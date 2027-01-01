"""OS MOTORES que pensam quando a memória não sabe, do mais barato ao mais forte: o Groq, de graça até a cota do dia, e o Claude: o Haiku, o Sonnet e o Opus.
Quem são, quanto custam, e quais servem a cada uso.

As chaves moram só nas variáveis do computador do dono e no cofre da nuvem, nunca no projeto (regra 22). O que ele quiser trocar sem mexer no código
(o modelo, o preço, o dia em que uma chave vence) fica em ~/.argus/escada.json."""
import datetime, json, os

GRATIS, CLAUDE = 'Groq', ('Haiku', 'Sonnet', 'Opus')
TROCADO = os.path.join(os.path.expanduser('~'), '.argus', 'escada.json')
_CLAUDE = {'tipo': 'anthropic', 'url': 'https://api.anthropic.com', 'chave': 'ANTHROPIC_API_KEY'}
PADRAO = {
    'degraus': [
        {'nome': GRATIS, 'tipo': 'openai', 'modelo': 'qwen/qwen3.8-27b',      # o único do Groq que enxerga
         'modelo_texto': 'openai/gpt-oss-120b',                               # sem foto: o que enxerga recusa pedido grande no plano grátis
         'url': 'https://api.groq.com/openai/v1', 'chave': 'GROQ_API_KEY'},
        # o preço de cada milhão de pedaços, do que entra e do que sai: a tabela da Anthropic em 21/12/2026. Pelo plano, quem diz a versão é o Claude Code do PC
        {'nome': 'Haiku', 'modelo': 'claude-haiku-5-5', 'usd_mtok': [0.10, 0.50], **_CLAUDE},
        {'nome': 'Sonnet', 'modelo': 'claude-sonnet-5-6', 'usd_mtok': [2.0, 10.0], **_CLAUDE},
        {'nome': 'Opus', 'modelo': 'claude-opus-5-6', 'usd_mtok': [4.0, 20.0], **_CLAUDE},
    ],
    'certeza_minima': 0.7,
    'vence': {'ANTHROPIC_API_KEY': '2027-12-15', 'ANTHROPIC_RESERVA_API_KEY': '2027-12-03'},
}
ESCREVE, LE = 1.25, 0.10         # a memória rápida do Claude tem preço próprio: escrever nela, e ler dela, sobre o preço do que entra

# QUEM SERVE A CADA USO. Quem precisa de um motor diz o que aquilo É, nunca o nome do motor (dono 11/12)
USO = {'conversa': (GRATIS,),               # quem fala com o dono: o Claude entra por cima (groq_e_claude)
       'dentro': ('Haiku', GRATIS),         # o trabalho de dentro: o resumo do dia, a leitura de um erro. O Groq só com o Claude fora
       'estudo': CLAUDE,                    # nunca o Groq: a cota dele é a dos clientes
       'estudo difícil': CLAUDE[1:]}        # o que o estudo marcou difícil começa um degrau acima
SO_PLANO = ('estudo', 'estudo difícil')     # quanto mais ela estuda, menos se gasta do Claude (dono 18/12): para estudar, nunca os créditos nem a reserva

SEM_PRAZO = float('inf')                    # quem espera a resposta inteira, demore o que demorar (o professor: a Central mostra, e o dono pausa ou cancela)


class Pula(Exception):
    """este motor fica de fora desta vez; o texto diz por quê"""


class SemChave(Pula):
    """não é doença dele: é este computador que não tem a chave"""


def cfg():
    """os motores e os preços de hoje: os daqui, com o que o dono trocou por cima"""
    c = json.loads(json.dumps(PADRAO))
    try: c.update(json.load(open(TROCADO)))
    except Exception: pass
    c['degraus'] = [d for d in c['degraus'] if d['tipo'] in ('openai', 'anthropic')]      # (um motor que esta escada não conhece, guardado no PC de outro tempo)
    return c


def custo(d, uso):
    """quanto custou, em US$. uso = os pedaços: o que entrou, o que saiu, o que escreveu na memória rápida e o que leu dela"""
    entra, sai = d['usd_mtok']; u = tuple(uso) + (0, 0)
    return (u[0] * entra + u[1] * sai + u[2] * entra * ESCREVE + u[3] * entra * LE) / 1e6


def segundos(prazo): return None if prazo == SEM_PRAZO else (prazo or 90)


def avisos(hoje=None):
    """AVISAR O SENHOR, ainda sem ligar: a chave que vence em 15 dias ou menos, ou que já venceu"""
    hoje = hoje or datetime.date.today(); L = []
    for k, dia in cfg().get('vence', {}).items():
        faltam = (datetime.date.fromisoformat(dia) - hoje).days
        if faltam < 0: L.append('a chave %s VENCEU em %s — crie outra (a Stella guia)' % (k, dia))
        elif faltam <= 15: L.append('a chave %s vence em %d dia(s) (%s) — renove antes (a Stella guia)' % (k, faltam, dia))
    return L
