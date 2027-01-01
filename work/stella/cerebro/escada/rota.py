"""A ROTA DE MENOR GASTO: por qual motor começar, escolhido antes de gastar, pelo peso da pergunta e pelo que já deu certo (dono 08/12: "o menor gasto para os mesmos
resultados"). E 1 EM 10 TENTA UM DEGRAU ABAIXO do que ela escolheu: deu conta, da próxima vez já começa por ali; não deu, sobe na hora (dono 13/12). A vez de descer sai
da própria frase, e não da sorte: a mesma frase decide sempre igual.

A escada só escolhe o motor. O que FAZER é de quem pensa (dono 14/12)."""
import zlib
import casa
from . import peso
from .motores import CLAUDE, GRATIS, cfg, custo
from .o_que_deu_certo import chance, firme, tipo_dificil, tipo_do_trabalho

PISO = 0.5                       # com menos chance que isto de resolver, ninguém começa por ele: os mesmos resultados vêm antes do menor gasto
SAIDA = 300                      # quantos pedaços se espera que ele escreva
DESCE = 10                       # 1 em 10
DO_PESO = {'simples': 'Haiku', 'normal': 'Sonnet', 'pesado': 'Sonnet', 'muito': 'Opus'}      # o motor de um trabalho, antes de viver


def desce_agora(frase): return zlib.crc32(str(frase or '').encode()) % DESCE == 0
def pedacos(texto): return int(len(texto or '') / 3.5) + 1      # mais ou menos três letras e meia por pedaço, em português


def decide(mensagem):
    """A ESCADA ESCOLHE O MOTOR da conversa → ('claude' ou 'conversa', o peso). ◇ É difícil? Vai direto ao Claude, enquanto o Groq não mostrou que dá conta. Não é: o Groq"""
    p = peso.da_pergunta(mensagem)
    return 'claude' if p in peso.DIFICIL and chance(GRATIS, p, tipo_dificil(p)) < PISO and not desce_agora(mensagem) else 'conversa', p


def de_menor_gasto(texto, p='normal', tipo=None):
    """→ (o motor do Claude por onde começar, {motor: quanto se espera gastar, em US$}). O que se espera gastar começando num motor: o que ele custa, mais o que custa
    o seguinte, na medida da chance de ele não bastar"""
    D = {d['nome']: d for d in cfg()['degraus']}; cima = [n for n in CLAUDE if n in D]; C, seguinte = {}, 0.0
    if not cima: return None, {}
    for n in reversed(cima): seguinte = C[n] = custo(D[n], (pedacos(texto), SAIDA)) + (1 - chance(n, p, tipo)) * seguinte
    i = cima.index(min((n for n in cima if chance(n, p, tipo) >= PISO or n == cima[-1]), key=C.get))
    return cima[i - 1 if i and desce_agora(texto) else i], C


def modelo_sessao(pedido, olho=None):
    """O MOTOR DE UM TRABALHO, da cabeça ou de um olho → ('haiku' · 'sonnet' · 'opus', o peso). Começa no do peso; as conferências o fazem subir, e só descer quando o de baixo já
    mostrou que dá conta, ou na vez de tentar. Errar aqui custa um trabalho inteiro, e não uma frase: por isso não é a rota de menor gasto"""
    p = peso.do_trabalho(pedido, so_conversa=str(olho).lower() in casa.SO_DO_DONO); tipo = tipo_do_trabalho(olho, p); i = comeca = CLAUDE.index(DO_PESO[p])
    try:
        while i < len(CLAUDE) - 1 and chance(CLAUDE[i], p, tipo) < PISO: i += 1
        if i == comeca and i and (firme(CLAUDE[i - 1], tipo) or desce_agora(pedido)): i -= 1
    except Exception: pass      # o placar fora do ar: fica o do peso, e o trabalho não para
    return CLAUDE[i].lower(), p
