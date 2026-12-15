# PROVA · O MOLDE DA STELLA (B8 05/12 23:54; molde 06/12 11:28 — 'isso é a Stella, não o Argus'): a mesa de um robô pela NUVEM com o PC
# fora, e a volta ao PC sem parecer outro robô — com o Argus (que tem corpo), com um 2º robô no MESMO molde e com um robô ainda sem corpo.
# Sala de mentira (sem rede): o dono escreve, o Argus da nuvem responde; o PC volta (presença ao vivo) → a nuvem termina e sai calada,
# deixando até onde respondeu; o vigia do PC entra calado e responde o que chegou no meio da troca — nada duas vezes, nada esquecido.
import os, sys, time, json, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/central'); sys.path.insert(0, L + '/work/stella/robos/argus/nuvem'); sys.path.insert(0, L + '/work/stella/robos/argus/setor_app'); sys.path.insert(0, L + '/work/stella/cerebro')
os.environ['STELLA_TRABALHO'] = tempfile.mkdtemp()
import vigia, lugar, ao_vivo
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + ('' if c or not d else ' · ' + str(d)))
vigia.pensa_argus = lambda msg, tela, tx, hist, **k: {'texto': 'Conferido: ' + msg, 'degrau': 'groq', 'caminho': []}

class Sala:
    def __init__(s): s.msgs, s.codigo, s.falas, s.chegou_usado, s.estado = [], '123456', [], 0, 'ligada'
    def entra(s): pass
    def sala(s): return {'estado': s.estado, 'criada': '2026-12-05T23:00:00'}
    def mensagens(s): return list(s.msgs)
    def _em(s):   # a hora da fala: logo depois da última mensagem da sala
        u = max([m['em'] for m in s.msgs] or ['2026-12-05T23:00:00']); return u[:17] + '%02d' % (int(u[17:19]) + 1)
    def fala(s, t): s.falas.append(t); s.msgs.append({'de': 'claude', 'sessao': 'ARGUS', 'texto': t, 'em': s._em()})
    def chegou(s, t): s.chegou_usado += 1; s.fala(t)
    def manda(s, n, o): pass
    def resposta(s, n): return {'tela': 'inicio', 'coleta': {'pecas': []}}
    def dono(s, t, em): s.msgs.append({'de': 'dono', 'texto': t, 'em': em})

S = Sala(); RT = {}; passo = [0]
ACESO = []
def rt(robo, c, v=None):   # o Realtime Database de mentira
    if v is None: return RT.get(c)
    if c == 'presenca/argus/nuvem' and v['on']: ACESO.append(True)
    RT[c] = v
lugar.rtdb = rt
import cotas; CADC = cotas.CadernoMemoria(); cotas.usar(CADC)   # a cota do Argus da nuvem (vCPU-s / GiB-s) cai aqui
def roteiro(_):   # cada volta do vigia é um passo do dono / do PC
    passo[0] += 1; p = passo[0]
    if p == 1: S.dono('Argus, confere a tela', '2026-12-05T23:10:01')
    if p == 3: S.dono('e o preço?', '2026-12-05T23:10:05'); RT['presenca/argus/pc'] = {'on': True}   # o PC voltou junto com a 2ª pergunta
