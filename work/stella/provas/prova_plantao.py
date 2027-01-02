"""O PLANTÃO, o coração do PC (plantao.plantao · dorme · saude · atualiza · caixa · prazo · maior · atende · sozinho · folha): a cada aviso, uma volta; e nada de um quebra o outro. De mentira: a internet, o que
cada pedido faria, e o Intelecto. O git é o de verdade, num projeto de mentira."""
from de_mentira import caso, fim, espera, pasta
import contextlib, importlib, io, json, os, shutil, subprocess, sys, threading, time, types
import casa; CX = casa.pc_central(); os.makedirs(os.path.join(CX, 'pedidos')); os.environ['ARGUS_PRAZO_REDE'] = '2'
import plantao
import atualiza, aviso, caixa_do_pc as caixa, caminho_da_cabeca, ciclo, conta_o_estudo, conversa_de_mesa, dono, estuda, estudo_da_folha as da_folha, montagem, pausa, ponte_stella, saude, vagas
from intelecto import de_pe, modelo
from voz import banco_da_voz, motor_quente
DISSE = []; log = DISSE.append; calado = lambda: contextlib.redirect_stdout(io.StringIO()); caso('a caixa e a pausa moram no PC, no lugar da casa', plantao.CX == CX and pausa.PAUSA == os.path.join(CX, 'pausa.json'), (plantao.CX, pausa.PAUSA))


# ── O SINAL DE VIDA ──
def conta(**k):
    with calado() as s: saude.conta(CX, **k)
    return s.getvalue(), json.load(open(os.path.join(CX, 'estado.json'), encoding='utf-8'))
dito, e = conta(etapa='conferindo o app', fazendo={'pedido': 'x'}, online=True); caso('o que ele faz, e desde quando, vai ao arquivo e à saída dele, que o escudinho lê', dito.startswith('ESTADO {') and e['etapa'] == 'conferindo o app' and time.time() - e['desde'] < 5, (dito[:80], e)); caso('nada mudou: não repete', conta(etapa='conferindo o app')[0] == '')
J = lambda e, **k: saude.saude(e, **k)['situacao']; r = J({'etapa': 'x', 'desde': time.time() - 36000}), J({'etapa': 'esperando pedidos'}), J({}), J({'etapa': 'x'}, vivo=False); caso('trabalhando há horas continua trabalhando (religar, quem decide é ele); saiu, está parado', r == ('trabalhando', 'esperando', 'esperando', 'parado'), r)
alvo, trava, troca = os.path.join(CX, 'x.json'), [3], os.replace
def presa(a, b):
    if trava[0]: trava[0] -= 1; raise PermissionError('outro programa o está lendo')
    return troca(a, b)
os.replace = presa; r = saude.grava(alvo, {'v': 1}, pausa=0.001), json.load(open(alvo)); trava[0] = 999; r += (saude.grava(alvo, {'v': 2}, pausa=0.001), json.load(open(alvo)), [f for f in os.listdir(CX) if f.endswith('.tmp')]); os.replace = troca
caso('outro programa lê o arquivo na mesma hora: ele espera; não soltou, fica o de antes, inteiro', r == (True, {'v': 1}, False, {'v': 1}, []), r)
nasceu, casa.NASCEU = casa.NASCEU, os.path.getmtime(saude.__file__) - 100; velho = saude.quem_sou(); casa.NASCEU = time.time() + 100; novo = saude.quem_sou(); casa.NASCEU = nasceu; caso('ele diz onde está, a versão, e se usa um código mais velho que o do disco', 'Estou no PC (' in novo and 'versão' in novo and 'Todo o meu código em uso é o do disco' in novo and 'mais velho que o arquivo do disco' in velho, (velho, novo))

