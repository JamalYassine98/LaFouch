import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O APRENDIZADO DA STELLA (B5 do plano aprovado 06/12 20:56; dono 23:55: "sim, imediatamente… se consertarmos todos os bugs ele fica
# sem coisas para consertar"). É da Stella, não do Argus nem do Groq: MORA NA NUVEM (dono 07/12 04:47, guarda.py — stellaAprendizado);
# a máquina onde ela está (PC ou nuvem) guarda a cópia em <central>/aprendizado.
#   PARTE 1 · O DIÁRIO DE CASOS: cada pedido do dono vira um caso (o pedido, a tela, o que ele respondeu, o que a mão fez, o resultado)
#             e a mensagem seguinte do dono dá o VEREDITO (bom / ruim). Ao responder, ele relê os casos parecidos que deram certo
#             (e os que deram errado, para não repetir).
#   PARTE 2 · "Argus, aprende: …" / "Argus, esquece: …" — o dono ensina e desensina direto (a lição dele já nasce aprovada).
#   PARTE 3 · a lição DELE: um caso que deu errado vira um rascunho de lição escrito pelo próprio Argus (a Stella pensa), que fica
#             PENDENTE — não vale nada até o dono dizer "Argus, aprova" (ou "recusa"). O que o dono aprova passa a valer sempre.
# Prova: work/stella/provas/prova_aprende.py
import json, os, re, time

PASTA = None   # a prova troca por uma pasta de mentira


def pasta(*m):
    p = PASTA or casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, *m)


def _le(nome):   # o cérebro mora na NUVEM (guarda.py; dono 07/12 04:47); o arquivo de sempre é a cópia desta máquina
    import guarda; return guarda.le('stellaAprendizado', nome.replace('.jsonl', ''), pasta(nome))


def _grava(nome, linhas):
    import guarda; guarda.grava('stellaAprendizado', nome.replace('.jsonl', ''), pasta(nome), linhas)


def _soma(nome, x): _grava(nome, _le(nome) + [x])


_PARADA = set('a o e de do da dos das que em no na um uma para com por se é não me te eu você ele ela isso esse essa tela argus senhor '
              'por favor aperte aperta toque toca abre abra'.split())
_PARADA_SA = {__import__('unicodedata').normalize('NFD', w).encode('ascii', 'ignore').decode() for w in _PARADA}
def palavras(t):   # sem o plural ("ajuste" = "ajustes") e sem acento ("inventário" = "inventario"): o dono escreve rápido
    import unicodedata
    t = unicodedata.normalize('NFD', (t or '').lower()); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return {(w[:-1] if len(w) > 4 and w.endswith('s') else w) for w in re.findall(r'[a-z0-9]+', t) if len(w) > 2 and w not in _PARADA_SA}


# ── parte 1 · o diário de casos ─────────────────────────────────────────────────────────────────────────────────────────────────
def caso(robo, pedido, tela, resposta, acao=None, resultado=None, em=None, estranhos=None):
    """um pedido do dono e o que aconteceu. resultado = o que a mão contou ('toquei em …') ou o 'Não toquei' — a verdade do app.
    estranhos = o que a conferência não achou na fonte (pensar e conferir = exercício, dono 07/12): o caso fica marcado PARA ESTUDO."""
    c = {'id': '%s-%d' % (robo, int(time.time() * 1000)), 'robo': robo, 'em': em or time.strftime('%Y-%m-%dT%H:%M:%S'), 'pedido': (pedido or '')[:300],
         'tela': tela, 'resposta': (resposta or '')[:300], 'acao': acao, 'resultado': (resultado or '')[:200], 'veredito': None}
    if estranhos: c['estudar'] = list(estranhos)[:6]
    _soma('casos.jsonl', c); return c['id']


BOM = ('exatamente', 'excelente', 'perfeito', 'muito bem', 'isso mesmo', 'isso aí', 'certo', 'ótimo', 'otimo', 'parabéns', 'gostei', 'maravilha')
RUIM = ('não fez', 'nao fez', 'não é isso', 'nao e isso', 'errado', 'errou', 'mentira', 'inventou', 'me ignora', 'ignorando', 'não apertou',
        'nao apertou', 'não tocou', 'nao tocou', 'não funcionou', 'nao funcionou', 'burro', 'pior', 'bugado', 'bugou',
        'não entendeu', 'nao entendeu', 'não entendi o que', 'burrinho')   # 08/12: "Você não entendeu, Argus" (o caso da mãe) não virava veredito


