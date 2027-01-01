"""A PROVA GRANDE: muitas perguntas NOVAS, cada uma já com a resposta certa: ninguém escreveria tantas à mão sem errar. Esta é a porta: uma linha por matéria, e quem sabe perguntar dela.

    chega o pedido da prova → acha quem sabe perguntar (novas) → sorteia uma pergunta → ◇ é nova? → guarda → ◇ já tem quantas pediram? → põe a ficha de quem responde → vai à prova da aula
    ninguém sabe perguntar daquela matéria: a prova é com as escritas

É a página "FAZ UMA PROVA GRANDE" do circuito. O que todas têm em comum mora em perguntas_novas.py. Quem abre a porta já carrega tudo: o estudo dura horas, e a pasta do projeto se
atualiza embaixo dele."""
import time
from perguntas_palavras import CLASSES, gerar                                                    # as palavras da frase: os nomes, os artigos, os números…
from perguntas_conversa import gerar_contexto                                                    # o que falta perguntar
from perguntas_situacao import gerar_situacao                                                    # qual é a situação
from perguntas_fala import _PEDE, gerar_montar                                                   # montar a fala · a fala pede alguma coisa à pessoa?
from perguntas_limites import gerar_limites                                                      # o que o robô não faz
from perguntas_lingua import gerar_lingua, gerar_real                                            # português ou espanhol · a língua da rua
from perguntas_ferramentas import AINDA_NAO_EXISTEM, com_a_ficha, gerar_ferramentas, saidas      # qual ferramenta · a ficha de hoje de quem responde, e o que se pode escolher

QUEM_PERGUNTA = {      # a matéria → f(quantas, as frases já escritas, a sorte, o livro aberto)
    'situacao': lambda n, ja, sorte, livro: gerar_situacao(n, ja, semente=sorte, livro=livro),
    'montar-frase': lambda n, ja, sorte, livro: gerar_montar(n, ja, semente=sorte, dificil=True),
    'limites': lambda n, ja, sorte, livro: gerar_limites(n, ja, semente=sorte, livro=livro),
    'lingua-real': lambda n, ja, sorte, livro: gerar_real(n, ja, semente=sorte, livro=livro),
    'lingua-certa': lambda n, ja, sorte, livro: gerar_lingua(n, ja, semente=sorte, livro=livro),
    'contexto': lambda n, ja, sorte, livro: [dict(q, gabarito=dict(q['gabarito'], precisa='*', ja_disse='*')) for q in gerar_contexto(n, livro, ja, semente=sorte, dificil=True)]}


def novas(materia, aula, n, ja, livro):
    """n perguntas feitas na hora: a resposta certa vem de como foram feitas, e nenhuma está no livro, nem entre as já escritas (ja) → elas; [] = ninguém sabe perguntar desta matéria. As da
    gramática se conhecem pelo formulário da aula: o que ele pede primeiro é uma classe de palavra"""
    sorte = int(time.time()) % 100000; classe = next(iter(aula['formulario'].get('properties') or {}), '')
    if materia in QUEM_PERGUNTA: return QUEM_PERGUNTA[materia](n, ja, sorte, livro)
    lg = 'es' if materia == 'espanhol' else 'pt'; return gerar(n, {lg: livro}, ja, semente=sorte, lg_lista=(lg,), chave=classe) if classe in CLASSES else []
