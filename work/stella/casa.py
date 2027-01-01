"""A CASA DA STELLA — a agenda de endereços (dono 05/12 09:15: "que coisa LINDA").
O único lugar que sabe onde mora cada coisa, no projeto e no PC. Ninguém mais guarda endereço: todos perguntam aqui.
Mudar algo de lugar = mudar uma linha AQUI (regra 12c: um lugar só, vale para tudo).
A raiz do projeto é achada SUBINDO a partir deste arquivo até achar a pasta que tem work/stella/casa.py — nunca contando pastas.
Como os outros arquivos chegam até aqui — UMA linha, sempre igual, que sobe até achar a casa (nunca conta pastas):
    import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
O único endereço fixo do projeto é o da própria casa: work/stella/casa.py."""
import os, threading, time

# O PLANTÃO DORME ATÉ UM AVISO (dono 21/12 18:59: "Tire tudo. Precisa ser por lógica"; 19:28 "Pode continuar"): no processo do PC (o plantão, com a
# ponte dentro), quem deixa trabalho para ele — um pedido na caixa, o aviso do main, um controle do dono — ou vê um processo dele acabar ou
# dizer algo acende este aviso; o laço do plantão dorme até ele (central/plantao.py), no lugar de olhar de 3 em 3 s. Um lugar só.
PLANTAO = threading.Event()
FEITO = threading.Condition()   # o plantão terminou um pedido da caixa: quem espera o resultado dele acorda (banco_da_voz.no_estudio)


NASCEU = time.time()   # quando ESTE corpo ficou de pé: a casa é a primeira que todo processo abre (saude.quem_sou diz)


def acorda():
    """há trabalho para o plantão: ele acorda já (no mesmo processo)."""
    PLANTAO.set()


def acorda_quando_sair(proc):
    """o processo que o plantão ligou acabou → o plantão acorda (sem ficar perguntando se ele ainda está vivo). Devolve o processo."""
    threading.Thread(target=lambda: (proc.wait(), PLANTAO.set()), daemon=True).start(); return proc

def _sobe(de):
    d = os.path.abspath(de)
    while True:
        if os.path.isfile(os.path.join(d, 'work', 'stella', 'casa.py')): return d
        cima = os.path.dirname(d)
        if cima == d: raise RuntimeError('não achei a raiz do projeto (work/stella/casa.py) subindo de %s' % de)
        d = cima

try: _RAIZ = _sobe(os.path.dirname(os.path.abspath(__file__)))
except RuntimeError: _RAIZ = None   # fora do projeto (o escudinho instalado no Windows leva esta casa junto): só os endereços do PC valem