def julga(texto):
    """o veredito na fala do dono: 'ruim' ganha de 'bom' (uma bronca com elogio no meio é bronca); nenhum dos dois = None."""
    t = ' %s ' % (texto or '').lower()
    if any(r in t for r in RUIM): return 'ruim'
    if any(re.search(r'\b%s\b' % re.escape(b), t) for b in BOM): return 'bom'
    return None


def veredito(robo, texto_do_dono):
    """a mensagem do dono logo depois de um caso dá o veredito do ÚLTIMO caso dele ainda sem veredito (uma vez só)."""
    v = julga(texto_do_dono)
    if not v: return None
    C = _le('casos.jsonl')
    for c in reversed(C):
        if c.get('robo') != robo: continue
        if c.get('veredito') is not None: return None
        c['veredito'], c['porque'] = v, (texto_do_dono or '')[:200]; _grava('casos.jsonl', C); return v
    return None


def exemplos(robo, pergunta, n=3):
    """os casos PARECIDOS (palavras do pedido em comum) com veredito: os bons como exemplo a seguir, os ruins como erro a não repetir."""
    q = palavras(pergunta)
    if not q: return ''
    C = [c for c in _le('casos.jsonl') if c.get('robo') == robo and c.get('veredito') in ('bom', 'ruim')]
    nota = lambda c: len(q & palavras(c.get('pedido')))
    melhores = [c for c in sorted(C, key=nota, reverse=True)[:n] if nota(c) > 0]
    linhas = []
    for c in melhores:
        fez = c.get('resultado') or c.get('resposta')
        linhas.append('- %s: o dono pediu "%s" na tela %s → %s%s' % ('DEU CERTO' if c['veredito'] == 'bom' else 'DEU ERRADO (não repita)',
                      c['pedido'][:120], c.get('tela') or '?', fez[:140], ('; o dono disse: "%s"' % c.get('porque', '')[:100]) if c['veredito'] == 'ruim' else ''))
    return '\n'.join(linhas)


# ── parte 2 · "aprende" e "esquece" ────────────────────────────────────────────────────────────────────────────────────────────
ORDEM = re.compile(r'^\s*(?:argus[\s,:]+)?(aprende|aprenda|esquece|esqueça|esqueca)\s*[:,\-–]?\s*(.+)$', re.I | re.S)


MUDOU = re.compile(r'^\s*(?:argus[\s,:]+)?mudou\s*[:\-–]\s*(.+)$', re.I | re.S)   # com os dois-pontos: "o que mudou hoje?" é conversa


def _mudou(o_que):
    """'Argus, mudou: o descubra seu formato virou provador virtual' (dono 10/12): todo ASSUNTO estudado cujo nome está inteiro na
    frase cai e volta ao estudo (estudo.mudou) — de todos os robôs, a memória é uma só. Sempre diz o que caiu."""
    import estudo
    q = palavras(o_que); A = [a for a in estudo.assuntos() if palavras(a) and palavras(a) <= q]
    if not A: return 'Não tenho nada estudado com esse nome, senhor. Os assuntos que estudei: %s.' % (', '.join(estudo.assuntos()[:20]) or 'nenhum ainda')
    R = [(a, estudo.mudou(a, o_que)) for a in A]
    n, v = sum(len(r['aposentadas']) for _, r in R), sum(len(r['voltam']) for _, r in R)
    suas = [l['texto'][:100] for _, r in R for l in r['do_dono']]
    return ('Anotado, senhor: mudou %s. Aposentei %d lição(ões) e %d item(ns) voltam ao estudo; o resto da memória fica como está.'
            % (', '.join('"%s"' % a for a in A), n, v)
            + (' O que o senhor mesmo me ensinou continua valendo: %s — diga "esquece: …" se também mudou.' % '; '.join(suas)[:300] if suas else ''))


