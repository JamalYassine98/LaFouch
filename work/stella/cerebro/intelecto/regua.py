# A RÉGUA DA FRASE (o circuito, 13/12 16:1x — a parte 2 da arrumação: work/esbocos/cerebro-sistema-unico/PROPOSTA.md): o que cada frase
# É — o peso, o verbo de mexer, o anúncio de um gesto, a pergunta que pede uma consulta. Antes morava em CINCO lugares
# (a escada, o vigia, as consultas…); agora mora no INTELECTO, a única porta de ler a frase. As réguas vieram PALAVRA POR PALAVRA, sem mudar o
# que decidem (o teste do Argus antes × depois: work/esbocos/cerebro-sistema-unico/TESTE-ANTES.md); melhorar é com a escola, depois.
import re, unicodedata

# ── da escada (cerebro/escada.py, A ESCADA INTELIGENTE de 08/12) ──
# (a lista de VERBOS DE ORDEM saiu em 14/12, a parte A do conserto: o verbo não escolhe o caminho — o cérebro escolhe a ferramenta,
#  e o trabalho no PC é a última delas: robos/argus/motor/pede_stella.py)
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


_LEVE = re.compile(r'^\W*(conta|conte|lista|liste|resume|resuma|l[eê]|leia|busca|busque|procura|procure|confere a lista|copia|copie|mostra|mostre)\b', re.I)   # o imperativo e o presente (OFICINA 08/12: "Leia…" ia ao sonnet)
_MEXE = re.compile(r'(implement|consert|corri[gj]|mud[ae]|escrev|cri[ae]\b|refa[zç]|edit|commit|publi[cq])', re.I)   # a raiz do verbo: "Implemente…" também (OFICINA 08/12)


# ── do vigia (central/vigia.py, AS MÃOS SÓ COM ORDEM, dono 06/12 20:00) ──
TOQUE = ('toca', 'toque', 'tocar', 'aperta', 'aperte', 'apertar', 'clica', 'clique', 'clicar', 'abre', 'abra', 'abrir', 'entra', 'entre',
         'entrar', 'vai', 'vá', 'ir', 'volta', 'volte', 'voltar', 'mostra', 'mostre', 'toque', 'pulsa', 'pulse', 'abrí', 'tocá',
         'leva', 'leve', 'levar', 'levá',
         'vem', 'venha', 'vir', 'ven', 'vení')   # "vem na minha tela" (14/12: o Argus vem à tela do dono pela fila, como as sessões)   # "me leva para Clientes" (13/12, teste na mesa: sem o verbo, a ordem caía na conversa e ele dizia "Conferido")


# A TELA DO DONO (14/12): a frase pede para OLHAR o que ele vê agora (o quadro do 'olhar' vai ao cérebro como a foto do chat)
VE_DONO = re.compile(r'\b(minha tela|meu celular|na minha frente|o que (eu )?(vejo|estou vendo|t[ôo] vendo)|olh[ae] (a |na |pra |para a )?minha|'
                     r'v[eê] (a |na )?minha|mi pantalla|mi celular)\b', re.I)


# OS 20 S EM VÍDEO (a sua tela ao vivo, aprovada 13/12): "olha isso", "piscou", "travou" — o vídeo vai à Visão, que marca os momentos
VIDEO_DONO = re.compile(r'\b(olha isso|olhe isso|viu isso|v[eê] isso|pisc(ou|a|ando)|trav(ou|a|ando)|apag(ou|a)|mira esto|parpade[oó])\b', re.I)


ANUNCIA = re.compile(r'\b(abr[io]ndo|abr[io]|abrirei|vou (abrir|tocar|apertar|clicar|entrar|voltar|mostrar|ir)|tocando|toquei|aperta?ndo|apertei|'
                     r'clicando|cliquei|entrando|entrei|indo (at[ée]|para|pra)|fui (at[ée]|para|pra)|voltando|mostrando|levando|te levo|levei)\b', re.I)


def _palavras(t):
    return re.findall(r'[\wç]+', unicodedata.normalize('NFC', (t or '').lower()))


def mandou_mexer(mensagem):
    """a frase do dono MANDA mexer? (um verbo de toque nela)"""
    return bool(set(_palavras(mensagem)) & set(TOQUE))


def ficha(frase):
    """A FICHA DA FRASE, num lugar só: o que a régua diz dela (quem usa cada parte: a escada, o vigia, as consultas)."""
    f = frase or ''
    return {'peso': peso(f), 'mexe_no_codigo': bool(_MEXE.search(f)), 'leve': bool(_LEVE.search(f)),
            'mandou_mexer': mandou_mexer(f), 'anuncia_gesto': bool(ANUNCIA.search(f))}
