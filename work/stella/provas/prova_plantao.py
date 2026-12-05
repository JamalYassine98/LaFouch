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
import os, re, sys, json, time, shutil, tempfile, subprocess, importlib, importlib.machinery
sys.dont_write_bytecode = True   # a prova não deixa rastro (__pycache__) no projeto
# a prova NUNCA toca a Central de verdade do PC (caso real de 05/12 15:05: rodada no PC, ela apagou a pausa.json de verdade porque
# o escudinho pega o endereço da casa — D:\Stella\central — e a prova só trocava a caixa e o estado). Todo endereço do PC vira de mentira:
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
        caso('14b o leitor segura 3 vezes: grava espera ele soltar e grava inteiro', _S.grava(_alvo, {'vivo': 1}) is True and json.load(open(_alvo)) == {'vivo': 1})
        _falhas[0] = 999
        caso('14b o leitor nunca solta: não quebra, não deixa sobra e o arquivo anterior fica inteiro', _S.grava(_alvo, {'vivo': 2}, pausa=0.001) is False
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
    caso('18 só as chaves da regra', set(m) <= {'por', 'fazendo', 'pausado', 'saude'} and m['por'] == 'argus')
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
        def manda(s, n, ordem):   # a regra da sala de verdade (NUVEM 05/12): ARGUS-0001…9999, inteiro, nunca repetido → senão 403
            if not (isinstance(n, int) and 1 <= n <= 9999) or n in s.usados: raise SystemExit('sala: 403 ordem ARGUS-%s' % n)
            s.usados.add(n); s.n = n
        def resposta(s, n): return {'tela': 'voz', 'coleta': {'pecas': [{'texto': 'Vozes', 'caixa': [24, 66, 80, 30]}, {'texto': 'procurando o PC…', 'caixa': [24, 265, 200, 20]}]}}
    caso('20 o vigia entra com o nome do Argus (nunca outro)', V.abre_sala('123456').sessao == 'ARGUS')
    CX6 = os.path.join(T, 'caixa20'); os.makedirs(CX6)
    sf = SalaFalsa(); voltas = []
    def dorme(_s):
        voltas.append(1)
        if len(voltas) == 2: sf.msgs.append({'de': 'dono', 'texto': 'Argus, está me ouvindo?', 'em': '2026-12-05T15:00:01.000Z'})
        if len(voltas) == 3: sf.msgs.append({'de': 'claude', 'sessao': 'ESBOCO', 'texto': 'oi', 'em': '2026-12-05T15:00:02.000Z'})
        if len(voltas) == 5: sf.estado = 'parada'
    FORA = lambda *a: {'texto': None, 'degrau': None, 'caminho': ['a Stella fora do ar (prova)']}   # estes casos: a resposta de sempre
    V.vigia(sf, CX6, lambda t: None, vence=time.time() + 600, dorme=dorme, pensa=FORA)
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
    V.vigia(sc, CX7, lambda t: None, vence=time.time() + 600, dorme=dorme_c, pensa=STELLA)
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
    V.vigia(sq, CX7, lambda t: None, vence=time.time() + 600, dorme=dorme_q, pensa=QUEBRA)
    caso('20b a Stella quebrou: a sala nunca fica sem resposta (a de sempre, com a tela)', any(d.startswith('Recebido: "oi"') and 'Vozes' in d for d in sq.ditas))
    sf2 = SalaFalsa(); v2 = []
    V.vigia(sf2, CX6, lambda t: None, vence=time.time() - 1, dorme=lambda s: v2.append(1))
    caso('20 sala vencida = sai sem ficar rodando', len(v2) == 0)
    # um vigia só: o pedido sala_entra liga o vigia uma vez; com a batida dele viva, outro pedido não liga um segundo
    ligou = []
    V.ATIVO.clear()
    r1 = json.loads(PS.atende(CX6, {'acao': 'sala_entra', '_id': 's1', 'dados': {'codigo': '123456', 'vence': time.time() + 600}}, liga=lambda *a: ligou.append(a)))
    json.dump({'codigo': '123456', 'batida': time.time()}, open(os.path.join(CX6, 'sala', 'vigia.json'), 'w'))
    r2 = json.loads(PS.atende(CX6, {'acao': 'sala_entra', '_id': 's2', 'dados': {'codigo': '123456', 'vence': time.time() + 600}}, liga=lambda *a: ligou.append(a)))
    caso('20 sala_entra liga o vigia uma vez só', len(ligou) == 1 and r1.get('vigia') == 'ligado' and r2.get('vigia') == 'já estava')
    caso('20 sala_entra é ação da ponte', 'sala_entra' in PS.ACOES_DA_PONTE)
    # 22 · MESA · CHAMAR (dono 19:47): o sala_entra com 'chama' faz o Argus tocar o PORTEIRO uma vez por sala, só com nomes da lista
    caso('22 sem chama = o porteiro não toca (a resposta nem fala dele)', 'porteiro' not in r1)
    CX9 = os.path.join(T, 'caixa22'); os.makedirs(CX9); TOQUES = []
    def TOCA(nomes): TOQUES.append(list(nomes)); return 'https://claude.ai/code/session_teste'
    pe = lambda cod, chama, toca=TOCA: json.loads(PS.atende(CX9, {'acao': 'sala_entra', '_id': 'p', 'dados': {'codigo': cod, 'vence': time.time() + 600, 'chama': chama}}, liga=lambda *a: None, toca=toca))
    q1 = pe('654321', ['ESBOCO', 'app', 'ARGUS', 'INVENTADA'])
    caso('22 toca o porteiro com as sessões marcadas (ARGUS e nome inventado saem)', TOQUES == [['ESBOCO', 'APP']] and q1.get('porteiro') == 'tocou: ESBOCO, APP')
    q2 = pe('654321', ['ESBOCO', 'APP'])
    caso('22 o mesmo pedido de novo não toca outra vez', len(TOQUES) == 1 and q2.get('porteiro', '').startswith('já chamados'))
    pe('654321', ['ESBOCO', 'APP', 'NUVEM'])
    caso('22 o dono marcou mais um na mesma sala = toca só o novo', TOQUES[-1] == ['NUVEM'] and len(TOQUES) == 2)
    pe('111222', ['ESBOCO'])
    caso('22 sala nova = chama de novo', TOQUES[-1] == ['ESBOCO'] and len(TOQUES) == 3)
    guarda = os.environ.pop('ARGUS_PORTEIRO_CHAVE', None)
    q3 = pe('333444', ['APP'], toca=None)
    caso('22 sem a chave no PC: não toca, diz por quê, e o vigia segue', q3.get('porteiro', '').startswith('não tocou: sem a chave') and q3.get('vigia') in ('ligado', 'já estava'))
    VISTO_HTTP = []; velho = PS._http
    PS._http = lambda m, url, corpo=None, tok=None, cab=None, cru=None: VISTO_HTTP.append((m, url, corpo, tok, cab)) or {'claude_code_session_url': 'https://claude.ai/code/session_x'}
    URL_T = 'https://api.anthropic.com/v1/claude_code/routines/trig_01TESTE/fire'
    try: onde = PS.toca_porteiro(['ESBOCO', 'APP'], chave='CHAVE-FALSA', url=URL_T)
    finally: PS._http = velho
    if guarda is not None: os.environ['ARGUS_PORTEIRO_CHAVE'] = guarda
    m, url, corpo, tok, cab = VISTO_HTTP[0]
    caso('22 o toque é o da API oficial (POST no endereço guardado no PC, beta e versão, texto "chama: …", chave no Bearer)',
         m == 'POST' and url == URL_T and corpo == {'text': 'chama: ESBOCO, APP'} and tok == 'CHAVE-FALSA'
         and cab.get('anthropic-beta') == 'experimental-cc-routine-2026-04-01' and cab.get('anthropic-version') == '2023-06-01' and onde == 'https://claude.ai/code/session_x')
    def recusa(url):
        try: PS.toca_porteiro(['ESBOCO'], chave='CHAVE-FALSA', url=url); return False
        except RuntimeError as e: return 'endereço de disparo' in str(e)
    guarda_u = os.environ.pop('ARGUS_PORTEIRO_URL', None)
    caso('22 sem endereço guardado, ou endereço que não é o de disparo da API = não toca (a chave nunca vai a outro lugar)',
         recusa('') and recusa('https://exemplo.com/routines/trig_01X/fire') and recusa('https://api.anthropic.com/v1/claude_code/routines/trig_01X/fire?x=1'))
    if guarda_u is not None: os.environ['ARGUS_PORTEIRO_URL'] = guarda_u
    fonte = open(PS.__file__, encoding='utf-8').read()
    caso('22 nem chave nem endereço do porteiro escritos no código (regra 22)', 'sk-ant-' not in fonte and not re.search(r'trig_[A-Za-z0-9]{10,}', fonte))
    # 21 · CONVERSAR SEM CÓDIGO na Sala do robô e na Mesa de reunião (dono 15:41): a ponte responde pela Stella no jeito dele
    CX8 = os.path.join(T, 'caixa21'); os.makedirs(CX8); VISTO = []
    def ST(msg, hist): VISTO.append((msg, [h['texto'] for h in hist])); return {'texto': 'Boa tarde, senhor.' if len(VISTO) == 1 else 'Conferido, senhor.', 'degrau': 'Groq', 'caminho': ['Groq: resolveu']}
    r1 = json.loads(PS.conversa(CX8, {'dados': {'texto': 'Oi Argus', 'lugar': 'sala'}}, 'argus', pensa=ST))
    r2 = json.loads(PS.conversa(CX8, {'dados': {'texto': 'Tudo certo?', 'lugar': 'sala'}}, 'argus', pensa=ST))
    caso('21 conversa é ação da ponte', 'conversa' in PS.ACOES_DA_PONTE)
    caso('21 a resposta vem da Stella e diz quem pensou', r1 == {'texto': 'Boa tarde, senhor.', 'degrau': 'Groq'})
    caso('21 a Stella recebe a conversa daquele lugar (lembra o que foi dito)', VISTO[1][1] == ['Oi Argus', 'Boa tarde, senhor.', 'Tudo certo?'])
    PS.conversa(CX8, {'dados': {'texto': 'Reunião', 'lugar': 'mesa'}}, 'argus', pensa=ST)
    caso('21 cada lugar tem a sua conversa (Sala × Mesa)', VISTO[2][1] == ['Reunião'] and os.path.exists(os.path.join(CX8, 'conversa', 'argus', 'mesa.jsonl')))
    r4 = json.loads(PS.conversa(CX8, {'dados': {'texto': 'oi', 'lugar': 'sala'}}, 'argus', pensa=lambda m, h: (_ for _ in ()).throw(ValueError('Groq fora'))))
    caso('21 a Stella fora do ar: ele responde mesmo assim (nunca fica mudo)', r4['texto'].startswith('Senhor, não consegui pensar agora') and r4['degrau'] is None)
    try: PS.conversa(CX8, {'dados': {'texto': '  '}}, 'argus', pensa=ST); vazio = False
    except ValueError: vazio = True
    caso('21 conversa sem texto é recusada', vazio)
    caso('21 conversando, a ponte olha a cada 3 s; parada, a cada 15 s', PS.espera() == 3 and (PS.CONVERSANDO.__setitem__(0, 0) or PS.espera() == 15))

caso('9 nada mexido no projeto', git_sujo() == antes)
shutil.rmtree(T, ignore_errors=True)
print('PROVA OK %d/%d' % (casos, casos) if not falhas else 'FALHOU %d de %d:\n - ' % (len(falhas), casos) + '\n - '.join(falhas))
sys.exit(1 if falhas else 0)
