"""TESTE DO EMULADOR — o documento da Central (stellaMaquinas/pc, fatia 2) contra as REGRAS DE VERDADE da NUVEM (05/12).
Não é prova_* (as provas da Stella rodam no PC sem emulador): roda à mão quando a ponte ou a regra mudar.
  git show origin/nuvem/<ramo publicado no teste>:firestore.teste.rules > regras.rules   (firebase.json: firestore.rules = regras.rules, porta 8085)
  firebase emulators:exec --only firestore --project lafouch-teste "python3 emulador_maquina.py"
Resultado de 05/12 (regras do ramo nuvem/f124): 12/12 — aceita o PC contando esperando/trabalhando/travado/pausado/parado; recusa crachá
da nuvem, vencido, sem crachá, chave a mais e vivo inventado; só o dono lê."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import sys, json, time, base64, os, urllib.request, urllib.error, tempfile
sys.path.insert(0, casa.central())
import ponte_stella as PS
FS = 'http://127.0.0.1:8085/v1/projects/lafouch-teste/databases/(default)/documents'
def tok(**c):
    b = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
    base = {'iss': 'https://securetoken.google.com/lafouch-teste', 'aud': 'lafouch-teste', 'iat': int(time.time()), 'exp': int(time.time()) + 3600,
            'auth_time': int(time.time()), 'sub': c.get('uid', 'stella-pc'), 'user_id': c.get('uid', 'stella-pc'), 'firebase': {'sign_in_provider': 'custom'}}
    base.update(c); return b({'alg': 'none', 'typ': 'JWT'}) + '.' + b(base) + '.'
def manda(w, t):
    r = urllib.request.Request(FS + ':commit', data=json.dumps({'writes': [w]}).encode(), headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + t}, method='POST')
    try: urllib.request.urlopen(r, timeout=20); return 200
    except urllib.error.HTTPError as e: return e.code
def le(t):
    r = urllib.request.Request(FS + '/stellaMaquinas/pc', headers={'Authorization': 'Bearer ' + t})
    try: return 200, json.loads(urllib.request.urlopen(r, timeout=20).read())
    except urllib.error.HTTPError as e: return e.code, None
ate = int(time.time() * 1000) + 3600000
PC = tok(robo='argus', onde='pc', ate=ate); NUVEM = tok(robo='argus', onde='nuvem', ate=ate)
VENCIDO = tok(robo='argus', onde='pc', ate=int(time.time() * 1000) - 1000)
DONO = tok(uid='uvYpqxPJZjTsSE9SACouW0nZH4d2', email='jamalaliyassine@gmail.com', email_verified=True, sub='uvYpqxPJZjTsSE9SACouW0nZH4d2')
OUTRO = tok(uid='qualquer', email='x@y.com', sub='qualquer')
CX = tempfile.mkdtemp(); R = []
def caso(n, ok): R.append(ok); print(('ok    ' if ok else 'FALHA ') + n)
def est(**k):
    e = dict(vivo=time.time(), etapa='esperando pedidos', desde=time.time(), prazo=120, online=True, atualizado=True, commit='abc1234', pausado=False, fazendo=None); e.update(k)
    json.dump(e, open(os.path.join(CX, 'estado.json'), 'w'))
for nome, k in (('esperando', {}), ('trabalhando', dict(etapa='conferindo o app', prazo=5400, fazendo={'pedido': 'dono-1', 'setor': 'app', 'modo': 'completa', 'desde': time.time() - 60})),
                ('travado sem internet', dict(etapa='buscando o código', desde=time.time() - 3600, prazo=120, online=False, motivo_rede='a rede não respondeu em 120 s')),
                ('pausado', dict(pausado=True))):
    est(**k); w = PS.escrita_maquina(PS.maquina_campos(CX), FS)
    caso('a regra da NUVEM ACEITA o PC contando: ' + nome, manda(w, PC) == 200)
os.remove(os.path.join(CX, 'estado.json')); caso('a regra ACEITA "parado" (sem estado)', manda(PS.escrita_maquina(PS.maquina_campos(CX), FS), PC) == 200)
est(); w = PS.escrita_maquina(PS.maquina_campos(CX), FS)
caso('RECUSA o crachá da nuvem escrevendo no documento do PC', manda(w, NUVEM) == 403)
caso('RECUSA crachá vencido', manda(w, VENCIDO) == 403)
caso('RECUSA quem não tem crachá (nem o dono escreve a máquina)', manda(w, DONO) == 403)
w2 = json.loads(json.dumps(w)); w2['update']['fields']['extra'] = {'stringValue': 'x'}
caso('RECUSA chave fora da regra', manda(w2, PC) == 403)
w3 = json.loads(json.dumps(w)); w3.pop('updateTransforms'); w3['update']['fields']['vivo'] = {'timestampValue': '2020-01-01T00:00:00Z'}
caso('RECUSA vivo inventado (tem de ser a hora do servidor)', manda(w3, PC) == 403)
c, d = le(DONO); print('dono leu:', c, d and d['fields']['saude']['mapValue']['fields']['situacao']); caso('o DONO lê o que o PC contou (o último aceito: parado)', c == 200 and d['fields']['saude']['mapValue']['fields']['situacao']['stringValue'] == 'parado')
c, d = le(OUTRO); caso('outra pessoa NÃO lê', c == 403)
print('RESULTADO %d/%d' % (sum(R), len(R))); sys.exit(0 if all(R) else 1)