# ── o PROJETO ── (as únicas linhas que dizem onde mora cada coisa)
LUGAR = {
    'stella':    ('work', 'stella'),
    'central':   ('work', 'stella', 'central'),
    'memoria':   ('work', 'stella', 'memoria'),
    'escola':    ('work', 'stella', 'escola'),     # a escola da Stella: forma as ferramentas (o placar, os exercícios, a medida; dono 13/12)
    'provas':    ('work', 'stella', 'provas'),
    'ferramentas': ('work', 'stella', 'ferramentas'),
    'robos':     ('work', 'stella', 'robos'),
    'cerebro':   ('work', 'stella', 'cerebro'),    # o cérebro da Stella: a escada de IA (um cérebro só para os seis — dono 05/12 14:33)
    'base':      ('work', 'stella', 'base'),       # A BASE COMUM do cérebro (dono 13/12 16:1x, o circuito): o que o sistema todo usa — a porta da nuvem (guarda), as cotas
    'esbocos':   ('work', 'esbocos'),
    'kit':       ('work', 'kit'),
    'obsoletos': ('work', 'obsoletos'),
}
ROBOS = ('argus', 'semp', 'titan', 'elia', 'lulinet', 'laulinet')   # UMA Stella, UM de cada (dono 07/12 05:07) — a lista única; todo o resto lê daqui
# A DIVISÃO, ESCRITA UMA VEZ (dono 11/12 13:26: "não da para reaproveitar essa mesma divisão?"; 13:34: "tomar cuidado com os nomes para não
# gerar duplicadas do que já existe"). É a mesma coisa com quatro nomes no código — `robo` (nas lições), `oficio` (nas fichas e nos
# planos), `area` (no estudo) e o escritório (a tela) —; os NOMES dos campos guardados não mudam, mas a LISTA do que vale é esta, e só esta.
# OS 8 OLHOS, NUM LUGAR SÓ DA CASA — SEM NOME E SEM OFÍCIO (dono 28/12 23:22–23:32: tirar os nomes de todos os olhos e dar a flexibilidade de até
# oito; o que se vê é só "Argus"): oito olhos IGUAIS, ferramentas do Argus — o que está livre pega o trabalho, e cada um trabalha no CÔMODO dele
# dentro do app do dono, com o ponteiro dele (cerebro/maos/aparelho.py). O nome de dentro (OLHO1…OLHO8) só diz QUAL câmera é qual (as regras da
# nuvem, a sala do app: SA_NOMES, src/89a-sala-argus.js — a mesma lista, na mesma ordem). De 15 a 28/12 cada olho tinha nome e função: work/obsoletos.
# A LISTA EXISTE UMA VEZ (16/12; dono 15/12: "cada coisa existe uma vez só"): quem precisa dos olhos lê DAQUI — as regras da nuvem e a
# lista da porta da sala são GERADAS por tools/regras-teste.py (functions/nomes.json; a trava: --conferir, que a prova da nuvem roda).
OLHO = 'OLHO'   # a ficha única (.claude/agents/olho.md): o Argus chama "olho", até 8 ao mesmo tempo, e dá a cada um a cadeira dele
OLHOS_TODOS = tuple('%s%d' % (OLHO, i) for i in range(1, 9))   # os 8, na ordem do escritório (as câmeras)
# A CADEIRA DO PRÓPRIO ARGUS (dono 29/12 01:12: o Claude é o Argus com um motor mais potente e usa as mesmas coisas — o olho é só a ferramenta, a
# câmera com o ponteiro): o que o Argus faz no app, pense por ele o motor dele ou o Claude, acontece na 1ª câmera; as outras sete são das partes
# que a sessão dele reparte. O Argus não tem mais um corpo fora das câmeras.
DO_ARGUS = OLHOS_TODOS[0]
def sem_acento(t):
    """o texto sem acento ("Esboço" → "Esboco", "día" → "dia"): a regra de comparar o que o dono disse com um nome, num lugar só."""
    import unicodedata; t = str(t or '')
    return t if t.isascii() else ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')   # sem acento nenhum: já é ele (25/12: a memória lê milhões de palavras, quase todas assim)
SESSAO = 'CLAUDINHO'   # A SESSÃO DO CLAUDE DE FORA (dono 15/12 03:58: a sessão de fora não é um olho do Argus; o desenho de 12/12: a
# mesa = o Argus + os 8 olhos sem chave + UMA sessão, a única com crachá): entra na mesa com a chave dela e senta na cadeira DELA — o nome
# é do dono ("Claudinho"). Não é olho: não entra em OLHOS_TODOS, não recebe trabalho do Argus nem roda no PC.
SALA = OLHOS_TODOS + (SESSAO,) + tuple(r.upper() for r in ROBOS)   # quem a porta da sala aceita: os olhos (cada um com o cômodo dele), a sessão de fora e os seis robôs
def olho(nome):
    """um nome como foi dito ou escrito ("Claudinho", "claudinho", "ARGUS") → o de dentro (CLAUDINHO, ARGUS). UM lugar só: sem acento e em
    maiúsculas."""
    return sem_acento(nome).strip().upper()
def fuso(z=None):
    """O FUSO DO DONO (dono 12/12 10:09: "teria que considerar o próprio fuso horário do local onde estou, então se algum dia eu viajo, ele
    acompanha"): quem sabe onde o dono está é o CELULAR dele — o app manda o fuso em cada conversa (dados.fuso) e a memória guarda o último
    (memoria/conversa.py). Aqui, um lugar só: esta máquina inteira passa a falar na hora dele (TZ + tzset: todo time.strftime/localtime
    segue), na nuvem e no PC. Guardar continua em UTC (o 'em' das falas); só o que se MOSTRA muda. z = um fuso IANA ('America/Asuncion');
    vazio ou desconhecido = não muda. Devolve o fuso em uso ('' = o relógio da máquina)."""
    import time
    if z and os.environ.get('TZ') != z:
        try:
            import zoneinfo; zoneinfo.ZoneInfo(z)
            os.environ['TZ'] = z; time.tzset()
        except Exception: pass
    return os.environ.get('TZ', '')
