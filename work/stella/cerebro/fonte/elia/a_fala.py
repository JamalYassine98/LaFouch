"""A FALA DELA, COMO SAI: a que já está escrita, na língua dele, e os balões que o app mostra.

    ◇ a fonte já tem a resposta escrita e inteira? sai como está (sozinha) · ele fala espanhol, e há mais o que dizer? a mesma, passada para o espanhol (noutra_lingua)
    a fala conferida → os balões: o texto, o cartão de cada versículo, a pergunta da aula que continua, a troca da língua (baloes)"""
import re
from intelecto import lingua
from .a_aula_do_dia import aula
from .as_marcas import MARCA, NA_LINGUA, NO_AR, marca, marcados
from .o_endereco import enderecos
from .o_texto import lingua_dele, versiculo
from .os_livros import TRADUCAO

EM_ESPANHOL = {'Quer ver o que vem depois?': '¿Quiere ver lo que sigue?', 'Este, senhor: Quer outro?': '¿Quiere otro?'}      # as ofertas que acompanham um cartão


def sozinha(certa, frase, fio=()):
    """a resposta que a fonte já tem escrita e inteira, como sai sem ninguém a escrever de novo. A da Bíblia e a da aula estão em português: em espanhol, só o que mostra um versículo sai assim ('' = havia mais o que
    dizer: noutra_lingua). A ficha em espanhol já é a fala, com o cartão na língua dela"""
    lg = lingua_dele(frase, fio)
    if lg == 'pt': return certa
    if lingua(MARCA.sub(' ', certa)) == lg: return MARCA.sub(lambda m: ' '.join(marca(e['r'], lg) for e in enderecos(m.group(1))[:1]), certa)
    em_volta = ' '.join(MARCA.sub('', certa).split()); oferta = EM_ESPANHOL.get(em_volta, '')
    return ' '.join([marca(r, 'es') for r in marcados(certa)] + [oferta]).strip() if oferta or not em_volta else ''


def noutra_lingua(certa, passa):
    """a resposta escrita em português, dita em espanhol: as marcas saem de vista enquanto o texto passa de uma língua à outra (passa), e voltam com o cartão na língua dela"""
    M = []; t = passa(re.sub(r'(?:%s|%s|%s)' % tuple(x.pattern for x in (MARCA, NO_AR, NA_LINGUA)), lambda m: M.append(m.group()) or ' [%d] ' % len(M), certa, flags=re.I))
    t = re.sub(r'\[(\d+)\]', lambda m: ' %s ' % M[int(m.group(1)) - 1] if int(m.group(1)) <= len(M) else '', t); t += ''.join(' ' + x for x in M if x not in t)
    return re.sub(r'\s+([.,;!?])', r'\1', ' '.join(MARCA.sub(lambda m: marca(enderecos(m.group(1))[0]['r'], 'es'), t).split()))


def baloes(fala, na_lingua=None):
    """A FALA COMO O APP A MOSTRA: cada marca de versículo é um cartão no alto do balão que traz o que vem depois dele; o que vem antes fica no balão anterior. A pergunta da aula que continua no ar vira 'el' no 1º.
    na_lingua = a que ele escolheu para os versículos (sem escolha, a da fala); a fala que a troca leva 'biblia' → [{'texto', 'versiculo'?: {'r', 't'}, 'el'?: {'id', 'trecho'}, 'biblia'?}, …]"""
    pergunta, troca = NO_AR.search(fala), NA_LINGUA.search(fala); na_lingua = troca.group(1) if troca else na_lingua if na_lingua in TRADUCAO else None
    antes, *P = MARCA.split(NA_LINGUA.sub('', NO_AR.sub('', fala))); B = [{'texto': antes.strip()}] if antes.strip() else []
    for r, x in zip(P[::2], P[1::2]):
        v = versiculo(r, na_lingua or ('es' if re.search(r'·\s*es\s*$', r) else 'pt')); x = x.strip().lstrip('.,;: ').strip()
        if v or x: B.append({'texto': x[:1].upper() + x[1:], **({'versiculo': v} if v else {})})
    a = aula(pergunta.group(1).strip()) if pergunta else None
    if a and B: B[0]['el'] = {'id': a['id'], 'trecho': a['trecho']}
    if troca and B: B[0]['biblia'] = troca.group(1)
    return B
