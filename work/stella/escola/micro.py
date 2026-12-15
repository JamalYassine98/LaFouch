import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# MICRO TESTES DO INTELECTO MAIOR (dono 15/12 11:50): a frase (ou a conversa em turnos) → ele INTERPRETA → a memória dá as palavras (as gavetas mais
# perto, achadas pelo intelecto menor, com os jeitos e as respostas da colheita) → ele devolve a resposta ou uma PERGUNTA para sanar a dúvida,
# só com palavras da memória. SÓ MEDE: nada vai ao cérebro; a nota é do professor, que lê cada saída (o programa só registra). Uso: micro.py
import os, json, glob, time
sys.path[:0] = [casa.cerebro(), casa.escola()]
import intelecto, treina

FORMA = {'type': 'object', 'properties': {
    'interpretacao': {'type': 'string'}, 'gaveta': {'type': 'integer'}, 'tipo': {'type': 'string', 'enum': ['resposta', 'pergunta']}, 'fala': {'type': 'string'}},
    'required': ['interpretacao', 'gaveta', 'tipo', 'fala'], 'additionalProperties': False}
PEDIDO = ('Você recebe a conversa e a MEMÓRIA: gavetas numeradas, cada uma com jeitos de dizer e respostas. '
          'Em "interpretacao" escreva o que a última fala quer dizer. Em "gaveta" o número da gaveta da memória que corresponde (0 se nenhuma). '
          'Se a fala já é clara, "tipo" é "resposta" e "fala" responde usando as palavras das respostas da gaveta. '
          'Se falta algo para atender, "tipo" é "pergunta" e "fala" é uma pergunta curta que sana a dúvida, com palavras da memória. '
          'Só use palavras que estão na memória ou na conversa.')


def colheita():
    D = {}
    for p in glob.glob(os.path.join(casa.escola('intelecto', 'colheita'), '*', '*.jsonl')):
        if os.path.basename(os.path.dirname(p)) == 'estudo': continue
        for l in open(p, encoding='utf-8'):
            x = json.loads(l); D[(x.get('situacao'), x.get('lingua'))] = x
    return D


def memoria(L, D, frases, robo, quem, lg, k=5):
    """as gavetas mais perto das frases (as últimas primeiro) → [(nome, nota, jeitos, respostas)]"""
    import numpy as np
    V = L['gavetas'].get(lg); out = []; vistos = set()
    for fr in frases:
        s = intelecto.notas(V, L['m'].encode([intelecto.cl(fr)], normalize_embeddings=True, show_progress_bar=False)[0], robo, quem)
        for i in np.argsort(-s)[:k]:
            sit, of, lgg = str(V['nomes'][i]).split('|')
            if (sit, lgg) in vistos or (sit, lgg) not in D: continue
            vistos.add((sit, lgg)); x = D[(sit, lgg)]
            out.append((sit, round(float(s[i]), 3), [j.replace('{robo}', '').strip(' ,') for j in x['jeitos'][:4]], [r for r in x['respostas'][:3]]))
        if len(out) >= k: break
    return out[:k + 3]


def roda(log=print):
    M = json.load(open(casa.escola('intelecto', 'micro', 'micro.json'), encoding='utf-8')); D = colheita()
    L = intelecto.ligado()
    if not L: raise SystemExit('o intelecto menor não está pronto (sem torch ou sem regua.json)')
    R = []
    with treina._gerador_ligado(log) as anota:
        def um(conversa, robo, quem, lg, rotulo):
            mem = memoria(L, D, [t for t in reversed([c['texto'] for c in conversa if c['de'] == 'cliente'])], robo, quem, lg)
            txt = '\n'.join('[%d] situação: %s\n    jeitos: %s\n    respostas: %s' % (i + 1, s, ' | '.join(j), ' | '.join(r)) for i, (s, n, j, r) in enumerate(mem))
            user = 'CONVERSA:\n%s\n\nMEMÓRIA:\n%s' % ('\n'.join('%s: %s' % (c['de'], c['texto']) for c in conversa), txt)
            f, seg, n, tm = anota(PEDIDO, user, FORMA, 160)
            g = f.get('gaveta'); esc = mem[g - 1][0] if isinstance(g, int) and 1 <= g <= len(mem) else None
            R.append({'rotulo': rotulo, 'conversa': conversa, 'memoria': [(s, n) for s, n, _, _ in mem], 'saida': f, 'gaveta_escolhida': esc, 's': seg})
            log('%s · %.1f s\n   memória: %s\n   ele: %s' % (conversa[-1]['texto'], seg, [(s, n) for s, n, _, _ in mem[:3]], json.dumps(f, ensure_ascii=False)[:300]))
            return f
        for q in M['soltas']: um([{'de': 'cliente', 'texto': q['frase']}], q['robo'], q['quem'], q['lingua'], {'frase': q['frase'], 'gabarito': q['gabarito_situacao']})
        for c in M['conversas']:
            conv = []
            for t in c['turnos']:
                conv.append({'de': 'cliente', 'texto': t}); f = um(list(conv), c['robo'], c['quem'], c['lingua'], {'conversa': c['nome']})
                conv.append({'de': c['robo'], 'texto': f.get('fala', '')})
    json.dump(R, open(casa.pc_escola('candidatos', treina.GERADOR[0], 'micro-%s.json' % time.strftime('%Y%m%d-%H%M'), materia='intelecto'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log('MICRO: %d saídas guardadas' % len(R)); return R


if __name__ == '__main__': roda()
