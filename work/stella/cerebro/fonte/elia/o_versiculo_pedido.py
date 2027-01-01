"""O VERSÍCULO QUE ELE PEDE PELO ENDEREÇO, OU AQUELE DE QUE SE FALAVA: mostrar, seguir a leitura, trocar a língua, explicar.

Cada ferramenta recebe o Pedido → a Mesa, ou None: não tem, e quem responde é quem pensa."""
from intelecto import lista
from . import a_historia, o_livro, o_pedaco_lembrado, o_que_a_stella_estuda
from .a_mesa import EXPLICAR, Mesa, a_aula_inteira, diz, escrito, mostrados
from .as_aulas import do_capitulo, explicacao, lidas, que_falam_de
from .as_marcas import marca
from .as_palavras import DE_ACEITAR, DE_LIGAR, todas
from .as_partes import oferece, oferecidas
from .o_endereco import CABE, enderecos, nao_e_livro
from .o_texto import do_lado, vizinho
from .os_livros import capitulo_de, escreve, livros

TRES = 3                         # quantos endereços cabem numa resposta, e quantos versículos mostra um capítulo que não cabe num cartão
PRONTO = {('es', 'pt'): 'Pronto, senhor. Os versículos agora saem em espanhol, na Reina-Valera de 1909. Para voltar ao português, é só me pedir.', ('pt', 'pt'): 'Pronto, senhor. Os versículos saem em português, na Bíblia Livre.',
          ('es', 'es'): 'Listo, señor. Los versículos ahora salen en español, en la Reina-Valera de 1909. Para volver al portugués, basta con pedírmelo.', ('pt', 'es'): 'Listo, señor. Los versículos salen en portugués, en la Bíblia Livre.'}      # (a língua dos versículos, a língua da fala) → o que ela diz


# ── MOSTRAR ──────────────────────────────────────────────────────────────────────────────────────

def mostra(c):
    """um endereço, o que não existe, ou as palavras de um versículo. Ele não disse nenhum ("vamos", "repete")? O de que se vinha falando, ou o de hoje"""
    E = c.E or enderecos(c.entendeu)
    if E: return do_endereco(E, False, c.lg)
    porque = nao_e_livro(c.frase)
    if porque: return _nao_existe(porque)
    return o_pedaco_lembrado.acha(c) if set(lista(c.frase)) - DE_ACEITAR - DE_LIGAR else de_novo(c) or do_dia(c)


def do_endereco(E, explica, lg):
    """o texto do que ele disse, ou a explicação que está escrita · o capítulo: inteiro, se cabe num cartão ("o salmo 23"), ou pelo começo · o que não existe, com o porquê"""
    ruim = next((e for e in E if e['porque']), None)
    if ruim: return _nao_existe(ruim['porque'], ' O senhor quis dizer %s?' % ruim['perto'] if ruim['perto'] else '')
    R = [e['r'] if e['de'] else _um_trecho_do_capitulo(e) for e in E][:TRES]; capitulo = E[0] if len(E) == 1 and not E[0]['de'] else None
    sobre = [x for e in E for x in o_que_a_stella_estuda.de(escreve(e['livro'], e['cap']))]
    saber = [escrito(R, lg), ('os-versiculos-em-volta', [diz(v, lg) for v in (vizinho(R[0], -1), vizinho(R[-1], 1)) if v])] + ([('do-que-fala-esse-capitulo', sobre[:3])] if sobre else [])
    if explica:
        x = explicacao(E[0]['todo'] if E[0]['de'] else R[0]) or oferece(que_falam_de(E[0]['todo'])); return x and Mesa(EXPLICAR, ['%s %s' % (marca(R[0]), x)], saber, True)      # (a que ninguém escreveu, quem pensa)
    if capitulo: return Mesa('ler ' + capitulo['r'], ['Aqui está, senhor: ' + marca(R[0]) if _quantos(capitulo) <= CABE else 'Assim começa %s, senhor: %s Quer que eu continue?' % (capitulo['r'], marca(R[0]))], saber, True)
    return Mesa('mostrar o versículo', [' '.join(marca(r) for r in R) + (' Quer ver o que vem depois?' if len(R) == 1 else '')], saber, True)


