# prova do tools/mesa.py entra com uma mesaEntra de mentira (a de verdade está no ramo da NUVEM, sem publicar)
import http.server, json, threading, subprocess, os, sys
RESP = {}; VISTO = []
class H(http.server.BaseHTTPRequestHandler):
    def do_POST(s):
        b = json.loads(s.rfile.read(int(s.headers['Content-Length'])))
        if s.path.endswith('/salaEntra'):
            VISTO.append(b); s.send_response(403); s.send_header('Content-Type', 'application/json'); s.end_headers(); s.wfile.write(b'{"motivo":"codigo"}'); return
        st, d = RESP.get(b['sessao'], (404, {'motivo': 'sem-mesa'}))
        if b['chave'] == 'errada' * 4: st, d = 403, {'motivo': 'chave'}
        s.send_response(st); s.send_header('Content-Type', 'application/json'); s.end_headers(); s.wfile.write(json.dumps(d).encode())
    def log_message(*a): pass
srv = http.server.HTTPServer(('127.0.0.1', 8899), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
env = dict(os.environ, MESA_FUNCOES='http://127.0.0.1:8899', SALA_FUNCOES='http://127.0.0.1:8899')
def roda(*a): p = subprocess.run([sys.executable, '/home/claude/lafouch/tools/mesa.py', *a], capture_output=True, text=True, env=env); return p.returncode, (p.stdout + p.stderr).strip()
ok = 0; casos = []
def caso(n, c): global ok; ok += bool(c); casos.append(('ok ' if c else 'FALHA ') + n)
K = 'k' * 43
caso('sem mesa aberta: não entra e diz por quê', 'não há mesa aberta' in roda('entra', 'APP', K)[1])
caso('chave errada: recusa', 'não confere' in roda('entra', 'APP', 'errada' * 4)[1])
RESP['APP'] = (200, {'ok': True, 'sessao': 'ESBOCO', 'codigo': '123456'})
caso('resposta para outra sessão: recusa', 'resposta estranha' in roda('entra', 'APP', K)[1])
RESP['APP'] = (200, {'ok': True, 'sessao': 'APP', 'codigo': '123456', 'vence': 1})
c, out = roda('entra', 'APP', K)
caso('mesa aberta: a porta do laboratório (salaEntra) recebe o código da NUVEM e o nome da sessão', 'entrando como APP' in out and VISTO == [{'codigo': '123456', 'sessao': 'APP'}])
caso('o código não aparece na saída', '123456' not in out)
caso('nome errado: recusa', 'sessão desconhecida' in roda('entra', 'XX', K)[1])
print('\n'.join(casos)); print('%d/%d' % (ok, len(casos))); print('saída do caso aberto:', out[:300])
