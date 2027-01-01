"""ACHA O QUE ELE LEMBRA. É a página "Acha onde está escrito" do circuito.

    a fala → ◇ disse um endereço? mostra → mede com cada versículo, e com o que o povo diz (a_busca) → ◇ é só um assunto? um para a hora dele → ◇ é um ditado? diz que não está na Bíblia
           → ◇ é mesmo aquele? · parecido: leva até três, sem afirmar · nenhum: quem pensa"""
from intelecto import lista
from . import o_versiculo_pedido, para_a_hora
from .a_busca import ditado, frase_famosa, procura, versiculos
from .a_medida import CERTO, PARECE
from .a_mesa import Mesa, escrito
from .as_marcas import marca
from .as_palavras import DE_PERGUNTAR, DE_UM_ASSUNTO, miolo, que_dizem
from .como_o_povo_diz import ESTA, PASSAGEM
from .o_texto import lingua_de
from .os_livros import TRADUCAO


def acha(c):
    """é aquele · são estes, parecidos · é um ditado, e não está na Bíblia → a Mesa, ou None"""
    if c.E: return o_versiculo_pedido.do_endereco(c.E, False, c.lg)
    famosa, d, V = frase_famosa(c.frase), ditado(c.frase), procura(c.frase); w = set(que_dizem(miolo(c.frase))) - DE_PERGUNTAR
    if not famosa and not d and len(w - DE_UM_ASSUNTO) < 2 and para_a_hora.o_tema([c.frase, c.entendeu])[0] != para_a_hora.QUALQUER: return para_a_hora.escolhe(c)      # "onde a Bíblia diz para não ter medo?" · "um que fale de paz"
    if d: return Mesa('essa frase é um ditado, e não está na Bíblia', [('Essa frase não está na Bíblia, senhor. É um ditado. O que está escrito é isto: %s %s' % (marca(d[0]), d[1])).strip()], [escrito([d[0]], c.lg)], True)
    if V and V[0][0] >= CERTO and (famosa or len(w & set(lista(V[0][2]))) >= 0.6 * len(w)): return _e_aquele(c, V[0], famosa)      # ("quem ama perdoa" não é "quem ama a sua vida a perderá": quase todas as palavras têm de estar lá)
    if not V or V[0][0] < PARECE or len(w) <= 2: return None
    return Mesa('achar o versículo que ele lembra', ['Acho que é este, senhor: ' + marca(r) for _, r, _ in V], [escrito([r for _, r, _ in V], c.lg)], False)


def _e_aquele(c, melhor, famosa):
    """o versículo que ele lembra; se o lembra de outra tradução, ou pelo nome da história, ela diz isso"""
    _, r, texto = melhor; outro_jeito = famosa and famosa[1] == r and versiculos(lingua_de(c.frase)).mede(miolo(c.frase))(texto) < CERTO and famosa[2]
    diz = {ESTA: 'É este, senhor. Na ' + TRADUCAO[c.lg][1] + ' está assim: %s', PASSAGEM: 'É aqui, senhor: %s Quer que eu continue?'}.get(outro_jeito) or '%s Quer ver o que vem depois?'
    return Mesa('mostrar o versículo que ele lembra', [diz % marca(r)], [escrito([r], c.lg)], True)
