#!/usr/bin/env python3
# ARGUS · setor NUVEM · prova do LOGIN ANÔNIMO (03/12/2026, Fila 123): o LaFouch Teste entra anônimo no lafouch-teste
# (relatório de erro e sala do teste ao vivo); a LOJA REAL continua SEM login anônimo.
# Pergunta de fora, exatamente como o app (accounts:signUp com a chave pública do app), e apaga o anônimo que criou.
# As chaves públicas são lidas do próprio app (src/97-nuvem.js: NV = loja, NV_T = teste); nada é guardado nem mostrado.
# Uso: python3 work/stella/robos/argus/setor_nuvem/login_anonimo.py      → sai 0 se as duas provas passam
import json, os, re, sys, urllib.error, urllib.request

def _raiz():   # a raiz do projeto (a pasta que tem src/97-nuvem.js), onde quer que este arquivo esteja
    d = os.path.dirname(os.path.abspath(__file__))
    while d != os.path.dirname(d) and not os.path.exists(os.path.join(d, 'src', '97-nuvem.js')):
        d = os.path.dirname(d)
    return d
RAIZ = _raiz()
API = 'https://identitytoolkit.googleapis.com/v1/accounts:'


def chave(nome, projeto):
    src = open(os.path.join(RAIZ, 'src', '97-nuvem.js'), encoding='utf-8').read()
    m = re.search(r"var %s = \{ p: '%s', k: '([^']+)' \}" % (nome, projeto), src)
    if not m: sys.exit('não achei a chave pública de %s (%s) no src/97-nuvem.js' % (projeto, nome))
    return m.group(1)


def pede(acao, k, corpo):
    r = urllib.request.Request(API + acao + '?key=' + k, data=json.dumps(corpo).encode(), headers={'Content-Type': 'application/json'})
    try: return 200, json.load(urllib.request.urlopen(r, timeout=20))
    except urllib.error.HTTPError as e:
        try: return e.code, json.load(e)
        except Exception: return e.code, {}


def anonimo(k):
    """(código, motivo) do signUp anônimo; apaga o anônimo criado, se criou."""
    c, j = pede('signUp', k, {'returnSecureToken': True})
    if c == 200 and j.get('idToken'): pede('delete', k, {'idToken': j['idToken']})
    return c, (j.get('error') or {}).get('message', '')


falhas = 0
def ok(cond, texto):
    global falhas
    print(('  ok  ' if cond else ' FALHA ') + texto)
    if not cond: falhas += 1

c, m = anonimo(chave('NV_T', 'lafouch-teste'))
ok(c == 200, 'o login anônimo do teste responde (lafouch-teste: %d %s)' % (c, m))
c, m = anonimo(chave('NV', 'lafouch-2f6bd'))
ok(c == 400 and m.startswith('ADMIN_ONLY_OPERATION'), 'a loja real continua SEM login anônimo (lafouch-2f6bd: %d %s)' % (c, m))
print(('%d FALHA(S)' % falhas) if falhas else 'login anônimo: tudo ok')
sys.exit(1 if falhas else 0)
