"""▤ O ÍNDICE: acha por assunto em tudo o que o projeto sabe: as regras, a memória, os planos, os esboços e as lições que valem. São megas de texto, grandes demais para ler a cada pergunta: ele
parte tudo em trechos e traz os certos. Os robôs, os olhos do Argus e o Claude procuram por esta mesma porta.

    BUSCA   as palavras → ◇ algum arquivo mudou? REFAZ O ÍNDICE → a nota de cada trecho (a palavra rara vale mais) → o que vale na frente → sem repetir
    O QUE VALE, entre os achados que importam: a linha do mapa (docs/APP-MAPA.md, a única fonte do que está aprovado), depois o SABER, e só então a HISTÓRIA. Um esboço que o mapa não cita vem
    com o aviso "não está no mapa": pode estar superado. É para abrir e conferir, nunca para apagar

Uso:  python indice.py monta            → refaz o índice (só se algum arquivo mudou)
      python indice.py busca "aparelho principal sincronização" [n]
Como módulo: busca(texto, n=6) → [{'arq','linha','texto','nota'[,'aviso']}]
Ele só grava na pasta dele (~/.stella): nunca no projeto. São as páginas "ACHA POR ASSUNTO" e "REFAZ O ÍNDICE DO PROJETO" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, hashlib, json, math, os, re, time

RAIZ = casa.raiz()
ONDE = os.path.join(os.path.expanduser('~'), '.stella'); os.makedirs(ONDE, exist_ok=True)
ARQ = os.path.join(ONDE, 'indice.json')
MAPA = 'docs/APP-MAPA.md'
FONTES = ['CLAUDE.md', 'docs/*.md', 'work/stella/robos/argus/*/provas/**/*.json', 'work/stella/robos/argus/*/provas/**/*.md', 'work/stella/ferramentas/*/provas/**/*.json', 'work/stella/ferramentas/*/provas/**/*.md', 'work/esbocos/*/ESBOCO.md',
          'work/esbocos/*/COMO-FAZER*.md',
          'work/stella/memoria/conhecimentos/*.md', 'work/stella/CADERNO.md', 'work/stella/robos/COMO-SAO-OS-ROBOS.md', 'work/stella/robos/*/identidade/PERSONALIDADE-*.md',      # o saber, o caderno, e quem são os robôs
          'work/stella/memoria/camadas/*.md',   # os resumos do dia
          'work/stella/memoria/planos/*.md']    # o que o dono planejou e decidiu
TAM = 1500             # tamanho do trecho em letras (as linhas da memória são longas: um trecho = uma ideia, não uma página)
VAZIAS = set('a o e de da do das dos em no na nos nas um uma para por com que se ao à os as é foi ser não sim mais como ou'.split())


def palavras(t):
    """as palavras que contam, só com as 6 primeiras letras: sincronização, sincronizar e sincroniza caem juntas"""
    return [w[:6] for w in re.findall(r'[a-zà-ú0-9]+', t.lower()) if len(w) > 1 and w not in VAZIAS]


# ── as três partes ──────────────────────────────────────────────────────────────────────────────
# O SABER diz O QUE FAZER (os conhecimentos, e as lições que valem) · OS PLANOS, o que o dono quer construir e decidiu · A HISTÓRIA é o resto: o que foi dito e feito

SABER = ('work/stella/memoria/conhecimentos/',)
PLANOS = ('work/stella/memoria/planos/',)
DA_CASA = 'casa da Stella: '                # o nome das lições no índice: elas não são um arquivo do projeto


def parte(arq): return 'saber' if arq.startswith(SABER) or arq.startswith(DA_CASA) else 'planos' if arq.startswith(PLANOS) else 'historia'
def _parte(d): return parte(d['arq'].replace(os.sep, '/'))
def _nome(p): return os.path.relpath(p, RAIZ) if os.path.abspath(p).startswith(RAIZ + os.sep) else DA_CASA + os.path.basename(p)


# ── refazer o índice, se algo mudou ───────────────────────────────────────────────────────────────────

CASA_SEG = 300                              # s: a página das lições se renova no máximo a cada tanto
CASA_MD = os.path.join(ONDE, 'casa-licoes.md')
_CASA = [0.0]


def da_casa():
    """as lições que valem (aprovadas pelo dono, ou provadas pelo app), de todos os robôs, numa página ao lado do índice. Sem internet, vale a última"""
    if time.time() - _CASA[0] > CASA_SEG:
        _CASA[0] = time.time()
        try:
            import cadernos
            L = [l for l in cadernos.le('licoes.jsonl') if isinstance(l, dict) and l.get('estado') in ('aprovada', 'provada') and l.get('texto')]
            t = '# AS LIÇÕES QUE VALEM (a casa da Stella, stellaAprendizado/licoes)\n' + ''.join(
                '- [%s%s] %s (%s; fonte: %s)\n' % (l.get('robo'), (' · toca ' + ', '.join(l['toca'])) if l.get('toca') else '', re.sub(r'\s+', ' ', l['texto'])[:400],
                                                   l.get('de') or '?', (l.get('fonte') or l.get('estado'))[:120]) for l in L)
            velho = open(CASA_MD, encoding='utf-8').read() if os.path.exists(CASA_MD) else None
            if t != velho: open(CASA_MD, 'w', encoding='utf-8').write(t)   # só reescreve se mudou: a assinatura do índice não muda à toa
        except Exception: pass
    return [CASA_MD] if os.path.exists(CASA_MD) else []


def arquivos():
    """o que se pode procurar, sem repetir"""
    return list(dict.fromkeys([p for f in FONTES for p in sorted(glob.glob(os.path.join(RAIZ, f), recursive=True)) if os.path.isfile(p)] + da_casa()))


def assinatura(lista):
    """um número para estes arquivos como estão: muda quando um deles muda, ou quando muda o jeito de cortar os trechos ("trechos-3")"""
    h = hashlib.sha1(b'trechos-3')
    for p in lista: st = os.stat(p); h.update(('%s|%d|%d' % (p, st.st_size, int(st.st_mtime))).encode())
    return h.hexdigest()


def trechos(p):
    """um arquivo → [(a linha onde começa, o texto)]. O saber e os planos: uma ideia por linha, com o título na frente, para a linha certa não se diluir entre as vizinhas. A história: até TAM letras,
    e um título abre trecho novo"""
    L = open(p, encoding='utf-8', errors='replace').read().split('\n'); out = []; i = 0
    if parte(_nome(p).replace(os.sep, '/')) != 'historia':
        titulo = ''
        for k, l in enumerate(L):
            if l.startswith('#'): titulo = l.lstrip('# ').strip()
            elif l.startswith('- ') and len(l) > 12: out.append((k + 1, ('%s — %s' % (titulo, l[2:].strip()) if titulo else l[2:].strip())[:TAM]))
        if out: return out
    while i < len(L):
        j = i + 1; tam = len(L[i])
        while j < len(L) and tam + len(L[j]) < TAM and not L[j].startswith('#'): tam += len(L[j]); j += 1
        txt = '\n'.join(L[i:j]).strip()
        if txt: out.append((i + 1, txt))
        i = j
    return out


def monta(forca=False):
    """◇ algum arquivo mudou? Lê tudo outra vez, parte em trechos e conta as palavras de cada um → onde o índice está"""
    lista = arquivos(); ass = assinatura(lista)
    if not forca and os.path.exists(ARQ):
        try:
            if _guardado()['assinatura'] == ass: return ARQ
        except (ValueError, KeyError): pass
    docs, df = [], {}
    for p in lista:
        for ln, txt in trechos(p):
            tf = {}
            for w in palavras(txt): tf[w] = tf.get(w, 0) + 1
            for w in tf: df[w] = df.get(w, 0) + 1
            docs.append({'arq': _nome(p), 'linha': ln, 'texto': txt, 'tf': tf, 'n': sum(tf.values())})
    json.dump({'assinatura': ass, 'df': df, 'docs': docs, 'media': sum(d['n'] for d in docs) / max(1, len(docs))},
              open(ARQ, 'w', encoding='utf-8'), ensure_ascii=False)
    return ARQ


def _guardado(): return json.load(open(ARQ, encoding='utf-8'))


# ── procurar ──────────────────────────────────────────────────────────────────────────────────

_I = None                                   # o índice, já na mão


def busca(texto, n=6, onde=None):
    """onde: None = tudo · 'saber' = o que fazer · 'planos' = os planos do dono · 'historia' = o que foi dito e feito"""
    global _I
    monta(); novo = _guardado()
    if _I is None or _I['assinatura'] != novo['assinatura']: _I = novo
    return escolhe(o_que_vale_na_frente(da_nota(_I, set(palavras(texto)), onde)), n)


def da_nota(I, q, onde=None):
    """os trechos que têm alguma destas palavras, do melhor ao pior → [(a nota, o trecho)]: a palavra rara vale mais, e o trecho comprido vale um pouco menos (BM25)"""
    N, df, med, k1, b = len(I['docs']), I['df'], I['media'], 1.4, 0.75; res = []
    for d in I['docs']:
        if onde and onde != _parte(d): continue
        s = 0.0
        for w in q:
            f = d['tf'].get(w)
            if not f: continue
            idf = math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5))
            s += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * d['n'] / med))
        if s: res.append((s, d))
    return sorted(res, key=lambda x: -x[0])


def o_que_vale_na_frente(res):
    """entre os achados que importam (a metade da melhor nota, ou mais): a linha do MAPA, depois o SABER, e só então a história. Dentro de cada vez, decide a nota"""
    if not res: return res
    corte = res[0][0] / 2; vez = lambda x: 0 if x[1]['arq'] == MAPA else 1 if _parte(x[1]) == 'saber' else 2
    return sorted((x for x in res if x[0] >= corte), key=vez) + [x for x in res if x[0] < corte]


def escolhe(res, n):
    """os n primeiros: a mesma linha guardada em dois arquivos conta uma vez, e o esboço que o mapa não cita leva o aviso"""
    cit = citados_no_mapa(); out = []; vistos = set()
    for s, d in res:
        if len(out) >= n: break
        if d['texto'] in vistos: continue
        vistos.add(d['texto'])
        r = {'arq': d['arq'], 'linha': d['linha'], 'texto': d['texto'], 'nota': round(s, 2)}; p = d['arq'].split('/')
        if p[:2] == ['work', 'esbocos'] and len(p) > 3 and p[2] not in cit: r['aviso'] = 'não está no mapa'
        out.append(r)
    return out


_C = {}


def citados_no_mapa():
    """as pastas de work/esbocos que o mapa cita (por caminho inteiro ou curto, como `central-pc/app/...`)"""
    f = os.path.join(RAIZ, MAPA); m = os.path.getmtime(f)
    if _C.get('m') != m:
        txt = open(f, encoding='utf-8').read(); pasta = casa.esbocos()
        nomes = os.listdir(pasta) if os.path.isdir(pasta) else []
        _C['m'] = m; _C['s'] = {d for d in nomes if re.search(r'(?<![a-z0-9\-])' + re.escape(d) + r'(?![a-z0-9\-])', txt)}
    return _C['s']


if __name__ == '__main__':
    if sys.argv[1:2] == ['monta']: print(monta(forca=True), len(_guardado()['docs']), 'trechos')
    elif sys.argv[1:2] == ['busca']:
        for r in busca(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 5):
            print('== %s:%d  (%.2f)%s\n%s\n' % (r['arq'], r['linha'], r['nota'], ('  ⚠ ' + r['aviso']) if r.get('aviso') else '', r['texto'][:400]))
    else: print(__doc__)
