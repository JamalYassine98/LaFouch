"""O QUE ESTÁ ESCRITO NUM ENDEREÇO, e em que língua.

    um endereço → ◇ existe, e é de um versículo ou de um trecho? → o texto, na língua pedida · não: nada

Um trecho de verdade não tem o limite do cartão: a aula de uma história tem mais de doze versículos."""
import re
from intelecto import lingua
from .as_marcas import MARCA
from .as_palavras import todas
from .o_endereco import enderecos, um_versiculo
from .os_livros import TRADUCAO, escreve, livros, nome_em, so_em_espanhol


def versiculo(r, lg='pt'):
    """→ {'r': o endereço, 't': o texto}; em espanhol, com o nome do livro em espanhol, e 'de': a tradução, que o app escreve no cartão. None = não existe, ou é o capítulo inteiro"""
    e = um_versiculo(r); return e and _na_lingua(e, lg)


def _na_lingua(e, lg):
    V = livros(lg)[e['livro']].get(e['cap'], {}); t = _sem_aspas_soltas(' '.join(V[v] for v in range(e['de'], e['ate'] + 1) if V.get(v)))
    if lg == 'pt': return {'r': e['r'], 't': t}
    return {'r': nome_em(e['livro'], lg) + e['r'][len(e['livro']):], 't': t, 'de': TRADUCAO[lg][1]} if t else _na_lingua(e, 'pt')      # (uns poucos capítulos têm um versículo a menos em espanhol)


def _sem_aspas_soltas(t):
    """as que abrem num versículo e fecham noutro: a que sobra sai (o cartão mostra só este)"""
    fica, abertas = [], []
    for c in t:
        if c == '“': abertas.append(len(fica))
        elif c == '”':
            if not abertas: continue
            abertas.pop()
        fica.append(c)
    return ''.join(c for i, c in enumerate(fica) if i not in abertas)


def trecho(r, lg='pt'):
    """os versículos de um endereço escrito como a fonte o escreve ("Romanos 3:27-31"), inteiro → [(o endereço, o texto, ou '')]"""
    livro, cap, de, ate = re.fullmatch(r'(.+) (\d+):(\d+)(?:-(\d+))?', r).groups(); cap = int(cap); V = livros(lg)[livro].get(cap, {})
    return [(escreve(livro, cap, v), V.get(v) or '') for v in range(int(de), int(ate or de) + 1)]


def capitulo(livro, cap): return [(escreve(livro, cap, v), t) for v, t in livros().get(livro, {}).get(cap, {}).items() if v and t]


# ── O DO LADO ─────────────────────────────────────────────────────────────────────────────────────

def vizinho(r, passo):
    """o versículo que vem depois (1), ou antes (-1), na ordem do livro → o endereço; None = é o fim, ou o começo"""
    e = um_versiculo(r)
    if not e: return None
    L = [(c, v) for c, V in livros()[e['livro']].items() for v in V if v and V[v]]
    i = L.index((e['cap'], e['ate'] if passo > 0 else e['de'])) + passo
    return escreve(e['livro'], *L[i]) if 0 <= i < len(L) else None


def do_lado(r, passo):
    """o que vem depois, ou antes, de um trecho: do mesmo tamanho, e no mesmo capítulo → o endereço, ou None"""
    e = enderecos(r)[0]; v = vizinho(r, passo); tamanho = e['ate'] - e['de']
    if not v or not tamanho: return v
    e = enderecos(v)[0]; livro, cap, de = e['livro'], e['cap'], e['de']
    return escreve(livro, cap, de, min(max(livros()[livro][cap]), de + tamanho)) if passo > 0 else escreve(livro, cap, max(1, de - tamanho), de)


# ── EM QUE LÍNGUA ELE FALA ───────────────────────────────────────────────────────────────────────────

def lingua_de(*frases):
    """a da 1ª frase que tiver marca de uma ("muéstrame Juan 14:6": o nome do livro já diz); nenhuma: português"""
    for f in frases:
        t = MARCA.sub(' ', str(f or '')); lg = lingua(t) or ('es' if so_em_espanhol() & set(todas(t)) else None)
        if lg: return lg
    return 'pt'


def lingua_dele(frase, fio=()):
    """a desta fala dele; não diz? a da última, nesta conversa, que disse"""
    return lingua_de(frase, *dele(fio))


def dele(fio): return [t for q, t in reversed(fio) if q in ('dono', 'cliente')]      # o que ele disse nesta conversa, do mais novo para trás
