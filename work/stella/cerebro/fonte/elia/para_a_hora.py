"""UM VERSÍCULO PARA A HORA DELE: o que ele vive agora (medo, tristeza, gratidão, trabalho) → um só, para aquilo.

    ◇ ele diz o tema? um daquele tema → ◇ diz o livro ("um salmo")? um daquele livro → ◇ não diz para quê? um dos que servem a qualquer hora
    o que já saiu nesta conversa não sai outra vez, até acabarem todos"""
import random
from intelecto import lista
from .a_mesa import Mesa, escrito, mostrados
from .as_marcas import marca
from .as_palavras import DE_ACEITAR, DE_LIGAR, todas
from .como_o_povo_diz import horas
from .o_endereco import livros_ditos
from .o_texto import dele

QUALQUER = 'qualquer'


def o_tema(frases, ja=()):
    """está na 1ª das frases que tiver um (a de agora, o que o Intelecto entendeu, as de antes) → (o tema, os endereços, sem os que já saíram nesta conversa: ja)"""
    H = horas(); tema, R = next((H[w] for f in frases for w in todas(f) if w in H and H[w][0] != QUALQUER), H[QUALQUER])
    return tema, [r for r in R if r not in ja] or R


def escolhe(c):
    """→ a Mesa; None: é um assunto que não é uma hora ("um que fale de José"), e quem escolhe é quem pensa"""
    de_que = set(lista(c.frase)) - DE_ACEITAR - DE_LIGAR - {w for w, h in horas().items() if h[0] == QUALQUER}      # ele disse para quê, ou de quê: o que falava antes não conta
    ja = mostrados(c.fio); tema, R = o_tema([c.frase, c.entendeu or ''] + ([] if de_que else dele(c.fio)), ja); L = livros_ditos(c.frase)
    if L: R = tema != QUALQUER and _so_de(L, R) or _so_de(L, {r for _, X in horas().values() for r in X} - set(ja))      # "lê um salmo para mim": um salmo
    if tema == QUALQUER and de_que and not L or not R: return None
    r = random.choice(sorted(R))
    return Mesa('mostrar um versículo' + ('' if tema == QUALQUER else ' para esta hora dele: ' + tema), ['Este, senhor: %s Quer outro?' % marca(r)], [escrito([r], c.lg)], True)


def _so_de(livros, R): return [r for r in R if r.rsplit(' ', 1)[0] in livros]
