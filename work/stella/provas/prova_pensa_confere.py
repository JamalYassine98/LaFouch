# PROVA · PENSAR E CONFERIR (ponto 2 da Stella, aprovado pelo dono 07/12; robos/argus/motor/pede_stella.py sem_fonte): o que ela afirma
# tem de existir na fonte que ela disse; fato sem fonte volta uma vez; de novo sem fonte = "Não sei, senhor". Sem rede: a escada é de mentira.
import os, sys
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella', L + '/work/stella/cerebro', L + '/work/stella/robos/argus/motor']
import pede_stella as P, escada
ok = 0; casos = []


def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' — ' + str(d) if d and not c else ''))


def falsa(*respostas):
    fila = list(respostas); vistas = []
    def pensa(q, imgs=(), **k):
        vistas.append(q); return {'resposta': fila.pop(0) if fila else None, 'degrau': 'Groq', 'caminho': ['Groq: mentira']}
    return pensa, vistas


MSG, TELA, TX = 'Argus, por que o botão Salvar sumiu dos Ajustes?', 'ajustes', ['Ajustes', 'Conta', 'Cópias e nuvem']
INV = {'resposta': 'É a atualização 5.2, senhor.', 'fatos': [{'diz': 'a atualização 5.2 tirou a permissão', 'fonte': 'tela'}]}
BOA = {'resposta': 'Não sei a causa, senhor. Na tela de Ajustes não há o Salvar.', 'fatos': [{'diz': 'a tela Ajustes mostra Conta', 'fonte': 'tela'}]}
escada.pensa, V = falsa(INV, BOA); r = P.conversa(MSG, TELA, TX, [])
caso('inventou → a conferência devolve UMA vez com o motivo, e vale a resposta com fonte', r['texto'].startswith('Não sei a causa') and len(V) == 2 and 'CONFERÊNCIA' in V[1] and 'atualização 5.2' in V[1], r)
escada.pensa, V = falsa(INV, INV); r = P.conversa(MSG, TELA, TX, [])
caso('inventou duas vezes → "Não sei, senhor" (nunca chega ao dono o que não tem fonte)', r['texto'].startswith('Não sei, senhor') and len(V) == 2, r)
escada.pensa, V = falsa(BOA); r = P.conversa(MSG, TELA, TX, [])
caso('com fonte de primeira → responde na hora (um pensamento só)', r['texto'].startswith('Não sei a causa') and len(V) == 1, r)
CONTA = {'resposta': 'Faltam 8 telas, senhor.', 'fatos': [{'diz': 'faltam 8 telas', 'fonte': 'conta'}]}
escada.pensa, V = falsa(CONTA); r = P.conversa('Argus, conferi 19 das 27 telas. Quantas faltam?', 'inicio', ['Início'], [])
caso('uma conta com os números da mensagem vale (o número novo pode, a palavra inventada não)', r['texto'] == 'Faltam 8 telas, senhor.' and len(V) == 1, r)
caso('a pergunta manda pensar antes e dar a fonte de cada fato', 'PENSE ANTES' in V[0] and '"fonte"' in V[0])
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