CORPOS = {'argus': 'vigia'}   # QUEM TEM CORPO (12/12: estava em dois lugares — lugar.CORPOS e ponte_stella.CORPO): robô → o módulo do corpo
                              # (em central/: abre_sala, vigia, SEM_PC), o mesmo no PC e na nuvem. Só isto: as mãos, a sala, a presença e a voz do banco
# QUEM CONVERSA (25/12, a Elia nasce): até aqui era "quem tem corpo" (CORPOS), e ela conversa sem ter mãos. Cada robô entra aqui quando nascer.
CONVERSAM = ('argus', 'elia')
# E QUEM É SÓ DO DONO: só responde a ele (para outra pessoa não aparece nem como opção), não tem mãos nem as ferramentas da loja, e o que ele lhe diz é
# pessoal — não vira estudo, aula, exemplo nem jeito de dizer, e não vai ao fio dos outros robôs (a Elia).
SO_DO_DONO = ('elia',)
def ensinam():
    """os robôs cujas conversas ensinam a memória (os casos vividos: aprende.casos, o ensaio da folha) — todos os que conversam, menos quem é só do dono"""
    return tuple(r for r in CONVERSAM if r not in SO_DO_DONO)
TODOS = 'todos'                                                           # o que vale para os seis (a base, a parte comum)
# PARA QUEM, num lugar só (dono 12/12, falas 329 e visita; CORRIGIDA 18/12: "quando eu disse que podiam usar tudo, me referia às ferramentas…
# não às limitações que se dão aos clientes" · "o site é puros clientes · o app é meu, de dono"): QUEM FALA só recebe da memória o que foi
# escrito PARA ELE ou para todos — o dono: o dele, o de todos e o que não diz para quem (None ou '': os livros e o que ele ensinou); o
# cliente (o site, o modo visita): o do cliente e o de todos. Até 18/12 "o dono via tudo" e uma recusa feita para cliente foi dita a ele.
# Quem não se sabe quem é recebe a parte do CLIENTE, a menor (ninguém vira dono por esquecimento). Usam: a memória (aprende._para) e o
# índice da bibliotecária (memoria/bibliotecaria.notas).
VE = {'dono': ('dono', TODOS, None, ''), 'cliente': ('cliente', TODOS)}
def ve(quem): return VE.get(quem, VE['cliente'])
def mesa(quem):
    """QUEM ESTÁ NA MESA DA CONVERSA (a conversa de mesa, dono 20/12: "imagina uma reunião de mesa, ou uma conversa de whatsapp em grupo"): os
    robôs que já conversam (CONVERSAM), na ordem da mesa — S.T.E.L.L.A: Semp, Titan, Elia, Lulinet, Laulinet, Argus (a lista única, ROBOS, a
    partir do 2º) — e a STELLA, que conduz e fala por último. quem = quem fala ('dono' · 'cliente', o que a porta disse): os que são SO_DO_DONO só
    estão nela para ele, e depois dos outros: quando ele fala com vários, o PRIMEIRO é quem faz (as ferramentas, as mãos), e eles não as têm.
    O app e a regra da nuvem têm a lista deles (outra língua): src/nucleo/chat-unico.js (chatRobo) e firestore.rules (dados.com)."""
    return tuple(sorted((r for r in ROBOS[1:] + ROBOS[:1] if r in CONVERSAM and (quem == 'dono' or r not in SO_DO_DONO)), key=lambda r: r in SO_DO_DONO)) + (STELLA,)
def donos(quem):
    """os ofícios cujo saber VALE para quem responde: o dele (ou os de uma MESA inteira — vários nomes — quando a frase ainda não tem dono e é o
    assunto que vai dizer quem responde) e o de todos. Um lugar só: a memória (aprende._de_quem) e a bibliotecária (bibliotecaria.notas)."""
    return ((quem,) if isinstance(quem, str) else tuple(quem)) + (TODOS,)
def oficios():
    """de quem pode ser um saber, um estudo ou um plano: os seis robôs, a STELLA (20/12: ela conversa, pelo circuito dela — tem as fichas e
    as respostas dela) e 'todos'. Os olhos do Argus não têm ofício (28/12): o saber deles é o do Argus."""
    return ROBOS + (STELLA,) + (TODOS,)

