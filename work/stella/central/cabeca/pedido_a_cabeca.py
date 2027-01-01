"""O PEDIDO À CABEÇA: de onde vem, como é, e a caixa em que espera.

    DA CONVERSA: quem respondeu pediu ajuda, ou escolheu uma ferramenta que só a cabeça roda → um arquivo deste PC, que nunca vai ao GitHub
    DO CLAUDINHO: o trabalho pesado, pelo GitHub → docs/status/pc/<id>.json no main (tools/status.py pede-pc)
    → A CAIXA DE PEDIDOS: os dois juntos, cada um conferido; o torto é recusado, e isso é dito uma vez só

São as três primeiras caixas da página "A CABEÇA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re, subprocess, time

STELLA = casa.STELLA.upper()
SO_DO_DONO = tuple(r.upper() for r in casa.SO_DO_DONO)          # a Elia: só conversa, nunca trabalho
PAPEIS = ('ARGUS', STELLA) + SO_DO_DONO                         # as sessões da cabeça. Nenhum pedido vai direto a um olho: quem reparte entre eles é o Argus
PASTA = 'docs/status/pc'                                        # no projeto: os pedidos do Claudinho, e em resultados/ o que cada um deu
SESSOES = os.path.join(os.path.expanduser('~'), '.stella', 'sessoes')   # nesta máquina: as pastas das vagas, os pedidos da conversa e as respostas dela
CAIXA = os.path.join(SESSOES, 'pedidos')                        # os pedidos da conversa
ORDEM = ('O dono escreveu ao Argus (no chat do app LaFouch): "%s".%s É uma ORDEM DE FAZER: faça (repartindo entre os olhos), confira e '
         'responda ao dono em português simples, sem código.')
_ID = re.compile(r'^[a-z0-9][a-z0-9-]{3,60}$')
_RECUSADOS = set()                                              # os que já foram recusados, para dizer uma vez só


def git(pasta, *a): return subprocess.run(['git', '-C', pasta, *a], capture_output=True, text=True)


def agora(): return time.strftime('%Y-%m-%d %H:%M:%S')


# ── DA CONVERSA ───────────────────────────────────────────────────────────────────────────

def sessao_de(q):
    """a sessão da cabeça de quem responde: a da Stella e a da Elia são delas; a dos outros é a do Argus"""
    return q.upper() if q == casa.STELLA or q in casa.SO_DO_DONO else 'ARGUS'


def da_conversa(ch, fala, junto=''):
    """O PEDIDO QUE SOBE: ch = {sessao, ferramenta: a que quem respondeu escolheu e só a cabeça roda} · junto = o que vai com a fala: a foto, o fio, a
    ficha. A hora dele vai sempre (o cumprimento é pela hora dele); à Stella, também onde ele está, pelo fuso do celular."""
    junto += ' (Agora, para ele, são %s: se cumprimentar, é pela hora dele.)' % time.strftime('%H:%M')
    if ch.get('ferramenta'): junto += ' (Quem respondeu já escolheu a ferramenta: use a "%s", com o comando que está em work/stella/cerebro/fonte/ferramentas.py, e conte o que veio.)' % ch['ferramenta']
    if ch['sessao'] == STELLA:
        onde = ' (Onde ele está, pelo celular: o fuso %s — use a cidade desse fuso quando o pedido depender do lugar, como o tempo, e DIGA qual cidade usou; se ele disser outra, vale a dele.)' % casa.fuso() if casa.fuso() else ''
        return 'O dono falou com a Stella no chat do app LaFouch: "%s".%s%s' % (fala, junto, onde)
    if ch['sessao'] in SO_DO_DONO: return 'O dono disse à %s, no chat do app LaFouch: "%s".%s' % (ch['sessao'].capitalize(), fala, junto)
    return ORDEM % (fala, junto)


def pede(papel, tarefa, quem='chat', raiz=None, caixa=None, modelo=None, **mais):
    """põe o pedido da conversa na caixa deste PC → o id dele. modelo = o motor, se quem pede já o escolheu. mais = o que diz a vaga dele
    (vagas.reparte): robo = quem responde ao dono · trabalho = o que o Intelecto leu (intelecto.mandou): True, mandou fazer; False, só conversa ou
    pergunta; None, pediu para olhar, ou ele não leu · fala = as palavras do dono."""
    raiz = raiz or casa.raiz(); caixa = caixa or CAIXA; os.makedirs(caixa, exist_ok=True); git(raiz, 'fetch', '-q', 'origin', 'main')
    pid = '%s-%s-%03d' % (papel.lower(), time.strftime('%m%d-%H%M%S'), int(time.time() * 1000) % 1000)
    p = {'id': pid, 'papel': papel, 'tarefa': tarefa, 'commit': git(raiz, 'rev-parse', 'origin/main').stdout.strip(), 'quem': quem, 'em': agora()}
    p.update({k: v for k, v in dict(mais, modelo=modelo).items() if v is not None})
    arq = os.path.join(caixa, pid)
    with open(arq + '.novo', 'w', encoding='utf-8') as f: json.dump(valida(p), f, ensure_ascii=False)
    os.replace(arq + '.novo', arq + '.json'); return pid          # (entra inteiro: o plantão pode estar lendo a caixa agora)


# ── A CAIXA DE PEDIDOS ───────────────────────────────────────────────────────────────────────

def da_caixa_do_pc(caixa=None):
    """os pedidos da conversa (_arq = o arquivo dele: o que for recusado, ou não se lê, sai da caixa)"""
    L = []
    for f in sorted(glob.glob(os.path.join(caixa or CAIXA, '*.json'))):
        try: L.append(dict(json.load(open(f, encoding='utf-8')), _arq=f))
        except ValueError: L.append({'id': os.path.basename(f)[:-5], '_arq': f})
    return L


def na_caixa(pid): return os.path.exists(os.path.join(CAIXA, pid + '.json'))      # o pedido da conversa (o recusado saiu dela)


def todos(raiz, caixa=None, so_deste_pc=False):
    """A CAIXA INTEIRA: os da conversa e os que o Claudinho mandou pelo main. so_deste_pc = só os da conversa"""
    L = da_caixa_do_pc(caixa)
    if so_deste_pc: return L
    git(raiz, 'fetch', '-q', 'origin', 'main', '+refs/heads/pc/*:refs/remotes/origin/pc/*')
    for f in git(raiz, 'ls-tree', '--name-only', 'origin/main', PASTA + '/').stdout.split():
        if not f.endswith('.json'): continue
        try: L.append(json.loads(git(raiz, 'show', 'origin/main:' + f).stdout))
        except ValueError: continue
    return L


def valida(p):
    """o pedido, limpo; ou ValueError, com o motivo, se pede algo fora do combinado"""
    if not isinstance(p, dict): raise ValueError('pedido que não é um objeto')
    pid, papel, tarefa, commit = str(p.get('id') or ''), str(p.get('papel') or '').upper(), str(p.get('tarefa') or '').strip(), str(p.get('commit') or '')
    if not _ID.match(pid): raise ValueError('id inválido')
    if papel not in PAPEIS: raise ValueError('papel desconhecido: %s' % papel)
    if not tarefa or len(tarefa) > 8000: raise ValueError('a tarefa precisa de 1 a 8000 letras')
    if not re.fullmatch(r'[0-9a-f]{7,40}', commit): raise ValueError('commit inválido (precisa do hash do main)')
    modelo = str(p.get('modelo') or '').lower()
    if modelo and modelo not in ('haiku', 'sonnet', 'opus'): raise ValueError('modelo desconhecido: %s' % modelo)
    return dict(p, id=pid, papel=papel, tarefa=tarefa, commit=commit, modelo=modelo or None)


def recusa(bruto, motivo, avisa=print):
    """o pedido torto nunca roda: dito uma vez só (os antigos do main, de antes da troca dos nomes, continuam lá); o da conversa sai da caixa"""
    if bruto.get('id') not in _RECUSADOS: _RECUSADOS.add(bruto.get('id')); avisa('trabalho: pedido recusado (%s): %s' % (bruto.get('id'), motivo))
    if not bruto.get('_arq'): return
    fora = os.path.join(os.path.dirname(bruto['_arq']), 'recusados'); os.makedirs(fora, exist_ok=True)
    try: os.replace(bruto['_arq'], os.path.join(fora, os.path.basename(bruto['_arq'])))
    except OSError: pass


# ── o que um pedido diz de si ─────────────────────────────────────────────────────────────────────

def veio_da_conversa(p): return str(p.get('quem') or '').startswith('chat')


def de_quem(p):
    """quem responde ao dono com o que este pedido der"""
    return str(p.get('robo') or p['papel']).lower()


def o_que_pede(p):
    """em poucas palavras, para contar a outro. O que ele diz à Elia é só dele"""
    return 'a conversa com o senhor' if de_quem(p) in casa.SO_DO_DONO else ' '.join(str(p.get('fala') or p.get('tarefa')).split())[:160]
