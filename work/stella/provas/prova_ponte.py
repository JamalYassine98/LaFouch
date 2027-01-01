"""A PONTE, do lado do PC (conversa.sinal · dentro · fora · pega · curso · acorda; plantao.escuta · ponte; central.pc · caixa · controles; corpo.nasala · acabou): a escuta a acorda, ela pega cada pedido uma vez
só, faz as ordens da Central, conta o que o PC faz, e põe o corpo de volta na sala. De mentira: a nuvem do app, o programa da escuta e a sala."""
from de_mentira import caso, fim, espera, na_hora, nuvem_do_app, pasta
import json, os, queue, threading, time
import aula_da_fala, aviso, caminho_da_mensagem, casa, central_stella as central, conversas_em_espera, dono, estudo_da_folha, pausa, pedido_do_app, ponte_stella as ponte, registro_da_cabeca, sala_do_app, vigia
from fonte import agora
from voz import banco_da_voz

APP, CX, LOG, ABRIU = nuvem_do_app(), casa.pc_central(), [], []; log = LOG.append; na_hora(pedido_do_app)
os.makedirs(CX, exist_ok=True); pausa.PAUSA = os.path.join(CX, 'pausa.json'); caminho_da_mensagem.abre = lambda CX_, doc, log=None: ABRIU.append(doc['_id'])
ACORDOU = []; aviso.acorda = lambda: ACORDOU.append(1)


# ── A ESCUTA AO VIVO ACORDA A PONTE ──
class Node:
    """o programa da escuta: o que ele disser sai daqui; o que a ponte lhe diz fica guardado"""
    def __init__(self, comando, **k): self.comando, self.ouviu, self.fila, self.morto = comando, [], queue.Queue(), None; NASCEU.append(self); self.stdin = self; self.stdout = iter(self.fila.get, None)
    def write(self, t): self.ouviu.append(json.loads(t))
    def flush(self): pass
    def poll(self): return self.morto
    def diz(self, **o): self.fila.put(json.dumps(o) + '\n')
    def cai(self): self.morto = 1; self.fila.put(None)
NASCEU, PASSE = [], ['passe-1']; ponte.subprocess = type('S', (), {'Popen': Node, 'PIPE': -1, 'STDOUT': -2, 'DEVNULL': -3}); ponte.cracha.passe = lambda robo: PASSE[0]
ponte.liga_a_escuta(CX, 'argus', log); ponte.liga_a_escuta(CX, 'argus', log); n1, E = NASCEU[0], ponte.escuta()
caso('uma escuta só, que marca o PC e recebe o crachá uma vez', len(NASCEU) == 1 and n1.comando[-2:] == ['argus', 'pc'] and n1.ouviu == [{'fora': False}, {'token': 'passe-1'}], (len(NASCEU), n1.ouviu))
PASSE[0] = 'passe-2'; ponte.liga_a_escuta(CX, 'argus', log); caso('o crachá renovou: vai à mesma escuta', len(NASCEU) == 1 and n1.ouviu[-1] == {'token': 'passe-2'})
n1.diz(presente=True); n1.diz(ouvindo=True); espera(lambda: E['ouvindo']); ponte.ACORDA.clear(); n1.diz(ouvindo=True, pedidos=True); caso('chegou um pedido: a ponte acorda', espera(ponte.ACORDA.is_set) and E['presente'] and E['ha'])
n = len(ACORDOU); n1.diz(main='abc'); caso('houve envio ao main: o plantão acorda', espera(lambda: ponte.AVISO['main'] == 'abc') and len(ACORDOU) > n); n1.diz(erro='marcar: x'); n1.diz(erro='marcar: x'); n1.diz(erro='outro'); espera(lambda: any('outro' in x for x in LOG)); caso('o mesmo erro vai ao registro uma vez só', len([x for x in LOG if 'marcar: x' in x]) == 1, LOG)
n1.cai(); espera(lambda: not E['ouvindo']); ponte.liga_a_escuta(CX, 'argus', log); caso('a escuta caiu: o PC deixa de estar presente, e nasce outra, com o crachá', not E['presente'] and len(NASCEU) == 2 and NASCEU[1].ouviu == [{'fora': False}, {'token': 'passe-2'}], len(NASCEU)); n2 = NASCEU[1]
VIA = []; vigia.NA_SALA.clear(); ponte.MAOS['sala'] = '123456'; v = ponte.MAOS['v']; n2.diz(sala='123456', respostas=1); caso('o celular respondeu na sala: quem espera por ele acorda', espera(lambda: ponte.MAOS['v'] == v + 1)); n2.diz(sala='999999', sala_fim='parada'); n2.diz(sala='123456', sala_fim='parada'); caso('a sala do corpo acabou: fica dito; a de outra, não', espera(lambda: ponte.MAOS['fim'] == 'parada') and ponte.MAOS['v'] == v + 2, ponte.MAOS['v'] - v); ponte.MAOS.update(sala='', fim='')

