"""OS TRABALHOS CURTOS: cada um com o seu livro, e um assunto só. O mesmo Intelecto lê, escreve e olha.

    vale: O QUE AINDA VALE numa ficha, depois da conversa (a arrumação) · respondeu: ELE RESPONDEU AO QUE ELA PEDIU? · caderno: ESCREVER NO CADERNO · passa: PASSAR PARA O ESPANHOL ·
    olha: OLHAR UMA FOTO. São caixas da página "O INTELECTO · um modelo, um livro para cada trabalho" do circuito."""
import base64, functools, re
from . import livros, modelo, ouvir
from .querer import SOLTA


def vale(nome, linhas, porta):
    """lê uma ficha com as linhas numeradas, na ordem em que aconteceram → {'corrigiu': sim ou não, 'o_que_vale': a coisa certa, como ficou, 'nao_valem': [os números das linhas que ele corrigiu]}.
    Não reescreve nada"""
    livro, forma = livros.aula('o-que-ainda-vale'); forma = dict(forma, properties=dict(forma['properties'], nao_valem={'type': 'array', 'maxItems': len(linhas), 'items': {'type': 'integer', 'enum': list(range(1, len(linhas) + 1))}}))
    return modelo.usa(porta, prazo=600)(livro, 'A FICHA "%s":\n%s' % (nome, '\n'.join('%d. %s' % x for x in enumerate(linhas, 1))), forma, 300)[0]


def respondeu(pedi, fio, fala, pedido=True):
    """lê o que ela pediu (ou perguntou) e a conversa até a última fala dele → 'sim', 'ainda não', 'não' (a um pedido) · 'respondeu' (a uma pergunta) · 'outra coisa'"""
    livro, forma = livros.aula('resposta-do-dono'); cabe = ['sim', 'ainda não', 'não'] if pedido else ['respondeu']
    forma = dict(forma, properties=dict(forma['properties'], resposta={'type': 'string', 'enum': cabe + ['outra coisa']}))
    return modelo.usa(prazo=modelo.da_conversa())(livro, 'O ROBÔ %s: %s\n\n%s' % ('PEDIU' if pedido else 'PERGUNTOU', pedi, ouvir.a_conversa(fala, fio, 'dono')), forma, 80)[0].get('resposta')


def caderno(ficha, fez, material, recado=False):
    """o que ficou do que ela fez → {'lapis': o que viu, 'tinta': o que ficou para ela} e, se for para o senhor, 'recado': como ela o diz a ele"""
    livro, forma = livros.capitulo('caderno')
    if recado: forma = dict(forma, required=forma['required'] + ['recado'], properties=dict(forma['properties'], recado={'type': 'string', 'maxLength': 300}))
    return modelo.usa(prazo=modelo.da_conversa())(livro, 'ESCREVER NO CADERNO\n\nQUEM EU SOU:\n%s\n\nO QUE FIZ: %s\n\nO QUE EU VI:\n%s' % (ficha, fez, material), forma, 700, solta=SOLTA)[0]


PASSA = ('Você passa um texto para o %s, simples e natural, como se fala no Paraguai. Diga exatamente o que está escrito: não acrescente, não tire, não explique, não resuma. "Senhor", quando é a quem se fala, '
         'vira "%s". Os nomes da Bíblia vão como se escrevem nessa língua (João = Juan, Zaqueu = Zaqueo). As marcas [1], [2]… ficam iguais, no mesmo lugar.')


@functools.lru_cache(maxsize=256)
def passa(texto, lingua='es'):
    """o mesmo texto noutra língua, sem mudar o que diz. As marcas vão como [1], [2]…"""
    forma = {'type': 'object', 'required': ['texto'], 'additionalProperties': False, 'properties': {'texto': {'type': 'string'}}}
    return str(modelo.usa(prazo=modelo.da_conversa())(PASSA % {'es': ('espanhol', 'señor'), 'pt': ('português', 'senhor')}[lingua], texto, forma, 900)[0].get('texto') or '').strip()


def olha(foto, pergunta, teto=140):
    """ele olha uma foto (os bytes de um PNG) e responde → o texto, numa linha. Sem os olhos ligados, levanta: quem chama segue só com o texto"""
    r = modelo._pede(modelo.PORTA, '/v1/chat/completions', {'messages': [{'role': 'user', 'content': [{'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + base64.b64encode(foto).decode()}}, {'type': 'text', 'text': pergunta}]}], 'max_tokens': teto, 'temperature': 0})
    return ' '.join(re.sub(r'\*+', '', r['choices'][0]['message']['content']).split())
