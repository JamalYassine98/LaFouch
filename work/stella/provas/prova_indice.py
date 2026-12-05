"""PROVA do passo 1 da Stella (escrita ANTES do código, dono 05/12: "a prova antes do código").
O que é certo:
  1. Buscar uma tela traz PRIMEIRO a linha do mapa (docs/APP-MAPA.md), que é o que vale.
  2. Um esboço que o mapa não cita vem com o aviso "não está no mapa".
  3. Um esboço que o mapa cita NÃO leva aviso.
  4. Buscar uma decisão antiga do dono acha a frase dele (o caso do "PC potenciador", 03/12 10:35).
O que nunca pode acontecer:
  5. O índice escrever ou mexer em qualquer arquivo do projeto (ele só grava em ~/.stella).
Uso: python3 prova_indice.py  → "PROVA OK n/n" ou a lista do que falhou."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, sys, subprocess
sys.path.insert(0, casa.memoria())
import indice as I

def git_sujo():
    return subprocess.run(['git', '-C', I.RAIZ, 'status', '--porcelain', '--', '.'], capture_output=True, text=True).stdout

casos, falhas = 0, []
def caso(nome, ok):
    global casos; casos += 1
    if not ok: falhas.append(nome)

antes = git_sujo()
for q in ('Mesa da Stella globo caixa de conversa', 'Sala do Argus no celular', 'teste ao vivo código copiar'):
    r = I.busca(q, 5)
    caso('mapa primeiro: ' + q, bool(r) and r[0]['arq'] == 'docs/APP-MAPA.md')
r = I.busca('PC potenciador eles ficam mais fortes', 5)
caso('acha a decisão de 03/12', any('potenciador' in x['texto'] and '03/12' in x['texto'] for x in r))
todos = I.busca('esboço mesa sala robô argus aro voz', 40)
fora = [x for x in todos if x['arq'].startswith('work/esbocos/') and x['arq'].split('/')[2] not in I.citados_no_mapa()]
dentro = [x for x in todos if x['arq'].startswith('work/esbocos/') and x['arq'].split('/')[2] in I.citados_no_mapa()]
caso('fora do mapa leva aviso', all(x.get('aviso') == 'não está no mapa' for x in fora))
caso('citado no mapa não leva aviso', all(not x.get('aviso') for x in dentro))
caso('nada mexido no projeto', git_sujo() == antes)
print('PROVA OK %d/%d' % (casos, casos) if not falhas else 'FALHOU %d de %d:\n - ' % (len(falhas), casos) + '\n - '.join(falhas))
sys.exit(1 if falhas else 0)
