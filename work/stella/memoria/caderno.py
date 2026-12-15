import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path[:0] = [casa.memoria(), casa.cerebro()]   # a memória mora em memoria/ (12/12, a casa arrumada); o cérebro ao lado
# O CADERNO DA STELLA · A BASE DE QUEM CADA ROBÔ É (o texto BASE.md + o que o mapa aprovado diz sobre a pergunta). A parte dos VEREDITOS
# (C2, 05/12: anota/licoes/exemplos/placar) saiu em 13/12 (a arrumação pelo circuito, parte 3): ninguém nunca a chamou para anotar — a
# página nunca existiu e a olhada da foto recebia sempre nada. O veredito do dono mora num lugar só: os casos (memoria/aprende.py).
# Prova: work/stella/provas/prova_cerebro.py
import os, re
from intelecto import palavras   # as palavras da frase: a porta do intelecto (13/12: aqui havia um atalho para ela)

RAIZ = casa.memoria('caderno')   # a prova troca por uma pasta de mentira (nunca escreve no caderno de verdade)
def pasta(*m): return os.path.join(RAIZ, *m)


def base(robo, pergunta='', teto=None):
    """O que a Stella passa ao robô (dono 06/12 18:39: um caderno só, o dela): a parte GERAL da BASE.md + a seção com o nome dele +
    (dono 18:43: "uma grande quantidade de conhecimento, para ele não ficar zerado") o que o MAPA APROVADO diz sobre o assunto da
    pergunta — o mapa é a fonte (docs/APP-MAPA.md, regra 2): nada copiado para cá, nada inventado. Relida a cada chamada.
    teto (B3: o caderno vem CURTO): cabe o que mais importa para ESTA pergunta — primeiro as lições que têm a ver com ela, depois quem
    o robô é (a seção dele), o mapa e o de sempre de todos — em blocos inteiros (antes cortava o texto pronto no meio e as lições da pergunta, que vêm no fim, sumiam:
    prova_vigia_entra "lição nova vale na próxima resposta")."""
    try: t = open(pasta('BASE.md'), encoding='utf-8').read()
    except OSError: t = ''
    partes = re.split(r'(?m)^## +', t); sec = {p.split('\n', 1)[0].strip().lower(): p.split('\n', 1)[1] if '\n' in p else '' for p in partes[1:]}
    (fg, pg), (fr, pr) = _blocos(sec.get('geral', ''), pergunta), _blocos(sec.get(robo, ''), pergunta)
    fixo, perto = fg + fr, pg + pr
    m = do_mapa(pergunta); mapa = ['\nO QUE O DONO APROVOU SOBRE ISSO (o mapa):\n' + m] if m else []
    if teto:   # escolhe pela importância, mostra na ordem de sempre
        cabe, n = set(), 0
        for b in fr[:1] + perto + fr[1:] + mapa + fg:   # QUEM O ROBÔ É e o que ele sabe fazer (o texto fixo da seção) nunca fica de fora (14/12) → a lição da pergunta → o resto dele → o mapa → o de sempre de todos
            if n + len(b) + 1 <= teto: cabe.add(b); n += len(b) + 1
        fixo, perto, mapa = [b for b in fixo if b in cabe], [b for b in perto if b in cabe], [b for b in mapa if b in cabe]
    return ('\n'.join(fixo + perto).strip() + ('\n' + mapa[0] if mapa else '')).strip()


FERRAMENTAS = re.compile(r'(?m)^- Ferramentas:\s*(.+)$')


def ferramentas(robo):
    """AS FERRAMENTAS DO ROBÔ, num lugar só (dono 14/12 02:37: "aprovado" — antes em quatro lugares: a lista das consultas inteira para
    todos, o caderno desatualizado e o texto fixo da pergunta): a linha "- Ferramentas:" da seção dele na BASE.md → os nomes, na ordem.
    As consultas são as de cerebro/fonte/ferramentas.py (o `quais`); os gestos valem só para quem tem corpo (casa.CORPOS)."""
    try: t = open(pasta('BASE.md'), encoding='utf-8').read()
    except OSError: return []
    sec = next((p.split('\n', 1)[1] for p in re.split(r'(?m)^## +', t)[1:] if p.split('\n', 1)[0].strip().lower() == robo and '\n' in p), '')
    m = FERRAMENTAS.search(sec.split('\n###', 1)[0])
    return [w for w in re.findall(r'[a-z_]+', m.group(1).split('(')[0].lower()) if w != 'gestos'] if m else []


def _blocos(secao, pergunta, n=5):
    """(o de sempre: o texto antes do 1º "###" e os "### Sempre: …", [as n lições mais perto da pergunta])"""
    blocos = re.split(r'(?m)^(?=### )', secao); topo = blocos[0].strip() if blocos and not blocos[0].startswith('### ') else ''
    lic = [b.strip() for b in blocos if b.startswith('### ')]
    sempre = [b for b in lic if b.lower().startswith('### sempre')]
    q = palavras(pergunta)
    def nota(b): t = b.split('\n', 1)[0]; return 2 * len(q & palavras(t)) + len(q & palavras(b))
    outras = [b for b in sorted((b for b in lic if b not in sempre), key=nota, reverse=True)[:n] if nota(b) > 0]
    return [x for x in [topo] + sempre if x], outras


def do_mapa(pergunta, n=4, teto=2400):
    """as n linhas do mapa aprovado que mais têm a ver com a pergunta (palavras em comum; a 1ª coluna — o nome da tela — vale o dobro)"""
    q = palavras(pergunta)
    if not q: return ''
    try: linhas = [l for l in open(os.path.join(casa.raiz(), 'docs', 'APP-MAPA.md'), encoding='utf-8') if l.startswith('| ') and not l.startswith('| ---')]
    except (OSError, RuntimeError): return ''
    def nota(l):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        return 2 * len(q & palavras(c[0] if c else '')) + len(q & palavras(l))
    melhores = [l for l in sorted(linhas, key=nota, reverse=True)[:n] if nota(l) > 0]
    limpa = lambda l: re.sub(r'`[^`]*`|\*\*|\s+', ' ', l).strip(' |')[:600]
    return '\n'.join('- ' + limpa(l) for l in melhores)[:teto]