# ── O PC SE ATUALIZA ──
T = pasta(); BIN = os.path.join(T, 'bin'); os.makedirs(BIN); falso = os.path.join(BIN, 'git'); antes = os.environ['PATH']
def o_git(faz): open(falso, 'w').write('#!/bin/sh\ncase "$*" in *rev-parse*) echo abc123def4567;; *fetch*) %s;; esac\n' % faz); os.chmod(falso, 0o755); t = time.time(); return atualiza.busca(), time.time() - t
os.environ['PATH'] = BIN + os.pathsep + antes; r, t = o_git('sleep 30'); caso('a internet caiu no meio da busca: desiste no prazo, e diz por quê', t < 6 and not r['online'] and 'não respondeu em 2 s' in r['motivo'], (r, t)); r, _ = o_git('echo recusado >&2; exit 1'); caso('o GitHub recusou: diz o que ele disse', not r['online'] and 'recusado' in r['motivo'], r)
r, _ = o_git('exit 0'); caso('veio: em dia, com a versão', r == {'online': True, 'atualizado': True, 'commit': 'abc123def4', 'motivo': None}, r); os.environ['PATH'] = antes
if shutil.which('git'):
    O, P, Q = (os.path.join(T, x) for x in ('origem.git', 'pc', 'outro')); g = lambda *a: subprocess.run(['git', '-C', Q, '-c', 'user.name=x', '-c', 'user.email=x@x', *a], capture_output=True, text=True); subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', O]); subprocess.run(['git', 'clone', '-q', O, Q], capture_output=True)
    def poe(onde, A): [(os.makedirs(os.path.dirname(os.path.join(onde, n)), exist_ok=True), open(os.path.join(onde, n), 'w').write(v)) for n, v in A.items()]
    def envia(A): poe(Q, A); g('add', '-A'); g('commit', '-qm', 'x'); g('push', '-q', 'origin', 'HEAD:main')
    envia({'work/stella/a.py': '1', 'work/stella/sai.py': '1', 'CLAUDE.md': '1'}); subprocess.run(['git', 'clone', '-q', O, P], capture_output=True); poe(P, {'work/stella/gerado.json': 'dele'}); g('rm', '-q', 'work/stella/sai.py'); envia({'work/stella/a.py': '2', 'work/stella/novo.py': '2'})
    raiz, casa.raiz, atualiza.LEITURA, pecas, montagem.PECAS = casa.raiz, lambda *a: P, ('CLAUDE.md',), montagem.PECAS, (('work/stella', ()),); r = atualiza.busca(); atualiza._troca_as_pecas(True); casa.raiz, montagem.PECAS = raiz, pecas; d = os.path.join(P, 'work/stella')
    tem = {n: open(os.path.join(d, n)).read() for n in os.listdir(d)}; caso('o código de hoje chega: entra o novo, sai o que saiu do main, e o que o PC gerou fica', r['atualizado'] and tem == {'a.py': '2', 'novo.py': '2', 'gerado.json': 'dele'}, (r, tem))
    envia({'work/stella/a.py': '3', 'CLAUDE.md': '3'}); raiz, casa.raiz, montagem.PECAS = casa.raiz, lambda *a: P, (('work/stella', ()),); atualiza.busca(); atualiza._troca_as_pecas(False); casa.raiz, montagem.PECAS = raiz, pecas
    tem = open(os.path.join(d, 'a.py')).read(), open(os.path.join(P, 'CLAUDE.md')).read(); caso('chegou sem o selo: o código fica o de antes, e o que se lê do projeto chega', tem == ('2', '3'), tem)
RECOMECOU, QUEM, CONTEUDO = [], ['a conversa'], ['velho']; veio = {'online': True, 'atualizado': True, 'commit': 'abc', 'motivo': None}; atualiza.RECOMECA[0] = lambda: RECOMECOU.append(1); SELO = [(True, 'pode ir')]; atualiza.selo.confere = lambda *a: SELO[0]; atualiza._troca_as_pecas = lambda com_selo: com_selo and CONTEUDO.append('novo'); atualiza._o_que_nao_vem_no_git = lambda: None; atualiza.busca = lambda: veio; atualiza._carregados = lambda: ['x']; atualiza._conteudo = lambda f: CONTEUDO[-1]
def vira():
    with calado(): atualiza.atualiza(CX, False, lambda: QUEM[0])
vira(); esperou = not RECOMECOU and atualiza.ESPERA[0]; QUEM[0] = ''; vira(); caso('código novo, com uma conversa no meio: espera ela acabar; e aí recomeça', esperou and RECOMECOU == [1] and not atualiza.ESPERA[0], (esperou, RECOMECOU)); vira(); caso('nada mudou do que ele já leu: não recomeça', RECOMECOU == [1])
SELO[0] = (False, 'SEM SELO'); vira(); e = json.load(open(os.path.join(CX, 'estado.json'), encoding='utf-8')); j = saude.saude(e); SELO[0] = (True, 'pode ir'); vira(); k = saude.saude(json.load(open(os.path.join(CX, 'estado.json'), encoding='utf-8')))
caso('o código novo não tem o selo: continua vivo e com internet, e diz por que não trocou; veio o selo, o motivo some', j['vivo'] and j['online'] and j['atualizado'] is False and j['motivo'] == 'SEM SELO' and k['motivo'] is None, (j, k))

