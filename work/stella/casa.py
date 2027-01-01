"""⌂ A CASA DA STELLA: onde mora cada coisa, e quem é da casa. Ninguém mais guarda um endereço, nem uma lista de quem é quem: todos perguntam aqui. Mudou
algo de lugar? Muda uma linha aqui.

Cada arquivo chega até ela com UMA linha, sempre igual, que sobe a partir de onde ele está até achar o projeto (nunca conta pastas):
    import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
e daí em diante alcança todos os cômodos pelo nome (import aprende, import escada…). O único endereço fixo do projeto é o dela mesma: work/stella/casa.py.
Fora do projeto (o escudinho, no Windows, leva uma cópia dela) só valem os endereços do PC. É a página "AS CASAS" do circuito.

    python casa.py pc_central → para quem não é Python (o instalador) perguntar"""
import os, subprocess, sys, time

NASCEU = time.time()             # quando este corpo ficou de pé: todo programa abre a casa primeiro


# ── ⬢ O PROJETO ─────────────────────────────────────────────────────────────────────────────────

LUGAR = {'stella': ('work', 'stella'), 'kit': ('work', 'kit'), 'esbocos': ('work', 'esbocos'), **{c: ('work', 'stella', c) for c in ('base', 'central', 'memoria', 'cerebro', 'escola', 'robos', 'ferramentas', 'provas')}}


def _sobe(d):
    while not os.path.isfile(os.path.join(d, 'work', 'stella', 'casa.py')):
        cima = os.path.dirname(d)
        if cima == d: return None
        d = cima
    return d


_RAIZ = _sobe(os.path.dirname(os.path.abspath(__file__)))


def raiz():
    if _RAIZ is None: raise RuntimeError('esta cópia da casa está fora do projeto: só os endereços do PC (pc_*) valem aqui')
    return _RAIZ


def _l(comodo, *m): return os.path.join(raiz(), *LUGAR[comodo], *m)
def stella(*m): return _l('stella', *m)
def base(*m): return _l('base', *m)                 # o que o sistema todo usa: o crachá, a guarda da memória, as cotas
def central(*m): return _l('central', *m)           # o PC: o plantão, a ponte, a conversa, a cabeça
def memoria(*m): return _l('memoria', *m)
def cerebro(*m): return _l('cerebro', *m)
def maos(*m): return _l('cerebro', 'maos', *m)      # o corpo
def escola(*m): return _l('escola', *m)
def provas(*m): return _l('provas', *m)
def ferramenta(nome, *m): return _l('ferramentas', nome, *m)
def kit(*m): return _l('kit', *m)                   # o simulador que o Argus usa para abrir o app
def esbocos(*m): return _l('esbocos', *m)


def robo(nome, *m):
    if nome not in ROBOS: raise KeyError('robô desconhecido: %s (a casa conhece: %s)' % (nome, ', '.join(ROBOS)))
    return _l('robos', nome, *m)


def robo_voz(nome, *m): return robo(nome, 'voz', *m)          # o timbre aprovado dele


def ref(pasta=None):
    """o código que esta cópia RODA, para o git: o PC troca as peças pelas do main e a HEAD dele fica parada. Numa cópia sem o main: a HEAD"""
    try: tem = subprocess.run(['git', '-C', pasta or raiz(), 'rev-parse', '--verify', '-q', 'origin/main'], capture_output=True, timeout=10).returncode == 0
    except (OSError, subprocess.SubprocessError): tem = False
    return 'origin/main' if tem else 'HEAD'


# ── ☺ QUEM É DA CASA ──────────────────────────────────────────────────────────────────────────────

ROBOS = ('argus', 'semp', 'titan', 'elia', 'lulinet', 'laulinet')       # uma Stella, e um de cada. Nos campos guardados eles são o robo, o oficio ou a area: a lista é esta
STELLA = 'stella'                                                       # ela mesma, na conversa: é dela que os robôs nascem
TODOS = 'todos'                                                         # o que vale para todos eles
SESSAO = 'CLAUDINHO'                                                    # a sessão do Claude de fora: entra na mesa com a chave dela, e não recebe trabalho do Argus
OLHO = 'OLHO'                                                           # a ferramenta do Argus (.claude/agents/olho.md): até oito ao mesmo tempo, iguais, sem nome e sem ofício (dono 28/12)
OLHOS_TODOS = tuple('%s%d' % (OLHO, i) for i in range(1, 9))            # as oito câmeras, na ordem do app: o número só diz qual é qual
DO_ARGUS = OLHOS_TODOS[0]                                               # o que o próprio Argus faz no app acontece na primeira; as outras são das partes que ele reparte
SALA = OLHOS_TODOS + (SESSAO,) + tuple(r.upper() for r in ROBOS)        # quem a porta da sala aceita (daqui saem as regras da nuvem: tools/regras-teste.py)
CONVERSAM = ('argus', 'elia')                                           # os que já nasceram para a conversa: cada um entra aqui quando nascer
CORPOS = {'argus': 'vigia'}                                             # quem tem corpo no app → o módulo dele
SO_DO_DONO = ('elia',)                                                  # só responde ao dono; o que ele lhe diz é pessoal: não vira estudo nem exemplo, e os outros não leem
# PARA QUEM: quem fala só recebe da memória o que foi escrito para ele, ou para todos (dono 18/12). O que não diz para quem é do dono. Quem não se sabe quem é
# recebe a parte do cliente, a menor: ninguém vira dono por esquecimento
VE = {'dono': ('dono', TODOS, None, ''), 'cliente': ('cliente', TODOS)}


