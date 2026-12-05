import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · o MAPA dos aprovados (docs/APP-MAPA.md, lugar único do "certo" do app — dono 18/11 e 29/11 15:00).
# Lê a tabela "## 6. Retratos do Argus × desvios abertos": para cada retrato, os desvios D que ela guardou do app de 26/11.
# Um retrato com D aberto NÃO é o certo naquele ponto: a porta avisa, e a diferença da tela continua FALHA até a ESBOCO
# conferir com o esboço e regravar o retrato (retrato.substitui) tirando o D da tabela. Nada aqui libera uma falha.
import os, re
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz()
MAPA = os.path.join(R, 'docs', 'APP-MAPA.md')
SECAO = '## 6. Retratos do Argus'
def le(caminho=MAPA):
    """{id do retrato: ['D01', …]} — só a tabela da seção 6. Sem a seção = erro (o mapa é obrigatório)."""
    t = open(caminho, encoding='utf-8').read()
    if SECAO not in t: raise SystemExit('o mapa %s não tem a seção "%s"' % (caminho, SECAO))
    s = t[t.index(SECAO):]; m = re.search(r'\n## ', s[3:]); s = s[:m.start() + 3] if m else s
    out = {}
    for ln in s.splitlines():
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c) == 3 and re.match(r'^app-[\w-]+$', c[0]): out[c[0]] = re.findall(r'D\d\d', c[2])
    return out
def abertos(id_, M=None):
    return (le() if M is None else M).get(id_, [])
def sem_mapa(ids, M=None):
    """Retratos que existem e não estão na tabela: o mapa ficou para trás (cada retrato precisa da sua linha)."""
    M = le() if M is None else M
    return sorted(i for i in ids if i not in M)
def avisos(retratos, difs, M=None):
    """O que a porta mostra (só aviso): cada retrato com D aberto, dizendo se a tela MUDOU nesta rodada (difs = {(id, tema)}),
    e cada retrato sem linha no mapa."""
    M = le() if M is None else M; mud = {i for i, _t in difs}; out = []
    for pl in retratos:
        d = abertos(pl['id'], M)
        if d: out.append('%s: desvio aberto %s%s' % (pl['tela'], ' '.join(d), ' — a tela MUDOU: se for o conserto, a ESBOCO confere com o esboço (docs/APP-MAPA.md) e regrava o retrato' if pl['id'] in mud else ''))
    return out + ['%s: retrato sem linha no mapa (docs/APP-MAPA.md §6)' % i for i in sem_mapa([pl['id'] for pl in retratos], M)]
