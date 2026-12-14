# A RÉGUA DA FRASE (o circuito, 13/12 16:1x — a parte 2 da arrumação: work/esbocos/cerebro-sistema-unico/PROPOSTA.md): o que cada frase
# É — o peso, a ordem de fazer, o verbo de mexer, o anúncio de um gesto, a pergunta que pede uma consulta. Antes morava em CINCO lugares
# (a escada, o vigia, as consultas…); agora mora no LEITOR, a única porta de ler a frase. As réguas vieram PALAVRA POR PALAVRA, sem mudar o
# que decidem (o teste do Argus antes × depois: work/esbocos/cerebro-sistema-unico/TESTE-ANTES.md); melhorar é com a escola, depois.
import re, unicodedata

# ── da escada (cerebro/escada.py, A ESCADA INTELIGENTE de 08/12 e a parte 2 de 13/12) ──
_MUITO = re.compile(r'(c[oó]digo|programa[rç]|programaci|\bfun[cç][aã]o\b|\bfunci[oó]n\b|algoritmo|l[oó]gica|refator|\bscript\b|python|javascript|\bdebug)', re.I)
_PESADO = re.compile(r'(\bpor ?qu[eé]\b|\bcausa\b|\bmotivo\b|\bcompar|\bdiferen[cç]a|\bexplica|\banalis|\bpasso a passo\b|\bplaneja)', re.I)
_SIMPLES = re.compile(r'^\W*(\w+[,!]?\s+)?(oi|ol[aá]|bom dia|boa (tarde|noite)|buen[oa]s|hola|obrigad|gracias|valeu|ok\b|sil[eê]ncio|falta muito|tudo bem|muito prazer)', re.I)
def peso(mensagem):
    """o peso da pergunta, pelo código (grátis, ~0 s): simples · normal · pesado · muito (programação e lógica pesada)."""
    m = mensagem or ''
    if _MUITO.search(m): return 'muito'
    if _PESADO.search(m): return 'pesado'
    if _SIMPLES.search(m) and len(m.split()) <= 8: return 'simples'
    return 'normal'


_LEVE = re.compile(r'^\W*(conta|conte|lista|liste|resume|resuma|l[eê]|leia|busca|busque|procura|procure|confere a lista|copia|copie|mostra|mostre)\b', re.I)   # o imperativo e o presente (PC 08/12: "Leia…" ia ao sonnet)
_MEXE = re.compile(r'(implement|consert|corri[gj]|mud[ae]|escrev|cri[ae]\b|refa[zç]|edit|commit|publi[cq])', re.I)   # a raiz do verbo: "Implemente…" também (PC 08/12)


_ORDEM = re.compile(r'^\W*(?:argus\W+)?(?:(?:por favor|pf|porfa)\W+)?(?:me\s+)?(implement|consert|corri[gj]|mud[ae]\b|muda\b|troqu|troca\b|refa[zç]|arrum|'
                    r'organiz|ajust|cri[ae]\b|fa[cç]a\b|faz\b|apag|tir[ae]\b|coloqu|coloca\b|p[oõ]e\b|adicion|acrescent|publi[cq]|instal|configur|'
                    r'atualiz|limp[ae]\b|confer[ei]\b|test[ae]\b|rod[ae]\b|abr[ae]\b|ger[ae]\b|prepar|escrev|edit|commit)', re.I)


# ── do vigia (central/vigia.py, AS MÃOS SÓ COM ORDEM, dono 06/12 20:00) ──
TOQUE = ('toca', 'toque', 'tocar', 'aperta', 'aperte', 'apertar', 'clica', 'clique', 'clicar', 'abre', 'abra', 'abrir', 'entra', 'entre',
         'entrar', 'vai', 'vá', 'ir', 'volta', 'volte', 'voltar', 'mostra', 'mostre', 'toque', 'pulsa', 'pulse', 'abrí', 'tocá',
         'leva', 'leve', 'levar', 'levá')   # "me leva para Clientes" (13/12, teste na mesa: sem o verbo, a ordem caía na conversa e ele dizia "Conferido")


ANUNCIA = re.compile(r'\b(abr[io]ndo|abr[io]|abrirei|vou (abrir|tocar|apertar|clicar|entrar|voltar|mostrar|ir)|tocando|toquei|aperta?ndo|apertei|'
                     r'clicando|cliquei|entrando|entrei|indo (at[ée]|para|pra)|fui (at[ée]|para|pra)|voltando|mostrando|levando|te levo|levei)\b', re.I)


def _palavras(t):
    return re.findall(r'[\wç]+', unicodedata.normalize('NFC', (t or '').lower()))


def mandou_mexer(mensagem):
    """a frase do dono MANDA mexer? (um verbo de toque nela)"""
    return bool(set(_palavras(mensagem)) & set(TOQUE))


# ── das consultas (cerebro/fonte/ferramentas.py) ──
# A PRÉ-CONSULTA (PC 08/12: "o que mudou hoje?" e "quantas telas tem o mapa?" saíram inventadas — o modelo pequeno não pedia a consulta):
# as perguntas comuns já chegam com o fato que precisam, pelo código (grátis, antes de pensar). Cada uma conta como UMA consulta.
PRE_CONSULTAS = ((re.compile(r'(mudou|novidade|aconteceu|fizeram|enviad).{0,20}\bhoje\b|\bhoje\b.{0,20}(mudou|fizeram|aconteceu)|\bandamento\b', re.I), 'mudou_hoje', None),
          # o "botao" é O QUE UM BOTÃO FAZ ("para que serve", "o que faz"): pré-consultar a cada "botão" trazia o histórico das versões
          # a "por que o botão Salvar sumiu?" e o cérebro tirava dali uma CAUSA inventada ("foi removido nas versões recentes" — prova
          # 09/12, causa-inventada). Pergunta de causa não tem pré-consulta: sem fonte da causa, a regra é "Não sei a causa, senhor."
          (re.compile(r'(?=.*\b(bot[aã]o|bot[oõ]es)\b)(?=.*(para\s+que\s+serve|pra\s+que\s+serve|serve\s+para|serve\s+pra|o\s+que\s+(ele\s+|o\s+bot[aã]o\s+)?faz|para\s+que\s+é|pra\s+que\s+é|como\s+funciona))', re.I), 'botao', re.compile(r'bot[aã]o\s+(?:de\s+|do\s+|da\s+)?["“]?([^"”?,.]{1,40})', re.I)),
          (re.compile(r'\b(telas?|mapa|aprovad[oa]s?|esbo[cç]os?|decid|aprovou|recusou)\b', re.I), 'memoria', None))


def ficha(frase):
    """A FICHA DA FRASE, num lugar só: o que a régua diz dela (quem usa cada parte: a escada, o vigia, as consultas)."""
    f = frase or ''
    return {'peso': peso(f), 'ordem': bool(_ORDEM.search(f)), 'mexe_no_codigo': bool(_MEXE.search(f)), 'leve': bool(_LEVE.search(f)),
            'mandou_mexer': mandou_mexer(f), 'anuncia_gesto': bool(ANUNCIA.search(f)),
            'consultas': [onde for rx, onde, _ in PRE_CONSULTAS if rx.search(f)]}