def ref(r=None):
    """o código que esta cópia RODA, para o git: o PC atualiza as peças com "checkout origin/main -- <peças>" e a HEAD dele fica parada
    (mesa 11/12: "versão 5b6653c81" e "o que mudou hoje" de 07/12) — então é o origin/main; numa cópia sem ele, a HEAD. Um lugar só."""
    import subprocess
    try: ok = subprocess.run(['git', '-C', r or raiz(), 'rev-parse', '--verify', '-q', 'origin/main'], capture_output=True, timeout=10).returncode == 0
    except Exception: ok = False
    return 'origin/main' if ok else 'HEAD'

PACOTE = 100000   # O QUE A NUVEM ACEITA NUMA RESPOSTA (firestore.rules pacote(), o mesmo número): só proteção. Ninguém corta uma fala para caber (dono 21/12 23:02 "pq fica tendo esses limites toscos?"): a resposta da Stella passou das 2.000 de antes, foi cortada calada e o app mostrou "…"
BALAO = 1500   # QUANTO DE UMA FALA VOLTA AO FIO, NUM LUGAR SÓ (dono 21/12 22:25, "abrir a fresta: concordo") — a fala que vai ao app nunca é cortada (até então 480 a 500 para escrever e 200 para reler: a lista de 9 matérias saiu com 2)
def raiz():
    if _RAIZ is None: raise RuntimeError('esta cópia da casa está fora do projeto: só os endereços do PC (pc_*) valem aqui')
    return _RAIZ
def _l(nome, *mais): return os.path.join(raiz(), *LUGAR[nome], *mais)
def stella(*m): return _l('stella', *m)
def central(*m): return _l('central', *m)
def memoria(*m): return _l('memoria', *m)
def escola(*m): return _l('escola', *m)
def provas(*m): return _l('provas', *m)
def esbocos(*m): return _l('esbocos', *m)
def kit(*m): return _l('kit', *m)
def obsoletos(*m): return _l('obsoletos', *m)
def ferramenta(nome, *m): return _l('ferramentas', nome, *m)
def cerebro(*m): return _l('cerebro', *m)
def maos(*m): return _l('cerebro', 'maos', *m)   # AS MÃOS (o corpo: de todos os robôs — dono 15/12 13:27); até 15/12 em robos/argus/maos
def base(*m): return _l('base', *m)
def robos(): return list(ROBOS)
def o_a(q):
    """o nome de quem trabalha como se diz numa frase: "o Argus", "a Stella"; um olho não tem nome: "um olho do Argus" — num lugar só."""
    q = str(q or '').lower(); return ('o ' if q in ('argus', 'semp', 'titan') else 'a ') + q.capitalize() if q in ROBOS + (STELLA,) else 'um olho do Argus'
def robo(nome, *m):
    if nome not in ROBOS: raise KeyError('robô desconhecido: %s (a casa conhece: %s)' % (nome, ', '.join(ROBOS)))
    return _l('robos', nome, *m)
# QUEM CHEGA À CASA ALCANÇA TODOS OS CÔMODOS (o circuito; a base desde 13/12, os outros desde 31/12): depois do `import casa`, é só
# `import aprende`, `import escada`, `import saida`… Um lugar só: até 31/12 cada arquivo punha os caminhos por conta própria (470 vezes), e
# dentro das funções, a cada fala, a lista crescia. Vão para o FIM da busca, nesta ordem: nunca passam na frente do que cada um pôs na dele.
# Ficam de fora os que repetem nomes (a voz e o setor do site têm a "porta", o "estudo" e o "aprende" deles): quem precisa deles os chama
# pelo endereço.
if _RAIZ is not None:
    import sys as _sys
    for _c in (base(), central(), central('cabeca'), memoria(), cerebro(), maos(), escola(), robo('argus', 'motor'), robo('argus', 'setor_app'), kit()):
        if _c not in _sys.path: _sys.path.append(_c)
STELLA = 'stella'   # ela mesma: o nome pelo qual o dono a chama na conversa (dono 20/12: "ela é literalmente um claude")
def quem_le(oficio): return ROBOS[0] if oficio == TODOS else oficio   # quem lê a frase de uma situação deste ofício, na escola: o dono dela (a da Stella, ela); a de todos, o Argus
def ficha(nome):
    """o arquivo da ficha de personalidade (um lugar só para quem a lê): a de um robô mora com ele (robos/<robô>/identidade); a da STELLA mora
    na casa (identidade/) — ela não é um robô: é dela que eles nascem (20/12)."""
    return stella('identidade', 'PERSONALIDADE-STELLA.md') if nome == STELLA else robo(nome, 'identidade', 'PERSONALIDADE-%s.md' % nome.upper())
