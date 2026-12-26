import sys, pathlib, types; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# AS MÃOS LEEM A FRASE COMO SE FALA (dono 25/12 05:02): a vírgula não esconde a tela; o "vai" é a tela dita primeiro; o toque não repete o
# nome que o "vai" já usou; e a fala da receita nunca sai sem o que foi lido. Sem celular: o corpo é de mentira.
sys.path[:0] = [casa.cerebro(), casa.central(), casa.memoria(), casa.robo('argus', 'motor'), casa.maos(), casa.kit()]
TELAS = {'inicio': ['Início', 'Marketing', 'Ajustes'], 'ajustes': ['Início', 'Ajustes', 'Atualização 5.86.97'], 'marketing': ['Início', 'Ajustes', 'Marketing']}
aqui = ['marketing']; feito = []
def pede(quem, g):
    if g['faz'] == 'olha': return {'tela': aqui[0], 'textos': TELAS[aqui[0]]}
    if g['faz'] == 'foto': feito.append(('foto', aqui[0])); return {'jpg': b'x'}
    alvo = g.get('tela') or g.get('texto'); feito.append((g['faz'], alvo)); n = {'Início': 'inicio', 'Ajustes': 'ajustes', 'Marketing': 'marketing'}.get(alvo)
    if n: aqui[0] = n
    return ('cheguei em %s' if g['faz'] == 'vai' else 'toquei em "%s"') % alvo
sys.modules['aparelho'] = types.SimpleNamespace(pede=pede, guarda_foto=lambda r, onde: True)
from fonte import ferramentas as F
import pede_stella as P
R = []
def ok(n, v, x=''): R.append(bool(v)); print('ok   ' if v else 'FALHA', n, '' if v else x)
PASSOS = [{'faz': 'vai', 'tela': '<frase>'}, {'faz': 'toca', 'texto': '<frase>'}]
for nome, frase, passos, quer in (
        ('a vírgula (sem passos)', 'vai rapidinho na tela de ajustes, e clique em atualização', None, ['Ajustes', 'Atualização 5.86.97']),
        ('a vírgula (com passos)', 'vai rapidinho na tela de ajustes, e clique em atualização', PASSOS, ['Ajustes', 'Atualização 5.86.97']),
        ('o Início dito antes do Marketing (com passos)', 'Agora quero que va a tela de inicio e clique em marketing', PASSOS, ['Início', 'Marketing']),
        ('o Início dito antes do Marketing (sem passos)', 'Agora quero que va a tela de inicio e clique em marketing', None, ['Início', 'Marketing'])):
    aqui[0] = 'marketing' if quer[0] != 'Marketing' else 'ajustes'; del feito[:]
    r = F.consulta({'onde': 'maos', 'busca': frase, 'quem': 'ARGUS', 'passos': passos}, 'argus')
    ok(nome, [a for _, a in feito] == quer, (feito, r))
# A FOTO QUE A FRASE PEDE (26/12): vai à tela, fotografa e a manda no balão; a palavra "foto" que é o nome de um botão é o toque, e não uma foto
for nome, frase, quer in (('vai e fotografa', 'Argus, vai na tela de marketing e tira uma foto por favor', [('vai', 'Marketing'), ('foto', 'marketing')]),
                          ('a foto dita antes da tela', 'me mostra uma foto da tela de Marketing', [('vai', 'Marketing'), ('foto', 'marketing')]),
                          ('a foto da tela de agora', 'tira uma foto', [('foto', 'inicio')]),
                          ('o botão que se chama Fotos', 'toca em fotos', [('toca', 'Fotos')])):
    TELAS['inicio'] = ['Início', 'Marketing', 'Ajustes', 'Fotos'] if 'Fotos' in str(quer) else ['Início', 'Ajustes']; aqui[0] = 'inicio'; del feito[:]
    r = F.consulta({'onde': 'maos', 'busca': frase, 'quem': 'ARGUS'}, 'argus')
    ok(nome, feito == quer and r.startswith('ARQUIVO{fotos/') == ('foto' in str(quer[-1][0])), (feito, r))
TELAS['inicio'] = ['Início', 'Marketing', 'Ajustes']
lista = '25/12 04:42:03 · "tenta de novo" · motor: Groq\ntotal: 0 pela memória, 1 pelo motor'
ok('a fala que é só a abertura leva a lista junto', P._leva_o_dado('Aqui está uma por uma.', lista, []).endswith(lista))
ok('a fala que já diz o dado fica como está', P._leva_o_dado('Foi 1 pelo motor, senhor.', lista, []) == 'Foi 1 pelo motor, senhor.')
ok('sem número nem aspas, nada muda', P._leva_o_dado('Cheguei, senhor.', 'cheguei em Ajustes', []) == 'Cheguei, senhor.')
print('RESULTADO: %d/%d' % (sum(R), len(R))); sys.exit(0 if all(R) else 1)