# ── OS PEDIDOS DA CAIXA ──
FEZ, BAIXOU = [], []; pausado = lambda **k: json.dump(dict({'desde': 1}, **k), open(pausa.PAUSA, 'w')); caixa._confere = lambda p, setor, modo, saida: FEZ.append(p['id']) or ({'estado': 'SELO DADO'} if p['id'] != 'quebra' else 1 / 0)
def na_caixa(*P):
    for i, p in enumerate(P): f = os.path.join(CX, 'pedidos', p['id'] + '.json'); json.dump(p, open(f, 'w')); os.utime(f, (1000 + i, 1000 + i))
def faz():
    FEZ.clear(); DISSE.clear()
    with calado(): caixa.para_os_estudos(CX, log); caixa.faz_os_pedidos(CX, lambda: BAIXOU.append(1), log)
    return list(FEZ)
la = lambda onde: sorted(os.listdir(os.path.join(CX, onde))) if os.path.isdir(os.path.join(CX, onde)) else []; saiu = lambda id_: json.load(open(os.path.join(CX, 'resultados', id_, 'resultado.json')))
na_caixa({'id': 'b', 'setor': 'app', 'modo': 'completa'}, {'id': 'a', 'setor': 'site'}, {'id': 'c', 'setor': 'app', 'modo': 'completa'}); caso('do mais velho para o mais novo; e dois toques iguais contam um só', faz() == ['b', 'a'] and la('repetidos') == ['c.json'] and la('feitos') == ['a.json', 'b.json'] and not la('pedidos'), (FEZ, la('repetidos'))); caso('o PC pega o código de hoje antes de cada um', len(BAIXOU) == 2)
na_caixa({'id': 'quebra', 'setor': 'app'}, {'id': 'd', 'setor': 'site'}); faz(); caso('um que quebrou diz por quê, e a fila anda', saiu('quebra')['estado'] == 'não rodou' and 'ZeroDivisionError' in saiu('quebra')['motivo'] and saiu('d')['estado'] == 'SELO DADO')
motor_quente.faz = lambda CX_, p, pid, saida, log_: FEZ.append(pid) or json.dump({'estado': 'FALA PRONTA'}, open(os.path.join(saida, 'resultado.json'), 'w')) or 0
pausado(); na_caixa({'id': 'e', 'setor': 'app'}, {'id': 'f', 'setor': 'voz'}); tudo = faz(); pausado(so_conferir=True); so = faz(); caso('pausado, tudo espera; pausadas só as conferências, a voz segue', (tudo, so, la('pedidos')) == ([], ['f'], ['e.json']) and saiu('f')['voz'] == {'estado': 'FALA PRONTA'}, (tudo, so)); pausado(ate=time.time() - 1); caso('a pausa de uma hora acaba sozinha', faz() == ['e'] and not os.path.exists(pausa.PAUSA))
COMECOU, PAROU, DEU = [], [], []; estuda.comeca = lambda CX_, arq, py: COMECOU.append(os.path.basename(arq)) or os.remove(arq) or 'rodando'; estuda.para = lambda CX_, motivo='', volta=False: PAROU.append((motivo, volta)) or 1; motor_quente.confere = lambda CX_, log_, dar_a_placa=False: DEU.append(dar_a_placa)
na_caixa({'id': 'g', 'acao': 'estuda'}, {'id': 'h', 'setor': 'site'}); caso('o estudo roda ao lado, com a placa, e ninguém espera por ele', faz() == ['h'] and COMECOU == ['g.json'] and DEU == [True], (COMECOU, DEU)); na_caixa({'id': 'i', 'acao': 'para_estudos'}); faz(); caso('mandou parar os estudos: para', len(PAROU) == 1 and 'i.json' in la('feitos'), PAROU)
da_folha.estado(CX, 'pausado', 'dono'); estuda.rodando = lambda: 'x'; PAROU.clear(); COMECOU.clear(); na_caixa({'id': 'j', 'acao': 'estuda'}); faz(); caso('ele pausou o estudo: o que roda para e volta à caixa, e nenhum começa', PAROU == [('o dono pausou o estudo', True)] and not COMECOU and la('pedidos') == ['j.json'], (PAROU, COMECOU)); da_folha.estado(CX, 'parado', 'a escola'); estuda.rodando = lambda: None; os.remove(os.path.join(CX, 'pedidos', 'j.json'))

