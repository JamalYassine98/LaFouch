"""◈ DE QUE BOLSO SAI o que o Claude gasta, no PC e na nuvem, para a conversa, o trabalho e o estudo: uma hierarquia só (dono 13/12).

    1º O PLANO DA SEMANA: o Claude Code com o login do dono. Já está pago, e vem sempre primeiro
    2º OS CRÉDITOS DO MÊS: os que vêm com o plano, pela chave da conta dele
    3º A RESERVA: a que ele compra, na conta da loja. Só numa emergência, com o sim dele
    nenhum dos três: o Claude fica de fora

Para estudar, só o 1º. Quanto há em cada bolso de dinheiro, quem sabe é o livro das cotas (base/cotas.py); do plano, quem diz é o próprio Claude Code: o retrato
que ele manda em cada resposta fica guardado, e decide o próximo pensamento e o próximo trabalho. É a página "QUEM PAGA · de que bolso sai" do circuito."""
import json, os, re, shutil, time
import cotas
from .motores import SemChave

RETRATO = os.path.join(os.path.expanduser('~'), '.stella', 'sessoes', 'plano.json')      # quanto do plano já se usou, e até quando ele está cheio
DESCANSA = 3600                  # s: bateu no limite e não disse a hora da volta
LIMITE = re.compile(r"usage limit|limit reached|hit your (usage )?limit|out of (extra )?usage|weekly limit|limite de uso", re.I)
RESERVA = 'ANTHROPIC_RESERVA_API_KEY'
CHAVES = ('ANTHROPIC_API_KEY', RESERVA, 'ANTHROPIC_AUTH_TOKEN')


def bolso(emergencia=False, so_plano=False):
    """de onde sai o próximo pensamento do Claude → 'plano' · 'mes' · 'reserva' · None: ele fica de fora"""
    if plano_livre(): return 'plano'
    return None if so_plano else cotas.bolso(0, emergencia)


def claude_pode(): return bool(bolso())
def alguem_pode(): return claude_pode() or cotas.pode('groq')      # TODOS FORA? A pergunta espera até isto mudar


# ── as chaves ──────────────────────────────────────────────────────────────────────────────

def _valor(nome): return os.environ.get(nome) or os.environ.get('STELLA_' + nome)      # (dentro do Claude Code ela vem com o outro nome: sem_as_chaves)
def chave_do_mes(): return _valor(CHAVES[0])


def creditos():
    """◇ há créditos do mês, e a chave deles?"""
    return bool(chave_do_mes()) and cotas.bolso(0) == 'mes'


def chave(d, b=None):
    """a chave deste motor, a do bolso que paga"""
    nome = RESERVA if b == 'reserva' and d.get('usd_mtok') else d.get('chave')
    if nome and not _valor(nome): raise SemChave('sem a chave %s neste computador' % nome)
    return _valor(nome) if nome else None


def sem_as_chaves(guarda=False):
    """O PLANO NUNCA GASTA OS CRÉDITOS: o ambiente do Claude Code, sem chave nenhuma. guarda = elas vão com outro nome: a escada, lá dentro, ainda pensa"""
    return {**{k: v for k, v in os.environ.items() if k not in CHAVES}, **({'STELLA_' + k: os.environ[k] for k in CHAVES[:2] if os.environ.get(k)} if guarda else {})}


# ── 1º O PLANO DA SEMANA ─────────────────────────────────────────────────────────────────────────

def claude_bin():
    """onde está o Claude Code nesta máquina (o instalador o põe numa pasta que o plantão pode não ter no caminho). None = não está"""
    return os.environ.get('STELLA_CLAUDE') or shutil.which('claude') or next((c for c in map(os.path.expanduser, ('~/.local/bin/claude', '~/.claude/local/claude')) if os.access(c, os.X_OK)), None)


def tem_login(): return bool(os.environ.get('CLAUDE_CODE_OAUTH_TOKEN')) or os.path.isfile(os.path.expanduser('~/.claude/.credentials.json'))


def plano_livre():
    """◇ o plano está livre? Há o Claude Code, há o login, e a semana não está cheia"""
    return bool(claude_bin()) and tem_login() and not plano_cheio()


def plano_cheio():
    try: return time.time() < float(json.load(open(RETRATO, encoding='utf-8')).get('cheio_ate') or 0)
    except (OSError, ValueError): return False


def le_retrato(saida):
    """o que o Claude Code disse do plano: quanto se usou da semana e das cinco horas, e até quando está cheio (0 = não está). {} = não disse; a última vez é a que vale"""
    r = {}
    for l in (saida or '').splitlines():
        if '"rate_limit_event"' not in l: continue
        try: r = json.loads(l).get('rate_limit_info') or r
        except ValueError: pass
    if not r: return {}
    janelas = r.get('unifiedWindows') or {}; usou = lambda j: (janelas.get(j) or {}).get('utilization')
    cheias = [j for j in janelas.values() if isinstance(j, dict) and j.get('status') == 'rejected'] or ([r] if r.get('status') == 'rejected' else [])
    return {'em': time.time(), 'semana': usou('seven_day'), 'cinco_horas': usou('five_hour'), 'estado': r.get('status'), 'cheio_ate': max([float(j.get('resetsAt') or 0) for j in cheias] or [0])}


def anota_plano(saida, fim=None, conta='plano'):
    """guarda o retrato que veio nesta saída. conta = de onde ela saiu: só a do plano diz que ele bateu no limite → o retrato ({} = não veio nenhum)"""
    r = le_retrato(saida)
    if conta == 'plano' and bateu_limite(fim or {}, saida, r) and not r.get('cheio_ate'): r = {**(r or {'em': time.time(), 'estado': 'rejected'}), 'cheio_ate': time.time() + DESCANSA}
    if r: os.makedirs(os.path.dirname(RETRATO), exist_ok=True); json.dump(r, open(RETRATO, 'w'))
    return r


def bateu_limite(fim, saida='', retrato=None):
    """ele parou porque o plano bateu no limite? Pelo retrato; sem ele, pela frase com que parou (fim = a linha em que acabou)"""
    if (le_retrato(saida) if retrato is None else retrato).get('cheio_ate'): return True
    return bool((fim.get('is_error') or not fim) and LIMITE.search(str(fim.get('result') or '') + ' ' + (saida or '')[-3000:]))
