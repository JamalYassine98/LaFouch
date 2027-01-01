"""O REGISTRO DA CABEÇA: o que se lê do que ela diz e faz enquanto trabalha, sem custo nenhum: o Claude Code escreve cada passo numa linha.

    O BALÃO MOSTRA O PASSO: lendo, procurando, escrevendo (passo)
    OS OLHOS AJUDAM: quais estão trabalhando, para as câmeras do app (os_olhos), e se ela chamou algum para este pedido (chamou_um_olho)
    O QUE É PARA O SENHOR: a resposta de cada pedido, do bloco "PEDIDO <id>: …" que ela escreve (respostas)

É a página "A CABEÇA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, re
import olhos, vagas
from pedido_a_cabeca import SO_DO_DONO, STELLA

CHAMAR = ('Agent', 'Task')      # a ferramenta com que ela chama um olho


# ── as linhas ────────────────────────────────────────────────────────────────────────────

def _linhas(escrito):
    for l in escrito.splitlines():
        try: x = json.loads(l)
        except ValueError: continue      # (o que não é do Claude Code, ou a linha que ainda está sendo escrita)
        if isinstance(x, dict): yield x


def _blocos(x, de='assistant'):
    """os pedaços de uma linha: o que ela escreveu (text), a ferramenta que usou (tool_use), o que voltou (tool_result). de = None: de qualquer um"""
    m = x.get('message') if de is None or x.get('type') == de else None
    for b in (m.get('content') or []) if isinstance(m, dict) and isinstance(m.get('content'), list) else []:
        if isinstance(b, dict): yield b


def comeco_e_fim(escrito):
    """a linha em que ela abriu (de onde veio a chave, o id da conversa) e a em que terminou (o resumo, o gasto)"""
    abriu, acabou = {}, {}
    for x in _linhas(escrito):
        if x.get('type') == 'system' and x.get('subtype') == 'init': abriu = x
        if x.get('type') == 'result': acabou = x
    return abriu, acabou


def acabou_a_vez(escrito):
    """◇ A VEZ DELA ACABOU? a última coisa que ela disse ou fez foi o fim da vez → essa linha (o resumo, e se deu erro), ou None: ainda trabalha"""
    for l in reversed(escrito.splitlines()):
        try: x = json.loads(l)
        except ValueError: continue
        if isinstance(x, dict) and x.get('type') == 'result': return x
        if isinstance(x, dict) and (x.get('type') in ('assistant', 'user') or x.get('subtype') == 'init'): return None


def gasto(escrito):
    """os pedaços que ela leu e escreveu, a conta crua, uma vez por fala: serve ao trabalho que foi parado, e que não deixa o custo. None = nada"""
    por = {}
    for x in _linhas(escrito):
        m = x.get('message') if x.get('type') == 'assistant' else None
        if isinstance(m, dict) and isinstance(m.get('usage'), dict): por[m.get('id') or len(por)] = m['usage']
    campos = ('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens', 'output_tokens')
    return dict({c: sum(int(u.get(c) or 0) for u in por.values()) for c in campos}, falas=len(por)) if por else None


# ── O QUE ELA DISSE ───────────────────────────────────────────────────────────────────────────

def falas(escrito):
    """tudo o que ela escreveu, cada fala inteira, na ordem"""
    L = []
    for x in _linhas(escrito):
        L += [b.get('text') or '' for b in _blocos(x) if b.get('type') == 'text']
        if x.get('type') == 'result' and x.get('result'): L.append(str(x['result']))
    return L


def respostas(escrito, sem_registro=''):
    """A RESPOSTA DE CADA PEDIDO → {id: {'resumo': …}}. O bloco vai da linha "PEDIDO <id>:" até a do pedido seguinte, ou até o fim da fala: a lista
    que vem uma embaixo da outra faz parte dele. O pedido sem bloco fica com o resumo inteiro dela"""
    de = r'^\W*PEDIDO\s+([a-z0-9][a-z0-9-]{3,60})\W*[:—-]'
    return {m.group(1): {'resumo': m.group(2).strip().lstrip('*_ ').strip()}
            for f in falas(escrito) or [sem_registro] for m in re.finditer(r'(?ms)%s\s*(.+?)(?=%s|\Z)' % (de, de), f or '')}


# ── O BALÃO MOSTRA O PASSO ───────────────────────────────────────────────────────────────────────

def passo(pid, sessao=''):
    """em que passo este pedido está, em palavras simples: a última ferramenta que ela usou desde que ele chegou. sessao = a de quem responde"""
    sessao = (sessao or '').upper(); ela = casa.o_a(sessao if sessao in (STELLA, *SO_DO_DONO) else 'ARGUS')
    v = vagas.do_pedido(pid)
    if not v: return '%s está começando…' % ela if sessao else 'chamando…'
    try:
        with open(v.registro.name, encoding='utf-8', errors='ignore') as f: f.seek(0, 2); fim = f.tell(); f.seek(max(v.desde.get(pid, 0), fim - 60000)); escrito = f.read()
    except OSError: return '%s está lendo o pedido…' % ela
    ultima = None
    for x in _linhas(escrito):
        for b in _blocos(x):
            if b.get('type') == 'tool_use': ultima = b
    if not ultima: return '%s está lendo o pedido…' % ela
    nome, com = ultima.get('name'), ultima.get('input') or {}; arquivo = os.path.basename(str(com.get('file_path') or ''))
    if nome in CHAMAR: return '%s está trabalhando…' % ela
    if nome == 'Read': return 'lendo %s…' % arquivo
    if nome in ('Grep', 'Glob'): return 'procurando no projeto…'
    if nome == 'Bash' and 'confere.py' in str(com.get('command') or ''): return 'conferindo…'
    if nome in ('Edit', 'Write'): return 'escrevendo %s…' % arquivo
    return 'trabalhando…'


# ── OS OLHOS AJUDAM ──────────────────────────────────────────────────────────────────────────

def _e_olho(b): return b.get('type') == 'tool_use' and b.get('name') in CHAMAR and casa.sem_acento(str((b.get('input') or {}).get('subagent_type') or '')).lower() == casa.OLHO.lower()


def chamou_um_olho(escrito, pid, juntos=()):
    """ela chamou um olho para este pedido? (juntos = os pedidos da mesma conversa: a chamada que diz o id de outro não é deste; a que não diz
    nenhum conta para todos). Outro ajudante que não seja um olho (um leitor de páginas) não conta"""
    for x in _linhas(escrito):
        for b in _blocos(x):
            if not _e_olho(b): continue
            t = json.dumps(b.get('input') or {}, ensure_ascii=False)
            if pid in t or not any(o in t for o in juntos): return True
    return False


def os_olhos(v):
    """os olhos desta vaga que trabalham agora → {a cadeira: o que faz}: cada chamada que ainda não teve resposta. Cada linha é lida uma vez só.
    A cadeira é a que ela deu ao olho no pedido ("Você é o OLHO3": é com ela que ele mexe no cômodo dele); sem ela, a primeira livre (só a câmera)"""
    try:
        with open(v.registro.name, 'rb') as f: f.seek(v.lido); novo = f.read()
    except OSError: return {}
    novo = novo[:novo.rfind(b'\n') + 1]; v.lido += len(novo)      # a linha pela metade fica para a próxima
    for x in _linhas(novo.decode('utf-8', 'ignore')):
        for b in _blocos(x, de=None):
            if b.get('type') == 'tool_result': olhos.levanta(v.olhos.pop(b.get('tool_use_id'), (None,))[0])
            elif _e_olho(b):
                com = b['input']; usadas = {c for c, _ in v.olhos.values()}; dada = re.search(r'\b(%s[1-8])\b' % casa.OLHO, str(com.get('prompt') or ''))
                livres = [c for c in ([dada.group(1)] if dada else []) + list(casa.OLHOS_TODOS) if c not in usadas and c != casa.DO_ARGUS]      # (a primeira cadeira é a dele)
                c = olhos.senta(livres)      # o grupo é um só, com os da conferência (robos/argus/motor/olhos.py)
                if c: v.olhos[b.get('id')] = (c, str(com.get('description') or 'trabalhando')); v.cadeiras.add(c)
    return dict(v.olhos.values())


def olhos_agora():
    """OS OLHOS TRABALHANDO, para as câmeras do app → {a cadeira: {'faz': até 80 letras, numa linha}}"""
    L = {}
    for v in list(vagas.RODANDO.values()):
        for c, faz in os_olhos(v).items() if any(p['papel'] == 'ARGUS' for p in v.espera()) else (): L.setdefault(c, faz)
    return {c: {'faz': re.sub(r'\s+', ' ', str(f)).strip()[:80] or 'trabalhando'} for c, f in L.items()}
