"""O CAMINHO ATÉ CADA TELA DO APP, calculado pelo código, sem motor nenhum: quem fala só precisa dizer “Despesas”. O MAPA VIVO vem primeiro: o que o próprio app mostrou no passeio
da última versão (motor/explorador). De reserva, os passos dos retratos aprovados. Ninguém inventa um caminho."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re

ABAS = ['Início', 'Vender', 'Peças', 'Dinheiro', 'Ajustes']
RETRATOS = casa.robo('argus', 'retratos', 'app')
NOMES = casa.escola('intelecto', 'nomes-da-casa.jsonl')      # os outros jeitos de chamar cada tela: a mesma matéria da escola
VIVO = ('stellaAprendizado', 'mapa')      # onde o mapa vivo mora, na casa dela: uma linha diz a versão; as outras, um lugar cada uma {nome, passos, tocaveis}


def _n(t):
    """um nome, para comparar: sem acento, em letras pequenas e simples"""
    return re.sub(r'\s+', ' ', casa.sem_acento((t or '').lower()).encode('ascii', 'ignore').decode()).strip()


def plano(destino):
    """→ {'tela', 'passos': [('aba', o nome) · ('toca', o nome)]}, ou None. Vale o nome inteiro; depois, a tela cujo nome aparece no pedido; por último, outro jeito de chamá-la
    (“configurações” é Ajustes). De dois que servem, o nome mais comprido"""
    M = _todas(); d = _n(destino); dito = lambda L: [k for k in L if k and re.search(r'\b%s\b' % re.escape(k), d)]
    if d in M: return M[d]
    if dito(M): return M[max(dito(M), key=len)]
    J = jeitos(); L = [j for j in dito(J) if _n(J[j]) in M]
    return M[_n(J[max(L, key=len)])] if L else None


def telas(): return sorted(v['tela'] for v in _todas().values())
def _todas(): return dict(mapa(), **vivo())


def jeitos():
    """{o jeito de chamar: o nome da tela}"""
    J = {}
    try:
        for l in open(NOMES, encoding='utf-8'):
            x = json.loads(l)
            for j in [j for L in (x.get('jeitos') or {}).values() for j in L] if x.get('tipo') == 'tela' else (): J.setdefault(_n(j), x['nome'])
    except (OSError, ValueError): pass
    return J


# ── o mapa vivo ───────────────────────────────────────────────────────────────────────────────

def vivo():
    """o que o app mostrou → {o nome, para comparar: {'tela', 'passos', 'tocaveis'}}"""
    try: L = _linhas()
    except Exception: return {}
    M = {}
    for v in L[1:]:
        nome = v.get('nome') or ''; tela = re.split(r'[›\]|]', nome.split(' | janela:')[0])[-1].strip() or nome
        passos = [('aba', ABAS[p[1]]) if p[0] == 'aba' and isinstance(p[1], int) and p[1] < len(ABAS) else ('toca', p[1]) for p in v.get('passos') or []]
        if nome: M.setdefault(_n(tela), {'tela': tela, 'passos': passos, 'tocaveis': v.get('tocaveis') or []})
    return M


def versao_viva():
    """a versão do app em que ele foi feito; None = ainda não há mapa"""
    L = _linhas(); return str(L[0]['versao']) if L and L[0].get('versao') else None


def grava_vivo(versao, lugares, feito=''):
    """lugares = {o nome: {'passos', 'tocaveis'}}"""
    import guarda
    guarda.grava(*VIVO, _copia(), [{'versao': str(versao), 'feito': feito}] + [{'nome': n, 'passos': v['passos'], 'tocaveis': v.get('tocaveis') or []} for n, v in lugares.items()])


def _copia(): return casa.caixa('aprendizado', 'mapa.jsonl')      # a desta máquina
def _linhas(): import guarda; return [x for x in guarda.le(*VIVO, _copia()) if isinstance(x, dict)]


# ── os retratos ───────────────────────────────────────────────────────────────────────────────

def mapa():
    """as telas dos retratos a que se chega só com o dedo → {o nome, para comparar: {'tela', 'passos'}}"""
    M = {}
    for f in sorted(glob.glob(os.path.join(RETRATOS, '*.json'))):
        try: j = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        passos = _com_o_dedo(j.get('passos') or []); nome = re.split(r'[›\]]', j.get('tela') or '')[-1].strip() or j.get('tela')
        if passos is not None: M.setdefault(_n(nome), {'tela': nome, 'passos': passos})
    return M


def _com_o_dedo(js):
    """os passos do retrato, como gestos; None = algum não é do dedo. O retrato escreve “#” no lugar dos números (“Clientes # cadastrados”): o dedo procura o pedaço fixo mais comprido"""
    L = []
    for p in js:
        aba, toca = re.search(r'aba\((\d)\)', p), re.search(r'tocaNome\("([^"]+)"', p)
        if aba: L.append(('aba', ABAS[int(aba.group(1))]))
        elif toca: L.append(('toca', max((x.strip() for x in json.loads('"%s"' % toca.group(1)).replace('#', '|').split('|')), key=len)))
        else: return None
    return L
