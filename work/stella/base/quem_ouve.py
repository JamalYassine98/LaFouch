"""QUEM OUVE ENQUANTO ELA PENSA: o balão da conversa (central/balao.py) recebe o que acontece antes de a resposta sair: a quem ele fala, a ferramenta que ela
usa, e o texto, enquanto é escrito. A conversa diz quem ouve (poe); quem pensa só conta (conta), sem saber quem é. Um por linha de execução: duas
conversas ao mesmo tempo nunca se misturam. É a página "A FALA APARECE ENQUANTO ELE ESCREVE" do circuito."""
import threading

_NESTA_LINHA = threading.local()


def poe(ouve):
    """ouve(o que, valor) recebe tudo o que esta conversa contar. None: ninguém"""
    _NESTA_LINHA.ouve = ouve


def quem(): return getattr(_NESTA_LINHA, 'ouve', None)


def conta(o_que, valor):
    """'para': os nomes a quem ele fala · 'passo': o que ela está fazendo · o nome de quem escreve: o texto até aqui"""
    ouve = quem()
    if ouve: ouve(o_que, valor)


def ja_escreveu(formulario, campo='resposta'):
    """o que um campo já diz, com o formulário ainda sendo escrito. '' = ele ainda não chegou ali"""
    t = formulario; i = t.find('"%s"' % campo); i = t.find('"', t.find(':', i) + 1) if i >= 0 else i
    if i < 0: return ''
    dito, k = [], i + 1
    while k < len(t) and t[k] != '"':
        if t[k] != '\\': dito.append(t[k]); k += 1; continue
        if k + 1 >= len(t) or t[k + 1] == 'u' and k + 6 > len(t): break      # a letra escrita com barra ainda não veio inteira
        if t[k + 1] == 'u':
            try: dito.append(chr(int(t[k + 2:k + 6], 16)))
            except ValueError: pass
            k += 6
        else: dito.append({'n': '\n', 't': ' ', 'r': ''}.get(t[k + 1], t[k + 1])); k += 2
    return ''.join(dito)
