"""GENTE DE VERDADE FALANDO: quem é de onde, e como eles falam. PARADO: o espelho do espanhol já está feito (verdade/espelho_es_py.json).

    separa   no acervo, o Paraguai vem junto com a Argentina e o Uruguai. No rio da Prata o "ll" e o "y" soam como "sh"; no Paraguai não. O ouvido conta, pessoa por pessoa
    espelho  quem ficou na separação vira o espelho da língua: o ritmo, as pausas, o "s", e a melodia da pergunta e da afirmação
Pedidos: {"sotaque": {"pasta": "<o acervo>", "genero": "male_masculine", "falas_por_pessoa": 4}}
         {"espelho": {"sotaque": "<o resultado da separação>", "pasta": "<o acervo>", "ate_sh": 0.2, "nome": "espelho_es_py", "fonte": "…"}}

    python3 gente_de_verdade.py <pasta de sons> <lista.json {texto: arquivo}, ou -> <saída.json> "<fonte>"        (o espelho de falas que o dono já aprovou)"""
import collections, csv, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lugares        # (os cômodos da voz no caminho)
import librosa, numpy as np, ritmo

LLY = re.compile(r'll|y(?=[aeiouáéíóú])', re.I)
SH_TEXTO = re.compile(r'sh|x', re.I)                       # palavras que já têm "sh" na escrita: ficam de fora
DO_SUL = 'Rioplatense: Argentina, Uruguay, este de Bolivia, Paraguay'        # só este: quem escreveu o país já saiu


def pedido(p, saida, base):
    d = p.get('espelho') or p['sotaque']; no = lambda a: os.path.normpath(os.path.join(base, a)); pasta = d['pasta'] if os.path.isabs(d['pasta']) else no(d['pasta'])
    return espelho(d, pasta, json.load(open(no(d['sotaque']), encoding='utf-8')), saida) if p.get('espelho') else separa(d, pasta)


def _acervo(pasta):
    """as linhas do acervo: quem falou, o som e a frase"""
    return [r for f in ('train.tsv', 'dev.tsv', 'test.tsv') for p in [os.path.join(pasta, f)] if os.path.exists(p) for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t')]


def separa(d, pasta):
    """→ cada pessoa, com a parte do "ll" e do "y" que soou "sh": perto de 1 é do rio da Prata, perto de 0 é do Paraguai"""
    N, genero, P, F = int(d.get('falas_por_pessoa', 4)), d.get('genero', 'male_masculine'), collections.defaultdict(list), []
    for r in _acervo(pasta):
        if r['accents'].strip() == DO_SUL and (not genero or r['gender'] == genero): P[r['client_id']].append(r)
    for quem, L in P.items():
        tem = sh = 0; amostras = []
        for r in [r for r in L if LLY.search(r['sentence']) and not SH_TEXTO.search(r['sentence'])][:N]:
            try: s = _os_sons(os.path.join(pasta, 'clips', r['path']))
            except Exception as e: amostras.append({'arquivo': r['path'], 'erro': str(e)[:80]}); continue
            n, soou = len(LLY.findall(r['sentence'])), sum(1 for i, c in enumerate(s) if c in ('ʃ', 'ʒ') and not (i and s[i - 1] == 't'))        # o "ch" não conta
            tem += n; sh += min(soou, n); amostras.append({'arquivo': r['path'], 'frase': r['sentence'], 'll_y': n, 'sh': soou})
        if tem: F.append({'pessoa': quem[:10], 'id': quem, 'falas': len(L), 'idade': L[0]['age'], 'parte_sh': round(sh / tem, 2), 'll_y': tem, 'amostras': amostras})
    F.sort(key=lambda x: x['parte_sh']); ficam = [x for x in F if x['parte_sh'] <= 0.2]
    return {'sotaque': {'pessoas': len(F), 'sem_sh': len(ficam), 'falas_sem_sh': sum(x['falas'] for x in ficam)}, 'pessoas': F, 'falas': [{'arquivo': 'sotaque', 'ok': True, 'problemas': []}]}


def _os_sons(arq):
    import sons; return [p for som, _, _ in sons.tocados(librosa.load(arq, sr=16000)[0]) for p in som.split()]


def espelho(d, pasta, separou, saida):
    """→ o espelho das pessoas que ficaram, gravado na pasta de saída"""
    ficam = {p['id'] for p in separou.get('voz', separou)['pessoas'] if p['parte_sh'] <= float(d.get('ate_sh', 0.2))}; nome = d.get('nome', 'espelho') + '.json'
    e = mede([(os.path.join(pasta, 'clips', r['path']), r['sentence']) for r in _acervo(pasta) if r['client_id'] in ficam], d.get('fonte', '') + ' — %d pessoas' % len(ficam))
    json.dump(e, open(os.path.join(saida, nome), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return {'espelho': e, 'falas': [{'arquivo': nome, 'ok': True, 'problemas': []}]}


def mede(itens, fonte):
    """itens = [(o som, o texto)] → o espelho: o pouco, o meio e o muito (10, 50 e 90 de cada 100) de cada medida"""
    R, M = [], {True: [], False: []}
    for arq, texto in itens:
        try: y, _ = librosa.load(arq, sr=ritmo.SR)
        except Exception: continue
        d = ritmo.medir(y)
        if not d: continue
        R.append(d); m = ritmo.melodia(y)
        if m: M[texto.strip().endswith('?')].append(m)
    tres = lambda a: [round(float(np.percentile(a, p)), 2) for p in (10, 50, 90)] if len(a) else []; pausas = [p for d in R for p in d['pausas']]
    tom = lambda L: {**{k: tres([m[k] for m in L]) for k in ('sobe_st', 'cai_st', 'faixa_st')}, 'falas': len(L)}
    return {'fonte': fonte, 'falas': len(R), 'silabas_por_s': tres([d['sil_s'] for d in R]), 'pausa_curta_ms': tres([p for p in pausas if p < 250]), 'pausa_longa_ms': tres([p for p in pausas if p >= 250]),
            's_ms': tres([s for d in R for s in d['s_ms']]), 'pergunta': tom(M[True]), 'afirmacao': tom(M[False])}


if __name__ == '__main__':
    pasta, lista, saida, fonte = sys.argv[1:5]; texto = {a: t for t, a in json.load(open(lista, encoding='utf-8')).items()} if lista != '-' else {}
    r = mede([(f, texto.get(os.path.basename(f), '')) for f in sorted(glob.glob(pasta + '/*.mp3') + glob.glob(pasta + '/*.wav'))], fonte)
    json.dump(r, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(json.dumps(r, ensure_ascii=False))