# ── ELA PEGA O PEDIDO, e ele fica anotado ──
E.update(ouvindo=True, ha=False); n = len(APP.chamadas); ponte.pega_os_novos(CX, log); caso('ouvindo, e sem aviso: não pergunta nada à nuvem', len(APP.chamadas) == n)
id_ = APP.pede('conversa', {'texto': 'oi'}); E['ha'] = True; ponte.pega_os_novos(CX, log); ponte.pega_os_novos(CX, log)
caso('com o aviso, pega: a conversa ganha a linha dela, uma vez só', ABRIU == [id_] and APP.docs['stellaPedidos/' + id_]['estado'] == 'recebido', ABRIU); pedido_do_app.solta({'_id': id_}); caso('e fica anotada até terminar', [d['_id'] for d, _ in pedido_do_app.no_meio(CX)] == [id_])
id_ = APP.pede('conversa', {'texto': 'oi'}); doc = pedido_do_app.novos('argus', ('conversa',))[0]; pegou = pedido_do_app.pega(CX, dict(doc)), pedido_do_app.pega(CX, dict(doc)); caso('o PC e a nuvem leram o mesmo: quem pega primeiro atende, e nunca os dois', pegou == (True, False), pegou)
APP.pede('conversa', {'texto': 'oi'}, para='titan'); APP.pede('apagar_tudo'); E['ha'] = True; ABRIU.clear(); ponte.pega_os_novos(CX, log); caso('o pedido de outro robô, ou de uma ordem que não existe, ela nem pega', not ABRIU and [d['estado'] for d in APP.docs.values() if d.get('acao') == 'apagar_tudo'] == ['novo'])
APP.fora = True; E['ha'] = True
try: ponte.pega_os_novos(CX, log)
except OSError: pass      # (o plantão diz por quê, e segue)
caso('sem internet: o aviso continua valendo', E['ha']); APP.fora = False

# RELIGOU NO MEIO
RELIGA = pedido_do_app._NA_MAO.clear; RELIGA(); ABRIU.clear(); ponte.retoma_os_pedidos(CX, log); uma = list(ABRIU); RELIGA(); ponte.retoma_os_pedidos(CX, log); velho = pedido_do_app.no_meio(CX)
caso('o PC religou no meio de uma conversa: ela é atendida de novo, uma vez; na segunda, ele avisa que não terminou', len(uma) == 1 and ABRIU == uma and not velho and APP.pedido(uma[0])['estado'] == 'falhou' and 'religou' in APP.pedido(uma[0])['resposta']['erro'], (uma, ABRIU))
id_ = APP.pede('religar'); doc = next(d for d in pedido_do_app.novos('argus', ('religar',))); pedido_do_app.pega(CX, doc); pedido_do_app.solta(doc); ponte.retoma_os_pedidos(CX, log); caso('a ordem da Central não se repete sozinha', APP.pedido(id_)['estado'] == 'falhou' and not pedido_do_app.no_meio(CX))

# ── O PC FORA DA CONVERSA ──
MARCOU = []; ponte.aviso.na_hora = lambda o_que, hora, faz: hora and MARCOU.append((hora - time.time(), faz))
dito = agora.ir_para_a_nuvem('vai para a nuvem por 5 minutos', 'argus', 'ARGUS'); ate = json.load(open(os.path.join(CX, 'fora.json')))['ate'] - time.time()
caso('“vai para a nuvem”: o PC sai da conversa pelo tempo que ele disse', dito.startswith('saindo da conversa') and ponte.fora(CX) and 290 < ate <= 300, (dito, ate)); ponte.liga_a_escuta(CX, 'argus', log); ponte.ACORDA.clear(); MARCOU[0][1](); caso('e na hora que ele escolheu a ponte acorda', 290 < MARCOU[0][0] <= 300 and ponte.ACORDA.is_set(), MARCOU)
a, b = APP.pede('conversa', {'texto': 'oi'}), APP.pede('pausar'); ABRIU.clear(); E['ha'] = True; ponte.pega_os_novos(CX, log)
caso('a conversa fica para a nuvem, e o que é do PC ele continua fazendo', not ABRIU and APP.docs['stellaPedidos/' + a]['estado'] == 'novo' and APP.pedido(b)['resposta'] == {'pausado': True}, APP.pedido(b)); ponte.liga_a_escuta(CX, 'argus', log); caso('e a escuta o marca ausente', n2.ouviu[-1] == {'fora': True})
ponte.sai_da_conversa(CX, 9999); longe = json.load(open(os.path.join(CX, 'fora.json')))['ate'] - time.time(); json.dump({'ate': time.time() - 1}, open(os.path.join(CX, 'fora.json'), 'w')); caso('nunca mais de duas horas; e, acabado o prazo, ele volta sozinho', longe <= 7200 and not ponte.fora(CX) and not ponte.fora(pasta()), longe)