# A VOZ AINDA TEM PRAZO: a fala travada não segura a fila
importlib.reload(motor_quente); M = os.path.join(CX, 'motores', 'voz'); [os.makedirs(os.path.join(M, d)) for d in ('entra', 'sai')]; MORTOS = []; motor_quente.os = types.SimpleNamespace(**dict(vars(os), kill=lambda pid, s: MORTOS.append(pid))); motor_quente.liga = lambda *a: M; banco_da_voz.teto = lambda fala: 1
json.dump({'em': time.time(), 'pid': 4242, 'codigo': 'x', 'so': 'posix'}, open(os.path.join(M, 'vivo'), 'w')); open(os.path.join(M, 'fazendo'), 'w').close(); r = motor_quente.faz(CX, {'fala': {'frase': 'x'}}, 'fala-1', T, io.StringIO())
caso('passou do tempo: o motor travado é desligado, e não sobra nada dele que engane o próximo', 'travou' in str(r) and MORTOS == [4242] and not la('motores/voz/entra') and la('motores/voz') == ['entra', 'sai'], (r, MORTOS, la('motores/voz')))

# ── O INTELECTO FICA DE PÉ ──
I = {'vivo': True, 'antigo': False}; ATOS = []; modelo.vivo = lambda *a, **k: I['vivo']; modelo.do_jeito_de_hoje = lambda *a: not I['antigo']; modelo.espera = lambda *a: False; modelo.placa = lambda: '0'; proc = types.SimpleNamespace(poll=lambda: I.get('saiu'))
modelo.desliga = lambda *a: (ATOS.append('desliga'), I.update(vivo=False, antigo=False)); modelo.liga = lambda *a, **k: (ATOS.append('liga'), I.update(vivo=True, saiu=None), (proc, None))[2]
def mantem(em_uso='', nao_liga='', de_antes=False):
    ATOS.clear()
    if de_antes: de_pe.ELE.update(proc=None, de_hoje=None, trocou=False, disse=None)
    de_pe.mantem(log, lambda: em_uso, lambda: nao_liga); I['vivo'] or de_pe.mantem(log, lambda: em_uso, lambda: nao_liga); return list(ATOS)
caso('de pé, do jeito de hoje: nada a fazer', mantem(de_antes=True) == []); I['antigo'] = True; r = mantem('a conversa', de_antes=True), mantem(); caso('de pé de um jeito antigo: é religado, mas nunca com alguém a usá-lo', r == ([], ['desliga', 'liga']), r)
I.update(vivo=False, saiu=1); r = mantem(nao_liga='pausado'), mantem(); caso('caiu: liga de novo; pausado, ou com um estudo na placa, não', r == ([], ['liga']), r)

# ── A FOLHA: o professor ──
LIGOU, TELA = [], []; conta_o_estudo.comeco, conta_o_estudo.fim = lambda *a: TELA.append('começo'), lambda: TELA.append('fim'); prof = types.SimpleNamespace(saiu=None, pid=999999, returncode=0); prof.poll = lambda: prof.saiu; cuida = lambda: da_folha.cuida(CX, log, lambda CX_: LIGOU.append(1) or prof)
cuida(); nada = not LIGOU; da_folha.estado(CX, 'estudando', 'dono'); cuida(); cuida(); caso('ele mandou estudar: chama um professor, e um só', nada and LIGOU == [1] and TELA == ['começo'], (LIGOU, TELA)); open(da_folha._registro(CX), 'w').write('li 3\n2 aulas entraram\n'); prof.saiu = 0; cuida(); e = da_folha.estado(CX); caso('ele acabou: o estado diz como foi, e a tela fecha', e['estado'] == 'parado' and e['resumo'] == '2 aulas entraram' and TELA == ['começo', 'fim'], e)
da_folha.estado(CX, 'estudando', 'dono', pid=os.getpid()); cuida(); caso('o plantão recomeçou com o professor trabalhando: não chama outro', LIGOU == [1]); prof.saiu = None; da_folha.estado(CX, 'estudando', 'dono'); cuida(); da_folha.estado(CX, 'pausado', 'dono'); prof.saiu = 0; cuida(); caso('o que ele pausou fica pausado', da_folha.estado(CX)['estado'] == 'pausado')

