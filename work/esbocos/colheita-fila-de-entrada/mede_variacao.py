import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# MEDE A VARIAÇÃO DA MEMÓRIA (TRACO, 19/12; dono: "por que a memória não escolhe novas frases em vez da mesma pela mesma pergunta?") — SÓ
# LEITURA: a mesma frase N vezes seguidas pela memória de verdade (aprende.pronta), no mesmo processo, com o Intelecto que está de pé.
# Mostra, a cada vez: as peças que foram ao maior, a fala que ele montou, e a lição que a memória ANOTOU como "a última" (a que ela
# evita na vez seguinte). Não conta uso nem grava nada (o contador é trocado por um de mentira).   python3 mede_variacao.py
import json
sys.path[:0] = [casa.memoria(), casa.cerebro()]; import aprende
aprende._usou = lambda L: None   # nada é gravado
VISTO = []
_monta = aprende._intelecto_monta
def espia(pergunta, f, licoes):
    m = _monta(pergunta, f, licoes); VISTO.append(([l['resposta'] for l in licoes][:3], len(licoes), m)); return m
aprende._intelecto_monta = espia
FRASES = ['Bom dia Argus', 'Argus', 'Argus, tudo bem?', 'Argus, hoje o dia foi puxado, viu', 'Boa noite Argus']
N = 6
for fr in FRASES:
    print('\n=== "%s"' % fr); ditas = []
    for i in range(N):
        VISTO.clear(); r = aprende.pronta('argus', fr, conta=True)
        if not r or not r.get('resposta'): print('  %d · a memória não respondeu (%s)' % (i + 1, r)); continue
        ditas.append(r['resposta'])
        pecas, quantas, m = VISTO[-1] if VISTO else ([], 0, 'o maior não foi chamado (sorteio)')
        ult = [(k, (l.get('resposta') or '')[:50]) for k, l in aprende._ULTIMA.items() if k[0] == 'argus'][-1:]
        print('  %d · DISSE: %s' % (i + 1, r['resposta'][:70]))
        print('      as peças (de %d): %s' % (quantas, ' | '.join(p[:40] for p in pecas)))
        print('      o maior: %s · ANOTOU como a última: %s' % ((m[0][:50] if isinstance(m, tuple) else m), ult[0][1] if ult else '—'))
    print('  → %d falas, %d diferentes; iguais seguidas: %d' % (len(ditas), len(set(ditas)), sum(a == b for a, b in zip(ditas, ditas[1:]))))
