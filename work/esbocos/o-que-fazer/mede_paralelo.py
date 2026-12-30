# A MEDIDA DO PARALELO (30/12, a "cereja" do dono: "a leitura pode ser MUITO mais eficiente… fazendo ele ler em paralelo"): com o Intelecto que JÁ está ligado, sem religar nada —
# quantas leituras ao mesmo tempo ele aceita hoje (as vagas do servidor) e quanto tempo levam 4 leituras em fila × as mesmas 4 juntas. Só LÊ fichas inventadas (as de mede_arruma); nada é guardado.
import sys, os, json, time, threading, urllib.request
try: import numpy  # noqa: F401
except ImportError:   # o python do sistema não tem o que a Stella usa: roda com o MESMO python do plantão dela
    import glob
    for c in glob.glob('/proc/[0-9]*/cmdline'):
        try: A = open(c, 'rb').read().split(b'\0')
        except OSError: continue
        if len(A) > 1 and any(x.endswith(b'plantao.py') for x in A[1:3]) and b'python' in A[0] and A[0].decode() != sys.executable: os.execv(A[0].decode(), [A[0].decode(), os.path.abspath(__file__), *sys.argv[1:]])
    raise
import mede_arruma as A   # as fichas inventadas, e a casa
from intelecto import maior
diz = lambda *a: (print(*a, flush=True), open(SAIDA, 'a', encoding='utf-8').write(' '.join(map(str, a)) + '\n'))
SAIDA = os.path.join(os.path.dirname(A.SAIDA), 'paralelo.txt'); open(SAIDA, 'w', encoding='utf-8').close()
def le(i, R): t = time.time(); r = maior.vale(A.F[i][0], A.F[i][1], maior.PORTA); R[i] = (round(time.time() - t, 1), sorted(r.get('nao_valem') or []) if r.get('corrigiu') == 'sim' else [])
if __name__ == '__main__':
    for caminho in ('/props', '/slots'):
        try:
            d = json.load(urllib.request.urlopen('http://127.0.0.1:%d%s' % (maior.PORTA, caminho), timeout=20))
            diz(caminho, '→', json.dumps({k: d[k] for k in ('total_slots',) if k in d} if isinstance(d, dict) else [{k: s.get(k) for k in ('id', 'n_ctx', 'is_processing')} for s in d], ensure_ascii=False), '· n_ctx:', (d.get('default_generation_settings') or {}).get('n_ctx') if isinstance(d, dict) else '')
        except Exception as e: diz(caminho, 'não respondeu:', str(e)[:120])
    Q = [0, 1, 4, 7]   # quatro fichas com correção
    le(2, {})   # uma leitura antes, para o livro já estar lido pelo servidor
    for n in (1, 2, 4):
        R = {}; t = time.time()
        for i in Q[:n] * (4 // n): le(i, R) if n == 1 else None
        if n == 1: diz('EM FILA · 4 leituras, uma de cada vez: %.1f s no total · cada uma: %s' % (time.time() - t, [R[i][0] for i in Q])); continue
        tot = 0.0
        for lote in [Q[k:k + n] for k in range(0, 4, n)]:
            R = {}; t = time.time(); T = [threading.Thread(target=le, args=(i, R)) for i in lote]; [x.start() for x in T]; [x.join() for x in T]; tot += time.time() - t
            diz('  %d juntas: %.1f s · cada uma: %s · certas: %s' % (n, time.time() - t, [R[i][0] for i in lote], [R[i][1] == A.F[i][2] for i in lote]))
        diz('JUNTAS DE %d EM %d · as mesmas 4 leituras: %.1f s no total' % (n, n, tot))