# ── ELE ESTÁ TRABALHANDO? ──
D = pasta(); r = [dono.ocupado(D)]; dono.falou(D, 'chat'); r += [dono.ocupado(D), dono.ocupado(D, time.time() + dono.JANELA + 60)]; D = pasta(); os.makedirs(os.path.join(D, 'memoria')); open(os.path.join(D, 'memoria', 'argus.jsonl'), 'w').write(json.dumps({'em': time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime()), 'de': 'dono', 'texto': 'oi'}) + '\n'); r.append(dono.ocupado(D)); caso('falou há pouco: o estudo espera; e quem religou sabe disso pela memória da conversa', r == [False, True, False, True], r)

# ── UMA VOLTA, E O SONO ──
ORDEM = []; anota = lambda n, r=None: (lambda *a, **k: ORDEM.append(n) or r); plantao.diz = log; motor_quente.confere = anota('a voz'); caixa.faz_os_pedidos = lambda *a: 1 / 0; caminho_da_cabeca.anda, caminho_da_cabeca.olha = anota('a cabeça anda', True), anota('a cabeça olha o main'); de_pe.mantem = anota('o Intelecto'); ciclo.olha, ciclo.a_lista = anota('o que mudou'), anota('a lista'); da_folha.cuida = anota('a folha'); ponte_stella.ACORDA.clear(); DISSE.clear()
with calado() as s: plantao.volta(True); com = list(ORDEM); ORDEM.clear(); plantao.volta(False)
caso('uma volta faz tudo, na ordem do desenho; a parte que falha diz por quê, e não para as outras', com == ['a voz', 'a cabeça anda', 'a cabeça olha o main', 'o Intelecto', 'o que mudou', 'a lista', 'a folha'] and 'os pedidos da caixa (segue): ZeroDivisionError' in s.getvalue(), (com, s.getvalue())); caso('sem envio ao main, não se pergunta nada ao GitHub; e a ponte acorda depois', ORDEM == ['a cabeça anda', 'o Intelecto', 'o que mudou', 'a lista', 'a folha'] and ponte_stella.ACORDA.is_set(), ORDEM)
Q = plantao.quem_trabalha; r = [Q()]; conversa_de_mesa.ABERTAS.append(1); r.append(Q()); conversa_de_mesa.ABERTAS.clear(); vagas.RODANDO['x'] = 1; r.append(Q()); vagas.RODANDO.clear(); estuda.rodando = lambda: 'e1'; r.append(Q()); estuda.rodando = lambda: None; caso('quem está no meio de alguma coisa: a conversa, a cabeça, um estudo', r == ['', 'a conversa', 'o trabalho da cabeça', 'o estudo e1'], r)
V = []; plantao.volta = V.append; plantao.liga_a_ponte = lambda: None; estuda.arruma = lambda CX_: None; plantao.se_atualiza = lambda: V.append('atualiza'); ponte_stella.AVISO['main'] = None; threading.Thread(target=plantao.laco, daemon=True).start(); espera(lambda: V); time.sleep(0.3); dormiu = list(V); aviso.acorda(); espera(lambda: len(V) == 2); ponte_stella.AVISO['main'] = 'abc'; aviso.acorda(); espera(lambda: len(V) == 4)
caso('ele dorme sem relógio, acorda a cada aviso, e só se atualiza quando houve envio ao main', (dormiu, V) == ([True], [True, False, 'atualiza', True]), (dormiu, V)); a = plantao.um_so(); r = subprocess.run([sys.executable, '-c', 'import fcntl\nf = open(%r, "w")\ntry: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); print("entrou")\nexcept OSError: print("saiu")' % a.name], capture_output=True, text=True).stdout.strip(); caso('há um plantão só: o segundo que abrir, sai', r == 'saiu', r); fim()
