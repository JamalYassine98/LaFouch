"""SEPARAR O PARAGUAI DENTRO DO RIOPLATENSE (dono 03/12 20:34: "a régua da Argentina é EXTREMAMENTE fácil de identificar, que é a única
que não queremos"). O Common Voice junta "Argentina, Uruguay, este de Bolivia, Paraguay" num sotaque só. A marca que separa: no rio da
Prata o "ll" e o "y" (antes de vogal) viram [ʃ]/[ʒ] ("ʃo" por "yo", "ʃave" por "llave"); no Paraguai NÃO (ll = [ʎ], y = [ʝ]/[ɟʝ]).
Para cada pessoa: até N falas que tenham "ll"/"y"; o ouvido fonético da régua (sons.ouvir, wav2vec2) escreve os sons de cada fala; conta
quantos [ʃ]/[ʒ] SOBRAM além dos que a frase já tem (o "ch" = [tʃ] não conta) contra quantos "ll"/"y" a frase tem.
  parte_sh ≈ 1 → rio da Prata (sai) · ≈ 0 → Paraguai ou leste da Bolívia (fica)
Pedido: {"setor": "voz", "id": "...", "sotaque": {"pasta": "<caminho do acervo>", "genero": "male_masculine", "falas_por_pessoa": 4}}"""
import os, csv, json, re, time, collections

LLY = re.compile(r'll|y(?=[aeiouáéíóú])', re.I)
SH_TEXTO = re.compile(r'sh|x', re.I)          # palavras que já têm "sh" na escrita (raras: show, flash, México)


def pessoas(pasta, genero):
    R = []
    for f in ('train.tsv', 'dev.tsv', 'test.tsv'):
        p = os.path.join(pasta, f)
        if os.path.exists(p): R += list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'))
    so = lambda a: a.strip() == 'Rioplatense: Argentina, Uruguay, este de Bolivia, Paraguay'   # quem escreveu Argentina/Uruguai já sai aqui
    P = collections.defaultdict(list)
    for r in R:
        if so(r['accents']) and (not genero or r['gender'] == genero): P[r['client_id']].append(r)
    return P


def ouvidos_fon(y):
    """só o ouvido fonético da régua (wav2vec2 de sons.py), sem o Whisper: os sons em ordem"""
    import torch, itertools, sons
    o = sons.ouvidos()
    with torch.no_grad():
        ids = o['m'](o['fe'](y, sampling_rate=16000, return_tensors='pt').input_values).logits.argmax(-1)[0].tolist()
    out = []
    for k, _ in itertools.groupby(ids):
        tok = o['v'][k]
        if tok not in ('<pad>', '<s>', '</s>', '<unk>'): out += tok.split()
    return out


def conta_sh(frase, s):
    """(quantos "ll"/"y" antes de vogal a frase tem, quantos [ʃ]/[ʒ] o ouvido fonético ouviu) — o "ch" = [tʃ] não conta."""
    return len(LLY.findall(frase)), sum(1 for i, c in enumerate(s) if c in ('ʃ', 'ʒ') and not (i and s[i - 1] == 't'))


def roda(pedido, saida, base='.'):
    import sons, librosa
    d = pedido['sotaque']; os.makedirs(saida, exist_ok=True); t = time.time()
    pasta = d['pasta'] if os.path.isabs(d['pasta']) else os.path.normpath(os.path.join(base, d['pasta']))
    N = int(d.get('falas_por_pessoa', 4)); P = pessoas(pasta, d.get('genero', 'male_masculine'))
    out = []
    for cid, L in P.items():
        boas = [r for r in L if LLY.search(r['sentence']) and not SH_TEXTO.search(r['sentence'])][:N]
        if not boas: continue
        esp = sh = 0; amostras = []
        for r in boas:
            try: s = ouvidos_fon(librosa.load(os.path.join(pasta, 'clips', r['path']), sr=16000)[0])
            except Exception as e:
                amostras.append({'arquivo': r['path'], 'erro': str(e)[:80]}); continue
            n_esp, n_sh = conta_sh(r['sentence'], s)
            esp += n_esp; sh += min(n_sh, n_esp)
            amostras.append({'arquivo': r['path'], 'frase': r['sentence'], 'll_y': n_esp, 'sh': n_sh})
        if esp: out.append({'pessoa': cid[:10], 'id': cid, 'falas': len(L), 'idade': L[0]['age'], 'parte_sh': round(sh / esp, 2), 'll_y': esp, 'amostras': amostras})
    out.sort(key=lambda x: x['parte_sh'])
    sem_sh = [o for o in out if o['parte_sh'] <= 0.2]
    res = {'setor': 'voz', 'sotaque': {'pessoas': len(out), 'sem_sh': len(sem_sh), 'falas_sem_sh': sum(o['falas'] for o in sem_sh)},
           'pessoas': out, 'falas': [{'arquivo': 'sotaque', 'ok': True, 'problemas': []}],
           'selo': False, 'estado': 'TESTE', 'minutos': round((time.time() - t) / 60, 1)}
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
