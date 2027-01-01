"""▤ O PLACAR DA ESCADA: o que cada motor já mostrou que dá conta, em cada tipo de pergunta. Mora no placar da escola (escola/placar.py, as linhas da 'escada'), e quem
ensina são três: as subidas (o de baixo não bastou), as conferências (o de cima confere uma amostra do que o de baixo resolveu) e o “bom” ou “errado” do dono.
Num trabalho do PC, quem ensina é a conferência da parte de cada olho, e a do Argus: é por elas que se escolhe o motor do próximo (rota.modelo_sessao).

    {tipo, ok}                       o Groq respondeu com certeza, e foi conferido: estava certo?
    {tipo, degrau, subiu}            este motor bastou, ou foi preciso subir?
    {tipo, degrau, subiu, auditado}  ele bastou, e foi conferido pelo de cima: estava certo?"""
import casa
from .motores import CLAUDE, GRATIS

MINIMO = 10                      # menos conferências que isto não provam nada
ACERTO = 0.80                    # o Groq abaixo disto, num tipo: o Claude confere sempre
FIRME = 0.90                     # o de baixo deu conta tantas vezes: o trabalho começa nele
PALPITE = {'simples': {'Groq': 0.9, 'Haiku': 0.95, 'Sonnet': 0.98, 'Opus': 1.0}, 'normal': {'Groq': 0.75, 'Haiku': 0.85, 'Sonnet': 0.95, 'Opus': 1.0},      # antes de viver: a chance de cada um, pelo peso
           'pesado': {'Groq': 0.3, 'Haiku': 0.55, 'Sonnet': 0.9, 'Opus': 1.0}, 'muito': {'Groq': 0.1, 'Haiku': 0.2, 'Sonnet': 0.45, 'Opus': 1.0}}
VALE = 5                         # o palpite pesa como cinco vezes vividas


def _placar(): import placar; return placar
def _linhas(tipo): return [x for x in _placar().linhas('escada') if x.get('tipo') == tipo] if tipo else []
def _anota(tipo, **linha): _placar().anota('escada', 'stella', {'tipo': tipo or 'outro', **linha})


def costuma_errar(tipo):
    """◇ o Groq costuma errar nisto, mesmo com certeza? (mais de 1 em 5)"""
    L = [x for x in _linhas(tipo) if 'subiu' not in x]
    return len(L) >= MINIMO and sum(bool(x.get('ok')) for x in L) / len(L) < ACERTO


def viveu(tipo, motor):
    """o que este motor já viveu neste tipo → ((quantas vezes tentou, em quantas bastou), (quantas foram conferidas, quantas estavam certas))"""
    L = [x for x in _linhas(tipo) if 'subiu' in x and x.get('degrau') == motor]; conta = lambda V: (len(V), sum(not x['subiu'] for x in V))
    return conta([x for x in L if not x.get('auditado')]), conta([x for x in L if x.get('auditado')])


def chance(motor, peso, tipo=None):
    """a chance de este motor resolver: a de bastar × a de estar certo quando basta. O palpite do peso, corrigido pelo que se viveu neste tipo"""
    (vezes, bastou_), (conferidas, certas) = viveu(tipo, motor); palpite = PALPITE.get(peso, PALPITE['normal']).get(motor, 1.0)
    return (palpite * VALE + bastou_) / (VALE + vezes) * (VALE + certas) / (VALE + conferidas)


def firme(motor, tipo):
    """ele já mostrou, muitas vezes, que dá conta deste tipo?"""
    (vezes, bastou_), (conferidas, certas) = viveu(tipo, motor); n = vezes + conferidas
    return n >= MINIMO and (bastou_ + certas) / n >= FIRME


# ── quem ensina ───────────────────────────────────────────────────────────────────────────────

def bastou(tipo, motor, sim): _anota(tipo, degrau=motor, subiu=not sim)
def groq_conferido(tipo, certo): _anota(tipo, ok=bool(certo))
def conferido(tipo, motor, certo, por): _anota(tipo, degrau=motor, subiu=not certo, auditado=True, por=por)


def anota_dono(motor, tipo, bom):
    """A ESCADA APRENDE TAMBÉM com o “bom” e o “errado” do dono: ele é o conferente de cima"""
    if motor == GRATIS: _anota(tipo, ok=bool(bom), por='dono')
    elif motor in CLAUDE: conferido(tipo, motor, bom, 'dono')


def tipo_do_trabalho(quem, peso):
    """o tipo de um trabalho: de quem é, e o peso. Os oito olhos são iguais: o que um mostrou vale para todos (o número é só a câmera dele)"""
    quem = str(quem or 'argus').upper(); return 'olho:%s:%s' % ((casa.OLHO if quem in casa.OLHOS_TODOS else quem).lower(), peso)


def tipo_dificil(peso): return 'peso:%s' % peso                                                     # o tipo de uma pergunta difícil: o Groq dá conta dela?


def anota_olho(olho, peso, motor, passou):
    """a conferência do trabalho de um olho, ou do Argus: passou = este motor deu conta"""
    bastou(tipo_do_trabalho(olho, peso), str(motor or '').capitalize(), passou)