lugar.na_nuvem('argus', '123456', S=S, log=lambda t: None, dorme=roteiro, cada=0)
caso('1ª fala: troca o "pensando…" (chegou) e avisa que o PC está desligado', S.chegou_usado == 1 and S.falas[0] == vigia.SEM_PC)
caso('um Argus só: nada de "Entrei" nem de "Argus da nuvem"', not any('Entrei' in f or 'nuvem' in f.lower() for f in S.falas))
import intelecto; J = lambda t: intelecto.junta('Conferido: ' + t)   # a fala do motor passa pela JUNÇÃO (12/12: o ponto final, as maiúsculas)
caso('respondeu as perguntas de antes da troca', J('Argus, confere a tela') in S.falas and J('e o preço?') in S.falas, S.falas)
caso('trabalhando na nuvem: marcou presenca/argus/nuvem e apagou ao sair', ACESO == [True] and RT.get('presenca/argus/nuvem', {}).get('on') is False)
caso('o PC sabe até onde o Argus respondeu pela própria conversa (sem caminho a mais)', vigia.respondido_ate(S) == '2026-12-05T23:10:05')
caso('a mesa soma na cota do mês o que gastou (vCPU-s e GiB-s)', CADC.le(cotas.periodo('cloudrun_vcpu_s')).get('cloudrun_vcpu_s', -1) >= 0 and 'cloudrun_gib_s' in CADC.le(cotas.periodo('cloudrun_gib_s')))
caso('saiu sem falar da troca', S.falas[-1] == J('e o preço?'))
nuvem = list(S.falas); S.falas.clear(); S.chegou_usado = 0
S.dono('chegou no meio da troca', '2026-12-05T23:10:19')   # escrita depois que a nuvem saiu e antes de o PC entrar
passo2 = [0]
def roteiro_pc(_):
    passo2[0] += 1
    if passo2[0] >= 2: S.estado = 'desligada'
vigia.vigia(S, os.environ['STELLA_TRABALHO'], lambda t: None, dorme=roteiro_pc, maos=False, abertura=None, desde=vigia.respondido_ate(S))
caso('o PC entra calado', S.chegou_usado == 0 and S.falas and not S.falas[0].startswith('Senhor'))
caso('o PC responde o que chegou no meio da troca', S.falas == [J('chegou no meio da troca')], S.falas)
caso('nada respondido duas vezes', not set(S.falas) & set(nuvem))
RT.clear(); lugar.RTDB = ''; import importlib; importlib.reload(lugar); RT2 = {}   # sem o banco ao vivo configurado: sem troca e sem quebrar
caso('sem STELLA_RTDB: rtdb não lê nem grava (None)', lugar.rtdb('argus', 'presenca/argus/pc') is None and lugar.rtdb('argus', 'presenca/argus/nuvem', {'on': False}) is None)
# O MOLDE: um 2º robô com corpo (aqui o mesmo corpo, de mentira, só para provar que nada no molde é do Argus) usa os caminhos DELE
lugar.TRAB = os.environ['STELLA_TRABALHO']; lugar.CORPOS = dict(lugar.CORPOS, titan='vigia'); VISTO = []
lugar.rtdb = lambda robo, c, v=None: (VISTO.append((robo, c)), RT2.__setitem__(c, v) if v is not None else RT2.get(c))[1]
T = Sala(); T.dono('Titan, como estão as contas?', '2026-12-06T11:00:01')
pt = [0]
def rot2(_):
    pt[0] += 1
    if pt[0] >= 2: RT2['presenca/titan/pc'] = {'on': True}
lugar.na_nuvem('titan', '654321', S=T, log=lambda t: None, dorme=rot2, cada=0)
caso('2º robô no mesmo molde: a presença e a troca são as DELE (presenca/titan/…), nada do Argus', VISTO and all(r == 'titan' and c.startswith('presenca/titan/') for r, c in VISTO), VISTO[:3])
caso('2º robô: marcou-se na nuvem e apagou ao sair', RT2.get('presenca/titan/nuvem', {}).get('on') is False)
N = Sala(); r = lugar.na_nuvem('lulinet', '111222', S=N, log=lambda t: None)
caso('robô ainda sem corpo: troca o "pensando…" por "ainda não converso" e não fica na mesa', r == 0 and N.falas == [lugar.NAO_CONVERSA] and N.chegou_usado == 1)
caso('robô que não é da S.T.E.L.L.A: recusado', lugar.na_nuvem('zeca', '1', S=Sala(), log=lambda t: None) == 2)
caso('a lista dos seis é a mesma do stellaPasse (semp, titan, elia, lulinet, laulinet, argus)', set(lugar.ROBOS) == {'semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus'})   # a mesma lista (casa.ROBOS), qualquer ordem
# a sala de verdade: chegou() troca o "pensando…" se ele existe, senão fala normal
class SN(ao_vivo.SalaNuvem):
    def __init__(s, existe): super().__init__('123456', sessao='ARGUS'); s.existe, s.pedidos = existe, []
    def _pede(s, m, u, corpo=None, auth=True):
        s.pedidos.append((m, u.split('/documents/')[-1], corpo)); return {'name': 'x'} if (m == 'GET' and s.existe) else None