def personalidade(nome, falar=False):
    """A FICHA DE PERSONALIDADE do robô (identidade/PERSONALIDADE-<NOME>.md — aprovada pelo dono), UMA para tudo o que ele diz: o motor,
    a memória e a fala sem motor (a ficha única, 0b, dono 14/12 14:00). Volta o JEITO: até os "Exemplos de fala" (o modelo pequeno
    repetia os exemplos como fato, 06/12 20:36), sem a voz, e as frases compridas entre aspas trocadas por "(um exemplo do jeito de falar)"
    (08/12: ele as copiava como resposta). '' = o robô ainda não tem ficha.
    falar=True (dono 19/12: "a memória tem as palavras, a ficha fica com as regras dos robôs"): só a parte "## Para falar" — quem ele é, o
    que faz, a personalidade —, a que a bibliotecária leva ao Intelecto em toda fala (bibliotecaria.quem_responde); os freios do motor ficam de
    fora. '' = a ficha do robô ainda não tem essa parte (a montagem segue como antes). A DA STELLA para falar tem as palavras do dono, que são pessoais: mora só na caixa do PC (26/12);
    sem ela (a nuvem), vale a parte da ficha da casa."""
    import re
    if falar and nome == STELLA:
        try: return open(pc_central('quem-e-a-stella.md'), encoding='utf-8').read().strip()
        except OSError: pass
    try: t = open(ficha(nome), encoding='utf-8').read()
    except (OSError, KeyError): return ''
    t = re.sub(r'"([^"\n]*)"', lambda m: '(um exemplo do jeito de falar)' if len(m.group(1)) >= 28 else m.group(), t.split('## Exemplos de fala')[0].split('## Voz')[0][:3500])   # aspa com aspa, em ordem (26/12: a que fecha "senhor" casava com a que abre "Deus", e a regra entre as duas sumia)
    if not falar: return t
    m = re.search(r'^## Para falar\n(.*?)(?=^## |\Z)', t, re.M | re.S)
    # O NOME VEM NA FRENTE (dono 30/12 06:15: "talvez ele só não sabia que ele era ele mesmo e disse o Argus em vez de eu"): a parte para falar diz "Quem ele é", e o nome só estava no título, que não chega a quem lê
    return 'Eu sou %s. O que está escrito abaixo é sobre mim.\n\n%s' % (o_a(nome), m.group(1).strip()) if m else ''


def colegas(nome):
    """QUEM SÃO OS OUTROS (dono 30/12 04:07: "eles sabem quem são e quem são os outros robôs" · 05:50: a Stella disse que o Argus coordena os robôs — só tinha os nomes, e acreditou no que ele disse na conversa):
    os outros da casa e o que cada um FAZ, lido da ficha aprovada de cada um ("### O que ele faz", em "## Para falar"; a da Stella, a da casa) → {o nome: o que faz}. A lista é ROBOS: robô novo = o nome nela e a ficha."""
    import re
    C = {}
    for r in ROBOS + (STELLA,):
        if r == nome: continue
        try: t = open(ficha(r), encoding='utf-8').read()
        except (OSError, KeyError): continue
        m = re.search(r'^### O que el[ea] faz[^\n]*\n(.*?)(?=^#|\Z)', t, re.M | re.S)
        o = re.sub(r'^%s = ' % r, '', m.group(1).strip().split('\n')[0].strip().strip('“”"'), flags=re.I) if m else ''   # a 1ª linha é o ofício; o resto da seção é para ele mesmo
        if o: C[r] = o if len(o) <= 320 else re.sub(r'(?<=[.!?])[^.!?]*$', '', o[:320]) or o[:320]
    return C


def da_ficha(nome, secao):
    """as falas de uma seção da ficha do robô ("## Sem motor", "## Orações"): as linhas "- …", sem as aspas → [as falas]"""
    import re
    try: t = open(ficha(nome), encoding='utf-8').read()
    except (OSError, KeyError): return []
    m = re.search(r'^## %s\b.*?\n(.*?)(?=^## |\Z)' % re.escape(secao), t, re.M | re.S)
    return [x.strip().strip('"') for x in re.findall(r'^- (.+)', m.group(1), re.M)] if m else []


