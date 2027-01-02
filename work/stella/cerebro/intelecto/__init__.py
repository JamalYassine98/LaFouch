"""O INTELECTO: entende o que se diz, e escreve o que ela responde. É um só, para todos os robôs; nada é guardado aqui (quem guarda é a memória). Cada arquivo é uma parte da página dele no circuito:

    ouvir: a leitura da fala, com quem ele fala, de quem é o fato · querer: a vontade, escolher, e saber ou imaginar · escrever: a fala · montar: a reserva, com frases prontas ·
    curtos: um livro e um assunto só · modelo: o programa na placa de vídeo · livros: o de cada trabalho · o_que_leu: fica guardado · de_pe: o plantão o mantém ligado

    porta: as palavras e a língua de uma frase, sem ele · juncao: a fala pronta, arrumada na saída · formas: as formas e os sentidos das palavras (a escola)"""
from .porta import VAZIAS, lista, palavras, chave, inteira, por_extenso, girias, perto, MESMA, semelhanca, mesma_coisa, as_palavras, lingua, _CURTAS
from .juncao import junta, so_conferencia, pela_hora
from .ouvir import gaveta, com_quem, de_quem, a_conversa, leu, entendeu, julgou, assunto, mandou, decidiu, anotou, hesitou, para_quem, o_que_fica, ultima
from .querer import conversa, em_linhas, quer, sabe, aprendi
from .montar import monta
from .curtos import vale, respondeu, caderno, passa, olha, quadros, e_video
from .formas import unidades, forma, sentidos
