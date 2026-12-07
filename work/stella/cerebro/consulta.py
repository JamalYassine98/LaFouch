# STELLA INTELIGENTE · B3 — AS FERRAMENTAS DE CONSULTA (pacote do dono 06/12 21:13) · R1 da RECEPÇÃO (aprovada 22:34): consultar em vez
# de inventar. O robô pergunta "o que o time está fazendo?" ao próprio projeto — o docs/STATUS.md que o status.py monta a cada passo
# de cada sessão (quem faz o quê agora, a Fila, as últimas mudanças). Lido na hora (o PC traz o main a cada 5 min).
import os, re
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa

STATUS = os.path.join(casa.raiz(), 'docs', 'STATUS.md')


def _secao(t, titulo):
    m = re.search(r'(?m)^## +%s.*$' % re.escape(titulo), t)
    if not m: return ''
    fim = re.search(r'(?m)^## ', t[m.end():])
    return t[m.end(): m.end() + fim.start()] if fim else t[m.end():]


def status(ultimas=6, arq=None):
    """o retrato do time agora, curto: quem está fazendo o quê (Em andamento) + as últimas mudanças (as mais novas)."""
    try: t = open(arq or STATUS, encoding='utf-8').read()
    except OSError: return ''
    agora = [l for l in _secao(t, 'Em andamento').splitlines() if l.startswith('| ') and not l.startswith(('| Sessão', '|---'))]
    linhas = ['- %s: %s' % tuple(c.strip() for c in l.strip('|').split('|')[:2]) for l in agora]
    mud = [l.strip() for l in _secao(t, 'Últimas mudanças').splitlines() if l.startswith('- ')][:ultimas]
    return ('Quem está fazendo o quê agora:\n' + '\n'.join(linhas) if linhas else '') + ('\nÚltimas mudanças:\n' + '\n'.join(m[:220] for m in mud) if mud else '')