def sem_motor(nome):
    """o que o robô diz quando nenhum motor pode pensar agora — a linha da seção "Sem motor" da ficha dele (a pergunta espera e é
    respondida quando um motor voltar: conversas_em_espera.a_cabeca_terminou)."""
    return next(iter(da_ficha(nome, 'Sem motor')), 'Vou confirmar e já respondo.')


def robo_voz(nome, *m): return robo(nome, 'voz', *m)      # o timbre aprovado DELE (a ferramenta sabe fazer, o robô sabe quem é)
def robo_gesto(nome, *m): return robo(nome, 'gesto', *m)

# ── a NUVEM ── (a CASA DA STELLA, dono 08/12: work/esbocos/casa-stella/ESBOCO.md) — onde mora cada parte dela fora do PC
CASA_NUVEM = 'lafouch-stella'      # a casa dela: o cérebro (lições, memória), o livro das cotas, o cofre das chaves e o corpo na nuvem
ESCRITORIO = 'lafouch-teste'       # a conversa com o app (pedidos, salas, presença, pendências, vozes): troca para a casa no passo 5
REGIAO_NUVEM = 'southamerica-east1'
CHAVE_PUBLICA = {'lafouch-teste': 'AIzaSyDifvgzljzelUrabP903Z0F1m9m6snC_kU',    # as chaves PÚBLICAS de web (as do app; nada secreto)
                 'lafouch-stella': 'AIzaSyDaLXRxY1Nxm8o8quH0mXG-kQvDsqeX24E'}
CONTA = {'pc': 'stella-pc', 'nuvem': 'stella-casa'}   # o crachá de cada máquina: contas SEM chave, que moram na casa
def conta(onde): return '%s@%s.iam.gserviceaccount.com' % (CONTA[onde], CASA_NUVEM)
def firestore(projeto): return 'https://firestore.googleapis.com/v1/projects/%s/databases/(default)/documents' % projeto
def porta_passe(projeto): return 'https://%s-%s.cloudfunctions.net/stellaPasse' % (REGIAO_NUVEM, projeto)
def canal_vivo(projeto): return 'https://%s-default-rtdb.firebaseio.com' % projeto   # o Realtime Database do projeto: a presença e o sinal da conversa

LAFOUCH_WIN, LAFOUCH_WSL = 'D:\\LaFouch', '/mnt/d/LaFouch'   # AS PASTAS DO DONO NO PC, num lugar só (dono 14/12 03:29: "D:\LaFouch <- é nesta pasta
#   que eu colei todas aquelas outras"; antes soltas em C:\Users\jamal; nomes curtos 14/12 03:45): projeto · apks · chaves · pacotes · backups · Stella
# ── o PC do dono ── (a caixa e os resultados) A STELLA MORA DENTRO DO LAFOUCH (o dono a moveu em 15/12 00:26; até ali D:\LaFouch\Stella), ao lado do
# projeto e fora do git dele: D:\LaFouch\Stella, visto do Windows ou do Ubuntu do WSL
PC_WIN, PC_WSL = LAFOUCH_WIN + '\\Stella', LAFOUCH_WSL + '/Stella'
def pc_raiz():
    if os.environ.get('STELLA_PC'): return os.environ['STELLA_PC']
    return PC_WIN if os.name == 'nt' else PC_WSL
def _pc(*m): return os.path.join(pc_raiz(), *m)
def pc_lafouch(*m):
    if os.environ.get('LF_PC'): return os.path.join(os.environ['LF_PC'], *m)
    return os.path.join(LAFOUCH_WIN if os.name == 'nt' else LAFOUCH_WSL, *m)
