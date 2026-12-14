"""ÍNDICE DA MEMÓRIA DA STELLA (S.T.E.L.L.A passo 1 — dono 05/12). Mora em work/stella/: a Stella é o sistema e APONTA para o
Argus (work/stella/robos/argus, o setor dela, que fica onde está); a Stella fica com a central, o escudinho (dono 05/12 07:45).
O conhecimento base dos robôs é o MESMO que o Claude lê no começo de cada sessão: CLAUDE.md, docs/ (memória, lista viva,
mapa do app, como-funciona, atlas, status) e as provas do Argus. São ~2,9 MB: grande demais para ler inteiro a cada
pergunta, então o índice parte tudo em trechos e acha os certos (BM25, sem dependência, roda em qualquer máquina).
Uso:  python indice.py monta            → refaz o índice (só se algum arquivo mudou)
      python indice.py busca "aparelho principal sincronização" [n]
Como módulo: busca(texto, n=6) → [{'arq','linha','texto','nota'[,'aviso']}]
O QUE VALE (passo 1.2, dono 05/12 07:37): o mapa (docs/APP-MAPA.md) é a única fonte do que está aprovado (dono 29/11).
Então, entre os achados que importam (nota ≥ metade da melhor), a linha do mapa vem primeiro; e um esboço que o mapa
não cita vem com o aviso "não está no mapa" (pode estar superado — abrir e conferir, nunca apagar por isso)."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, re, sys, json, math, glob, hashlib
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = casa.raiz()   # work/stella → raiz do projeto
ONDE = os.path.join(os.path.expanduser('~'), '.stella'); os.makedirs(ONDE, exist_ok=True)
ARQ = os.path.join(ONDE, 'indice.json')
FONTES = ['CLAUDE.md', 'docs/*.md', 'work/stella/robos/argus/*/provas/**/*.json', 'work/stella/robos/argus/*/provas/**/*.md', 'work/stella/ferramentas/*/provas/**/*.json', 'work/stella/ferramentas/*/provas/**/*.md', 'work/esbocos/*/ESBOCO.md',
          'work/esbocos/*/COMO-FAZER*.md',
          # B4 (08/12): os 10 conhecimentos, o caderno, a ficha comum dos robôs e as personalidades — a mesma porta para robôs e olhos
          'work/stella/memoria/conhecimentos/*.md', 'work/stella/CADERNO.md', 'work/stella/robos/COMO-SAO-OS-ROBOS.md', 'work/stella/robos/*/identidade/PERSONALIDADE-*.md',
          'work/stella/memoria/camadas/*.md',   # os resumos do dia (a memória em camadas)
          'work/stella/memoria/planos/*.md']    # a memória dos PLANOS (planos.py): o que o dono planejou e decidiu, com as palavras dele
TAM = 1500             # tamanho do trecho em letras (as linhas da memória são longas: um trecho = uma ideia, não uma página)
VAZIAS = set('a o e de da do das dos em no na nos nas um uma para por com que se ao à os as é foi ser não sim mais como ou'.split())

def palavras(t):
    t = t.lower()
    # raiz curta (6 letras): sincronização/sincronizar/sincroniza caem juntas — português flexiona muito
    return [w[:6] for w in re.findall(r'[a-zà-ú0-9]+', t) if len(w) > 1 and w not in VAZIAS]

# A MEMÓRIA COM UMA PORTA SÓ (dono 08/12, cerebro-final parte 4): a busca lê também o que mora na CASA DA STELLA na nuvem — as lições
# que valem (aprovadas pelo dono ou provadas pelo app), de todos os robôs, com a área. A cópia desta máquina se renova no máximo a cada
# CASA_SEG (guarda: sem internet, vale a última cópia). Os robôs (a ferramenta "memoria") e os olhos (indice.py busca) usam a MESMA porta.
CASA_SEG = 300
CASA_MD = os.path.join(ONDE, 'casa-licoes.md')
_CASA = [0.0]
def da_casa():
    import time
    if time.time() - _CASA[0] > CASA_SEG:
        _CASA[0] = time.time()
        try:
            sys.path.insert(0, casa.memoria()); import aprende
            L = [l for l in aprende._le('licoes.jsonl') if isinstance(l, dict) and l.get('estado') in ('aprovada', 'provada') and l.get('texto')]
            t = '# AS LIÇÕES QUE VALEM (a casa da Stella, stellaAprendizado/licoes)\n' + ''.join(
                '- [%s%s] %s (%s; fonte: %s)\n' % (l.get('robo'), (' · toca ' + ', '.join(l['toca'])) if l.get('toca') else '', re.sub(r'\s+', ' ', l['texto'])[:400],
                                                   l.get('de') or '?', (l.get('fonte') or l.get('estado'))[:120]) for l in L)
            velho = open(CASA_MD, encoding='utf-8').read() if os.path.exists(CASA_MD) else None
            if t != velho: open(CASA_MD, 'w', encoding='utf-8').write(t)   # só reescreve se mudou (a assinatura do índice não muda à toa)
        except Exception: pass
    return [CASA_MD] if os.path.exists(CASA_MD) else []

def arquivos():
    vistos = []
    for f in FONTES:
        for p in sorted(glob.glob(os.path.join(RAIZ, f), recursive=True)):
            if os.path.isfile(p) and p not in vistos: vistos.append(p)
    return vistos + [p for p in da_casa() if p not in vistos]

def assinatura(lista):
    h = hashlib.sha1(b'trechos-3')   # muda quando o jeito de cortar os trechos muda (o índice guardado é refeito)
    for p in lista: st = os.stat(p); h.update(('%s|%d|%d' % (p, st.st_size, int(st.st_mtime))).encode())
    return h.hexdigest()

# O SABER × A HISTÓRIA (10/12, a busca do estudo: a regra "com pessoas: educado e caloroso" vinha em 6º de 6, atrás de cinco registros da
# DISCUSSÃO do caso). As páginas de SABER — os conhecimentos e as lições que valem — dizem O QUE FAZER, uma ideia por linha; o resto é
# a HISTÓRIA do projeto (o que foi dito, decidido, feito). No saber, cada linha é um trecho (com o título da página na frente), para a
# linha certa não se diluir entre as vizinhas; e quem busca pode pedir só um dos dois (busca(..., onde='saber' | 'historia')).
SABER = ('work/stella/memoria/conhecimentos/',)
def e_saber(arq): return arq.startswith(SABER) or arq.startswith('casa da Stella: ')
# OS PLANOS (dono 11/12: a 3ª parte da memória — memoria/planos.py): o que o dono quer construir e decidiu, um plano por linha debaixo do
# título do assunto. Nem saber (o que fazer ao responder) nem história (o que foi dito e feito): quem busca pede onde='planos'.
PLANOS = ('work/stella/memoria/planos/',)
def e_plano(arq): return arq.startswith(PLANOS)
def parte(arq): return 'saber' if e_saber(arq) else 'planos' if e_plano(arq) else 'historia'

def _nome(p): return os.path.relpath(p, RAIZ) if os.path.abspath(p).startswith(RAIZ + os.sep) else 'casa da Stella: ' + os.path.basename(p)

def trechos(p):
    L = open(p, encoding='utf-8', errors='replace').read().split('\n'); out = []; i = 0
    if parte(_nome(p).replace(os.sep, '/')) != 'historia':   # o saber e os planos: uma ideia por linha, com o título (o assunto) na frente
        titulo = ''
        for k, l in enumerate(L):
            if l.startswith('#'): titulo = l.lstrip('# ').strip()
            elif l.startswith('- ') and len(l) > 12: out.append((k + 1, ('%s — %s' % (titulo, l[2:].strip()) if titulo else l[2:].strip())[:TAM]))
        if out: return out
    while i < len(L):
        j = i + 1
        tam = len(L[i])
        while j < len(L) and tam + len(L[j]) < TAM and not L[j].startswith('#'): tam += len(L[j]); j += 1   # título abre trecho novo
        txt = '\n'.join(L[i:j]).strip()
        if txt: out.append((i + 1, txt))
        i = j
    return out

def monta(forca=False):
    lista = arquivos(); ass = assinatura(lista)
    if not forca and os.path.exists(ARQ):
        try:
            if json.load(open(ARQ, encoding='utf-8'))['assinatura'] == ass: return ARQ
        except (ValueError, KeyError): pass
    docs, df = [], {}
    for p in lista:
        for ln, txt in trechos(p):
            tf = {}
            for w in palavras(txt): tf[w] = tf.get(w, 0) + 1
            for w in tf: df[w] = df.get(w, 0) + 1
            arq = _nome(p)
            docs.append({'arq': arq, 'linha': ln, 'texto': txt, 'tf': tf, 'n': sum(tf.values())})
    json.dump({'assinatura': ass, 'df': df, 'docs': docs, 'media': sum(d['n'] for d in docs) / max(1, len(docs))},
              open(ARQ, 'w', encoding='utf-8'), ensure_ascii=False)
    return ARQ

MAPA = 'docs/APP-MAPA.md'
_C = {}
def citados_no_mapa():
    """as pastas de work/esbocos que o mapa cita (por caminho inteiro ou curto, como `central-pc/app/...`)"""
    f = os.path.join(RAIZ, MAPA); m = os.path.getmtime(f)
    if _C.get('m') != m:
        txt = open(f, encoding='utf-8').read(); pasta = casa.esbocos()
        nomes = os.listdir(pasta) if os.path.isdir(pasta) else []
        _C['m'] = m; _C['s'] = {d for d in nomes if re.search(r'(?<![a-z0-9\-])' + re.escape(d) + r'(?![a-z0-9\-])', txt)}
    return _C['s']

_I = None
def busca(texto, n=6, onde=None):
    """onde: None = tudo · 'saber' = só as páginas de saber (o que fazer) · 'planos' = só os planos do dono · 'historia' = só o resto
    (o que foi dito e feito)."""
    global _I
    monta()
    if _I is None or _I['assinatura'] != json.load(open(ARQ, encoding='utf-8'))['assinatura']:
        _I = json.load(open(ARQ, encoding='utf-8'))
    N, df, med, k1, b = len(_I['docs']), _I['df'], _I['media'], 1.4, 0.75
    q = set(palavras(texto)); res = []
    for d in _I['docs']:
        if onde and onde != parte(d['arq'].replace(os.sep, '/')): continue
        s = 0.0
        for w in q:
            f = d['tf'].get(w)
            if not f: continue
            idf = math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5))
            s += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * d['n'] / med))
        if s: res.append((s, d))
    res.sort(key=lambda x: -x[0])
    if res:   # o que vale primeiro, entre os achados que importam (a metade da melhor nota ou mais): a linha do MAPA (o aprovado), depois o
        # SABER (as páginas arrumadas: o que fazer) e só então a história e os esboços — o rascunho nunca passa na frente da regra arrumada
        # (13/12, prova_conhecimentos: "quando não sabe a causa" achava 3 trechos de esboço antes da página 01-jeito-de-pensar)
        corte = res[0][0] / 2
        vez = lambda x: 0 if x[1]['arq'] == MAPA else 1 if parte(x[1]['arq'].replace(os.sep, '/')) == 'saber' else 2
        res = sorted((x for x in res if x[0] >= corte), key=vez) + [x for x in res if x[0] < corte]   # (sorted é estável: a nota decide dentro de cada vez)
    cit = citados_no_mapa(); out = []; vistos = set()
    for s, d in res:
        if len(out) >= n: break
        if d['texto'] in vistos: continue   # a mesma linha guardada em dois arquivos (a memória e a lista viva) conta uma vez
        vistos.add(d['texto'])
        r = {'arq': d['arq'], 'linha': d['linha'], 'texto': d['texto'], 'nota': round(s, 2)}
        p = d['arq'].split('/')
        if p[:2] == ['work', 'esbocos'] and len(p) > 3 and p[2] not in cit: r['aviso'] = 'não está no mapa'
        out.append(r)
    return out

if __name__ == '__main__':
    if sys.argv[1:2] == ['monta']: print(monta(forca=True), len(json.load(open(ARQ, encoding='utf-8'))['docs']), 'trechos')
    elif sys.argv[1:2] == ['busca']:
        for r in busca(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 5):
            print('== %s:%d  (%.2f)%s\n%s\n' % (r['arq'], r['linha'], r['nota'], ('  ⚠ ' + r['aviso']) if r.get('aviso') else '', r['texto'][:400]))
    else: print(__doc__)
