# ARGUS NOVO · Fase A4 (aprovada 02/12 00:59): a ESCOLHA INTELIGENTE do que conferir primeiro e do que a rápida confere.
#   · completa: TUDO, mas as telas que mais quebraram nas últimas rodadas vão NA FRENTE — a falha aparece nos primeiros minutos.
#   · rápida (a cada passo da implementadora): as telas que o comparador achou diferentes + as que mais quebraram + 3 que giram por
#     dia (todas passam em ~9 dias). Falta (próximo passo da A4): as telas cujo CÓDIGO o commit mexeu, pela cobertura de cada tela.
import os, re, json, time
from fila import ESTADO
def _hist(setor): return os.path.join(ESTADO, '..', 'historico-%s.json' % setor)
def _le(setor):
    try: return json.load(open(_hist(setor)))
    except Exception: return {}
def ordena(setor, telas):
    """As telas com mais quebras recentes primeiro (empate: a ordem de sempre)."""
    h = _le(setor); return sorted(telas, key=lambda pl: -h.get(pl['id'], 0))
def rapida(setor, telas, difs):
    h = _le(setor); dia = int(time.time() // 86400)
    giro = [pl for k, pl in enumerate(telas) if (k - dia * 3) % len(telas) < 3] if telas else []
    quer = {i for i, _ in difs} | {i for i, n in h.items() if n > 0}
    return [pl for pl in telas if pl['id'] in quer] + [pl for pl in giro if pl['id'] not in quer]
def anota(setor, commit, telas, difs):
    """Guarda quantas vezes cada tela quebrou (vai diminuindo: uma tela que passou 3 rodadas seguidas sai da frente)."""
    h = _le(setor); ruins = {i for i, _ in difs}
    for pl in telas: h[pl['id']] = (h.get(pl['id'], 0) + 1) if pl['id'] in ruins else max(0, h.get(pl['id'], 0) - 1)
    os.makedirs(os.path.dirname(os.path.abspath(_hist(setor))), exist_ok=True); json.dump(h, open(_hist(setor), 'w'))


# ── CONFERÊNCIA INTELIGENTE · PARTE 2 — A ESCOLHA PELO PEDIDO (aprovada 06/12 20:22; liberada pelo dono 08/12) ──────────────────────
# As telas vêm do PEDIDO (o item da Fila que a implementadora faz diz as telas do esboço aprovado: a linha "Telas: A, B" do item);
# o MAPA (parte 1, dados/mapa_telas_app.json, gravado na última completa) só CONFERE: cada linha que o commit mexeu precisa cair nas
# telas pedidas; caiu fora (código que outra tela usa) = essa tela entra também e o Argus avisa "mexeu além do pedido". Sempre junto:
# a abertura, o Início e a navegação (a tela Início). Volta a pedir a COMPLETA quando: não há mapa (sem completa antes) · o pedido não
# diz as telas · arquivo novo ou fora do mapa · build.js / www/index.html / www/sw.js mudaram de verdade (não só o número) · as telas
# somam quase todas. Só ESCOLHE: o selo inteligente é a parte 3.
SEMPRE = ('Início',)
QUASE_TODAS = 0.8
VERSAO = re.compile(r"lafouch-v\d+|\bv\d{3,}\b|\d+\.\d+\.\d+|\b1[6-9]\d{8}\b")   # o que muda a cada versão sem ser código


def telas_do_pedido(item, fila_dir=None):
    """a linha 'Telas: A, B' do item da Fila (docs/status/fila/<item>.md); [] se não disser."""
    import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
    d = fila_dir or os.path.join(casa.raiz(), 'docs', 'status', 'fila')
    try: t = open(os.path.join(d, item + '.md'), encoding='utf-8').read()
    except OSError: return []
    m = re.search(r'^\s*telas\s*:\s*(.+)$', t, re.I | re.M)
    return [x.strip() for x in re.split(r'[,;·]', m.group(1)) if x.strip()] if m else []


def mexidas(base, raiz, commit='HEAD'):
    """{arquivo: [linhas da BASE que o commit mexeu]} (o mapa é da base; inserir no meio conta a linha onde entrou) + os arquivos
    novos + se o build mudou de verdade. git diff -U0 base..commit."""
    import subprocess
    nomes = subprocess.run(['git', 'diff', '--name-status', base, commit, '--', 'src', 'www/style.css', 'build.js', 'www/index.html', 'www/sw.js'],
                           cwd=raiz, capture_output=True, text=True).stdout.split('\n')
    novos = [l.split('\t', 1)[1] for l in nomes if l[:1] in ('A', 'R', 'C') and '\t' in l]
    linhas, build = {}, []
    for f in [l.split('\t')[-1] for l in nomes if '\t' in l]:
        d = subprocess.run(['git', 'diff', '-U0', base, commit, '--', f], cwd=raiz, capture_output=True, text=True).stdout
        if f in ('build.js', 'www/index.html', 'www/sw.js'):
            mud = [l[1:] for l in d.split('\n') if l[:1] in ('+', '-') and not l.startswith(('+++', '---'))]
            if any(VERSAO.sub('', x).strip() for x in mud) and len({VERSAO.sub('', x) for x in mud}) > 1: build.append(f)
            continue
        for h in re.finditer(r'^@@ -(\d+)(?:,(\d+))? \+', d, re.M):
            a, n = int(h.group(1)), int(h.group(2) if h.group(2) is not None else 1)
            linhas.setdefault(f, set()).update(range(a, a + n) if n else (max(a, 1),))
    return {k: sorted(v) for k, v in linhas.items()}, novos, build


def pelo_pedido(pedidas, mapa, linhas, novos=(), build=()):
    """→ {'completa': motivo ou None, 'telas': [...], 'alem': [...], 'linhas_fora': [...]}. mapa = mapa_telas.le(); linhas =
    {arquivo de src ou 'www/style.css': [linhas]}."""
    if not mapa or not mapa.get('telas'): return {'completa': 'não há mapa (nenhuma completa antes)', 'telas': [], 'alem': [], 'linhas_fora': []}
    if not pedidas: return {'completa': 'o pedido não diz as telas', 'telas': [], 'alem': [], 'linhas_fora': []}
    if novos: return {'completa': 'arquivo novo: %s' % ', '.join(novos), 'telas': [], 'alem': [], 'linhas_fora': []}
    if build: return {'completa': 'o build mudou de verdade: %s' % ', '.join(build), 'telas': [], 'alem': [], 'linhas_fora': []}
    T = mapa['telas']; todas = sorted({v['tela'] for v in T.values()})
    quem, fora = set(), []
    for f, ls in linhas.items():
        chave = 'css' if f == 'www/style.css' else None
        nome = f[len('src/'):] if f.startswith('src/') else f
        achou_arq = False
        for v in T.values():
            usadas = set(v.get('css') or []) if chave else set((v.get('js') or {}).get(f) or (v.get('js') or {}).get(nome) or [])
            if usadas: achou_arq = True
            if usadas & set(ls): quem.add(v['tela'])
        if not achou_arq and not chave: return {'completa': 'arquivo fora do mapa: %s' % f, 'telas': [], 'alem': [], 'linhas_fora': []}
        sem = [l for l in ls if not any(l in set(v.get('css') or []) if chave else l in set((v.get('js') or {}).get(f) or (v.get('js') or {}).get(nome) or [])
                                        for v in T.values())]
        fora += ['%s:%d' % (f, l) for l in sem]   # linhas que nenhuma tela roda (código ainda não ligado, comentário): não puxam tela
    alem = sorted(quem - set(pedidas))
    telas = sorted(set(pedidas) | quem | set(SEMPRE))
    if len(set(telas) & set(todas)) >= QUASE_TODAS * len(todas):
        return {'completa': 'as telas somam quase todas (%d de %d)' % (len(set(telas) & set(todas)), len(todas)), 'telas': telas, 'alem': alem, 'linhas_fora': fora}
    return {'completa': None, 'telas': telas, 'alem': alem, 'linhas_fora': fora}
