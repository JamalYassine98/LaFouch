"""A VAGA DE QUEM RESPONDE: cada um trabalha com a cabeça na sua, e ninguém espera o trabalho de ninguém.

    a cabeça é uma só (a mesma memória, os mesmos planos); cada um que responde tem as vagas dele (argus, argus-2, …): uma pasta do projeto e uma
    conversa do Claude, que continua de vez em vez. A última é só para conversar
    → ◇ a vaga já está aberta, e sem nada esperando? → o pedido entra na mesma conversa (caminho_da_cabeca)
    → A BATERIA DECIDE: segue a conversa de antes, ou nasce outra, leve

São as caixas A VAGA DE QUEM RESPONDE, a pergunta "já está aberta?" e A BATERIA DECIDE da página "A CABEÇA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, shutil, time
import bateria, olhos
from pedido_a_cabeca import SESSOES, agora, de_quem, git, veio_da_conversa

QUANTAS = 6                     # as vagas de cada um
RODANDO = {}                    # as ocupadas agora: o id do pedido que abriu cada uma → a Vaga
ADIADOS = {}                    # os que esperam o plano da semana voltar, sem ocupar vaga: o id → o pedido, com a hora da volta (caminho_da_cabeca.adia)


class Vaga:
    """uma vaga com a cabeça trabalhando: a conversa do Claude aberta nela, e os pedidos que ela atende"""

    def __init__(self, P, info, pasta, sessoes, claude):
        self.p, self.P = P[0], list(P)                  # o pedido que a abriu (é dele o nome do ramo da pasta), e todos os que ela atende
        self.info, self.pasta = info, pasta             # o que a resposta conta do trabalho · a pasta do projeto
        self.sessoes, self.claude = sessoes, claude     # a casa da cabeça nesta máquina · o programa
        self.proc = self.registro = self.escuta = None  # a conversa do Claude · o arquivo em que tudo o que ela diz é escrito · a linha que a ouve e escreve nele
        self.comecou, self.ultima = time.time(), time.monotonic()      # quando começou · quando deu notícia pela última vez (um relógio que para se o PC dorme)
        self.feitos = set()                             # os pedidos já respondidos
        self.voltaram = set()                           # os que já voltaram a ela uma vez: eram do trabalho de outro, que tinha acabado, ou ficaram sem a linha
        self.desde = {}                                 # em que ponto do registro cada pedido chegou
        self.olhos, self.cadeiras, self.lido = {}, set(), 0   # os olhos trabalhando agora · as cadeiras que já usaram · até onde o registro foi lido

    def espera(self): return [p for p in self.P if p['id'] not in self.feitos]

    def aberta(self):
        """◇ A VAGA JÁ ESTÁ ABERTA? a conversa vive, e ainda recebe"""
        return self.proc.poll() is None and not self.proc.stdin.closed

    def diz(self, texto):
        """uma mensagem à conversa aberta. → False: ela já fechou"""
        try:
            self.proc.stdin.write(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': texto}}, ensure_ascii=False) + '\n'); self.proc.stdin.flush()
            self.ultima = time.monotonic(); return True
        except (OSError, ValueError): return False

    def escrito(self):
        """tudo o que ela disse e fez até agora: o registro"""
        try: return open(self.registro.name, encoding='utf-8', errors='ignore').read()
        except OSError: return ''

    def fecha(self):
        """a conversa acabou: a entrada fecha, e o registro só depois da última linha dela"""
        for c, _ in self.olhos.values(): olhos.levanta(c)      # a conversa acabou no meio: ninguém fica sentado
        try: self.proc.stdin.closed or self.proc.stdin.close()
        except OSError: pass
        self.escuta.join(10); self.registro.close()

    def solta(self):
        """a vaga fica livre, com a resposta já guardada: quem olha nunca vê um pedido sem vaga e sem resposta"""
        for pid in [k for k, v in RODANDO.items() if v is self]: RODANDO.pop(pid)


def do_pedido(pid): return RODANDO.get(pid) or next((v for v in list(RODANDO.values()) if any(p['id'] == pid for p in v.P)), None)


# ── A VAGA ──────────────────────────────────────────────────────────────────────────────

def lugar(p): return p.get('lugar') or de_quem(p)


def de_cada_um(quem): return [quem] + ['%s-%d' % (quem, n) for n in range(2, QUANTAS + 1)]


def reparte(grupo):
    """em que vaga entra cada pedido que chegou → [(a Vaga já aberta ali, ou None, [os pedidos])], na ordem: a primeira livre de quem responde; a
    última, só quem veio conversar. O que foi adiado volta à vaga dele. O trabalho que o Claudinho manda entra junto, na primeira: o Argus o
    reparte entre os olhos."""
    roda = {lugar(v.p): v for v in RODANDO.values()}; vao = {}
    livre = lambda l: l not in vao and (l not in roda or roda[l].aberta() and not roda[l].espera())
    for p in grupo:
        L = de_cada_um(de_quem(p))
        l = p.get('lugar') or (L[0] if not veio_da_conversa(p) else next((l for l in (L if p.get('trabalho') is False else L[:-1]) if livre(l)), L[0]))
        vao.setdefault(l, []).append(dict(p, lugar=l))
    return [(roda.get(l), P) for l, P in vao.items()]


def pasta(p, sessoes=SESSOES):
    """a pasta da vaga, sempre a mesma: é por ela que o Claude Code acha a conversa para continuar"""
    return os.path.join(sessoes, lugar(p))


def monta(raiz, pasta, local, de):
    """A PASTA DO TRABALHO, no ramo `local`, a partir de `de`, limpa: a que já existe só troca o que mudou; do zero, só a que não existe ou não serve
    (uma trava deixada, uma junção pela metade). → o que o git respondeu"""
    if os.path.exists(os.path.join(pasta, '.git')):
        meio = git(pasta, 'rev-parse', '--git-path', 'rebase-merge', '--git-path', 'rebase-apply').stdout.split('\n')
        if not any(m and os.path.exists(os.path.join(pasta, m)) for m in meio):
            r = git(pasta, 'checkout', '-q', '-f', '-B', local, de)
            if r.returncode == 0 and git(pasta, 'clean', '-ffdxq').returncode == 0: return r
    if os.path.isdir(pasta): git(raiz, 'worktree', 'remove', '--force', pasta); shutil.rmtree(pasta, ignore_errors=True)
    git(raiz, 'worktree', 'prune'); return git(raiz, 'worktree', 'add', '-q', '-f', '-B', local, pasta, de)


def ainda_e_dela(pasta, ids):
    """a pasta continua no ramo desta conversa (ids = os pedidos dela)? o que ela mudou, e ninguém gravou, ainda está ali"""
    return git(pasta, 'symbolic-ref', '-q', '--short', 'HEAD').stdout.strip().rsplit('/', 1)[-1] in ids


# ── A BATERIA DECIDE ─────────────────────────────────────────────────────────────────────────

def _da_vaga(sessoes, lugar): return os.path.join(sessoes, lugar + '-sessao.json')   # a conversa desta vaga: {id, vezes, em, parados: os pedidos que pararam no meio dela}


def conversa_de_antes(sessoes, lugar):
    try: return json.load(open(_da_vaga(sessoes, lugar), encoding='utf-8'))
    except (OSError, ValueError): return None


def continua(sessoes, lugar):
    """A BATERIA DECIDE → (o id da conversa de antes, para seguir nela; ou None: nasce outra, e lê a memória, e o porquê). Nasce quando não há
    conversa de antes, quando ela não está nesta máquina, ou quando seguir custa mais que recarregar (bateria.py)"""
    antes = conversa_de_antes(sessoes, lugar)
    if not antes or not antes.get('id'): return None, 'primeira vez'
    arq = next(iter(glob.glob(os.path.join(os.path.expanduser('~/.claude/projects'), '*', antes['id'] + '.jsonl'))), None)   # o que o Claude Code guarda dela
    if not arq: return None, 'a conversa de antes não está nesta máquina'
    m = bateria.da_cabeca(arq)
    if m and m['motivo']: return None, 'a bateria mandou recarregar: ' + m['motivo']
    return antes['id'], 'continua (%d vezes nesta conversa)' % int(antes.get('vezes') or 1)


def guarda_a_conversa(v, sid, abriu, parados=()):
    """a conversa desta vez fica guardada na vaga, para a próxima seguir nela, também quando o dono a mandou parar (parados = os pedidos que ficaram no
    meio). Não abriu, e era a de antes: a próxima nasce"""
    arq, antes = _da_vaga(v.sessoes, lugar(v.p)), conversa_de_antes(v.sessoes, lugar(v.p)) or {}
    if sid and (abriu or parados):
        v.info['sessao_id'] = sid
        json.dump({'id': sid, 'vezes': int(antes.get('vezes') or 0) + 1 if antes.get('id') == sid else 1, 'em': agora(), 'parados': list(parados)}, open(arq, 'w', encoding='utf-8'))
    elif v.info.get('continua') and not parados:
        try: os.remove(arq)
        except OSError: pass
