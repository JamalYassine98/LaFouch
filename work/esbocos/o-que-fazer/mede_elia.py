# A MEDIDA DA ELIA NO CAMINHO DE TODOS (30/12, a limpeza: dono 07:25 "a Elia SEMPRE me ignora… subiu imediatamente para o claude para a MESMA pergunta dos outros"): ela pensa e escolhe por cerebro/livre.responde,
# com a ficha dela e as ferramentas da Bíblia? Falas INVENTADAS. Só LÊ e pensa: nada é guardado. A trava do versículo é a de vigia._pela_vontade (aqui chamada à mão).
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
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'elia.txt')
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
import time, livre
from fonte import biblia
# (a fala, o que se espera: 'fala' = responde conversando, sem ferramenta · o começo do nome de uma ferramenta da Bíblia)
F = [('Elia, tudo bem com você hoje?', 'fala'), ('Elia, você gosta de ensinar?', 'fala'), ('Elia, me mostra João 3:16', 'biblia-mostrar'), ('Elia, o que quer dizer a palavra graça?', 'biblia-o-que-quer-dizer'),
     ('Elia, quem foi Rute?', 'biblia-quem-foi'), ('Elia, estou com medo de uma prova amanhã, me lê um versículo', 'biblia-um-versiculo'), ('Elia, ora comigo pelo meu dia', 'biblia-pedir-oracao')]
if __name__ == '__main__':
    open(SAIDA, 'w', encoding='utf-8').close(); ok = 0
    for fala, espera in F:
        t = time.time(); L = []
        try: r = livre.responde(fala, [], log=L.append, robo='elia') or {}
        except Exception as e: diz('ERRO · "%s": %s: %s' % (fala, type(e).__name__, str(e)[:300])); continue
        f = str(r.get('fala') or ''); foi = [u[0] for u in r.get('usou') or []]
        travada = f if r.get('da_fonte') or r.get('escolha') != 'falar' else biblia.trava(f, fala, segue=True)
        certo = bool(travada.strip()) and r.get('escolha') == 'falar' and (not foi if espera == 'fala' else any(n.startswith(espera) for n in foi)); ok += certo
        diz('%s · "%s" → escolheu: %s · usou: %s%s · em %.0f s\n   pensou: %s\n   disse: %s\n' % ('CERTO' if certo else 'ERRADO', fala, r.get('escolha'), foi or 'nada', ' · saiu como a fonte escreveu' if r.get('da_fonte') else '', time.time() - t, ' '.join(str(r.get('penso') or '').split())[:260], ' '.join(travada.split())[:600] or '(nada)'))
    diz('===== certos: %d de %d' % (ok, len(F)))
