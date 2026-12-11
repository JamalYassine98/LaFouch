# PROVA · PENSAR E CONFERIR = EXERCÍCIO, NÃO CENSURA (proposta do dono 07/12, pela PC; a 1ª versão que trocava por "Não sei" deu 7/12 na
# prova de raciocínio e não entrou). A resposta do cérebro chega INTEIRA; o que não tem a fonte que ela disse volta em 'estranhos' e vira
# caso PARA ESTUDO no aprendizado. Sem rede: a escada é de mentira.
# REESCRITA para a ESCADA NOVA (10/12): a conversa pede a escada.responde (antes a prova trocava escada.pensa, que a conversa já não
# chamava direto desde 08/12 — a prova caía com KeyError 'gasto'); a ferramenta de pré-consulta fica de fora (tem a prova dela).
import os, sys, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella', L + '/work/stella/cerebro', L + '/work/stella/central', L + '/work/stella/robos/argus/motor']
import pede_stella as P, escada, aprende, ferramentas
ferramentas.antecipa = lambda m: []
ok = 0; casos = []


def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' — ' + str(d) if d and not c else ''))


def falsa(*respostas):
    fila = list(respostas); vistas = []
    def responde(q, **k):
        vistas.append(q); return {'resposta': fila.pop(0) if fila else None, 'degrau': 'Groq', 'caminho': ['Groq: mentira'], 'gasto': {'usd': 0.0, 'pedacos': 0}}
    return responde, vistas


MSG, TELA, TX = 'Argus, por que o botão Salvar sumiu dos Ajustes?', 'ajustes', ['Ajustes', 'Conta', 'Cópias e nuvem']
INV = {'resposta': 'É a atualização 5.2, senhor.', 'fatos': [{'diz': 'a atualização 5.2 tirou a permissão', 'fonte': 'tela'}]}
escada.responde, V = falsa(INV); r = P.conversa(MSG, TELA, TX, [])
caso('a resposta do cérebro chega INTEIRA (nada de trocar por "Não sei")', r['texto'] == 'É a atualização 5.2, senhor.' and len(V) == 1, r)
caso('o fato sem fonte volta em "estranhos" (vai para o estudo)', r['estranhos'] == [{'diz': 'a atualização 5.2 tirou a permissão', 'fonte': 'tela'}], r)
RAC = {'resposta': 'Estão certas 9, senhor.', 'fatos': [{'diz': 'subtraí os defeitos do total', 'fonte': 'regra'}, {'diz': 'estão certas 9', 'fonte': 'conta'}]}
escada.responde, V = falsa(RAC); r = P.conversa('Argus, das 12 telas, 3 têm defeito. Quantas estão certas?', 'inicio', ['Início'], [])
caso('raciocínio (regra, conta) não é estranho', r['texto'] == 'Estão certas 9, senhor.' and r['estranhos'] == [], r)
ES = {'resposta': 'Señor, veo el Inicio.', 'fatos': [{'diz': 'respondo en español', 'fonte': 'lengua'}, {'diz': 'Início', 'fonte': 'tela'}]}
escada.responde, V = falsa(ES); r = P.conversa('Argus, ¿qué ves en la pantalla?', 'inicio', ['Início'], [])
caso('a resposta em espanhol chega como veio', r['texto'] == 'Señor, veo el Inicio.', r)
caso('a pergunta pede a fonte de cada fato e proíbe inventar botão, número e causa', 'PENSE ANTES' in V[0] and 'Não invente' in V[0])
aprende.PASTA = tempfile.mkdtemp()
import guarda; guarda.NUVEM = guarda.SoCopia()
aprende.caso('argus', MSG, 'ajustes', 'É a atualização 5.2, senhor.', estranhos=[{'diz': 'a atualização 5.2 tirou a permissão', 'fonte': 'tela'}])
c = aprende._le('casos.jsonl')[-1]
caso('o caso estranho fica marcado PARA ESTUDO no aprendizado', c.get('estudar') == [{'diz': 'a atualização 5.2 tirou a permissão', 'fonte': 'tela'}], c)
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
