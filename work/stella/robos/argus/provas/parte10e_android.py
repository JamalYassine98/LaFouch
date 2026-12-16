# ARGUS · prova dos consertos do Android emulado (01/12, dúvidas da OBRA na completa da v642):
#  1 a rodada em que o app recebeu resposta da internet de fora NÃO vale (a La Moneda respondeu no claro e no escuro com o proxy morto)
#  2 os milissegundos do Android são AVISO; laço (tela que não para) continua travando
#  3 a coleta começa cada abertura LIMPA (nada vaza da anterior) e grava a tela ANTES das medidas de tempo
#  4 o bloqueio da internet de fora vale também para os pedidos nativos (DNS privado), e o prazo do escuro cabe as medidas
import sys, os, json, tempfile, shutil, re
A = '/home/claude/lafouch/work/stella/robos/argus'; sys.path[:0] = [os.path.join(A, 'motor'), os.path.join(A, 'setor_app')]
import emulador, tempo
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
D = tempfile.mkdtemp(); P = tempfile.mkdtemp()
pl = {'id': 'x', 'tela': 'Tela X', 'passos': [], 'temas': {}, 'conhecidos': {}}
json.dump(pl, open(os.path.join(P, 'x.json'), 'w'))
for t in ('claro', 'escuro'):
    os.makedirs(os.path.join(D, t))
    json.dump({'tema': t, 'letra': '1.0', 'tela_css': [407, 832, 407, 904, 3], 'conectado': True}, open(os.path.join(D, t, 'info-%s-1.0.json' % t), 'w'))
    for l in ('1.0', '1.15', '1.3'):
        e = {'id': 'x', 'tela': 'Tela X', 'pecas': [], 'familia': {}, 'versao': ''}
        if t == 'escuro' and l == '1.0': e['tempo'] = {'abrir_ms': tempo.ABRIR_MS + 4000, 'toques': [['Botão', tempo.TOQUE_MS + 900]], 'sozinha': 0}
        json.dump(e, open(os.path.join(D, t, 'x-%s-%s.json' % (t, l)), 'w'))
open(os.path.join(D, 'claro', 'claro-logcat.txt'), 'w').write("12-01 I CapacitorCookies: Setting cookie 'A=1' at: 'https://localhost/x'\n")
open(os.path.join(D, 'escuro', 'escuro-logcat.txt'), 'w').write("12-01 I CapacitorCookies: Setting cookie 'PHPSESSID=1; path=/' at: 'https://www.lamoneda.com.py/cotizaciones'\n")
emulador.familia.mede_tela = lambda *a, **k: []
r = emulador.compara_tudo(D, P)
fora = [x for x in r['faltou'] if 'internet de fora' in x]
ok('resposta da internet de fora = a rodada do tema não vale', len(fora) == 1 and fora[0].startswith('escuro') and 'lamoneda' in fora[0], str(fora))
ok('o próprio app (localhost) não conta como internet de fora', not any(x.startswith('claro') and 'internet' in x for x in r['faltou']))
ok('milissegundos do Android = aviso, nunca falha', len(r['tempo_aviso']) == 2 and not r['tempo'], str(r['tempo']))
e = json.load(open(os.path.join(D, 'escuro', 'x-escuro-1.0.json'))); e['tempo'] = {'abrir_ms': 100, 'toques': [], 'sozinha': tempo.SOZINHA_MAX + 5}
json.dump(e, open(os.path.join(D, 'escuro', 'x-escuro-1.0.json'), 'w')); r = emulador.compara_tudo(D, P)
ok('tela que não para (laço) continua travando', any('muda sozinha' in x for x in r['tempo']), str(r['tempo']))
C = open(os.path.join(A, 'setor_app/no_emulador/coleta.py')).read()
ab = C[C.index('def abre('):C.index('pasta = os.environ')]
ok('cada abertura começa limpa (apaga a origem do app antes de pôr a loja)', 'Storage.clearDataForOrigin' in ab and ab.index('Storage.clearDataForOrigin') < ab.index('loja.POE'))
ok('a limpeza é feita numa página quieta (sem o app rodando): o que o app grava sozinho ao abrir (lf_boas no APK) não parece vazamento',
   "url=QUIETA" in ab and '#test' not in ab[:ab.index('Storage.clearDataForOrigin')] and "QUIETA = ORIGEM + '/version.json'" in C)
lp = C[C.index('for pl in retratos:'):]
ok('a tela é gravada antes das medidas de tempo', lp.index("json.dump(r, open(os.path.join(OUT, nome + '.json')") < lp.index("if LETRA == '1.0' and TEMA == 'escuro':"))
S = open(os.path.join(A, 'setor_app/no_emulador/roda.sh')).read()
ok('sem internet de fora também para os pedidos nativos (DNS privado), e sem o proxy morto', 'private_dns_specifier' in S and 'http_proxy 127.0.0.1:9' not in S)
W = open('/home/claude/lafouch/.github/workflows/argus-android.yml').read()
ok('o prazo do job cabe as medidas do escuro (3600 s) e as outras letras', int(re.search(r'timeout-minutes: (\d+)', W).group(1)) >= 120 and 'echo 3600' in S)
shutil.rmtree(D); shutil.rmtree(P)
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
