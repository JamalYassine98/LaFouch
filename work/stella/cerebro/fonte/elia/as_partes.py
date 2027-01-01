"""AS PARTES DE UM CAPÍTULO, que são as aulas dele: ela as oferece pelo nome, e ele escolhe."""
from .as_aulas import do_capitulo
from .as_marcas import marcados
from .o_endereco import enderecos, os_capitulos
from .os_livros import capitulo_de

NENHUMA = 'nenhuma'              # ele não quer nenhuma delas


def _nome(a): return '%s (%s)' % (a['titulo'], a['trecho'].split(':')[1].replace('-', ' a '))      # "A oliveira (17 a 24)"


def oferece(A):
    """de duas a seis aulas, pelo nome → a fala; com uma só, ou mais de seis, ''"""
    n = {2: 'duas', 3: 'três', 4: 'quatro', 5: 'cinco', 6: 'seis'}.get(len(A))
    return 'São %s partes: %s. Quer que eu explique uma delas?' % (n, ' · '.join(map(_nome, A))) if n else ''


def oferecidas(fio):
    """as que ela acabou de oferecer, na última fala da conversa (em espanhol também: os versículos de cada uma são os mesmos) → {"1, Nascer de novo (1 a 15)": a aula}, na ordem, ou {}"""
    t = fio[-1][1] if fio and fio[-1][0] == 'robô' else ''; cap = capitulo_de(next(iter(marcados(t) or os_capitulos(enderecos(t))), ''))
    return {'%d, %s' % (i + 1, _nome(a)): a for i, a in enumerate(a for a in do_capitulo(cap) if _nome(a)[len(a['titulo']):] in t)}
