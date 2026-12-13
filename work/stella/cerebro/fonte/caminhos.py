# STELLA INTELIGENTE · B2 — O MAPA DE CAMINHOS (aprovado no pacote do dono 06/12 21:13; work/esbocos/argus-aprende/PLANO.md).
# O CAMINHO até uma tela é calculado pelo CÓDIGO, não pelo cérebro (dono 21:03: "não faz sentido ele ficar mais burro" sem o Groq):
# o cérebro só precisa entender "ele quer Despesas"; os passos vêm dos RETRATOS APROVADOS (o caminho que o Argus já usa para abrir
# cada tela na conferência) — fato, nada inventado. Vale para qualquer robô da Stella que tenha mãos.
import os, re, json, glob
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa

ABAS = ['Início', 'Vender', 'Peças', 'Dinheiro', 'Ajustes']
RETRATOS = os.path.join(casa.raiz(), 'work', 'stella', 'robos', 'argus', 'retratos', 'app')


def _n(t): return re.sub(r'\s+', ' ', casa.sem_acento((t or '').lower()).encode('ascii', 'ignore').decode()).strip()   # o sem-acento da casa; e só letras simples (sem ›, ·)


def _passos(js):
    """os passos de um retrato → [('aba', 'Dinheiro'), ('toca', 'Câmbio')…]; None se algum passo não é de dedo (setView interno)."""
    out = []
    for p in js:
        m = re.search(r"aba\((\d)\)", p)
        if m: out.append(('aba', ABAS[int(m.group(1))])); continue
        m = re.search(r'tocaNome\("([^"]+)"', p)
        if m:   # o nome do retrato tem "#" no lugar dos números ("Clientes # cadastrados"): o dedo procura a 1ª parte fixa
            t = json.loads('"%s"' % m.group(1)).replace('#', '|'); out.append(('toca', max((x.strip() for x in t.split('|')), key=len))); continue
        return None
    return out


def mapa(pasta=None):
    """{nome normalizado da tela: {'tela': nome, 'passos': [...]}} — só as telas a que se chega pelo dedo (aba e toque)."""
    M = {}
    for f in sorted(glob.glob(os.path.join(pasta or RETRATOS, '*.json'))):
        try: j = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        ps = _passos(j.get('passos') or [])
        if ps is None: continue
        nome = re.split(r'[›\]]', j.get('tela') or '')[-1].strip() or j.get('tela')
        M.setdefault(_n(nome), {'tela': nome, 'passos': ps})
    return M


VIVO = os.path.join(casa.raiz(), 'work', 'stella', 'robos', 'argus', 'dados', 'mapa_vivo_app.json')   # o ÚNICO endereço do mapa vivo (quem grava: motor/explorador; quem vê a versão: cerebro/ciclo)


def vivo(arq=None):
    """O MAPA VIVO (13/12): o que o próprio app mostrou no passeio da versão (motor/explorador.grava_mapa) → o mesmo formato do mapa
    dos retratos. É ele que vale primeiro: está sempre na versão do app; os retratos ficam de reserva."""
    try: M = json.load(open(arq or VIVO, encoding='utf-8'))
    except (OSError, ValueError): return {}
    out = {}
    for nome, v in (M.get('lugares') or {}).items():
        ps = [('aba', ABAS[p[1]]) if p[0] == 'aba' and isinstance(p[1], int) and p[1] < len(ABAS) else ('toca', p[1]) for p in v.get('passos') or []]
        tela = re.split(r'[›\]|]', nome.split(' | janela:')[0])[-1].strip() or nome
        out.setdefault(_n(tela), {'tela': tela, 'passos': ps, 'tocaveis': v.get('tocaveis') or []})
    return out


def plano(destino, pasta=None):
    """o caminho até a tela pedida ("despesas", "a aba de câmbio") → {'tela', 'passos'} ou None. Primeiro o nome inteiro; depois a
    tela cujo nome aparece no pedido (o mais comprido ganha: "Ajustes do catálogo" antes de "Ajustes")."""
    M = dict(mapa(pasta), **vivo()) if pasta is None else mapa(pasta); d = _n(destino)   # o mapa vivo vale por cima dos retratos
    if d in M: return M[d]
    achados = [k for k in M if re.search(r'\b%s\b' % re.escape(k), d)]
    return M[max(achados, key=len)] if achados else None


def telas(pasta=None): return sorted(v['tela'] for v in (dict(mapa(pasta), **vivo()) if pasta is None else mapa(pasta)).values())
