# A FUMAÇA DA FALA (29/12 22:25, depois de duas quebras minhas no mesmo dia): UMA fala de verdade pela vontade dela (livre.responde), com o código e o livro que estão no ar, antes de eu dizer
# ao dono que a conversa está funcionando. Nenhuma ferramenta roda, nada é guardado. Diz FUNCIONA ou o erro.
import sys, os, json, pathlib
try: import numpy  # noqa: F401
except ImportError:   # o python do sistema não tem o que a Stella usa: roda com o MESMO python do plantão dela
    import glob
    for c in glob.glob('/proc/[0-9]*/cmdline'):
        try: A = open(c, 'rb').read().split(b'\0')
        except OSError: continue
        if len(A) > 1 and any(x.endswith(b'plantao.py') for x in A[1:3]) and b'python' in A[0] and A[0].decode() != sys.executable: os.execv(A[0].decode(), [A[0].decode(), os.path.abspath(__file__)])
    raise
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]
import time, traceback
import livre
from fonte import ferramentas
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'fumaca-da-fala.txt'); open(SAIDA, 'w', encoding='utf-8').close()
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
if __name__ == '__main__':
    ferramentas.viva = lambda nome, *a, **k: 'nada'
    for frase in sys.argv[1:] or ['Boa noite, Stella. Tudo bem com você?', 'Me passa o que levar num piquenique, em formato de lista.']:
        t = time.time()
        try: q = livre.responde(frase, (), log=lambda *a: None) or {}; diz('FUNCIONA (%.0f s) · %s → escolha %s · fala: %r' % (time.time() - t, frase, q.get('escolha'), str(q.get('fala') or '')[:400]))
        except Exception: diz('ERRO · %s\n%s' % (frase, traceback.format_exc()[-900:]))
