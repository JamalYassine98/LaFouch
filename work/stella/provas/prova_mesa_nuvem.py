# PROVA · B8 (aprovado pelo dono 05/12 23:54): a mesa no Argus da NUVEM com o PC fora, e a volta ao PC sem parecer outro Argus.
# Sala de mentira (sem rede): o dono escreve, o Argus da nuvem responde; o PC volta (presença ao vivo) → a nuvem termina e sai calada,
# deixando até onde respondeu; o vigia do PC entra calado e responde o que chegou no meio da troca — nada duas vezes, nada esquecido.
import os, sys, time, json, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/central'); sys.path.insert(0, L + '/work/stella/robos/argus/nuvem'); sys.path.insert(0, L + '/work/stella/robos/argus/setor_app')
os.environ['ARGUS_TRABALHO'] = tempfile.mkdtemp()
import vigia, entrada, ao_vivo
ok = 0; casos = []
def caso(n, c):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n)
vigia.pensa_argus = lambda msg, tela, tx, hist: {'texto': 'Conferido: ' + msg, 'degrau': 'groq', 'caminho': []}   # o cérebro de mentira

class Sala:
    def __init__(s): s.msgs, s.codigo, s.falas, s.chegou_usado, s.estado = [], '123456', [], 0, 'ligada'
    def entra(s): pass
    def sala(s): return {'estado': s.estado, 'criada': '2026-12-05T23:00:00'}
    def mensagens(s): return list(s.msgs)
    def fala(s, t): s.falas.append(t)
    def chegou(s, t): s.chegou_usado += 1; s.falas.append(t)
    def manda(s, n, o): pass
    def resposta(s, n): return {'tela': 'inicio', 'coleta': {'pecas': []}}
    def dono(s, t, em): s.msgs.append({'de': 'dono', 'texto': t, 'em': em})

S = Sala(); RT = {}; passo = [0]
entrada.rtdb = lambda S_, c, v=None: (RT.__setitem__(c, v) if v is not None else RT.get(c))   # o Realtime Database de mentira
def roteiro(_):   # cada volta do vigia é um passo do dono / do PC
    passo[0] += 1; p = passo[0]
    if p == 1: S.dono('Argus, confere a tela', '2026-12-05T23:10:01')
    if p == 3: S.dono('e o preço?', '2026-12-05T23:10:05'); RT['presenca/pc'] = True   # o PC voltou junto com a 2ª pergunta
entrada.mesa('123456', time.time() + 30, S=S, vigia=vigia, log=lambda t: None, dorme=roteiro, cada=0)
caso('1ª fala: troca o "pensando…" (chegou) e avisa que o PC está desligado', S.chegou_usado == 1 and S.falas[0] == vigia.SEM_PC)
caso('um Argus só: nada de "Entrei" nem de "Argus da nuvem"', not any('Entrei' in f or 'nuvem' in f.lower() for f in S.falas))
caso('respondeu as perguntas de antes da troca', 'Conferido: Argus, confere a tela' in S.falas and 'Conferido: e o preço?' in S.falas)
caso('o PC voltou → saiu e deixou até onde respondeu', RT.get('mesa/123456') == {'saiu': 'nuvem', 'desde': '2026-12-05T23:10:05'})
caso('saiu sem falar da troca', S.falas[-1] == 'Conferido: e o preço?')
nuvem = list(S.falas); S.falas.clear(); S.chegou_usado = 0
S.dono('chegou no meio da troca', '2026-12-05T23:10:09')   # escrita depois que a nuvem saiu e antes de o PC entrar
passo2 = [0]
def roteiro_pc(_):
    passo2[0] += 1
    if passo2[0] >= 2: S.estado = 'desligada'
vigia.vigia(S, os.environ['ARGUS_TRABALHO'], lambda t: None, time.time() + 30, dorme=roteiro_pc, maos=False, abertura=None, desde=RT['mesa/123456']['desde'])
caso('o PC entra calado', S.chegou_usado == 0 and S.falas and not S.falas[0].startswith('Senhor'))
caso('o PC responde o que chegou no meio da troca', S.falas == ['Conferido: chegou no meio da troca'])
caso('nada respondido duas vezes', not set(S.falas) & set(nuvem))
RT.clear(); entrada.RTDB = ''
import importlib; importlib.reload(entrada)   # sem o banco ao vivo configurado: sem troca e sem quebrar
caso('sem ARGUS_RTDB: rtdb não lê nem grava (None)', entrada.rtdb(S, 'presenca/pc') is None and entrada.rtdb(S, 'mesa/x', {'a': 1}) is None)
# a sala de verdade: chegou() troca o "pensando…" se ele existe, senão fala normal
class SN(ao_vivo.SalaNuvem):
    def __init__(s, existe): super().__init__('123456', sessao='ARGUS'); s.existe, s.pedidos = existe, []
    def _pede(s, m, u, corpo=None, auth=True):
        s.pedidos.append((m, u.split('/documents/')[-1], corpo)); return {'name': 'x'} if (m == 'GET' and s.existe) else None
a = SN(True); a.chegou(vigia.SEM_PC); b = SN(False); b.chegou(vigia.SEM_PC)
caso('chegou: com o "pensando…" → PATCH no mesmo documento (ARGUS-chegando), pensando=false', a.pedidos[-1][0] == 'PATCH' and 'mensagens/ARGUS-chegando' in a.pedidos[-1][1] and a.pedidos[-1][2]['fields']['pensando'] == {'booleanValue': False})
caso('chegou: sem "pensando…" → uma fala comum (POST)', b.pedidos[-1][0] == 'POST' and b.pedidos[-1][1].endswith('/mensagens'))
print('\n'.join(casos)); print('prova_mesa_nuvem: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
