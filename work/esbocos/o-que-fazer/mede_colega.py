# A MEDIDA DO COLEGA (30/12, os robôs conversam entre si — dono: "a Elia pede ao Semp sobre o assunto" · "os robôs se comunicam entre si"): os robôs que têm ficha e ainda não conversam no app
# (o Titan, o Semp, a Lulinet, a Laulinet) conseguem PENSAR pelo caminho de todos (cerebro/livre.responde, com a ficha de cada um)? Falas INVENTADAS. Só LÊ e pensa: nada é guardado, nenhuma ferramenta que FAZ roda (cumpre=None).
import sys, os, json, pathlib
try: import numpy  # noqa: F401
except ImportError:   # o python do sistema não tem o que a Stella usa: roda com o MESMO python do plantão dela
    import glob
    for c in glob.glob('/proc/[0-9]*/cmdline'):
        try: A = open(c, 'rb').read().split(b'\0')
        except OSError: continue
        if len(A) > 1 and any(x.endswith(b'plantao.py') for x in A[1:3]) and b'python' in A[0] and A[0].decode() != sys.executable: os.execv(A[0].decode(), [A[0].decode(), os.path.abspath(__file__), *sys.argv[1:]])
    raise
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'colega.txt')
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
import time, livre
F = [('titan', 'Titan, quem é você e do que você cuida aqui?'), ('titan', 'Titan, um óculos de 300 mil com 15 por cento de desconto fica por quanto?'), ('titan', 'Titan, que versículo fala de paciência?'),
     ('semp', 'Semp, quem é você e do que você cuida aqui?'), ('semp', 'Semp, me dá uma ideia de post para o Dia dos Avós'),
     ('lulinet', 'Lulinet, quem é você e do que você cuida aqui?'), ('laulinet', 'Laulinet, quem é você e do que você cuida aqui?')]
if __name__ == '__main__':
    open(SAIDA, 'w', encoding='utf-8').close(); ok = 0
    for robo, fala in F:
        t = time.time(); L = []
        try: r = livre.responde(fala, [], log=L.append, robo=robo) or {}
        except Exception as e: diz('ERRO · %s · "%s": %s: %s' % (robo, fala, type(e).__name__, str(e)[:300])); continue
        f = ' '.join(str(r.get('fala') or '').split()); ok += bool(f) or r.get('escolha') == 'pedir ajuda'
        diz('%s · "%s" → escolheu: %s · em %.0f s · usou: %s\n   pensou: %s\n   disse: %s\n' % (robo.upper(), fala, r.get('escolha'), time.time() - t, [u[0] for u in r.get('usou') or []], ' '.join(str(r.get('penso') or '').split())[:300], f[:500] or '(nada)'))
    diz('===== responderam (ou pediram ajuda): %d de %d' % (ok, len(F)))