def comando(robo, texto):
    """'Argus, aprende: X' / 'Argus, esquece: X' / 'Argus, mudou: X' → a resposta para o dono; None = não é um desses."""
    mu = MUDOU.match(texto or '')
    if mu and len(mu.group(1).strip()) >= 3: return _mudou(mu.group(1).strip()[:400])
    m = ORDEM.match(texto or '')
    if not m or len(m.group(2).strip()) < 3: return None
    verbo, o_que = m.group(1).lower(), m.group(2).strip()[:400]
    if verbo.startswith('aprend'):
        L = [l for l in _le('licoes.jsonl') if not (l.get('robo') == robo and l.get('texto', '').lower() == o_que.lower())]
        L.append({'robo': robo, 'texto': o_que, 'de': 'dono', 'estado': 'aprovada', 'em': time.strftime('%Y-%m-%dT%H:%M:%S')})
        _grava('licoes.jsonl', L); return 'Aprendi, senhor: %s' % o_que[:200]
    q = palavras(o_que); L = _le('licoes.jsonl'); fica, saiu = [], []
    for l in L:
        p = palavras(l.get('texto'))
        igual = l.get('robo') == robo and (o_que.lower() in l.get('texto', '').lower() or (q and len(q & p) >= max(2, int(.6 * len(q)))))
        (saiu if igual else fica).append(l)
    if not saiu: return 'Não achei essa lição, senhor. Diga com as palavras dela.'
    _grava('licoes.jsonl', fica)
    return 'Esqueci, senhor: %s' % '; '.join(l['texto'][:120] for l in saiu)[:300]


# ── parte 3 · a lição dele, pendente até o dono aprovar ──────────────────────────────────────────────────────────────────────
def ultimo_ruim(robo):
    C = [c for c in _le('casos.jsonl') if c.get('robo') == robo and c.get('veredito') == 'ruim']
    return C[-1] if C else None


def rascunha(robo, c, pensa):
    """o Argus escreve a lição do caso que deu errado (pensa = a escada da Stella; volta o JSON {'licao': '…'}). Fica PENDENTE."""
    p = ('Você é o Argus e ERROU. O dono pediu: "%s". Você estava na tela: %s. Você respondeu: "%s". O que aconteceu de verdade: %s. '
         'O dono disse: "%s". Escreva UMA lição curta (no máximo 25 palavras), em português, como uma regra para você não repetir '
         'esse erro — concreta (o que fazer da próxima vez), sem desculpa e sem inventar o que não está aqui. Responda só com JSON: '
         '{"licao": "…"}') % (c.get('pedido'), c.get('tela'), c.get('resposta'), c.get('resultado') or '(nada)', c.get('porque', ''))
    r = pensa(p)
    t = ((r or {}).get('licao') or '').strip()
    if not t: return None
    L = _le('licoes.jsonl')
    L.append({'robo': robo, 'texto': t[:300], 'de': robo, 'estado': 'pendente', 'caso': c.get('id'), 'em': time.strftime('%Y-%m-%dT%H:%M:%S')})
    _grava('licoes.jsonl', L); return t[:300]


DECIDE = re.compile(r'^\s*(?:argus[\s,:]+)?(aprova|aprovo|aprovada|recusa|recuso|recusada)\b', re.I)


def decide(robo, texto):
    """'Argus, aprova' / 'Argus, recusa' → a lição pendente mais nova dele: aprovada passa a valer sempre; recusada sai."""
    m = DECIDE.match(texto or '')
    if not m: return None
    L = _le('licoes.jsonl'); pend = [l for l in L if l.get('robo') == robo and l.get('estado') == 'pendente']
    if not pend: return 'Não há lição minha esperando o senhor.'
    l = pend[-1]
    if m.group(1).lower().startswith('aprov'):
        l['estado'], l['aprovada_em'] = 'aprovada', time.strftime('%Y-%m-%dT%H:%M:%S'); _grava('licoes.jsonl', L)
        return 'Aprovada, senhor. Vale a partir de agora: %s' % l['texto'][:200]
    L.remove(l); _grava('licoes.jsonl', L); return 'Recusada, senhor. Não vale.'