def ve(quem): return VE.get(quem, VE['cliente'])


def mesa(quem):
    """QUEM ESTÁ NA MESA DA CONVERSA: os que já conversam, na ordem de S.T.E.L.L.A, e ela por último, que é quem conduz. Os que são só do dono só estão para
    ele, e depois dos outros: quando ele fala com vários, o primeiro é quem faz, e eles não têm as ferramentas"""
    return tuple(sorted((r for r in ROBOS[1:] + ROBOS[:1] if r in CONVERSAM and (quem == 'dono' or r not in SO_DO_DONO)), key=lambda r: r in SO_DO_DONO)) + (STELLA,)


def oficios(): return ROBOS + (STELLA, TODOS)                                       # de quem pode ser um saber, um estudo ou um plano
def donos(quem): return ((quem,) if isinstance(quem, str) else tuple(quem)) + (TODOS,)      # o saber que vale para quem responde (um, ou uma mesa inteira): o dele, e o de todos
def ensinam(): return tuple(r for r in CONVERSAM if r not in SO_DO_DONO)             # as conversas que viram ensino
def quem_le(oficio): return ROBOS[0] if oficio == TODOS else oficio                  # quem lê, na escola, a frase de uma situação deste ofício


def numa_linha(t, n):
    """o texto numa linha só, com um espaço entre as palavras, e no máximo n letras"""
    return ' '.join(str(t or '').split())[:n]


def sem_acento(t):
    """"Esboço" → "Esboco": como se compara o que o dono disse com um nome"""
    import unicodedata; t = str(t or '')
    return t if t.isascii() else ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')


def olho(nome): return sem_acento(nome).strip().upper()                              # um nome, como foi dito ou escrito → o de dentro ("Claudinho" → CLAUDINHO)


def o_a(nome):
    """como se diz o nome numa frase: "o Argus", "a Stella"; um olho não tem nome"""
    n = str(nome or '').lower(); return ('o ' if n in ('argus', 'semp', 'titan') else 'a ') + n.capitalize() if n in ROBOS + (STELLA,) else 'um olho do Argus'


# ── ☁ A NUVEM ───────────────────────────────────────────────────────────────────────────────────

CASA_NUVEM = 'lafouch-stella'                       # a casa dela: a memória, o livro das cotas, o cofre das chaves, e a máquina que atende quando o PC está desligado
ESCRITORIO = 'lafouch-teste'                        # o laboratório: a conversa com o app, a presença e a Central
CHAVE_PUBLICA = {'lafouch-teste': 'AIzaSyDifvgzljzelUrabP903Z0F1m9m6snC_kU', 'lafouch-stella': 'AIzaSyDaLXRxY1Nxm8o8quH0mXG-kQvDsqeX24E'}      # as públicas, as mesmas que o app mostra a qualquer um
PACOTE = 100000                                     # quanto cabe numa resposta (firestore.rules: pacote()): só proteção; ninguém corta uma fala para caber (dono 21/12)
BALAO = 1500                                        # quanto de uma fala volta para quem a relê


def conta(onde): return '%s@%s.iam.gserviceaccount.com' % ({'pc': 'stella-pc', 'nuvem': 'stella-casa'}[onde], CASA_NUVEM)      # o crachá de cada máquina: contas sem chave
def porta_passe(projeto): return 'https://southamerica-east1-%s.cloudfunctions.net/stellaPasse' % projeto
def firestore(projeto): return 'https://firestore.googleapis.com/v1/projects/%s/databases/(default)/documents' % projeto
def canal_vivo(projeto): return 'https://%s-default-rtdb.firebaseio.com' % projeto


# ── ▣ O PC DO DONO ────────────────────────────────────────────────────────────────────────────────

