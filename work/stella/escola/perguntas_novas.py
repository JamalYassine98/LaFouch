"""SÓ PERGUNTA NOVA: o que as provas grandes têm em comum. Sorteia até ter quantas pediram; nenhuma frase se repete, nem está numa prova já escrita ou no livro aberto.

    sorteia uma pergunta → ◇ é nova? → guarda → ◇ já tem quantas pediram?

É a página "FAZ UMA PROVA GRANDE" do circuito. Cada prova sabe fazer UMA pergunta; a porta de todas é supergerar.py."""
import re

PERDIDAS = 5000      # as tentativas que não deram pergunta nova, até ela parar com as que tem


def enche(n, uma):
    """sorteia até ter as n, ou até perder tentativas demais → as perguntas. uma(quantas já há) = uma pergunta nova, ou None"""
    P = []; perdidas = 0
    while len(P) < n and perdidas < PERDIDAS:
        q = uma(len(P))
        if q: P.append(q)
        else: perdidas += 1
    return P


def chave(frase):
    """como se compara uma frase com outra: sem maiúscula, e com um espaço só entre as palavras"""
    return re.sub(r'\s+', ' ', frase.lower())


def sem_marcas(frase):
    """como se compara com um livro que tem exemplos: sem maiúscula, e sem os colchetes e as aspas deles"""
    return re.sub(r'[\[\]"]', '', frase.lower())


def pedacos(frase):
    """cada quatro palavras seguidas da frase: se umas delas estão no livro, a frase é copiada"""
    w = sem_marcas(frase).split(); return [' '.join(w[i:i + 4]) for i in range(len(w) - 3)]
