# PROVA · PENSAR E CONFERIR = EXERCÍCIO, NÃO CENSURA (proposta do dono 07/12, pela OFICINA; a 1ª versão que trocava por "Não sei" deu 7/12 na
# prova de raciocínio e não entrou). A resposta do cérebro chega INTEIRA; o que não tem a fonte que ela disse volta em 'estranhos' e vira
# caso PARA ESTUDO no aprendizado. Sem rede: a escada é de mentira.
import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
import os, sys, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella', L + '/work/stella/cerebro', L + '/work/stella/central', L + '/work/stella/robos/argus/motor']
import pede_stella as P, escada, aprende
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
escada.pensa, V = falsa(INV); r = P.conversa(MSG, TELA, TX, [])
caso('a resposta do cérebro chega INTEIRA (nada de trocar por "Não sei")', r['texto'] == 'É a atualização 5.2, senhor.' and len(V) == 1, r)
caso('o fato sem fonte volta em "estranhos" (vai para o estudo)', r['estranhos'] == [{'diz': 'a atualização 5.2 tirou a permissão', 'fonte': 'tela'}], r)
RAC = {'resposta': 'Estão certas 9, senhor.', 'fatos': [{'diz': 'subtraí os defeitos do total', 'fonte': 'regra'}, {'diz': 'estão certas 9', 'fonte': 'conta'}]}
escada.pensa, V = falsa(RAC); r = P.conversa('Argus, das 12 telas, 3 têm defeito. Quantas estão certas?', 'inicio', ['Início'], [])
caso('raciocínio (regra, conta) não é estranho', r['texto'] == 'Estão certas 9, senhor.' and r['estranhos'] == [], r)
ES = {'resposta': 'Señor, veo el Inicio.', 'fatos': [{'diz': 'respondo en español', 'fonte': 'lengua'}, {'diz': 'Início', 'fonte': 'tela'}]}
escada.pensa, V = falsa(ES); r = P.conversa('Argus, ¿qué ves en la pantalla?', 'inicio', ['Início'], [])
caso('a resposta em espanhol chega como veio', r['texto'] == 'Señor, veo el Inicio.', r)
caso('a pergunta pede a fonte de cada fato e proíbe inventar botão, número e causa', 'PENSE ANTES' in V[0] and 'Não invente' in V[0])
aprende.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado')
import guarda; guarda.NUVEM = guarda.SoCopia()
aprende.caso('argus', MSG, 'ajustes', 'É a atualização 5.2, senhor.', estranhos=[{'diz': 'a atualização 5.2 tirou a permissão', 'fonte': 'tela'}], quem='dono')
c = aprende.casos('argus')[-1]
caso('o caso estranho fica marcado PARA ESTUDO no aprendizado', c.get('estudar') == [{'diz': 'a atualização 5.2 tirou a permissão', 'fonte': 'tela'}], c)
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
