"""▤ QUEM CADA ROBÔ É, e o que a Stella passa a ele antes de responder: o de todos e a parte dele (caderno/BASE.md), e o que o dono aprovou sobre o assunto (o mapa do app:
docs/APP-MAPA.md). Lido de novo a cada pergunta; nada é copiado do mapa para cá.

    a pergunta → a parte GERAL e a dele: o texto fixo, e as lições que têm a ver → as linhas do mapa que têm a ver → ◇ tem teto? fica o que mais importa, em blocos inteiros"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, re
from intelecto import palavras

RAIZ = casa.memoria('caderno')   # (a prova põe outra pasta)


def pasta(*m): return os.path.join(RAIZ, *m)


def base(robo, pergunta='', teto=None):
    """o que o robô lê sobre si e sobre esta pergunta. teto = quantas letras cabem: primeiro quem ele é, depois as lições da pergunta, o resto dele, o mapa e, por fim, o de sempre de todos"""
    try: t = open(pasta('BASE.md'), encoding='utf-8').read()
    except OSError: t = ''
    partes = re.split(r'(?m)^## +', t); sec = {p.split('\n', 1)[0].strip().lower(): p.split('\n', 1)[1] if '\n' in p else '' for p in partes[1:]}
    (fg, pg), (fr, pr) = _blocos(sec.get('geral', ''), pergunta), _blocos(sec.get(robo, ''), pergunta)
    fixo, perto = fg + fr, pg + pr
    m = do_mapa(pergunta); mapa = ['\nO QUE O DONO APROVOU SOBRE ISSO (o mapa):\n' + m] if m else []
    if teto:                     # escolhe pela importância, mostra na ordem de sempre
        cabe, n = set(), 0
        for b in fr[:1] + perto + fr[1:] + mapa + fg:
            if n + len(b) + 1 <= teto: cabe.add(b); n += len(b) + 1
        fixo, perto, mapa = ([b for b in L if b in cabe] for L in (fixo, perto, mapa))
    return ('\n'.join(fixo + perto).strip() + ('\n' + mapa[0] if mapa else '')).strip()


def _blocos(secao, pergunta, n=5):
    """→ (o de sempre: o texto antes do 1º "###" e os "### Sempre: …", [as n lições mais perto da pergunta])"""
    blocos = re.split(r'(?m)^(?=### )', secao); topo = blocos[0].strip() if blocos and not blocos[0].startswith('### ') else ''
    lic = [b.strip() for b in blocos if b.startswith('### ')]
    sempre = [b for b in lic if b.lower().startswith('### sempre')]
    q = palavras(pergunta)
    def nota(b): t = b.split('\n', 1)[0]; return 2 * len(q & palavras(t)) + len(q & palavras(b))
    return [x for x in [topo] + sempre if x], _melhores([b for b in lic if b not in sempre], nota, n)


def _melhores(L, nota, n): return [x for x in sorted(L, key=nota, reverse=True)[:n] if nota(x) > 0]


def do_mapa(pergunta, n=4, teto=2400):
    """as n linhas do mapa que mais têm a ver com a pergunta (o nome da tela, a 1ª coluna, vale o dobro)"""
    q = palavras(pergunta)
    if not q: return ''
    try: linhas = [l for l in open(os.path.join(casa.raiz(), 'docs', 'APP-MAPA.md'), encoding='utf-8') if l.startswith('| ') and not l.startswith('| ---')]
    except (OSError, RuntimeError): return ''
    def nota(l):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        return 2 * len(q & palavras(c[0] if c else '')) + len(q & palavras(l))
    limpa = lambda l: re.sub(r'`[^`]*`|\*\*|\s+', ' ', l).strip(' |')[:600]
    return '\n'.join('- ' + limpa(l) for l in _melhores(linhas, nota, n))[:teto]