def pc_central(*m): return _pc('central', *m)                       # a caixa: pedidos, feitos, estado, sinal de vida
# ONDE ESTE CORPO ESTÁ: no PC, ou na nuvem, com o PC desligado. A marca é posta por quem nasce lá, e nunca aqui: a máquina que atende a conversa
# (central/nuvem/mesa.py: STELLA_TRABALHO, a pasta dela) e a do GitHub, que faz um trabalho do Claudinho (trabalho_na_nuvem.py: STELLA_ONDE).
def na_nuvem(): return bool(os.environ.get('STELLA_TRABALHO') or os.environ.get('STELLA_ONDE') == 'nuvem')
def caixa(*m): return os.path.join(os.environ['STELLA_TRABALHO'], *m) if os.environ.get('STELLA_TRABALHO') else pc_central(*m)   # a caixa deste corpo: a memória, a conversa e os pedidos dele
def pc_aprendizado_voz(*m): return _pc('ferramentas', 'voz', 'aprendizado', *m)   # o banco de erros da voz
def pc_ferramenta(nome, *m): return _pc('ferramentas', nome, *m)    # voz: qwen-tts, dados\vozes-paraguai · gesto: LivePortrait
PC_PYTHON310 = '/mnt/c/Users/jamal/AppData/Local/Programs/Python/Python310/python.exe'   # o python do Windows com que o plantão monta o venv de uma ferramenta (no_windows.venv)
PC_VOZ_PYTHON = '/mnt/d/Backup LaFouch Voices/LaFouch-voz/venv-voz/Scripts/python.exe'   # o python das vozes (Whisper e fonemas na placa): motor_quente.python
MATERIAS = ('intelecto', 'voz')   # as matérias da escola (G2, 14/12): cada uma com a pasta dela (pc_escola) e o python dela (pc_ferramenta)
def pc_escola(*m, materia='voz'):   # A ESCOLA, UM LUGAR SÓ (dono 13/12: "a escola não ia ficar em um só lugar?"): D:\LaFouch\Stella\escola\<matéria>
    # · voz (dono 08/12: os estudos longos na placa do PC): o livro do Common Voice (entonacao\), as melodias, o cache do Whisper — a pasta de
    #   dados dos estudos: ESTUDO_DADOS (o pedido 'estuda' passa); sem ele, D:\LaFouch\Stella\escola\voz (até 13/12: D:\LaFouch\Stella\escola-voz).
    # · intelecto (13/12): os treinos COMPLETOS (precisão cheia) — o material de onde o próximo treino parte (work/stella/escola/treina.py).
    #   O intelecto que a Stella USA não mora aqui: é do cérebro (pc_cerebro, abaixo; dono 14/12 02:10: "o leitor é NO CÉREBRO… a escola é o
    #   material de estudo").
    # Fora do PC (a sessão da nuvem) basta ESTUDO_DADOS=/a/pasta (voz) ou STELLA_INTELECTO (intelecto).
    return os.path.join((os.environ.get('ESTUDO_DADOS') if materia == 'voz' else None) or _pc('escola', materia), *m)
def pc_cerebro(*m):   # O CÉREBRO NO PC (dono 14/12 02:21–02:26): o que a Stella USA para pensar e é grande demais para o projeto — o intelecto
    # (D:\LaFouch\Stella\cerebro\intelecto: a versão que vale, em MEIA precisão, a mesma nota da completa com metade do tamanho). A escola entrega
    # aqui cada treino que melhorou; só a última versão vale. Na nuvem, por enquanto, não há (dono: "depois vemos onde a gente coloca na nuvem").
    return _pc('cerebro', *m)
PC_MODELOS = 'D:\\huggingface'   # os modelos abertos já baixados no PC (o HF_HOME de todos; hoje a voz o lê em cerebro/voz/porta.py)
ESPEAK_WIN = r'D:\Dev\eSpeak NG\eSpeak NG'   # o eSpeak NG do PC (o oficial do GitHub, 1.52.0; a 08/12, sem admin: msiexec /a)
def pc_espeak():   # as variáveis que o phonemizer lê no python das vozes (o ouvido de sons wav2vec2-espeak): a biblioteca e os dados
    return {'PHONEMIZER_ESPEAK_LIBRARY': ESPEAK_WIN + r'\libespeak-ng.dll', 'PHONEMIZER_ESPEAK_DATA_PATH': ESPEAK_WIN + r'\espeak-ng-data'}
def pc_robo(nome, *m):
    if nome not in ROBOS: raise KeyError('robô desconhecido: %s' % nome)
    return _pc('robos', nome, *m)                                    # vozes\ e gestos\ com data e frase no nome


if __name__ == '__main__':   # quem não é Python (o instalador .bat) pergunta aqui:  python casa.py pc_central
    import sys
    print(globals()[sys.argv[1]](*sys.argv[2:]))
