# ARGUS · prova do casamento dos DEFEITOS CONHECIDOS de toque (APP 29/11, completa v642: os 21 de Compras viravam FALHA).
# Causa: os retratos gravaram o nome do botão cortado em 40 letras ANTES de tirar os números; desde 28/11 o toque tira os números e
# depois corta (toques.ROTULO), e o mesmo botão saía com outro nome. Sem navegador: só as duas funções.
import os, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import conhecidos, toques
RS = []
def ok(nome, cond): RS.append(bool(cond)); print(('ok    ' if cond else 'FALHA ') + nome)
cru = 'Pré-graduados · +0,25 faltam 24 · 1 pacote ›'
gravado = conhecidos.chave('botão "%s"' % cru[:40], 'faz "abre a janela de baixo: Pré-graduados · +0,25"; o retrato diz "abre tela por cima: (sem título)"')   # o jeito de 26/11
pl = {'conhecidos': {'toques': [gravado]}}
agora = toques.ROTULO(cru)
ok('o nome de agora tira os números e depois corta', agora == 'botão "Pré-graduados · +# faltam # · # pacote ›"')
ok('o mesmo botão, gravado do jeito antigo, é conhecido', conhecidos.tem(pl, 'toques', agora, 'faz "abre a janela de baixo: Pré-graduados · +1,75"; o retrato diz "abre tela por cima: (sem título)"'))
ok('o mesmo botão gravado do jeito novo também é conhecido', conhecidos.tem({'conhecidos': {'toques': [conhecidos.chave(agora, 'faz "x"')]}}, 'toques', agora, 'faz "x"'))
ok('o mesmo botão fazendo OUTRA coisa continua falha', not conhecidos.tem(pl, 'toques', agora, 'faz "nada"; o retrato diz "abre tela por cima: (sem título)"'))
ok('outro botão com o mesmo achado continua falha', not conhecidos.tem(pl, 'toques', toques.ROTULO('Solares · Masculino · Metal faltam 3'), 'faz "abre a janela de baixo: Pré-graduados · +#"; o retrato diz "abre tela por cima: (sem título)"'))
ok('achado que não é de botão só casa igual', conhecidos.tem({'conhecidos': {'medidor': [conhecidos.chave('L3', 'x 12 px')]}}, 'medidor', 'L3', 'x 9 px') and not conhecidos.tem({'conhecidos': {'medidor': [conhecidos.chave('L3', 'x')]}}, 'medidor', 'L3', 'x y'))
print('\n%d de %d' % (sum(RS), len(RS))); sys.exit(0 if all(RS) else 1)
