"""PROVA do passo 2 da Stella — o sinal de vida HONESTO do PC (escrita ANTES do código; dono 05/12 08:17: "precisamos aproveitar
isso para nunca mais se repetir").
O caso real (05/12): a internet de casa caiu; um `git fetch` sem limite de tempo prendeu o laço do plantão desde 04/12; o coração
(uma linha à parte) seguiu batendo "vivo" e escondeu o travamento; o escudinho não religou; ninguém soube por horas.

O que é CERTO:
  1. Rede caída no meio da busca do código: a busca DESISTE dentro do prazo (não fica presa) e o estado diz online = falso + motivo.
  2. Rede de volta: a próxima busca traz o código; o estado diz online = verdadeiro e atualizado = verdadeiro (com o commit).
  3. O estado diz em que ETAPA o plantão está, desde quando e qual o PRAZO dela.
  4. A saúde tem três partes — vivo, online, atualizado — e o motivo quando uma falha.
  5. Pedido longo DENTRO do prazo = "trabalhando", nunca "travado" (decisão do dono de 03/12 19:50: não confundir trabalhando com morto).
  6. Etapa que passou do prazo = "travado", mesmo com o coração batendo.
  7. O escudinho RELIGA quando a saúde diz "travado".
  8. Um pedido "religar" na caixa faz o escudinho religar o plantão, mesmo com o plantão travado; o pedido vai para feitos/.
O que NUNCA pode acontecer:
  9. Usar a rede de verdade ou mexer em arquivo do projeto durante a prova.
 10. Apagar qualquer coisa da caixa além de mover o próprio pedido "religar" para feitos/.
Uso: python3 prova_plantao.py → "PROVA OK n/n" ou a lista do que falhou."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, sys, json, time, shutil, tempfile, subprocess, importlib
sys.dont_write_bytecode = True   # a prova não deixa rastro (__pycache__) no projeto
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = casa.raiz()
PL = casa.central()
casos, falhas = 0, []
def caso(nome, ok):
    global casos; casos += 1
    if not ok: falhas.append(nome)

GIT = shutil.which('git')   # o git DE VERDADE, guardado antes de a prova pôr o git falso no PATH
def git_sujo(): return ''.join(l for l in subprocess.run([GIT, '-C', RAIZ, 'status', '--porcelain', '--', 'work/stella/robos/argus', 'work/stella'], capture_output=True, text=True).stdout.splitlines(True) if '__pycache__' not in l)
antes = git_sujo()

# um mundo de mentira: caixa própria, um "git" falso no PATH que dorme (rede caída) ou responde (rede ok); nada de rede de verdade
T = tempfile.mkdtemp(prefix='prova_plantao_'); CX = os.path.join(T, 'caixa'); os.makedirs(os.path.join(CX, 'pedidos')); os.makedirs(os.path.join(CX, 'feitos'))
BIN = os.path.join(T, 'bin'); os.makedirs(BIN)
open(os.path.join(BIN, 'git'), 'w').write('#!/bin/sh\nif [ -f "%s/rede_caida" ]; then sleep 600; fi\ncase "$*" in *rev-parse*) echo abc123def456;; esac\nexit 0\n' % T)
os.chmod(os.path.join(BIN, 'git'), 0o755)
os.environ.update(PATH=BIN + os.pathsep + os.environ['PATH'], ARGUS_CAIXA=CX, ARGUS_PRAZO_REDE='3', ARGUS_PROVA='1')
sys.path.insert(0, PL)
try:
    import saude as S   # o juízo da saúde: um lugar só, lido pelo plantão, pelo escudinho, pela ponte e pelo app
except Exception as e:
    caso('existe work/stella/central/saude.py (%s)' % type(e).__name__, False); S = None

if S:
    # 1 · rede caída: desiste dentro do prazo e diz por quê
    open(os.path.join(T, 'rede_caida'), 'w').close(); t = time.time()
    r = S.busca_codigo(RAIZ)
    caso('1 rede caída: desiste dentro do prazo', time.time() - t < 10)
    caso('1 rede caída: online falso com motivo', r.get('online') is False and bool(r.get('motivo')))
    # 2 · rede de volta: traz e diz atualizado
    os.remove(os.path.join(T, 'rede_caida')); r = S.busca_codigo(RAIZ)
    caso('2 rede de volta: online e atualizado', r.get('online') is True and r.get('atualizado') is True and bool(r.get('commit')))
    # 3 e 4 · o estado tem etapa, desde, prazo; a saúde tem as três partes
    agora = time.time()
    e = {'vivo': agora, 'etapa': 'esperando pedidos', 'desde': agora - 5, 'prazo': 60, 'online': True, 'atualizado': True, 'commit': 'abc123'}
    s = S.saude(e, agora)
    caso('3/4 saúde com vivo, online, atualizado e situação', all(k in s for k in ('vivo', 'online', 'atualizado', 'situacao')))
    # 5 · pedido longo dentro do prazo = trabalhando
    e2 = dict(e, etapa='conferindo o app', desde=agora - 1800, prazo=5400)
    caso('5 pedido longo no prazo = trabalhando', S.saude(e2, agora)['situacao'] == 'trabalhando')
    # 6 · passou do prazo = travado, mesmo vivo
    e3 = dict(e, etapa='buscando o código', desde=agora - 3600, prazo=120)
    s3 = S.saude(e3, agora)
    caso('6 passou do prazo = travado (mesmo vivo)', s3['vivo'] and s3['situacao'] == 'travado' and 'buscando o código' in s3.get('motivo', ''))
    # 7 · o escudinho religa quando travado; não religa quando trabalhando
    caso('7 escudinho religa no travado', S.escudinho_decide(e3, agora, CX) == 'religar')
    caso('7 escudinho não religa no trabalhando', S.escudinho_decide(e2, agora, CX) is None)
    # 8 · pedido "religar" na caixa → religar, e o pedido vai para feitos/
    p = os.path.join(CX, 'pedidos', 'religar-1.json'); json.dump({'id': 'religar-1', 'religar': True}, open(p, 'w'))
    caso('8 pedido religar → religar', S.escudinho_decide(e, agora, CX) == 'religar')
    caso('8 o pedido religar foi para feitos/', not os.path.exists(p) and os.path.exists(os.path.join(CX, 'feitos', 'religar-1.json')))
    # 10 · nada além disso some da caixa
    outro = os.path.join(CX, 'pedidos', 'stella-x.json'); json.dump({'setor': 'stella'}, open(outro, 'w'))
    S.escudinho_decide(e, agora, CX)
    caso('10 outros pedidos ficam onde estão', os.path.exists(outro))

caso('9 nada mexido no projeto', git_sujo() == antes)
shutil.rmtree(T, ignore_errors=True)
print('PROVA OK %d/%d' % (casos, casos) if not falhas else 'FALHOU %d de %d:\n - ' % (len(falhas), casos) + '\n - '.join(falhas))
sys.exit(1 if falhas else 0)
