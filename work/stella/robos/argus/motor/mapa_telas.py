# ARGUS · CONFERÊNCIA INTELIGENTE · PARTE 1 — O MAPA (aprovada pelo dono 06/12 20:22; hoje: work/stella/robos/argus — o esboço de 06/12 foi implementado).
# Na completa, para cada tela de retrato aprovado, o Chrome diz LINHA por LINHA o código de src/ que rodou ao abrir a tela (pelos passos
# do retrato) e as linhas do style.css cujas regras ela usa. O mapa só é GRAVADO (dados/mapa_telas_app.json, com o commit): não muda
# selo nem conferência nenhuma — quem usa é a parte 2 (o pedido diz as telas; o mapa confere se o commit mexeu além delas).
# Pela cobertura por BLOCO: uma função que só entra e sai cedo ("não é a minha tela") conta só as linhas até o return.
import os, json, glob, bisect
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = os.path.join(A, 'dados', 'mapa_telas_app.json')


class Fonte:
    """O app.js montado e os arquivos de src/ dentro dele (achados pelo próprio texto: não depende da ordem do build)."""
    def __init__(self, www):
        self.app = open(os.path.join(www, 'app.js'), encoding='utf-8').read()
        self.css = open(os.path.join(www, 'style.css'), encoding='utf-8').read()
        self.u2p = []   # o Chrome conta em UTF-16 (um emoji vale 2): a posição dele → a posição do texto aqui
        for i, ch in enumerate(self.app): self.u2p.extend((i, i) if ord(ch) > 0xFFFF else (i,))
        self.u2p.append(len(self.app))
        src = os.path.join(os.path.dirname(www), 'src'); self.faixas = []
        for f in sorted(glob.glob(os.path.join(src, '**', '*.js'), recursive=True)):
            t = open(f, encoding='utf-8').read(); c = t.strip()
            i = self.app.find(c) if c else -1
            if i < 0: continue
            lead = t[:len(t) - len(t.lstrip())].count('\n')
            nl = [k for k, ch in enumerate(c) if ch == '\n']
            self.faixas.append((i, i + len(c), os.path.relpath(f, os.path.dirname(src)).replace(os.sep, '/'), lead, nl))
        self.faixas.sort(); self._ini = [x[0] for x in self.faixas]
        self._css_nl = [k for k, ch in enumerate(self.css) if ch == '\n']
        self.linhas = [0] + [k + 1 for k, ch in enumerate(self.app) if ch == '\n']   # o começo de cada linha do app.js
    def onde(self, p):
        """(arquivo de src, linha) de uma posição do app.js; None fora de src/."""
        k = bisect.bisect_right(self._ini, p) - 1
        if k < 0: return None
        a, b, nome, lead, nl = self.faixas[k]
        return (nome, lead + bisect.bisect_right(nl, p - a - 1) + 1) if a <= p < b else None
    def linha_de(self, p): return bisect.bisect_right(self.linhas, p) - 1
    def linha_css(self, off): return bisect.bisect_right(self._css_nl, off - 1) + 1


def liga(pg):
    """antes de o app carregar (abrir.abre(antes=…)): cobertura do JS por bloco e o uso das regras de CSS."""
    cdp = pg.context.new_cdp_session(pg); pg._argus_mapa = cdp
    cdp.send('Profiler.enable'); cdp.send('Profiler.startPreciseCoverage', {'callCount': True, 'detailed': True})
    cdp.send('DOM.enable'); cdp.send('CSS.enable'); cdp.send('CSS.startRuleUsageTracking')


def colhe(pg, F):
    """o que rodou até agora (desde a abertura) → {'js': {arquivo: [linhas]}, 'css': [linhas do style.css]}."""
    # todas as faixas de todas as funções, da maior para a menor: a de DENTRO pinta por cima (função nunca chamada, bloco que não
    # rodou = 0). Assim o invólucro do app.js (que roda uma vez e contém tudo) não faz o app inteiro parecer "rodado".
    cdp = pg._argus_mapa; u = F.u2p; fx = []
    for s_ in cdp.send('Profiler.takePreciseCoverage')['result']:
        if not s_['url'].split('?')[0].endswith('/app.js'): continue
        for fn in s_['functions']:
            for x in fn['ranges']: fx.append((u[x['startOffset']], u[x['endOffset']], x['count'] > 0))
    viva = bytearray(len(F.linhas))
    for a, b, v in sorted(fx, key=lambda t: t[0] - t[1]):   # maior primeiro
        i, j = F.linha_de(a), F.linha_de(max(a, b - 1)) + 1
        viva[i:j] = (b'\x01' if v else b'\x00') * (j - i)
    js = {}
    for k in range(len(viva)):
        if viva[k]:
            w = F.onde(F.linhas[k])
            if w: js.setdefault(w[0], set()).add(w[1])
    css = sorted({F.linha_css(x['startOffset']) for x in cdp.send('CSS.stopRuleUsageTracking')['ruleUsage'] if x['used']})
    return {'js': {k: sorted(v) for k, v in sorted(js.items())}, 'css': css}


def da_tela(pw, pl, www, porta=None, navegador=None):
    """o mapa de UMA tela de retrato: abre pelos passos do retrato com a cobertura ligada e colhe."""
    import retrato
    tela = retrato.tela_de(pl); F = Fonte(www)
    b, pg = retrato._abre_tela(pw, tela, retrato.setor(tela)['tema_base'], porta, navegador=navegador, antes=liga)
    try: return colhe(pg, F)
    finally: b.close()


def grava(commit, telas, arq=ARQ):
    """telas = {id do retrato: {'tela', 'js', 'css'}} → o arquivo do mapa (substitui o anterior: vale o da última completa)."""
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    json.dump({'commit': commit, 'telas': telas}, open(arq, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return arq


def le(arq=ARQ):
    try: return json.load(open(arq, encoding='utf-8'))
    except Exception: return None