# ── parte 4 · OS TRÊS ANDARES DO CONHECIMENTO (aprovado pelo dono 10/12 08:07): OFÍCIO (de quem é; 'todos' = saber comum, como óculos e
# lentes) → ASSUNTO (o nome da coisa, com a FICHA) → LIÇÃO. A ficha do assunto (assuntos.jsonl): {assunto, oficio, nomes (os outros nomes
# que o cliente usa: frete = entrega = envio), muda (a coisa muda ou é fixa), fonte}. A busca acha primeiro o ASSUNTO — pelo nome ou por
# um dos outros nomes, sem IA — e só depois escolhe entre as lições dele: a lição certa não se perde entre milhares.
TODOS = 'todos'


def _chave(nome): return ' '.join(sorted(palavras(nome)))   # o mesmo assunto, escrito de qualquer jeito ("Formato de Rosto" = "formato do rosto")


def fichas(): return [a for a in _le('assuntos.jsonl') if isinstance(a, dict) and a.get('assunto')]


def ficha(nome, oficio=TODOS, nomes=(), muda=False, fonte=''):
    """a FICHA do assunto: cria, ou completa a que já existe (o mesmo assunto não entra duas vezes; os outros nomes se somam)."""
    if not _chave(nome): raise ValueError('o assunto precisa de um nome')
    A = fichas(); f = next((a for a in A if _chave(a['assunto']) == _chave(nome)), None)
    if not f: f = {'assunto': nome.strip()[:60], 'nomes': [], 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}; A.append(f)
    f['oficio'], f['muda'], f['fonte'] = oficio, bool(muda), (fonte or f.get('fonte', ''))[:300]
    f['nomes'] = sorted({n.strip().lower()[:60] for n in list(f['nomes']) + list(nomes) if _chave(n) and _chave(n) != _chave(nome)})
    _grava('assuntos.jsonl', A); return f


def do_assunto(pergunta):
    """os assuntos de que a pergunta fala: o nome da ficha, ou um dos outros nomes, está INTEIRO na pergunta. O que casa mais palavras
    vem primeiro ("armação para rosto redondo" é mais 'formato de rosto' que 'armação')."""
    q = palavras(pergunta); achou = []
    for a in fichas():
        m = max((len(p) for p in (palavras(n) for n in [a['assunto']] + list(a.get('nomes') or [])) if p and p <= q), default=0)
        if m: achou.append((m, a['assunto']))
    return [n for _, n in sorted(achou, key=lambda x: -x[0])]


def licoes(robo, pergunta='', n=6):
    """as lições valendo (aprovadas pelo dono ou provadas) do ofício do robô, das que o TOCAM e do saber de todos: primeiro as do
    ASSUNTO de que a pergunta fala, depois as que têm palavra em comum. Sem assunto achado: as que mais têm a ver e, sem palavra em
    comum, as mais novas (uma lição do dono vale sempre um pouco)."""
    L = [l for l in _le('licoes.jsonl') if (l.get('robo') in (robo, TODOS) or robo in (l.get('toca') or [])) and l.get('estado') in ('aprovada', 'provada')]   # a área dela, a que ela TOCA (08/12: as áreas não se misturam) ou o saber de todos
    q = palavras(pergunta); A = [_chave(a) for a in do_assunto(pergunta)]
    dele = lambda l: bool(l.get('assunto')) and _chave(l['assunto']) in A
    comum = lambda l: len(q & palavras(l.get('texto')))
    if A: L = [l for l in L if dele(l) or comum(l)]   # achou o assunto: só ele e o que fala da mesma coisa (o pedido à IA vai curto)
    L.sort(key=lambda l: (dele(l), comum(l), l.get('em', '')), reverse=True)
    return '\n'.join('- ' + l['texto'] for l in L[:n])


def para_o_cerebro(robo, pergunta):
    """o que vai na ficha a cada pergunta: as lições do dono e os casos parecidos."""
    partes = []
    l = licoes(robo, pergunta)
    if l: partes.append('O QUE O DONO TE ENSINOU (vale sempre):\n' + l)
    e = exemplos(robo, pergunta)
    if e: partes.append('CASOS PARECIDOS QUE VOCÊ JÁ VIVEU:\n' + e)
    return '\n\n'.join(partes)