# ── A CENTRAL: as ordens ──
def ordem(acao, de='dono', **dados): id_ = APP.pede(acao, dados, de); E['ha'] = True; ponte.pega_os_novos(CX, log); return APP.pedido(id_)
pausa.continua(); r = [ordem('pausar')['resposta'], pausa.pausado(), ordem('retomar')['resposta'], pausa.pausado()]; caso('pausar e retomar: a mesma pausa do escudinho', r == [{'pausado': True}, True, {'pausado': False}, False], r)
import contextlib, io; saiu = io.StringIO()
with contextlib.redirect_stdout(saiu): r = ordem('religar')['resposta']
caso('religar: vai na saída do plantão, onde o escudinho a lê', r == {'religar': True} and saiu.getvalue().startswith('RELIGAR'), saiu.getvalue()); caso('ele mexeu na Central: está trabalhando, e o estudo sozinho espera', dono.ocupado(CX))
r = [ordem('controle', que='voz', faz='desliga')['resposta'], banco_da_voz.ligada(CX), ordem('controle', que='voz', faz='liga')['resposta'], banco_da_voz.ligada(CX)]; caso('os Controles: a voz', r == [{'voz': False}, False, {'voz': True}, True], r)
r = [ordem('controle', que='estudo', faz=f)['resposta'].get('estudo') for f in ('inicia', 'pausa', 'continua', 'cancela')]; caso('os Controles: o estudo da folha', r == ['estudando', 'pausado', 'estudando', 'parado'] and estudo_da_folha.estado(CX)['por'] == 'dono', r)
APROVOU = []; aula_da_fala.aprova = lambda CX_, pid: APROVOU.append(pid) or {'aula': 'aprovada'}; r = ordem('controle', que='aula', faz='argus-1'), ordem('controle', de='sessao', que='aula', faz='argus-2'); caso('a aula, só ele aprova: sem o carimbo dele, é recusada', APROVOU == ['argus-1'] and r[1]['estado'] == 'falhou' and 'só do dono' in r[1]['resposta']['erro'], (APROVOU, r))
r = ordem('controle', que='loja', faz='apaga'); caso('o que não é do combinado volta recusado', r['estado'] == 'falhou' and 'fora do combinado' in r['resposta']['erro'], r)

# ── O PC CONTA o que faz ──
def estado(**k): json.dump(dict({'etapa': 'esperando pedidos', 'online': True, 'atualizado': True, 'commit': 'abc', 'pausado': False}, **k), open(os.path.join(CX, 'estado.json'), 'w'))
pc = lambda: APP.docs.get('stellaMaquinas/pc') or {}; OLHOS = [{}]; registro_da_cabeca.olhos_agora = lambda: OLHOS[0]
estado(); um = central.conta_o_que_faz(CX, log), central.conta_o_que_faz(CX, log); caso('só quando muda: a primeira vez, e mais nada enquanto é o mesmo', um == (True, False), um)
caso('esperando: sem nada a fazer, com a saúde e a hora da nuvem', pc()['fazendo'] is None and pc()['saude']['situacao'] == 'esperando' and pc()['vivo'] and set(pc()) == {'por', 'olhos', 'pausado', 'saude', 'fazendo', 'vivo'} and len(pc()['saude']) <= 8, pc())
estado(etapa='conferindo o app', fazendo={'pedido': 'x' * 90, 'setor': 'app', 'desde': 1700000000.0}); mudou = central.conta_o_que_faz(CX, log); f = pc()['fazendo']; caso('trabalhando: o que faz, em até 80 letras, e desde quando', mudou and f['robo'] == 'argus' and f['o_que'].startswith('conferindo o app · x') and len(f['o_que']) == 80 and f['desde'].startswith('2023-11-14'), f)
OLHOS[0] = {'OLHO3': {'faz': 'mede a tela'}}; caso('um olho começou: a câmera dele aparece', central.conta_o_que_faz(CX, log) and pc()['olhos'] == OLHOS[0], pc().get('olhos')); estado(etapa='buscando o código', online=False, motivo_rede='a rede não respondeu'); central.conta_o_que_faz(CX, log); caso('sem internet: ele diz isso, e por quê', pc()['saude']['online'] is False and pc()['saude']['motivo'] == 'a rede não respondeu', pc()['saude'])
central._CONTOU.clear(); r = central.conta_os_controles(CX), central.conta_os_controles(CX); caso('os Controles vão ao app como estão, só quando mudam', r == (True, False) and APP.vivo['escola/controles'] == {'estudo': 'parado', 'voz': True}, (r, APP.vivo.get('escola/controles')))