def _nao_existe(porque, perto=''): return Mesa('esse versículo não existe', ['Esse não existe: %s.%s' % (porque, perto)], [], True)
def _quantos(e): return max(livros()[e['livro']][e['cap']])      # quantos versículos tem o capítulo
def _um_trecho_do_capitulo(e): n = _quantos(e); return escreve(e['livro'], e['cap'], 1, n if n <= CABE else TRES)


# ── SEGUIR A LEITURA ─────────────────────────────────────────────────────────────────────────────────

def ao_lado(passo):
    """o que vem depois (1), ou antes (-1), do que ele disse ou do que se vinha lendo; de nenhum ("por onde a gente começa?"), a aula de hoje. "A próxima aula" é a que vem depois da aberta"""
    def faz(c):
        outra = _a_aula_ao_lado(c, passo)
        if outra: return outra
        r = c.E[0]['r'] if c.E and c.E[0]['de'] and not c.E[0]['porque'] else c.este
        if not r: return do_dia(c)
        v = do_lado(r, passo); return v and Mesa('mostrar o que vem %s de %s' % ('depois' if passo > 0 else 'antes', r), [marca(v)], [escrito([v], c.lg)], True)
    return faz


def _a_aula_ao_lado(c, passo):
    if not ({'aula', 'licao', 'clase', 'leccion'} & set(todas(c.frase)) and (c.aula or {}).get('id')): return None
    A = list(lidas().todas.values()); i = next((i for i, a in enumerate(A) if a['id'] == c.aula['id']), -2) + passo
    return Mesa('ele quer saber da outra aula', ['A %s é “%s”, senhor, em %s.' % ('próxima' if passo > 0 else 'aula de antes', A[i]['titulo'], A[i]['trecho'])], [], True) if 0 <= i < len(A) else None


def de_novo(c): return do_endereco(c.E or enderecos(c.este), False, c.lg) if c.E or c.este else None


def do_dia(c):
    a = c.aula if (c.aula or {}).get('hoje') else None
    return Mesa('ele quer a aula, ou o versículo, de hoje', ['A de hoje é “%s”, senhor, em %s. %s' % (a['titulo'], a['trecho'], marca(a['hoje'])) if a else 'A de hoje está no alto da minha página, senhor: o versículo, e logo abaixo a aula.'], [], True)


def noutra_lingua(c):
    """ELE QUER A BÍBLIA NOUTRA LÍNGUA (a ferramenta que o Intelecto disse já diz qual): ela conta que trocou e mostra na outra o que ele pediu, ou o último da conversa"""
    if c.E: return de_novo(c)
    return Mesa('a língua dos versículos', [' '.join([PRONTO[c.na, c.lg]] + [marca(r) for r in mostrados(c.fio)[-1:]])], [], True)


# ── EXPLICAR ─────────────────────────────────────────────────────────────────────────────────────

def explica(c):
    """a parte que ele escolheu ("a terceira"), ou a primeira, se ela acabou de oferecer as de um capítulo e ele só aceitou; o versículo que ele disse, ou aquele de que se vinha falando; o capítulo inteiro, as
    partes dele; se ele fala de outra passagem ("me explica a parábola do semeador"), a história"""
    parte = c.parte or next((a for a in oferecidas(c.fio).values() if not c.E and (c.passagem or capitulo_de(a['trecho'])) == capitulo_de(a['trecho'])), None)
    if parte: return a_aula_inteira(parte, c.lg)
    E = c.E or (enderecos(c.este) if c.este and (not c.passagem or c.este.startswith(c.passagem + ':')) else ())
    if not E: return a_historia.conta(c) if c.passagem else None      # (sem versículo nem passagem não há o que explicar: "não entendi nada")
    A = _as_aulas_de(E[0]) if len(E) == 1 and not E[0]['porque'] else ()
    return a_aula_inteira(A[0], c.lg) if len(A) == 1 else o_livro.do_que_fala(c) if A else do_endereco(E, True, c.lg)


def _as_aulas_de(e):
    """as do capítulo, se é ele inteiro; ou a que tem exatamente este trecho"""
    return [a for a in do_capitulo(capitulo_de(e['todo'])) if not e['de'] or a['trecho'] == e['todo']]