a = SN(True); a.chegou(vigia.SEM_PC); b = SN(False); b.chegou(vigia.SEM_PC)
caso('chegou: com o "pensando…" → PATCH no mesmo documento (ARGUS-chegando), pensando=false', a.pedidos[-1][0] == 'PATCH' and 'mensagens/ARGUS-chegando' in a.pedidos[-1][1] and a.pedidos[-1][2]['fields']['pensando'] == {'booleanValue': False})
caso('chegou: sem "pensando…" → uma fala comum (POST)', b.pedidos[-1][0] == 'POST' and b.pedidos[-1][1].endswith('/mensagens'))
# LER SÓ O QUE É NOVO (dono 15/12 16:38): a 1ª leitura traz a conversa; as seguintes pedem só o que veio depois (menos a folga) e juntam pelo nome
class SM(ao_vivo.SalaNuvem):
    def __init__(s): super().__init__('123456', sessao='ARGUS'); s.pedidos = []; s.nuvem = [('m1', 'dono', 'oi', '2026-12-15T18:00:00.000Z'), ('ARGUS-chegando', 'claude', 'pensando…', '2026-12-15T18:00:01.000Z')]
    def _doc_(s, n, de, t, em): return {'name': 'x/mensagens/' + n, 'fields': {'de': {'stringValue': de}, 'texto': {'stringValue': t}, 'em': {'stringValue': em}}}
    def _pede(s, m, u, corpo=None, auth=True):
        s.pedidos.append((m, u.split('/documents/')[-1], corpo))
        if m == 'GET': return {'documents': [s._doc_(*x) for x in s.nuvem]}
        desde = corpo['structuredQuery']['where']['fieldFilter']['value']['stringValue']
        return [{'document': s._doc_(*x)} for x in s.nuvem if x[3] > desde] or [{'readTime': 'x'}]
m = SM(); L1 = m.mensagens()
m.nuvem[1] = ('ARGUS-chegando', 'claude', 'Às ordens, senhor.', '2026-12-15T18:00:05.000Z'); m.nuvem.append(('m3', 'dono', 'atrasada', '2026-12-15T17:58:00.000Z')); L2 = m.mensagens()
caso('mensagens: a 1ª leitura traz a conversa inteira (GET)', m.pedidos[0][0] == 'GET' and [x['texto'] for x in L1] == ['oi', 'pensando…'])
caso('mensagens: a 2ª pede só o novo (runQuery, depois da última menos a folga de 10 min)', m.pedidos[1][0] == 'POST' and m.pedidos[1][1].endswith(':runQuery') and m.pedidos[1][2]['structuredQuery']['where']['fieldFilter']['value']['stringValue'] == '2026-12-15T17:50:01')
caso('mensagens: a fala que mudou troca a anterior (não duplica) e a do relógio atrasado entra — a lista volta inteira, em ordem', [x['texto'] for x in L2] == ['atrasada', 'oi', 'Às ordens, senhor.'])
# TRAVA (08/12): o crachá da nuvem pede a prova no endereço CERTO do Google (o errado dava 404 e a nuvem nunca entrava)
caso('o crachá da nuvem pede a prova em service-accounts/default/identity, com o e-mail (format=full)', lugar.METADATA_ID.startswith('http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/identity?') and 'format=full' in lugar.METADATA_ID)
print('\n'.join(casos)); print('prova_mesa_nuvem: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
