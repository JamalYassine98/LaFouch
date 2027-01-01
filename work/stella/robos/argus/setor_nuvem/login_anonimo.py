#!/usr/bin/env python3
# ARGUS · setor NUVEM · prova do LOGIN ANÔNIMO (03/12/2026, Fila 123): o LaFouch Teste entra anônimo no lafouch-teste
# (relatório de erro e sala do teste ao vivo); a LOJA REAL continua SEM login anônimo.
# Pergunta de fora, exatamente como o app (accounts:signUp com a chave pública do app), e apaga o anônimo que criou.
# As chaves públicas são lidas do próprio app, more a chave onde morar (no main, src/97-nuvem.js; no laboratório, src/nucleo/canal.js); nada é guardado nem mostrado.
# Uso: python3 work/stella/robos/argus/setor_nuvem/login_anonimo.py [saida.json]     → sai 0 se as duas provas passam; saida.json = o que viu, no molde do seguranca.py (PROVAS)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re, urllib.error, urllib.request

API = 'https://identitytoolkit.googleapis.com/v1/accounts:'


def chave(projeto):
    """a chave pública do app para este projeto, como está escrita no código dele: { p: '<projeto>', k: '<chave>' }"""
    for f in sorted(glob.glob(os.path.join(casa.raiz(), 'src', '**', '*.js'), recursive=True)):
        m = re.search(r"\bp: '%s', k: '([^']+)'" % re.escape(projeto), open(f, encoding='utf-8').read())
        if m: return m.group(1)
    sys.exit('não achei a chave pública de %s no código do app (src/)' % projeto)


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


casos = []
def ok(onde, o_que, devia, cond, veio):
    print(('  ok  ' if cond else ' FALHA ') + '%s: %s (%s)' % (onde, o_que, veio)); casos.append([onde, 'sem login', o_que, devia, cond, veio])

c, m = anonimo(chave('lafouch-teste'))
ok('lafouch-teste', 'o login anônimo do teste responde', True, c == 200, ('%d %s' % (c, m)).strip())
c, m = anonimo(chave('lafouch-2f6bd'))
ok('lafouch-2f6bd', 'a loja real continua SEM login anônimo', False, c == 400 and m.startswith('ADMIN_ONLY_OPERATION'), ('%d %s' % (c, m)).strip())
if len(sys.argv) > 1:
    with open(sys.argv[1], 'w', encoding='utf-8') as f: json.dump({'casos': casos}, f, ensure_ascii=False, indent=1)
falhas = sum(1 for x in casos if not x[4]); print(('%d FALHA(S)' % falhas) if falhas else 'login anônimo: tudo ok')
sys.exit(1 if falhas else 0)