LAFOUCH_WIN, LAFOUCH_WSL = 'D:\\LaFouch', '/mnt/d/LaFouch'         # a pasta dele, vista do Windows e do Ubuntu: o projeto, os apks, as chaves, os backups, e a Stella
PC_WIN, PC_WSL = LAFOUCH_WIN + '\\Stella', LAFOUCH_WSL + '/Stella'
MATERIAS = ('intelecto', 'voz')                                    # as da escola: cada uma com a pasta e o python dela


def pc_lafouch(*m): return os.path.join(os.environ.get('LF_PC') or (LAFOUCH_WIN if os.name == 'nt' else LAFOUCH_WSL), *m)
def pc_raiz(): return os.environ.get('STELLA_PC') or (PC_WIN if os.name == 'nt' else PC_WSL)
def pc_central(*m): return os.path.join(pc_raiz(), 'central', *m)                    # A CAIXA: os pedidos, a conversa, a memória, o estado
def pc_cerebro(*m): return os.path.join(pc_raiz(), 'cerebro', *m)                    # o que ela usa para pensar, e é grande demais para o projeto
def pc_escola(*m, materia='voz'): return os.path.join((os.environ.get('ESTUDO_DADOS') if materia == 'voz' else None) or os.path.join(pc_raiz(), 'escola', materia), *m)     # o material e as provas
def pc_ferramenta(nome, *m): return os.path.join(pc_raiz(), 'ferramentas', nome, *m)
def pc_aprendizado_voz(*m): return pc_ferramenta('voz', 'aprendizado', *m)           # o que o dono corrigiu na voz


PC_PYTHON310 = '/mnt/c/Users/jamal/AppData/Local/Programs/Python/Python310/python.exe'           # o que monta o python de uma ferramenta (no_windows.venv)
PC_VOZ_PYTHON = '/mnt/d/Backup LaFouch Voices/LaFouch-voz/venv-voz/Scripts/python.exe'           # o das vozes: o ouvido e os fonemas, na placa de vídeo
PC_MODELOS = 'D:\\huggingface'                                                                    # os modelos abertos já baixados
ESPEAK_WIN = r'D:\Dev\eSpeak NG\eSpeak NG'


def pc_espeak(): return {'PHONEMIZER_ESPEAK_LIBRARY': ESPEAK_WIN + r'\libespeak-ng.dll', 'PHONEMIZER_ESPEAK_DATA_PATH': ESPEAK_WIN + r'\espeak-ng-data'}      # o que o python das vozes precisa para achá-lo


# ── ONDE ESTE CORPO ESTÁ ────────────────────────────────────────────────────────────────────────────

def na_nuvem():
    """no PC, ou na nuvem, com o PC desligado? A marca é posta por quem nasce lá, e nunca aqui: a máquina que atende a conversa (central/nuvem/mesa.py:
    STELLA_TRABALHO, a pasta dela) e a que faz um trabalho do Claudinho (trabalho_na_nuvem.py: STELLA_ONDE)"""
    return bool(os.environ.get('STELLA_TRABALHO') or os.environ.get('STELLA_ONDE') == 'nuvem')


def caixa(*m): return os.path.join(os.environ.get('STELLA_TRABALHO') or pc_central(), *m)         # a caixa DESTE corpo: a memória, a conversa e os pedidos dele


def fuso(z=None):
    """A HORA É A DO DONO, onde ele estiver: o celular dele diz o fuso em cada conversa, e a máquina inteira passa a falar nele. Guarda-se sempre em UTC: só muda
    o que se mostra. z = 'America/Asuncion'; vazio, ou desconhecido: não muda. → o que está valendo ('' = o relógio da máquina)"""
    if z and os.environ.get('TZ') != z:
        try: import zoneinfo; zoneinfo.ZoneInfo(z); os.environ['TZ'] = z; time.tzset()
        except Exception: pass
    return os.environ.get('TZ', '')


# QUEM CHEGA À CASA ALCANÇA TODOS OS CÔMODOS. Vão para o fim da busca: nunca passam na frente do que cada um pôs na dele. Ficam de fora os que repetem nomes (a voz
# e o setor do site têm a "porta", o "estudo" e o "aprende" deles): quem precisa desses os chama pelo endereço
if _RAIZ: sys.path.extend(c for c in (base(), central(), central('cabeca'), memoria(), cerebro(), maos(), escola(), robo('argus', 'fiscal'), robo('argus', 'motor'), robo('argus', 'setor_app'), kit()) if c not in sys.path)

if __name__ == '__main__': print(globals()[sys.argv[1]](*sys.argv[2:]))
