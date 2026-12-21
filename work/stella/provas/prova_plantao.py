import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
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
import os, sys, json, time, shutil, tempfile, subprocess, importlib, importlib.machinery
sys.dont_write_bytecode = True   # a prova não deixa rastro (__pycache__) no projeto
# a prova NUNCA toca a Central de verdade do PC (caso real de 05/12 15:05: rodada no PC, ela apagou a pausa.json de verdade porque
# o escudinho pega o endereço da casa — D:\LaFouch\Stella\central — e a prova só trocava a caixa e o estado). Todo endereço do PC vira de mentira:
PC_DE_MENTIRA = tempfile.mkdtemp(prefix='prova_pc_'); os.environ['STELLA_PC'] = PC_DE_MENTIRA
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

    # 11 e 12 · o PLANTÃO de verdade usa a saúde: com a rede caída, a busca volta no prazo e o estado conta; depois, esperando
    roda = ('import sys, json, importlib.util as U; s = U.spec_from_file_location("plantao_central", %r)\n'   # nome próprio: o motor também tem um plantao.py
            'PL = U.module_from_spec(s); s.loader.exec_module(PL)\n'
            'PL.atualiza_argus(); PL.entra("esperando pedidos")\n'
            'print(json.dumps(json.load(open(PL.os.path.join(PL.CX, "estado.json")))))') % os.path.join(PL, 'plantao.py')
    amb = dict(os.environ, HOME=T)   # o ~/.argus do PC de verdade nunca é lido nem escrito pela prova
    def roda_plantao():   # com prazo e matando o grupo todo: um plantão que fica preso reprova, não prende a prova
        p = subprocess.Popen([sys.executable, '-c', roda], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=amb, cwd=T, start_new_session=True)
        try: out, _ = p.communicate(timeout=30); return p.returncode, out
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, 9); p.communicate(); return None, ''
    open(os.path.join(T, 'rede_caida'), 'w').close(); t = time.time()
    rc, out = roda_plantao()
    try: est = json.loads(out.strip().splitlines()[-1])
    except Exception: est = {}
    caso('11 plantão com rede caída: a busca volta no prazo (%.0f s)' % (time.time() - t), rc == 0)
    caso('11 plantão com rede caída: o estado diz sem internet, com motivo', est.get('online') is False and bool(est.get('motivo_rede')))
    caso('12 depois da busca, o estado diz a etapa, desde e prazo', est.get('etapa') == 'esperando pedidos' and est.get('desde') and est.get('prazo'))
    caso('12 a saúde lida do estado: vivo e esperando', S.saude(est)['vivo'] and S.saude(est)['situacao'] == 'esperando')
    os.remove(os.path.join(T, 'rede_caida'))
    rc, out = roda_plantao()
    try: est = json.loads(out.strip().splitlines()[-1])
    except Exception: est = {}
    caso('11 plantão com rede de volta: online e atualizado', est.get('online') is True and est.get('atualizado') is True)

    # 13 · o pedido "religar" é do escudinho: o plantão não o pega como conferência (deixa onde está)
    CX2 = os.path.join(T, 'caixa13'); os.makedirs(os.path.join(CX2, 'pedidos'))
    rel = os.path.join(CX2, 'pedidos', 'religar-2.json'); json.dump({'id': 'religar-2', 'religar': True}, open(rel, 'w'))
    r13 = subprocess.run([sys.executable, '-c', 'import importlib.util as U; s = U.spec_from_file_location("plantao_central", %r)\n'
                          'PL = U.module_from_spec(s); s.loader.exec_module(PL); PL.uma()' % os.path.join(PL, 'plantao.py')],
                         capture_output=True, text=True, timeout=60, env=dict(amb, ARGUS_CAIXA=CX2), cwd=T)
    caso('13 o plantão deixa o pedido religar para o escudinho', r13.returncode == 0 and os.path.exists(rel))

    # 14 · o ESCUDINHO de verdade (stella.pyw, com o Windows de mentira): religa quando a saúde diz travado e atende o pedido religar
    import types, importlib.util as U
    ic = U.spec_from_file_location('icone_prova', os.path.join(PL, 'stella.pyw'), loader=importlib.machinery.SourceFileLoader('icone_prova', os.path.join(PL, 'stella.pyw')))
    I = U.module_from_spec(ic); ic.loader.exec_module(I)
    CX3 = os.path.join(T, 'caixa14'); os.makedirs(os.path.join(CX3, 'pedidos'))
    I.CAIXA, I.ESTADO, I.CASA = CX3, os.path.join(CX3, 'estado.json'), T
    ligou = []
    class ProcFalso:
        pid = 1; returncode = None
        def poll(self): return None
        def terminate(self): pass
        def wait(self, *a): return 0
    I.wsl = lambda comando, **kw: (ligou.append(comando), ProcFalso())[1]
    I.Junto = lambda: types.SimpleNamespace(poe=lambda p: None)
    pl = I.Plantao(); pl.liga(); ligou.clear(); pl.desde = time.time() - 600
    agora = time.time()
    json.dump(dict(e, vivo=agora, etapa='conferindo o app', desde=agora - 1800, prazo=5400), open(I.ESTADO, 'w'))
    pl.vigia(); caso('14 escudinho: trabalhando no prazo = não religa', not ligou)
    json.dump(dict(e, vivo=agora, etapa='buscando o código', desde=agora - 3600, prazo=120), open(I.ESTADO, 'w'))
    pl.vigia(); caso('14 escudinho: travado (coração batendo) = religa e diz por quê', len(ligou) == 1 and 'prazo' in pl.motivo)
    caso('14 escudinho: o Argus diz travado, em vermelho', pl.estado()[0] == 'vermelha' and 'travado' in pl.estado()[1])
    ligou.clear(); pl.quedas = []; pl.desde = time.time() - 600   # o pedido chega depois da 1ª batida (recém-ligado, o escudinho espera até 60 s)
    json.dump(dict(e, vivo=time.time(), etapa='esperando pedidos', desde=time.time(), prazo=120), open(I.ESTADO, 'w'))
    json.dump({'id': 'religar-3', 'religar': True}, open(os.path.join(CX3, 'pedidos', 'religar-3.json'), 'w'))
    pl.vigia(); caso('14 escudinho: pedido religar = religa', len(ligou) == 1 and os.path.exists(os.path.join(CX3, 'feitos', 'religar-3.json')))

    # 14b · gravar o estado com alguém lendo (caso de 05/12: 6 "Permission denied" no estado.json, o escudinho lendo no mesmo instante)
    import saude as _S
    _alvo = os.path.join(T, 'grava', 'estado.json'); _rep = os.replace; _falhas = [3]
    def _troca(a, b):
        if _falhas[0] > 0: _falhas[0] -= 1; raise PermissionError(13, 'Permission denied (o escudinho está lendo)')
        return _rep(a, b)
    os.replace = _troca
    try:
        caso('14b o intelecto segura 3 vezes: grava espera ele soltar e grava inteiro', _S.grava(_alvo, {'vivo': 1}) is True and json.load(open(_alvo)) == {'vivo': 1})
        _falhas[0] = 999
        caso('14b o intelecto nunca solta: não quebra, não deixa sobra e o arquivo anterior fica inteiro', _S.grava(_alvo, {'vivo': 2}, pausa=0.001) is False
             and json.load(open(_alvo)) == {'vivo': 1} and not [f for f in os.listdir(os.path.dirname(_alvo)) if f.endswith('.tmp')])
    finally: os.replace = _rep
    caso('14b o plantão e o escudinho gravam só pelo saude.grava', 'S.grava(' in open(os.path.join(PL, 'plantao.py'), encoding='utf-8').read()
         and 'os.replace' not in open(os.path.join(PL, 'stella.pyw'), encoding='utf-8').read().split('def novidades')[0])

    caso('14c a prova nunca toca a Central de verdade (pausa, estado e pedidos são de mentira)', all(str(x).startswith((PC_DE_MENTIRA, T)) for x in (I.PAUSA, I.ESTADO, I.CAIXA))
         and casa.pc_central().startswith(PC_DE_MENTIRA))

    # 15 · a cópia OFICIAL é uma só (a instalada): qualquer outra não liga o plantão, abre a oficial e anota onde estava
    OF = os.path.join(T, 'oficial'); os.makedirs(OF); I.CASA = OF
    PECA = lambda n: casa.stella(n) if n == 'casa.py' else os.path.join(PL, n)   # a casa mora em work/stella; as outras peças na central
    for n in I.PECAS: shutil.copy(PECA(n), os.path.join(OF, n))   # a oficial instalada (com a casa: os endereços do PC)
    caso('15 a cópia do repositório não é a oficial', not I.oficial())
    abriu = []
    caso('15 cópia que não é a oficial = recusa', I.recusa_se_copia(abre=abriu.append) is True)
    caso('15 a recusa abre a oficial e anota onde a cópia estava', abriu == [os.path.join(OF, 'stella.pyw')]
         and os.path.abspath(I.__file__) in open(os.path.join(OF, 'recusas.txt'), encoding='utf-8').read())
    I.__file__ = os.path.join(OF, 'stella.pyw'); abriu.clear()
    caso('15 a oficial não se recusa', I.oficial() and I.recusa_se_copia(abre=abriu.append) is False and not abriu)

    # 16 · a oficial se atualiza sozinha pelo que o plantão trouxe: nunca código quebrado, nunca no meio de um pedido
    repo = {n: open(PECA(n), 'rb').read() for n in I.PECAS}
    caso('16 a casa anda junto com o escudinho (os endereços do PC num lugar só)', 'casa.py' in I.PECAS and 'CAIXA = casa.pc_central()' in open(os.path.join(PL, 'stella.pyw'), encoding='utf-8').read())
    ler = lambda n: repo.get(n)
    caso('16 em dia = nada a trocar', I.novidades(ler) == {})
    repo['saude.py'] = repo['saude.py'] + b'\n# versao nova\n'
    caso('16 mudou no repositório = traz a peça nova', list(I.novidades(ler)) == ['saude.py'])
    quebrado = dict(repo, **{'stella.pyw': b'def x(:\n'})
    caso('16 código quebrado nunca é instalado', I.novidades(lambda n: quebrado.get(n)) == {})
    caso('16 faltou uma peça = não troca nada', I.novidades(lambda n: None if n == 'stella.pyw' else repo[n]) == {})
    trocou = []
    json.dump(dict(e, vivo=time.time(), fazendo={'setor': 'app', 'pedido': 'x', 'desde': time.time()}), open(I.ESTADO, 'w'))
    caso('16 no meio de um pedido = espera', I.atualiza_se_preciso(pl, ler, relanca=lambda: trocou.append(1)) is False and not trocou)
    json.dump(dict(e, vivo=time.time(), etapa='esperando pedidos', desde=time.time(), prazo=120, fazendo=None), open(I.ESTADO, 'w'))
    caso('16 esperando = troca e se reabre', I.atualiza_se_preciso(pl, ler, relanca=lambda: trocou.append(1)) is True and trocou == [1]
         and open(os.path.join(OF, 'saude.py'), 'rb').read() == repo['saude.py'])
    caso('16 depois de trocar, está em dia', I.novidades(ler) == {})

    # 16b · o nome é STELLA (dono 05/12 13:56: o escudinho é a Stella no PC): instalar põe stella.pyw em %LOCALAPPDATA%\Stella,
    #       aposenta a casa antiga (%LOCALAPPDATA%\Argus vai inteira para dentro da nova, nada apagado) e troca o "liga junto"
    LA = os.path.join(T, 'localappdata'); AD = os.path.join(T, 'appdata'); INI = os.path.join(AD, 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')
    os.makedirs(os.path.join(LA, 'Argus')); os.makedirs(INI); open(os.path.join(LA, 'Argus', 'icone.pyw'), 'w').write('# o velho')
    open(os.path.join(INI, 'Argus.pyw'), 'w').write('# liga o velho')
    _ad = os.environ.get('APPDATA'); os.environ['APPDATA'] = AD
    _f, _c, _ca = I.__file__, I.CASA, I.CASA_ANTIGA; I.__file__ = os.path.join(PL, 'stella.pyw'); I.CASA = os.path.join(LA, 'Stella'); I.CASA_ANTIGA = os.path.join(LA, 'Argus')
    try: I.instalar()
    finally:
        I.__file__, I.CASA, I.CASA_ANTIGA = _f, _c, _ca
        if _ad is None: os.environ.pop('APPDATA', None)
        else: os.environ['APPDATA'] = _ad
    caso('16b instalar: stella.pyw, saude.py e casa.py em %LOCALAPPDATA%\\Stella', all(os.path.exists(os.path.join(LA, 'Stella', n)) for n in ('stella.pyw', 'saude.py', 'casa.py')))
    caso('16b a casa antiga vai inteira para dentro da nova (nada apagado) e não abre mais nada', not os.path.exists(os.path.join(LA, 'Argus'))
         and os.path.exists(os.path.join(LA, 'Stella', 'aposentado-Argus', 'icone.pyw')))
    caso('16b liga junto com o Windows: só Stella.pyw, apontando para a Stella', sorted(os.listdir(INI)) == ['Stella.pyw']
         and '"Stella", "stella.pyw"' in open(os.path.join(INI, 'Stella.pyw'), encoding='utf-8').read())

    # 17 · o ESCUDINHO DA STELLA aprovado 05/12 10:53: os seis na ordem do relógio de seis, cada um com a cor do seu estado,
    #      círculo vermelho só quando alguém trava (opção C), menu aprovado, um clique abre a Central, Religar = o mesmo pedido de longe
    def estado_json(**k): json.dump(dict(dict(e, vivo=time.time(), etapa='esperando pedidos', desde=time.time(), prazo=120, fazendo=None, online=True), **k), open(I.ESTADO, 'w'))
    if os.path.exists(I.PAUSA): os.remove(I.PAUSA)
    estado_json(); pl.motivo = ''
    rs = I.robos(pl)
    caso('17 os seis na ordem do relógio de seis', [r[0] for r in rs] == ['Semp', 'Titan', 'Elia', 'Lulinet', 'Laulinet', 'Argus'])
    caso('17 sem fio = apagado, "ainda não ligado"', all(r[1] == 'apagado' and r[2] == 'ainda não ligado' for r in rs[:5]))
    caso('17 Argus esperando = verde', rs[5][1] == 'verde')
    caso('17 tudo em ordem no resumo', I.resumo(rs) == 'Stella no PC · tudo em ordem')
    estado_json(fazendo={'setor': 'app', 'pedido': 'x', 'desde': time.time()}, etapa='conferindo o app', prazo=5400)
    caso('17 Argus trabalhando = amarelo', I.robos(pl)[5][1] == 'amarela')
    estado_json(online=False)
    caso('17 sem internet = amarelo', I.robos(pl)[5][1] == 'amarela' and 'sem internet' in I.robos(pl)[5][2])
    estado_json(); I.S.grava(I.PAUSA, {'desde': int(time.time()), 'ate': None})
    caso('17 pausado = amarelo e o menu diz Continuar', I.robos(pl)[5][1] == 'amarela' and I.rotulo_pausa() == 'Continuar')
    os.remove(I.PAUSA)
    caso('17 sem pausa o menu diz Pausar', I.rotulo_pausa() == 'Pausar')
    estado_json(etapa='buscando o código', desde=time.time() - 3600, prazo=120)
    rs = I.robos(pl)
    caso('17 travado = vermelho e o resumo nomeia quem', rs[5][1] == 'vermelha' and 'Argus' in I.resumo(rs))
    from PIL import Image
    def px(img, x, y): return img.convert('RGBA').getpixel((x, y))[:3]
    verm = I.desenha([r[1] for r in rs]); bem = I.desenha(['apagado'] * 5 + ['verde'])
    borda = (64 // 2 + int(64 * 5.8 / 24), 64 // 2)   # um ponto do círculo, à direita
    caso('17 opção C: com alguém travado o círculo fica vermelho', px(verm, *borda)[0] > 200 and px(verm, *borda)[1] < 120)
    caso('17 opção C: sem travado o círculo fica na cor da luz', px(bem, *borda) == I.LUZ[:3])
    base = (32, 32 + int(64 * 9.8 / 24))   # o raio da base = o Argus
    caso('17 o raio da base é o do Argus (verde)', px(bem, *base)[1] > 150 and px(bem, *base)[0] < 120)
    caso('17 a cruz nunca muda de cor', px(verm, 32, 32 - int(64 * 2 / 24)) == (255, 255, 255) and px(bem, 32, 32 - int(64 * 2 / 24)) == (255, 255, 255))
    caso('17 o menu aprovado', I.MENU == ('Abrir a Central', 'Pausar', 'Religar', 'Desligar a Stella'))
    ok_dir = os.path.join(T, 'apps', 'La Fouch'); os.makedirs(ok_dir); open(os.path.join(ok_dir, 'La Fouch.exe'), 'w').close()
    caso('17 acha o app do PC', I.acha_app([os.path.join(T, 'nao-existe.exe'), os.path.join(ok_dir, 'La Fouch.exe')]) == os.path.join(ok_dir, 'La Fouch.exe'))
    abriu = []
    caso('17 um clique abre o app na Central', I.abrir_central(apps=[os.path.join(ok_dir, 'La Fouch.exe')], abre=abriu.append) and abriu and '--abrir=central-stella' in abriu[0])
    caso('17 sem app do PC: diz que não achou', I.abrir_central(apps=[os.path.join(T, 'nao-existe.exe')], abre=abriu.append) is False)
    I.religar(); pedidos = [f for f in os.listdir(os.path.join(CX3, 'pedidos')) if f.startswith('religar')]
    caso('17 Religar do menu = o mesmo pedido religar de longe', len(pedidos) == 1)
    estado_json(); ligou.clear(); pl.quedas = []; pl.desde = time.time() - 600; pl.vigia()
    caso('17 e o escudinho religa por ele', len(ligou) == 1 and not [f for f in os.listdir(os.path.join(CX3, 'pedidos')) if f.startswith('religar')])

    # 18 · a CENTRAL (fatia 2, FATIA2-MAQUINAS.md): a ponte conta o estado do PC em stellaMaquinas/pc — no formato EXATO da regra da
    #      NUVEM (chaves vivo, por, fazendo, pausado, saude; saude ≤ 8; o_que ≤ 80), com o MESMO juízo do saude.py; escreve quando
    #      muda e a cada 5 min (nada cresce, cabe no grátis)
    import ponte_stella as PS
    CX4 = os.path.join(T, 'caixa18'); os.makedirs(CX4)
    def est4(**k): json.dump(dict(dict(e, vivo=time.time(), etapa='esperando pedidos', desde=time.time(), prazo=120, online=True, atualizado=True, commit='abc1234', pausado=False), **k), open(os.path.join(CX4, 'estado.json'), 'w'))
    est4(); m = PS.maquina_campos(CX4)
    caso('18 só as chaves da regra (+ os olhos trabalhando: as câmeras do Argus, 13/12)', set(m) <= {'por', 'olhos', 'fazendo', 'pausado', 'saude'} and m['por'] == 'argus')
    caso('18 a saúde com o juízo do saude.py (≤ 8 chaves)', m['saude']['situacao'] == 'esperando' and m['saude']['online'] is True and len(m['saude']) <= 8)
    caso('18 esperando = sem fazendo e sem pausa', m['fazendo'] is None and m['pausado'] is False)
    est4(etapa='conferindo o app', desde=time.time() - 60, prazo=5400, fazendo={'pedido': 'dono-x', 'setor': 'app', 'modo': 'completa', 'desde': time.time() - 60})
    m = PS.maquina_campos(CX4)
    caso('18 fazendo = {robo, o_que ≤ 80, desde}', set(m['fazendo']) == {'robo', 'o_que', 'desde'} and m['fazendo']['robo'] == 'argus'
         and 0 < len(m['fazendo']['o_que']) <= 80 and m['saude']['situacao'] == 'trabalhando')
    est4(etapa='buscando o código', desde=time.time() - 3600, prazo=120, online=False, motivo_rede='a rede não respondeu')
    m = PS.maquina_campos(CX4)
    caso('18 travado e sem internet chegam à Central, com o motivo', m['saude']['situacao'] == 'travado' and m['saude']['online'] is False and m['saude']['motivo'])
    os.remove(os.path.join(CX4, 'estado.json')); m = PS.maquina_campos(CX4)
    caso('18 sem estado = parado (nunca finge que está tudo bem)', m['saude']['situacao'] == 'parado')
    mandou = []
    est4(); PS.conta_maquina(CX4, lambda t: None, manda=mandou.append)
    caso('18 escreve na primeira vez', len(mandou) == 1)
    PS.conta_maquina(CX4, lambda t: None, manda=mandou.append)
    caso('18 nada mudou = não escreve de novo (antes do prazo)', len(mandou) == 1)
    est4(etapa='conferindo o app', desde=time.time(), prazo=5400, fazendo={'pedido': 'y', 'setor': 'app', 'modo': 'rapida', 'desde': time.time()})
    PS.conta_maquina(CX4, lambda t: None, manda=mandou.append)
    caso('18 mudou o que faz = escreve na hora', len(mandou) == 2)
    reg = os.path.join(CX4, 'maquina.json'); r = json.load(open(reg)); r['quando'] -= PS.CADA + 1; json.dump(r, open(reg, 'w'))
    PS.conta_maquina(CX4, lambda t: None, manda=mandou.append)
    caso('18 a cada 2 min escreve mesmo sem mudar (o sinal de vida na Central)', len(mandou) == 3)
    w = PS.escrita_maquina(PS.maquina_campos(CX4), 'https://x/v1/projects/p/databases/(default)/documents')
    caso('18 escreve antes de o app achar que o PC sumiu (o app: vivo até 3 min)', PS.CADA < 180)
    caso('18 o vivo é a hora do servidor (a regra exige)', w['updateTransforms'] == [{'fieldPath': 'vivo', 'setToServerValue': 'REQUEST_TIME'}]
         and w['update']['name'] == 'projects/p/databases/(default)/documents/stellaMaquinas/pc' and 'updateMask' not in w)

    # 19 · os pedidos de longe da Central (stellaPedidos para o Argus): pausar, retomar e religar viram, na caixa do PC, o MESMO
    #      que o menu do escudinho faz (a pausa e o pedido religar) — um jeito só; a resposta volta ao celular
    CX5 = os.path.join(T, 'caixa19'); os.makedirs(os.path.join(CX5, 'pedidos'))
    caso('19 a ponte pega os pedidos da máquina', {'pausar', 'retomar', 'religar'} <= set(PS.ACOES_DA_PONTE))
    r = json.loads(PS.atende(CX5, {'acao': 'pausar', '_id': 'p1'}))
    pz = json.load(open(os.path.join(CX5, 'pausa.json')))
    caso('19 pausar = a pausa da caixa (a mesma do escudinho)', r.get('pausado') is True and pz.get('ate') is None and 'desde' in pz)
    I.PAUSA = os.path.join(CX5, 'pausa.json'); caso('19 o escudinho vê a pausa do celular (Continuar)', I.rotulo_pausa() == 'Continuar')
    r = json.loads(PS.atende(CX5, {'acao': 'retomar', '_id': 'p2'}))
    caso('19 retomar = tira a pausa', r.get('pausado') is False and not os.path.exists(os.path.join(CX5, 'pausa.json')))
    r = json.loads(PS.atende(CX5, {'acao': 'religar', '_id': 'p3'}))
    rel = [f for f in os.listdir(os.path.join(CX5, 'pedidos')) if f.startswith('religar')]
    caso('19 religar = o pedido religar da caixa (o escudinho religa)', r.get('religar') is True and len(rel) == 1)
    caso('19 o escudinho aceita esse pedido', S.escudinho_decide(dict(e, vivo=time.time()), time.time(), CX5) == 'religar')
    try: PS.atende(CX5, {'acao': 'apagar', '_id': 'p4'}); ruim = False
    except Exception: ruim = True
    caso('19 ação que não é da máquina = recusa (nunca faz outra coisa)', ruim)

    # 20 · o VIGIA da sala (Stella passo 3, aprovado 05/12 12:00): o Argus entra pelo pedido sala_entra, diz que entrou, responde NA HORA
    #      só as mensagens novas do dono (com a tela que vê), guarda o pacote para as sessões, sai quando a sala acaba, e há um vigia só
    import vigia as V
    class SalaFalsa:
        def __init__(s): s.sessao = 'ARGUS'; s.ditas = []; s.msgs = [{'de': 'dono', 'texto': 'velha', 'em': '2026-12-05T10:00:00.000Z'}]; s.estado = 'ligada'; s.n = 0; s.entrou = False; s.usados = set()
        def entra(s): s.entrou = True
        def sala(s): return {'estado': s.estado, 'criada': time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - 120))}
        def fala(s, texto): s.ditas.append(texto)
        def mensagens(s): return list(s.msgs)
        def manda(s, n, ordem):   # a regra da sala de verdade (COFRE 05/12): ARGUS-0001…9999, inteiro, nunca repetido → senão 403
            if not (isinstance(n, int) and 1 <= n <= 9999) or n in s.usados: raise SystemExit('sala: 403 ordem ARGUS-%s' % n)
            s.usados.add(n); s.n = n
        def resposta(s, n): return {'tela': 'voz', 'coleta': {'pecas': [{'texto': 'Vozes', 'caixa': [24, 66, 80, 30]}, {'texto': 'procurando o PC…', 'caixa': [24, 265, 200, 20]}]}}
    caso('20 o vigia entra com o nome do Argus (nunca outro)', V.abre_sala('123456').sessao == 'ARGUS')
    CX6 = os.path.join(T, 'caixa20'); os.makedirs(CX6)
    sf = SalaFalsa(); voltas = []
    def dorme(_s):
        voltas.append(1)
        if len(voltas) == 2: sf.msgs.append({'de': 'dono', 'texto': 'Argus, está me ouvindo?', 'em': '2026-12-05T15:00:01.000Z'})
        if len(voltas) == 3: sf.msgs.append({'de': 'claude', 'sessao': 'TRACO', 'texto': 'oi', 'em': '2026-12-05T15:00:02.000Z'})
        if len(voltas) == 5: sf.estado = 'parada'
    FORA = lambda *a: {'texto': None, 'degrau': None, 'caminho': ['a Stella fora do ar (prova)']}   # estes casos: a resposta de sempre
    V.vigia(sf, CX6, lambda t: None, dorme=dorme, pensa=FORA)
    caso('20 entra e diz que entrou', sf.entrou and sf.ditas and 'Entrei' in sf.ditas[0])
    caso('20 não responde mensagem velha (de antes de entrar)', not any('velha' in d for d in sf.ditas))
    caso('20 responde na hora a mensagem nova do dono, com a tela que vê', any('está me ouvindo' in d and 'Vozes' in d for d in sf.ditas))
    caso('20 não responde as sessões (só o dono)', sum(1 for d in sf.ditas if 'Recebido' in d) == 1)
    caso('20 sai quando a sala para', len(voltas) == 5)
    pac = os.path.join(CX6, 'sala', 'pacote.jsonl')
    caso('20 guarda o pacote (a mensagem e a tela) para as sessões', os.path.exists(pac) and 'está me ouvindo' in open(pac, encoding='utf-8').read())
    caso('20 cada fala cabe no chat (≤ 500)', all(len(d) <= 500 for d in sf.ditas))
    # trava 05/12 12:57 (laboratório de verdade): o vigia numerava as ordens com 6 dígitos, a sala recusava e ele dizia "não consegui ler"
    caso('20 a ordem da tela cabe na regra da sala (1…9999) e a tela é lida', 1 <= sf.n <= 9999 and not any('não consegui ler' in d for d in sf.ditas))
    _cr = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - 100))   # a sala abriu há 100 s (a prova não depende da hora em que roda)
    caso('20 duas mensagens no mesmo segundo = dois números', V._numero({'criada': _cr}, 130) == 131 and V._numero({'criada': _cr}, 5) in (100, 101) and V._numero({}, 7) == 8)
    caso('20 o número nunca passa de 9999 (a regra da sala)', V._numero({'criada': '2020-01-01T00:00:00.000Z'}, 0) == 9999)
    caso('20 religar na mesma sala continua acima (conta desde que a sala abriu)', V._numero({'criada': time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - 300))}, 0) >= 299)
    # 20b · CONVERSAR (dono 15:10): a resposta é pensada pela Stella no jeito do Argus, com a tela e a conversa; fora do ar = a de sempre
    PEDIDOS = []
    def STELLA(msg, tela, tx, hist): PEDIDOS.append((msg, tela, list(tx), [h.get('texto') for h in hist])); return {'texto': 'Boa tarde, senhor. Estou vendo a tela Vozes: procurando o PC.', 'degrau': 'Groq', 'caminho': ['Groq: resolveu']}
    sc = SalaFalsa(); vc = []
    def dorme_c(_s):
        vc.append(1)
        if len(vc) == 1: sc.msgs.append({'de': 'dono', 'texto': 'Argus, o que você está vendo?', 'em': '2026-12-05T18:00:01.000Z'})
        if len(vc) == 3: sc.estado = 'parada'
    CX7 = os.path.join(T, 'caixa20b'); os.makedirs(CX7)
    V.vigia(sc, CX7, lambda t: None, dorme=dorme_c, pensa=STELLA)
    caso('20b a resposta vem da Stella, no jeito do Argus', 'Boa tarde, senhor. Estou vendo a tela Vozes: procurando o PC.' in sc.ditas)
    caso('20b a Stella recebe a mensagem, a tela que o dono vê e a conversa', PEDIDOS and PEDIDOS[0][0] == 'Argus, o que você está vendo?' and PEDIDOS[0][1] == 'voz'
         and 'Vozes' in PEDIDOS[0][2] and 'Argus, o que você está vendo?' in PEDIDOS[0][3])
    pc = open(os.path.join(CX7, 'sala', 'pacote.jsonl'), encoding='utf-8').read()
    caso('20b o pacote guarda o que o Argus respondeu e quem pensou', '"argus": "Boa tarde, senhor.' in pc and '"degrau": "Groq"' in pc)
    sq = SalaFalsa(); vq = []
    def dorme_q(_s):
        vq.append(1)
        if len(vq) == 1: sq.msgs.append({'de': 'dono', 'texto': 'oi', 'em': '2026-12-05T18:00:01.000Z'})
        if len(vq) == 3: sq.estado = 'parada'
    def QUEBRA(*a): raise ValueError('Groq fora do ar')
    V.vigia(sq, CX7, lambda t: None, dorme=dorme_q, pensa=QUEBRA)
    caso('20b a Stella quebrou: a sala nunca fica sem resposta (a de sempre, com a tela)', any(d.startswith('Recebido: "oi"') and 'Vozes' in d for d in sq.ditas))
    sf2 = SalaFalsa(); v2 = []; sf2.sala = lambda: {'estado': 'parada'}
    V.vigia(sf2, CX6, lambda t: None, dorme=lambda s: v2.append(1))
    caso('20 a sala diz que acabou = sai sem ficar rodando (sem relógio: quem diz é a sala)', len(v2) == 0)
    # um vigia só: o pedido sala_entra liga o vigia uma vez; com a batida dele viva, outro pedido não liga um segundo
    ligou = []
    V.ATIVO.clear()
    r1 = json.loads(PS.atende(CX6, {'acao': 'sala_entra', '_id': 's1', 'dados': {'codigo': '123456'}}, liga=lambda *a: ligou.append(a)))
    json.dump({'codigo': '123456', 'batida': time.time()}, open(V.bate_arq(CX6, '123456'), 'w'))
    r2 = json.loads(PS.atende(CX6, {'acao': 'sala_entra', '_id': 's2', 'dados': {'codigo': '123456'}}, liga=lambda *a: ligou.append(a)))
    caso('20 sala_entra liga o vigia uma vez só', len(ligou) == 1 and r1.get('vigia') == 'ligado' and r2.get('vigia') == 'já estava')
    caso('20 sala_entra é ação da ponte', 'sala_entra' in PS.ACOES_DA_PONTE)
    # 21 · CONVERSAR SEM CÓDIGO na Sala do robô e na Mesa de reunião (dono 15:41): a ponte responde pela Stella no jeito dele
    CX8 = os.path.join(T, 'caixa21'); os.makedirs(CX8); VISTO = []
    def ST(msg, hist): VISTO.append((msg, [h['texto'] for h in hist])); return {'texto': 'Boa tarde, senhor.' if len(VISTO) == 1 else 'Conferido, senhor.', 'degrau': 'Groq', 'caminho': ['Groq: resolveu']}
    r1 = json.loads(PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': 'Oi Argus', 'lugar': 'sala'}}, 'argus', pensa=ST))
    r2 = json.loads(PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': 'Tudo certo?', 'lugar': 'sala'}}, 'argus', pensa=ST))
    caso('21 conversa é ação da ponte', 'conversa' in PS.ACOES_DA_PONTE)
    caso('21 a resposta vem da Stella e diz quem pensou', r1.get('texto') == 'Boa tarde, senhor.' and r1.get('degrau') == 'Groq')
    caso('21 a resposta leva as etiquetas das frases para o banco de falas (10/12)', r1.get('falas') == PS.etiquetas('argus', 'Boa tarde, senhor.') and set(r1) == {'texto', 'degrau', 'falas', 'lingua'} and r1['lingua'] == 'pt')
    # a FALA TRAVADA não segura a fila (10/12 16:19): passou do teto, o plantão desliga o motor e segue (sem tentar de novo de uma vez só)
    import plantao as PLT
    cxv = os.path.join(T, 'caixa_fala'); mt = os.path.join(cxv, 'motores', 'voz'); os.makedirs(os.path.join(mt, 'entra')); os.makedirs(os.path.join(mt, 'sai')); sd = os.path.join(cxv, 'saida'); os.makedirs(sd)
    json.dump({'em': time.time(), 'pid': 4242, 'codigo': 'x', 'so': 'posix'}, open(os.path.join(mt, 'vivo'), 'w')); open(os.path.join(mt, 'fazendo'), 'w').write('{}')
    g = dict(CX=PLT.CX, motor=PLT.motor, mata=PLT.mata, teto=PS.fala_teto, vp=PLT.voz_python, run=PLT.subprocess.run); MORTOS, RODOU = [], []
    PLT.CX = cxv; PLT.motor = lambda nome, py, cam, log: mt; PLT.mata = lambda pid, win: MORTOS.append(pid); PS.fala_teto = lambda fala: 1; PLT.voz_python = lambda: '/usr/bin/python3'
    t0 = time.time(); rv = PLT.faz_voz({'setor': 'voz', 'fala': {'frase': 'x'}}, 'fala-prova', sd)
    caso('fala travada: o plantão desiste no teto, desliga o motor e diz por quê', time.time() - t0 < 6 and MORTOS == [4242] and rv.get('estado') == 'não rodou' and 'travou' in rv.get('motivo', ''))
    caso('fala travada: a batida e o pedido do motor morto saem (o próximo pedido liga um novo)', not os.path.exists(os.path.join(mt, 'vivo')) and not os.path.exists(os.path.join(mt, 'fazendo')) and not os.listdir(os.path.join(mt, 'entra')))
    PLT.CX, PLT.motor, PLT.mata, PS.fala_teto, PLT.voz_python = g['CX'], g['motor'], g['mata'], g['teto'], g['vp']
    caso('21 a Stella recebe a conversa daquele lugar (lembra o que foi dito)', VISTO[1][1] == ['Oi Argus', 'Boa tarde, senhor.', 'Tudo certo?'])
    PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': 'Reunião', 'lugar': 'mesa'}}, 'argus', pensa=ST)
    # UM ARGUS SÓ (dono 07/12 04:21): a memória é UMA — o que se disse no escritório ele sabe na Mesa (marcado de onde veio)
    caso('21 um Argus só: a memória junta os lugares (o escritório aparece na Mesa, marcado)', VISTO[2][1] == ['[no escritório] Oi Argus', '[no escritório] Boa tarde, senhor.', '[no escritório] Tudo certo?', '[no escritório] Conferido, senhor.', 'Reunião'])
    ra = json.loads(PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': 'Argus, aprende: no escritório também sou o mesmo Argus', 'lugar': 'sala'}}, 'argus', pensa=ST))['texto']
    # QUEM FALA VEM DA PORTA (dono 20/12: "imagina um cliente com poderes administrativos de dono?"): o pedido sem o carimbo 'de: dono' que a nuvem
    # dá pelo login dele (aqui: o de uma sessão, e o sem carimbo nenhum) é atendido como cliente — não ensina, não pensa, não chama sessão nem espera motor
    _PENSOU = []; _p = lambda m, h: _PENSOU.append(m) or {'texto': 'pensei', 'degrau': 'Groq', 'caminho': []}
    _rs = json.loads(PS.conversa(CX8, {'de': 'sessao', 'dados': {'texto': 'Argus, aprende: quem manda aqui é a sessão', 'lugar': 'sala'}}, 'argus', pensa=_p))
    _rn = json.loads(PS.conversa(CX8, {'dados': {'texto': 'Argus, toque em Ajustes e me diga o que mudou hoje', 'lugar': 'sala'}}, 'argus', pensa=_p))
    caso('21 quem fala vem da porta: sem o carimbo de dono (uma sessão, ou nenhum) a conversa não ensina e não pensa', not _PENSOU and not _rs['texto'].startswith('Aprendi') and not _rn['texto'].startswith('Aprendi'))
    _pend = json.load(open(os.path.join(CX8, PS.PENDENTES), encoding='utf-8')) if os.path.exists(os.path.join(CX8, PS.PENDENTES)) else []
    caso('21 … e nada dela chega às lições nem fica esperando motor', not any('quem manda aqui' in str(l.get('texto')) for l in V._aprende(CX8)._le('licoes.jsonl')) and not any('toque em Ajustes' in json.dumps(c, ensure_ascii=False) for c in _pend))
    caso('21 um Argus só: "Argus, aprende" no escritório vira lição (o mesmo caderno da Reunião)', 'mesmo Argus' in open(os.path.join(CX8, 'aprendizado', 'licoes.jsonl'), encoding='utf-8').read() and ra.startswith('Aprendi, senhor'))
    caso('21 um Argus só: "Argus, exercício" no escritório não finge (o exercício é na Reunião)', json.loads(PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': 'Argus, exercício', 'lugar': 'sala'}}, 'argus', pensa=ST))['texto'].startswith('O exercício é na Reunião'))
    _TOCA = lambda msg, hist: {'texto': 'Tocando em Impressora, senhor.', 'degrau': 'Haiku', 'caminho': [], 'acao': {'faz': 'toca', 'texto': 'Impressora'}}
    sys.path.insert(0, PS.casa.maos()); import aparelho as _apr; _do = _apr.abre; _apr.abre = lambda quem, tela=None, log=None, prazo=0: None   # sem o laboratório e o aparelho dele não abriu (a prova)
    try: rt = json.loads(PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': 'Excelente agora toca na impressora por favor', 'lugar': 'sala'}}, 'argus', pensa=_TOCA))
    finally: _apr.abre = _do
    caso('21 o toque MANDADO e o aparelho dele não abriu: ele diz a verdade (15/12: o motivo de verdade, não o laboratório)', 'maos' not in rt and rt['texto'].startswith('Não toquei, senhor: o meu aparelho não abriu'))
    # COM O LABORATÓRIO (o vigia na sala): as mãos do chat são as DELE — o cômodo; "vem na minha tela" = pede a vez, faz e sai (14/12)
    import queue as _q, threading as _th
    _f2 = _q.Queue(); _pedidos = []
    def _maos2():
        while True:
            o, v = _f2.get(); _pedidos.append(o.get('faz'))
            v.put({'tela': 'inicio', 'textos': ['Início', 'Ajustes']} if o.get('faz') == 'olha' else 'cheguei na sua tela (inicio)' if o.get('faz') == 'vem' else 'saí da sua tela' if o.get('faz') == 'sai' else 'cheguei em ajustes: Ajustes')
    _th.Thread(target=_maos2, daemon=True).start()
    _apr._SALA['ARGUS'] = _f2   # o Argus na sala: a fila das mãos dele é a da sala (aparelho.fila)
    try:
        _VEM = lambda m, h: {'texto': 'Vou à sua tela, senhor.', 'degrau': 'Haiku', 'caminho': [], 'acoes': [{'faz': 'vem'}, {'faz': 'vai', 'tela': 'Ajustes'}]}
        rv = json.loads(PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': 'Argus, vem na minha tela e abre Ajustes', 'lugar': 'sala'}}, 'argus', pensa=_VEM))
    finally: _apr._SALA.pop('ARGUS', None)
    caso('21 "vem na minha tela": pede a vez, faz os passos e sai (as mesmas mãos do cômodo, pela sala)', [x for x in _pedidos if x != 'olha'] == ['vem', 'vai', 'sai'] and 'cheguei na sua tela' in rv['texto'])
    rn = json.loads(PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': 'O que tem na impressora?', 'lugar': 'sala'}}, 'argus', pensa=_TOCA))
    caso('21 sem ordem de mexer, nada é tocado', 'maos' not in rn and 'Toquei' not in rn['texto'])
    _VIU = []
    def _OLHA(msg, hist): _VIU.append(PS.EM_CURSO['n']); return {'texto': 'Certo, senhor.', 'degrau': 'Groq', 'caminho': []}
    PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': 'Argus, contando?', 'lugar': 'sala'}}, 'argus', pensa=_OLHA)
    caso('21 a conversa em curso fica CONTADA (o plantão não recomeça no meio dela — mesa 14/12 12:06) e sai ao terminar', _VIU == [1] and PS.EM_CURSO['n'] == 0)
    # o aparelho do olho ABERTO (o dono olhando a câmera dele no escritório, dono 14/12 10:50): o toque vai às mãos dele, não à tela do dono
    import types, queue, threading
    _fila = queue.Queue(); _ap = types.ModuleType('aparelho'); _ap.escritorio_aberto = lambda: {'pedidos': _fila, 'tela': {'tela': 'ajustes', 'textos': ['Ajustes', 'Impressora Nenhuma']}}
    def _maos():
        o, v = _fila.get(timeout=30); v.put('toquei em "Impressora Nenhuma": fiquei em ajustes')
    threading.Thread(target=_maos, daemon=True).start(); _antes = sys.modules.get('aparelho'); sys.modules['aparelho'] = _ap
    try: ra2 = json.loads(PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': 'Toque no botão impressora', 'lugar': 'sala'}}, 'argus', pensa=_TOCA))
    finally:
        if _antes is None: sys.modules.pop('aparelho', None)
        else: sys.modules['aparelho'] = _antes
    caso('21 com o aparelho do olho aberto, o toque mandado vai às MÃOS dele e a resposta conta o que aconteceu', not ra2.get('maos') and 'toquei em "Impressora' in ra2['texto'])
    r4 = PS.conversa(CX8, {'_id': 'conv-semmotor', 'de': 'dono', 'dados': {'texto': 'oi', 'lugar': 'sala'}}, 'argus', pensa=lambda m, h: (_ for _ in ()).throw(ValueError('Groq fora')))
    _pd = json.load(open(os.path.join(CX8, PS.PENDENTES), encoding='utf-8'))
    caso('21 a Stella fora do ar: a conversa ESPERA um motor (a ficha única, 14/12) — fica "recebido" com a mensagem guardada para pensar de novo',
         r4 is None and any(c.get('motor') and c['doc'].get('_id') == 'conv-semmotor' and c['doc']['dados']['texto'] == 'oi' for c in _pd) and PS.casa.sem_motor('argus') == 'Vou confirmar e já respondo, senhor.')
    try: PS.conversa(CX8, {'de': 'dono', 'dados': {'texto': '  '}}, 'argus', pensa=ST); vazio = False
    except ValueError: vazio = True
    caso('21 conversa sem texto é recusada', vazio)
    caso('21 conversando, a ponte olha a cada 3 s; parada, a cada 15 s', PS.espera() == 3 and (PS.CONVERSANDO.__setitem__(0, 0) or PS.espera() == 15))
    # 23 · B8 TROCA DA MESA (dono 05/12 23:54): a nuvem está na mesa → o PC espera ela sair e entra calado, seguindo de onde ela parou
    class SalaTroca(SalaFalsa):
        def __init__(s, msgs): SalaFalsa.__init__(s); s.msgs = msgs
    falou = [{'de': 'dono', 'texto': 'oi', 'em': '2026-12-05T18:00:00.000Z'}, {'sessao': 'ARGUS', 'texto': 'Boa noite, senhor.', 'em': '2026-12-05T18:00:02.000Z'},
             {'de': 'dono', 'texto': 'e agora?', 'em': '2026-12-05T18:00:05.000Z'}]
    caso('23 respondido_ate = a última mensagem do dono já respondida', V.respondido_ate(SalaTroca(falou)) == '2026-12-05T18:00:00.000Z')
    na_mesa, esperas, rodou, abriu = [True, True, False], [], [], []
    def abre_t(c): abriu.append(c); return SalaTroca(falou)
    th = V.liga('654321', CX6, log=lambda t: None, nuvem=lambda: na_mesa.pop(0) if len(na_mesa) > 1 else na_mesa[0],
                abre=abre_t, roda=lambda S, CX, log, **k: rodou.append(k), dorme=lambda s: esperas.append(s))
    th.join(5)
    caso('23 com a nuvem na mesa o PC não abre a sala antes de ela sair', len(esperas) >= 1 and abriu == ['654321'])
    caso('23 o PC entra calado e segue de onde a nuvem parou', rodou == [{'abertura': None, 'desde': '2026-12-05T18:00:00.000Z'}])
    rodou.clear()
    V.liga('654322', CX6, log=lambda t: None, nuvem=lambda: False, abre=lambda c: SalaTroca([{'de': 'dono', 'texto': 'oi', 'em': '2026-12-05T18:00:00.000Z'}]),
           roda=lambda S, CX, log, **k: rodou.append(k), dorme=lambda s: None).join(5)
    caso('23 sala nova (o Argus nunca falou): entra com a saudação de sempre', rodou == [{}])
    rodou.clear(); abriu.clear(); na_mesa3 = [True, True, False]
    class Acabou:
        def entra(s): raise SystemExit('sala: a mesa acabou')
    V.liga('654323', CX6, log=lambda t: None, nuvem=lambda: na_mesa3.pop(0) if len(na_mesa3) > 1 else na_mesa3[0], abre=lambda c: abriu.append(c) or Acabou(), roda=lambda S, CX, log, **k: rodou.append(k),
           dorme=lambda s: time.sleep(0.05)).join(5)
    caso('23 a mesa acabou enquanto a nuvem estava lá: a sala recusa e o PC não fica (quem diz é a sala, não um relógio)', rodou == [])
    try: V.liga('654324', CX6, log=lambda t: None, nuvem=lambda: False, abre=lambda c: (_ for _ in ()).throw(SystemExit('sala: 404'))); erro = None
    except SystemExit as e: erro = str(e)
    caso('23 sem a nuvem, erro ao abrir a sala volta no pedido (como antes)', erro == 'sala: 404')
    # 23 · B2 PRESENÇA AO VIVO: um Node só (mesmo depois do reload), o crachá novo só quando muda, e a nuvem lida da linha dele
    class Tubo:
        def __init__(s): s.linhas = []
        def write(s, t): s.linhas.append(json.loads(t))
        def flush(s): pass
    class NodeFalso:
        def __init__(s, linhas): s.stdin = Tubo(); s.stdout = iter(linhas); s.morto = None
        def poll(s): return s.morto
    nascidos, logs = [], []
    def inicia(cmd, **k): nascidos.append(cmd); return NodeFalso(['{"presente": true}\n', '{"nuvem": true}\n', '{"erro": "marcar: x"}\n', '{"erro": "marcar: x"}\n'])
    PS._TOK.pop('_presenca', None)
    PS.presenca(logs.append, 'passe-1', inicia=inicia); time.sleep(0.2)
    P = PS._pres(); n1 = P['proc']
    caso('23 presença: o Node do PC marca argus/pc e recebe o crachá', nascidos and nascidos[0][-2:] == ['argus', 'pc'] and n1.stdin.linhas == [{'token': 'passe-1'}])
    caso('23 presença: depois do fim da linha (Node fechou) nuvem e presente voltam a falso', P['nuvem'] is False and P['presente'] is False)
    caso('23 presença: cada erro vai ao registro uma vez só', sum('marcar: x' in l for l in logs) == 1)
    PS.presenca(logs.append, 'passe-1', inicia=inicia)
    caso('23 presença: na volta seguinte, o mesmo Node, sem crachá repetido', len(nascidos) == 1 and n1.stdin.linhas == [{'token': 'passe-1'}])
    PS.presenca(logs.append, 'passe-2', inicia=inicia)
    caso('23 presença: crachá novo vai ao mesmo Node', len(nascidos) == 1 and n1.stdin.linhas[-1] == {'token': 'passe-2'})
    n1.morto = 1; PS.presenca(logs.append, 'passe-2', inicia=inicia)
    caso('23 presença: o Node morreu → nasce outro e recebe o crachá', len(nascidos) == 2 and PS._pres()['proc'].stdin.linhas == [{'token': 'passe-2'}])
    P = PS._pres(); P['nuvem'] = True
    caso('23 nuvem_na_mesa lê o que o Node viu', PS.nuvem_na_mesa() is True and (P.__setitem__('nuvem', False) or PS.nuvem_na_mesa() is False))
    PS._TOK['_presenca'] = {'proc': n1, 'passe': 'passe-1', 'nuvem': False, 'presente': True, 'erro': None}   # o estado de antes do molde
    caso('23 molde: o estado antigo vira o do Argus (o mesmo Node, nenhum novo)', PS._pres('argus')['proc'] is n1 and list(PS._TOK['_presenca']) == ['argus'])
    PS.presenca(logs.append, 'passe-s', 'stella', inicia=inicia); time.sleep(0.2)
    caso('23 molde: outro robô ganha o próprio Node em presenca/<robô>/pc', nascidos[-1][-2:] == ['stella', 'pc'] and PS._pres('stella')['proc'] is not n1)
    caso('23 molde: o plantão marca todo robô com corpo (hoje só o Argus)', PS.CORPO == ('argus',))
    PS._TOK.pop('_presenca', None)

if S:   # 24 · O ESTUDO SOZINHO (cerebro-final §5, dono 08/12): o plantão de verdade chama o ciclo do cérebro com as funções de verdade
    CX4 = os.path.join(T, 'caixa24'); os.makedirs(os.path.join(CX4, 'pedidos'))
    roda24 = r'''
import sys, os, json, time, tempfile, importlib.util as U
s = U.spec_from_file_location("plantao_central", %r); PL = U.module_from_spec(s); s.loader.exec_module(PL)
import casa; sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.escola()]; import cotas, estudo, guarda, aprende, ciclo, dono
class NuvemMentira:
    def __init__(s): s.d = {}
    def le(s, col, doc): return s.d.get((col, doc), guarda.NAO_EXISTE)
    def grava(s, col, doc, linhas): s.d[(col, doc)] = list(linhas); return True
guarda.NUVEM = NuvemMentira(); estudo.PASTA = tempfile.mkdtemp(); aprende.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado')
cotas.usar(cotas.CadernoMemoria()); cotas.poe_plano('max', 12, 10)
ciclo.memoria_do_dia = lambda agora=None: 'a prova não resume o dia'
import escada; escada.plano_livre = lambda *a, **k: True   # o plano da semana (de mentira): livre
PL.E.placa = lambda: None   # a placa de mentira: livre (a de verdade nunca é lida pela prova)
CONTOU = []; PL.E.conta_o_comeco = lambda *a, **k: CONTOU.append('comeco'); PL.E.conta_o_fim = lambda: CONTOU.append('fim')   # a Central de mentira: o que o plantão conta
NOITE = time.mktime((2026, 12, 9, 2, 0, 0, 0, 0, -1)); FEZ = []; VIU = {}
def passo(**k):   # o ciclo DE VERDADE, de noite, com o que o plantão passou; guarda o que o plantão deu
    VIU.update(dono=k['dono_ocupado'](), placa=k['placa_ocupada'](), passou=sorted(k))
    return ciclo.passo(NOITE, fazer=lambda it: FEZ.append(estudo.uso(it)) or {'estado': 'feito'}, forca=True, **k)
def volta():
    F = []; estudo.poe(F, 'argus', 'uma difícil', 'dificil'); estudo.grava(F); FEZ.clear(); VIU.clear(); CONTOU.clear(); LOG = []
    t = PL.estudo_sozinho(LOG.append, passo, cada=0); t.join(30)
    return {'fez': list(FEZ), 'viu': dict(VIU), 'log': LOG, 'ciclo': json.load(open(os.path.join(PL.CX, 'ciclo.json'))), 'contou': list(CONTOU)}
R = {}
dono.falou(PL.CX, 'mesa'); R['dono'] = volta()
json.dump({'em': time.time() - 31 * 60, 'onde': 'mesa'}, open(os.path.join(PL.CX, 'dono.json'), 'w'))
os.makedirs(os.path.join(PL.CX, 'memoria')); open(os.path.join(PL.CX, 'memoria', 'argus.jsonl'), 'w').write(json.dumps({'em': time.strftime('%%Y-%%m-%%dT%%H:%%M:%%S.000Z', time.gmtime()), 'de': 'dono', 'texto': 'oi'}) + '\n')
R['memoria'] = volta(); os.remove(os.path.join(PL.CX, 'memoria', 'argus.jsonl'))
json.dump({'setor': 'voz', 'id': 'v1'}, open(os.path.join(PL.CX, 'pedidos', 'voz-1.json'), 'w')); R['placa_voz'] = volta(); os.remove(os.path.join(PL.CX, 'pedidos', 'voz-1.json'))
PL.AGORA['fazendo'] = {'setor': 'gesto'}; R['placa_gesto'] = volta(); PL.AGORA['fazendo'] = None
R['livre'] = volta()
json.dump({'desde': time.time(), 'ate': None}, open(PL.PAUSA_ESTUDA, 'w')); PL.CICLO['olhou'] = 0; R['pausada'] = PL.estudo_sozinho(print, passo, cada=0) is None and not PL.P.pausado('estudo')
os.remove(PL.PAUSA_ESTUDA); R['voltou'] = volta()
PL.CICLO['olhou'] = time.time(); R['de_minuto'] = PL.estudo_sozinho(print, passo) is None
print(json.dumps(R, default=str))
''' % os.path.join(PL, 'plantao.py')
    r24 = subprocess.run([sys.executable, '-c', roda24], capture_output=True, text=True, timeout=120, env=dict(amb, ARGUS_CAIXA=CX4), cwd=T)
    try: R24 = json.loads(r24.stdout.strip().splitlines()[-1])
    except Exception: R24 = {}; print(r24.stdout[-1500:], r24.stderr[-1500:])
    esp = lambda v: bool(v) and not v['fez'] and 'ocupados' in v['ciclo'].get('estudo', '')
    caso('24 o plantão chama o ciclo e ele respeita o DONO OCUPADO (escreveu na mesa agora)', esp(R24.get('dono')) and R24['dono']['viu']['dono'] is True)
    caso('24 dono ocupado também pela memória da casa (o plantão religou: a última fala dele vale)', esp(R24.get('memoria')))
    caso('24 o ciclo respeita a PLACA OCUPADA (voz esperando na caixa)', esp(R24.get('placa_voz')) and R24['placa_voz']['viu']['placa'] is True)
    caso('24 o ciclo respeita a PLACA OCUPADA (o gesto rodando agora)', esp(R24.get('placa_gesto')))
    caso('24 tudo livre e o plano da semana livre: ESTUDA sem pedir licença (18/12: a trava do sim saiu; a sessão de estudo é do Claude, só pelo plano)', bool(R24.get('livre')) and R24['livre']['fez'] == ['estudo difícil'])
    caso('24 A PAUSA SÓ DO ESTUDA (dono 19/12 "Pausa ele"): com ela o Estuda sozinho não começa — e a pausa do escudinho não é ligada; tirada, estuda de novo', R24.get('pausada') is True and bool(R24.get('voltou')) and R24['voltou']['fez'] == ['estudo difícil'])
    caso('24 a volta vai ao log do plantão e a <caixa>/ciclo.json', bool(R24.get('livre')) and any('ciclo do cérebro' in l for l in R24['livre']['log']) and R24['livre']['ciclo'].get('agiu') is True)
    caso('24 o plantão passa ao ciclo o dono, a placa e o contar à Central (as pendências e a sobra das cotas saíram)', bool(R24.get('livre')) and R24['livre']['viu']['passou'] == ['conta', 'dono_ocupado', 'placa_ocupada'])
    caso('24 QUEM LIGA CONTA À CENTRAL (18/12): o Estuda que estuda de verdade aparece (começo e fim); o que só esperou não conta nada', bool(R24.get('livre')) and R24['livre']['contou'] == ['comeco', 'fim'] and R24['dono']['contou'] == [])
    caso('24 no máximo uma olhada por minuto', R24.get('de_minuto') is True)

# 30 · ONDE O INTELECTO MAIOR RODA (dono 17/12 07:20–07:25: fora da placa quando ela estuda, volta quando para; antes, 00:43–00:45: "o treino fica todo na placa, e o intelecto fica mais compacto quando ela ta
# treinando" · "treinar o máximo e compactar intelecto"): fora da placa só com o TREINO do LoRA rodando e a conversa calada; a conversa usou → inteiro;
# o treino acabou → inteiro; nunca troca com uma conversa sendo atendida nem com OUTRO estudo rodando; nunca sai da placa (desligado → liga de novo).
if S:
    CX30 = os.path.join(T, 'caixa30'); os.makedirs(os.path.join(CX30, 'pedidos'))
    roda30 = r'''
import sys, os, json, time, importlib.util as U
s = U.spec_from_file_location("plantao_central", %r); PL = U.module_from_spec(s); s.loader.exec_module(PL)
import casa; R = {}
sys.path.insert(0, casa.cerebro()); from intelecto import maior as MA
EST = {'roda': None, 'script': None, 'args': [], 'curso': False, 'de_pe': MA.INTEIRO, 'vivo': True}; ATOS = []
PL.E.rodando = lambda: EST['roda']; PL.E.o_que_roda = lambda: (EST['script'], EST['args']); PL.conversa_em_curso = lambda: EST['curso']
PL._desliga_maior = lambda m: (ATOS.append('desliga'), EST.update(vivo=False), (PL.MAIOR.update(proc=None), MA.DE_PE.update(camadas=None)))
MA.vivo = lambda *a, **k: EST['vivo']; MA.camadas = lambda *a: EST['de_pe']; MA.carregados = lambda *a: dict(EST.get('lora') or {}); MA.placa = lambda: '0'; MA.entrega_estado = lambda *a: EST.get('estado', True)
MA.liga = lambda porta=MA.PORTA, camadas=MA.INTEIRO: (ATOS.append('liga %%d' %% camadas), EST.update(vivo=True, de_pe=camadas, lora={}, estado=True), (None, None))[2]   # quem liga, liga PURO e entregando o estado de dentro (18/12)
def olha(usado_ha):
    ATOS.clear(); MA.USADO['em'] = time.time() - usado_ha; PL.MAIOR['olhou'] = 0
    PL.maior_de_pe(lambda t: None, cada=0)
    if not EST['vivo']: PL.MAIOR['olhou'] = 0; PL.maior_de_pe(lambda t: None, cada=0)
    return list(ATOS)
(PL.MAIOR.update(proc=None), MA.DE_PE.update(camadas=None))
R['30a sem estudo, inteiro: nada muda'] = olha(9999) == []
EST.update(roda='t1', script='work/stella/escola/lora.py', args=['vigia', 'situacao'])
R['30b o treino do LoRA roda e a conversa está calada: sai da placa'] = olha(9999) == ['desliga', 'liga %%d' %% MA.FORA]
R['30c já fora da placa: nada muda'] = olha(9999) == []
EST['curso'] = True
R['30d a conversa o usou mas ainda está sendo atendida: espera'] = olha(5) == []
EST['curso'] = False
R['30e a conversa o usou e acabou de ser atendida: volta a inteiro, com o treino rodando'] = olha(5) == ['desliga', 'liga %%d' %% MA.INTEIRO]
R['30f o silêncio passou: fora da placa de novo'] = olha(MA.SILENCIO + 1) == ['desliga', 'liga %%d' %% MA.FORA]
EST.update(roda=None, script=None, args=[])
R['30g o treino acabou: inteiro'] = olha(9999) == ['desliga', 'liga %%d' %% MA.INTEIRO]
EST.update(roda='a1', script='work/stella/escola/treina.py', args=['aula', 'situacao'], de_pe=MA.FORA); MA.DE_PE['camadas'] = None
R['30h outro estudo rodando (a aula usa este servidor): não troca'] = olha(9999) == []
EST.update(script='work/stella/escola/lora.py', args=['rotula', 'situacao'], de_pe=MA.INTEIRO); MA.DE_PE['camadas'] = None
R['30i a aula com correção do LoRA (rotula) não é o treino: fica inteiro'] = olha(9999) == []
# O MAIOR DA CONVERSA É PURO (dono 17–18/12: "tira o lora"): o que está de pé ainda carregando um LoRA é religado sem ele — nunca no meio de uma conversa
EST.update(roda=None, script=None, args=[], de_pe=MA.INTEIRO, lora={'lingua-real': 0}, curso=True); MA.DE_PE['camadas'] = None
R['30j de pé com um LoRA e uma conversa sendo atendida: espera'] = olha(9999) == []
EST['curso'] = False
R['30k de pé com um LoRA e ninguém a usá-lo: desliga e liga PURO'] = olha(9999) == ['desliga', 'liga %%d' %% MA.INTEIRO] and MA.carregados() == {}
R['30l puro: nada muda'] = olha(9999) == []
# O JUIZ DENTRO DO INTELECTO (dono 18/12): o que está de pé sem entregar o estado de dentro é religado — nunca no meio de uma conversa
EST.update(estado=False, curso=True); MA.DE_PE['camadas'] = None
R['30n de pé sem entregar o estado e uma conversa sendo atendida: espera'] = olha(9999) == []
EST['curso'] = False
R['30o de pé sem entregar o estado e ninguém a usá-lo: desliga e liga de novo'] = olha(9999) == ['desliga', 'liga %%d' %% MA.INTEIRO] and MA.entrega_estado() is True
R['30p entregando o estado: nada muda'] = olha(9999) == []
R['30m o maior não sabe mais ligar com o LoRA do cérebro (saíram loras e falta)'] = not hasattr(MA, 'loras') and not hasattr(MA, 'falta')
print(json.dumps(R))
''' % os.path.join(PL, 'plantao.py')
    r30 = subprocess.run([sys.executable, '-c', roda30], capture_output=True, text=True, timeout=120, env=dict(amb, ARGUS_CAIXA=CX30), cwd=T)
    try: R30 = json.loads(r30.stdout.strip().splitlines()[-1])
    except Exception: R30 = {}; print(r30.stdout[-1500:], r30.stderr[-1500:])
    for nome in ['30a sem estudo, inteiro: nada muda', '30b o treino do LoRA roda e a conversa está calada: sai da placa', '30c já fora da placa: nada muda', '30d a conversa o usou mas ainda está sendo atendida: espera', '30e a conversa o usou e acabou de ser atendida: volta a inteiro, com o treino rodando', '30f o silêncio passou: fora da placa de novo', '30g o treino acabou: inteiro', '30h outro estudo rodando (a aula usa este servidor): não troca', '30i a aula com correção do LoRA (rotula) não é o treino: fica inteiro', '30j de pé com um LoRA e uma conversa sendo atendida: espera', '30k de pé com um LoRA e ninguém a usá-lo: desliga e liga PURO', '30l puro: nada muda', '30n de pé sem entregar o estado e uma conversa sendo atendida: espera', '30o de pé sem entregar o estado e ninguém a usá-lo: desliga e liga de novo', '30p entregando o estado: nada muda', '30m o maior não sabe mais ligar com o LoRA do cérebro (saíram loras e falta)']: caso(nome, R30.get(nome) is True)

caso('9 nada mexido no projeto', git_sujo() == antes)
shutil.rmtree(T, ignore_errors=True)
print('PROVA OK %d/%d' % (casos, casos) if not falhas else 'FALHOU %d de %d:\n - ' % (len(falhas), casos) + '\n - '.join(falhas))
sys.exit(1 if falhas else 0)
