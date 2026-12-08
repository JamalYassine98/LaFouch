# PROVA · A TRAVA DAS COTAS (aprovada 06/12 00:12): um caderno só, uma tabela só; 80% avisa uma vez, 100% fecha; sem caderno, o que
# se paga fecha. Sem rede: o caderno é de memória e o da nuvem é conferido pelo que ELE mandaria ao Firestore.
import os, sys, time, json
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/cerebro'); import cotas
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
T = time.mktime((2026, 12, 6, 12, 0, 0, 0, 0, -1)); C = cotas.CadernoMemoria(); cotas.usar(C)
caso('Test Lab real: 25 min cabem nos 30 do dia', cotas.pode('testlab_fisico_min', 25, T))
cotas.gastou('testlab_fisico_min', 20, T)
caso('20 de 30 min (66%): sem aviso', not C.pend, C.pend)
caso('mais 25 não cabem (passaria de 30)', not cotas.pode('testlab_fisico_min', 25, T))
cotas.gastou('testlab_fisico_min', 5, T)
caso('25 de 30 (83%): uma Pendência de atenção', list(C.pend) == ['cota-testlab_fisico_min-2026-12-06-80'] and not C.pend['cota-testlab_fisico_min-2026-12-06-80']['grave'], C.pend)
cotas.gastou('testlab_fisico_min', 1, T)
caso('o aviso de 80% não repete no mesmo dia', len(C.pend) == 1, C.pend)
cotas.gastou('testlab_fisico_min', 4, T)
p = C.pend.get('cota-testlab_fisico_min-2026-12-06-100', {})
caso('30 de 30: Pendência URGENTE com o que fecha ("fica para amanhã")', p.get('grave') and 'fica para amanhã' in p.get('sub', ''), p)
caso('no dia seguinte a página é outra: volta a caber', cotas.pode('testlab_fisico_min', 25, T + 86400))
caso('o Argus da nuvem conta por MÊS (240 mil vCPU-s)', cotas.periodo('cloudrun_vcpu_s', T) == '2026-12' and cotas.pode('cloudrun_vcpu_s', 3600, T))
cotas.gastou('cloudrun_vcpu_s', 200000, T)
caso('200 mil de 240 mil (83%): avisa com o número', C.pend.get('cota-cloudrun_vcpu_s-2026-12-80', {}).get('sub', '').startswith('200.000 de 240.000'), C.pend)
cotas.regua('groq', 150, 1000, T)
caso('Groq: a régua é DELE (sobram 150 de 1.000 = 85% usado) → avisa', 'cota-groq-2026-12-06-80' in C.pend)
cotas.regua('groq', 0, 1000, T)
caso('Groq: sobrou 0 → fecha até virar o dia', not cotas.pode('groq', 0, T) and cotas.pode('groq', 0, T + 86400))
# O PLANO DO MÊS (08/12): os créditos do plano primeiro, a reserva só em emergência (com teto e um aviso na 1ª vez do mês)
caso('sem plano anotado = "sem": o Claude fica de fora (na dúvida, não gasta)', cotas.plano(T)['plano'] == 'sem' and cotas.bolso(0.5, False, T) is None)
cotas.poe_plano('max', 15, 20)
caso('Max: US$ 100 de créditos no ciclo; Titan é quem avisa', cotas.limite('claude_mes_usd', T) == 100 and cotas.TABELA['claude_mes_usd']['robo'] == 'titan')
caso('o ciclo começa no dia em que o plano renova (dia 15: 06/12 está no ciclo de 15/11)', cotas.periodo('claude_mes_usd', T) == 'ciclo-2026-11-15', cotas.periodo('claude_mes_usd', T))
caso('dia 31 num mês curto = o último dia do mês', cotas._ciclo(time.mktime((2027, 3, 1, 12, 0, 0, 0, 0, -1)), 31) == '2027-02-28')
caso('cabe nos créditos do mês → sai do bolso "mes"', cotas.bolso(1.0, False, T) == 'mes')
cotas.gastou_claude(99.5, 'mes', T)
caso('créditos do mês acabando: não cabe → sem emergência, o pago fica de fora', cotas.bolso(1.0, False, T) is None)
caso('a reserva NÃO foi tocada sem emergência (nenhum aviso dela)', not any('reserva' in k for k in C.pend), list(C.pend))
caso('em emergência: sai da reserva e o dono é avisado (1ª vez no mês)', cotas.bolso(1.0, True, T) == 'reserva' and 'cota-claude_reserva_usd-2026-12-tocada' in C.pend)
cotas.gastou_claude(19.5, 'reserva', T)
caso('a reserva chega perto do teto (US$ 20): mais US$ 1 não cabe, nem em emergência', cotas.bolso(1.0, True, T) is None)
caso('o ciclo novo (15/12) traz créditos novos: os velhos não passam', cotas.bolso(1.0, False, T + 10 * 86400) == 'mes')
cotas.sem_credito(T)
caso('a Anthropic recusou por saldo: os dois bolsos fecham e o Titan avisa urgente', cotas.bolso(0, True, T) is None and C.pend['cota-claude_mes_usd-ciclo-2026-11-15-100']['robo'] == 'titan')
cotas.recarregou(T)
caso('o dono recarregou: abre', cotas.pode('claude_reserva_usd', 0, T) or cotas.pode('claude_mes_usd', 0, T + 10 * 86400))
cotas.poe_plano('ultra', 15, 20)
caso('trocou para o Ultra: US$ 200 no ciclo', cotas.limite('claude_mes_usd', T) == 200)
try: cotas.poe_plano('gold', 1, 0); caso('plano desconhecido é recusado', False)
except ValueError: caso('plano desconhecido é recusado', True)
C.fora = True
caso('sem acesso ao caderno: o pago e o contado FECHAM', cotas.bolso(0, True, T) is None and not cotas.pode('testlab_fisico_min', 1, T))
caso('sem acesso ao caderno: o Groq segue (a régua é dele)', cotas.pode('groq', 0, T))
cotas.gastou('testlab_virtual_min', 5, T)   # não quebra sem caderno
C.fora = False
cotas.usar(None)
caso('caderno não ligado nesta máquina = o mesmo que sem acesso (fecha o pago)', cotas.bolso(0, True, T) is None)
# o caderno da NUVEM: o que ele manda ao Firestore (sem rede)
N = cotas.CadernoNuvem(lambda: 'id-cracha'); ENV = []
N._http = lambda m, u, c=None: ENV.append((m, u, c)) or {}
N.soma('2026-12', 'cloudrun_vcpu_s', 3600)
w = ENV[-1][2]['writes'][0]
caso('nuvem: a soma é um INCREMENTO do Firestore (duas máquinas não se atropelam)', w['transform']['fieldTransforms'][0] == {'fieldPath': 'cloudrun_vcpu_s', 'increment': {'doubleValue': 3600.0}} and w['transform']['document'].endswith('/stellaCotas/2026-12'), w)
N.pendencia('cota-x-2026-12-80', {'robo': 'stella', 'titulo': 't', 'grave': False})
w = ENV[-1][2]['writes'][0]
caso('nuvem: a Pendência nasce com id fixo e SÓ SE NÃO EXISTE (uma vez por período)', w['currentDocument'] == {'exists': False} and w['update']['name'].endswith('/stellaPendencias/cota-x-2026-12-80'), w)
import re; caso('nenhum livro local: o caderno não grava arquivo nenhum', not re.search(r'(?<![.\w])open\(', open(L + '/work/stella/cerebro/cotas.py').read()))
print('\n'.join(casos)); print('prova_cotas: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
