import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A PROVA DA PÁGINA DO CADERNO (escola/aula_ao_vivo.py): o que o app recebe de cada pergunta. O círculo na opção (dono 26/12 03:15) depende de a opção que ela marcou, e a certa, estarem na página, pelo número.
sys.path[:0] = [casa.escola(), casa.cerebro(), casa.memoria()]; import aula_ao_vivo as A
certas = todas = 0
def v(nome, ok):
    global certas, todas; todas += 1; certas += bool(ok); print('%s %s' % ('ok   ' if ok else 'FALHA', nome))
SIT = {'frase': 'CONVERSA:\ndono: rolei na cama a noite toda\n\nSITUAÇÕES CANDIDATAS:\n' + '\n'.join('[%d] s%d — %s' % (i + 1, i + 1, t) for i, t in enumerate(('reclama de sono', 'conversa na madrugada', 'está com insônia', 'cliente cansado', 'dormiu bem', 'quer café'))), 'gabarito': {'numero': '3'}}
p = A.da_resposta(SIT, {'interpretacao': 'O dono não dormiu.', 'numero': '6'}, False, None)
v('1 a escolhida, que era a última das seis, e a certa estão na página, pelo número', p['f'].endswith(' · 1) reclama de sono · 2) conversa na madrugada · 3) está com insônia · 4) quer café') and p['r'] == '4' and p['g'] == '3')
v('2 a página de antes da resposta já traz a certa entre as quatro', 'está com insônia' in A.da_frase(SIT, None)['f'])
p = A.da_resposta(SIT, {'interpretacao': 'x', 'numero': '0'}, False, None)
v('3 "nenhuma destas" também é uma opção', '4) nenhuma destas' in p['f'] and p['r'] == '4')
FORMA = {'pedido': 'Que forma tem?', 'formulario': {'properties': {'forma': {'type': 'string', 'enum': ['redondo', 'oval', 'quadrado', 'triangular', 'hexagonal']}}}}
q = {'frase': 'La mesa es para seis: un lado para cada persona.', 'gabarito': {'forma': 'hexagonal'}}
p = A.da_resposta(q, {'forma': 'hexagonal'}, True, FORMA)
v('4 a que ela escolhe de uma lista do formulário', p['f'].endswith('1) redondo · 2) oval · 3) quadrado · 4) hexagonal') and p['r'] == p['g'] == '4' and p['p'] == 'Que forma tem?')
q = {'frase': 'Qual é a certa?\n1) sim\n2) não', 'gabarito': {'numero': '2'}}; p = A.da_resposta(q, {'numero': '1'}, False, FORMA)
v('5 a pergunta que já traz as opções escritas fica como está', p['f'].count('1)') == 1 and p['r'] == '1' and p['g'] == '2')
q = {'frase': 'Quanto é 3 + 4?', 'gabarito': {'conta': '7'}}; p = A.da_resposta(q, {'conta': '8'}, False, {'formulario': {'properties': {'conta': {'type': 'string'}}}})
v('6 a resposta livre continua escrita', ')' not in p['f'] and p['r'] == '8' and p['g'] == '7')
longa = dict(SIT, frase=SIT['frase'].replace('rolei na cama a noite toda', 'rolei ' * 200)); p = A.da_resposta(longa, {'numero': '1'}, False, None)
v('7 a frase comprida perde o fim, e nunca as opções', len(p['f']) <= A.TETO and p['f'].endswith('4) cliente cansado'))
print('prova_caderno: %d/%d' % (certas, todas)); sys.exit(certas != todas)
