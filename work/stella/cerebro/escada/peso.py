"""O PESO DE UMA PERGUNTA, medido pelas palavras, antes de gastar qualquer motor: simples · normal · pesado · muito. É a régua com que a escada escolhe por onde começar."""
import re

DIFICIL = ('pesado', 'muito')
PROGRAMAR = re.compile(r'(c[oó]digo|programa[rç]|programaci|\bfun[cç][aã]o\b|\bfunci[oó]n\b|algoritmo|l[oó]gica|refator|\bscript\b|python|javascript|\bdebug)', re.I)
PENSAR = re.compile(r'(\bpor ?qu[eé]\b|\bcausa\b|\bmotivo\b|\bcompar|\bdiferen[cç]a|\bexplica|\banalis|\bpasso a passo\b|\bplaneja)', re.I)
CUMPRIMENTO = re.compile(r'^\W*(\w+[,!]?\s+)?(oi|ol[aá]|bom dia|boa (tarde|noite)|buen[oa]s|hola|obrigad|gracias|valeu|ok\b|sil[eê]ncio|falta muito|tudo bem|muito prazer)', re.I)
LER = re.compile(r'^\W*(conta|conte|lista|liste|resume|resuma|l[eê]|leia|busca|busque|procura|procure|confere a lista|copia|copie|mostra|mostre)\b', re.I)
MUDAR = re.compile(r'(implement|consert|corri[gj]|mud[ae]|escrev|cri[ae]\b|refa[zç]|edit|commit|publi[cq])', re.I)


def da_pergunta(frase):
    f = frase or ''
    return 'muito' if PROGRAMAR.search(f) else 'pesado' if PENSAR.search(f) else 'simples' if CUMPRIMENTO.search(f) and len(f.split()) <= 8 else 'normal'


def do_trabalho(frase, so_conversa=False):
    """o de um trabalho: mudar o código é muito; só ler, contar ou listar é simples. so_conversa = com a Elia não se trabalha: “todo mundo que crê” não é criar"""
    if MUDAR.search(frase or '') and not so_conversa: return 'muito'
    p = da_pergunta(frase); return 'simples' if p == 'normal' and LER.search(frase or '') else p
