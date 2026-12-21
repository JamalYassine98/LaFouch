# PROVA · O MOLDE DA STELLA (B8 05/12 23:54; molde 06/12 11:28 — 'isso é a Stella, não o Argus'; 21/12: a sala não liga mais a nuvem —
# o corpo do Argus no app é só do PC; a nuvem atende o escritório): o banco ao vivo sem configuração, a lista dos seis, a leitura só do
# que é novo na sala e o crachá da nuvem.
import os, sys, time, json, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/central'); sys.path.insert(0, L + '/work/stella/robos/argus/nuvem'); sys.path.insert(0, L + '/work/stella/robos/argus/setor_app'); sys.path.insert(0, L + '/work/stella/cerebro')
os.environ['STELLA_TRABALHO'] = tempfile.mkdtemp()
import lugar, ao_vivo
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + ('' if c or not d else ' · ' + str(d)))
RT = {}
RT.clear(); lugar.RTDB = ''; import importlib; importlib.reload(lugar); RT2 = {}   # sem o banco ao vivo configurado: sem troca e sem quebrar
caso('sem STELLA_RTDB: rtdb não lê nem grava (None)', lugar.rtdb('argus', 'presenca/argus/pc') is None and lugar.rtdb('argus', 'presenca/argus/pc', {'on': False}) is None)
caso('a lista dos seis é a mesma do stellaPasse (semp, titan, elia, lulinet, laulinet, argus)', set(lugar.ROBOS) == {'semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus'})   # a mesma lista (casa.ROBOS), qualquer ordem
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
