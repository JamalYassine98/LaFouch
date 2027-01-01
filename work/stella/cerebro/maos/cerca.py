"""A CERCA das mãos no navegador do PC: só o app do Teste, nunca a loja de verdade nem o site; e nunca um botão que apaga, vende, salva, publica ou paga (a lista é a da conferência:
robos/argus/motor/perigo.py), nem os da mesa. No celular do dono, que é o laboratório, não há cerca: as mãos tocam em tudo, para testar (dono 31/12)."""
import re
import perigo

CASA = 'lafouch-teste'           # o nome com que o app do Teste é aberto aqui
SAI = re.compile(r'^https?://(lafouch-teste|127\.0\.0\.1|localhost)[:/]|lafouch-teste|^data:|^https://(identitytoolkit|securetoken)\.googleapis\.com/')      # (os dois últimos: o login do Teste)
DA_MESA = re.compile(r'aparelho principal|este é o principal|fechar mesa|trocar a base', re.I), re.compile(r'^(syncbase|tvParar|apApaga|apaprova)', re.I)      # pelo nome · pela ação


class Recusa(Exception):
    """a mão não tocou: a mensagem diz por quê"""


def so_o_teste(navegador):
    """o navegador só fala com o app do Teste e com a nuvem dele: qualquer outro endereço é barrado"""
    navegador.route('**/*', lambda r: r.continue_() if SAI.search(r.request.url) else r.abort())


def trava(botao):
    """→ por que este botão {nome, act} não se toca, ou '' """
    nome, acao = DA_MESA
    if nome.search(botao.get('nome', '')) or acao.search(botao.get('act', '')): return 'botão da mesa/sincronização (só o dono)'
    return 'botão que muda dados (lista de sempre)' if perigo.perigoso(botao) else ''