# ── O CORPO NA SALA ──
class Sala:
    """uma sala de mentira: quem não entrou não lê"""
    def __init__(self, codigo, quem=None): self.codigo, self.entrou = codigo, False
    def entra(self):
        if SALA.get('recusa'): raise SystemExit('a sala não abriu: código errado, ou já acabou')
        self.entrou = True
    def sala(self): return dict(SALA) if self.entrou else 1 / 0
SALA, LIGOU = {'estado': 'ligada'}, []; vigia.abre_sala = Sala; ligar = vigia.liga; vigia.liga = lambda codigo, CX_: LIGOU.append(codigo)
def depois_de_religar(u):
    if os.path.exists(vigia.ultima_arq(CX)): os.remove(vigia.ultima_arq(CX))
    os.makedirs(os.path.dirname(vigia.ultima_arq(CX)), exist_ok=True); u is not None and json.dump(u, open(vigia.ultima_arq(CX), 'w')); LIGOU.clear()
    try: ponte.o_corpo_volta(CX, log)
    except SystemExit: pass
    return list(LIGOU), bool(vigia.ultima(CX).get('fechada'))
caso('a sala continua aberta: o corpo volta sozinho', depois_de_religar({'codigo': '977556'}) == (['977556'], False)); caso('nunca houve sala, ou ela já está marcada como acabada: nem pergunta', (depois_de_religar(None), depois_de_religar({'codigo': '977556', 'fechada': True})) == (([], False), ([], True)))
SALA['estado'] = 'parada'; r = depois_de_religar({'codigo': '977556'}); SALA.update(estado='ligada', recusa=True); caso('ela acabou, ou recusa o código: fica marcada, e não se tenta mais', (r, depois_de_religar({'codigo': '977556'})) == (([], True), ([], True)), r); SALA.pop('recusa')
viva = threading.Event(); vigia.NA_SALA['977556'] = threading.Thread(target=viva.wait, daemon=True); vigia.NA_SALA['977556'].start(); caso('o corpo já está nela: não entra outra vez', depois_de_religar({'codigo': '977556'}) == ([], False)); viva.set(); vigia.NA_SALA['977556'].join(); caso('e quem saiu deixa de contar', not vigia.vivo('977556'))
LIGOU.clear(); r = ordem('sala_entra', codigo='111111'), ordem('sala_entra', codigo='11'); caso('o app abriu a sala do corpo: ele entra nela, e é a mais nova que vale; o código torto é recusado', LIGOU == ['111111'] and vigia.ultima(CX) == {'codigo': '111111'} and r[0]['resposta'] == {'vigia': 'ligado'} and r[1]['estado'] == 'falhou', (LIGOU, r))
vigia.liga = ligar; VIU = []; vigia._fica = lambda S, log: VIU.append(S.entrou); vigia.liga('123456', CX).join(5); threading.excepthook = lambda a: None; SALA['recusa'] = True; vigia.liga('123457', CX).join(5); escrito = open(os.path.join(CX, 'sala', 'vigia.log'), encoding='utf-8').read(); caso('ele entra antes de usar a sala; e o erro fica escrito, nunca calado', VIU == [True] and 'parou com erro' in escrito and 'a sala não abriu' in escrito, (VIU, escrito))

# ── UMA VOLTA ──
FEZ = []; ponte.o_corpo_volta = lambda *a: 1 / 0; central.conta_o_que_faz = lambda *a: FEZ.append('conta'); conversas_em_espera.olha = lambda *a: FEZ.append('espera'); central.conta_a_escola = lambda *a: FEZ.append('escola'); ponte.pega_os_novos = lambda *a: FEZ.append('pedidos'); LOG.clear(); ponte.aviso.ao_lado = lambda nome, faz: faz(); ponte.volta(CX, log); caso('uma parte falhou: diz por quê, e as outras seguem', FEZ == ['pedidos', 'espera', 'conta', 'escola'] and any('o corpo volta à sala (segue)' in x for x in LOG), (FEZ, LOG))
DEU = []; ponte.volta = lambda *a: DEU.append(1); ponte.aquece = ponte._o_canal_dos_olhos = lambda *a: None; threading.Thread(target=ponte.laco, args=(CX, log), daemon=True).start(); espera(lambda: DEU); time.sleep(0.3); dormiu = len(DEU); ponte.ACORDA.set(); caso('sem aviso, ela dorme; a cada aviso, uma volta', dormiu == 1 and espera(lambda: len(DEU) == 2), (dormiu, len(DEU))); fim()
