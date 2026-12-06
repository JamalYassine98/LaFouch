import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · TRAVAS DE LIMPEZA (FASE 1 · 28/11/2026, dono liberou 08:31; work/esboco/modular/PLANO-MODULAR.md "Regras que o Argus passa a travar").
# Mede o código como está e compara com a FOTO de hoje (limpeza_base.json): nada pode PIORAR. O que melhorar aperta a foto sozinho
# (catraca: só desce). Nenhuma tela é aberta — é leitura do código, rápida.
#  1. função/ação definida 2×        (a de baixo apaga a de cima em silêncio = remendo)
#  2. "!important" só pode cair
#  3. arquivo novo só dentro de família (src/familias|nucleo|estilo|cerebro|atualiza/…) e sem nome de sessão/versão (s374, v641)
#  4. cor/espaço solto (fora dos tokens) só pode cair  (cor #hex / px fora do :root)
#  5. UMA REGRA SÓ POR ASSUNTO: (a) o mesmo seletor de CSS escrito em mais de um bloco; (b) a mesma frase da tela escrita em 2+
#     arquivos; (c) assuntos com nome (ASSUNTOS) definidos em mais de um arquivo — ex.: "Últimas unidades" (limite 3 no
#     96-loja-online.js e 2 no 97-marketing.js) e o .ulin escrito 3× no www/loja/loja.html.
import os, re, json, glob, collections
import selo   # onde mora o site (selo.CAT): um lugar só para os caminhos
R = casa.raiz()   # o projeto onde este Argus está (aqui ou no PC)
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'limpeza_base.json')   # (a mudança da casa de 05/12 tinha engolido esta linha num comentário)
PASTAS_FAMILIA = ('familias', 'nucleo', 'estilo', 'cerebro', 'atualiza')
CSS = ['www/style.css', 'www/loja/loja.html']
ASSUNTOS = {   # assunto → expressão que acha ONDE ele é decidido (no texto ou no limite). Um assunto = um arquivo só.
    'ultimas-unidades': r'[ÚúUu]LTIM[AO]S?\b[^\n]{0,20}UNIDAD|[Úú]ltim[ao]s?\b[^\n]{0,20}unidad|f\.ult\b',
}
def _js():
    return sorted(p for p in glob.glob(os.path.join(R, 'src', '**', '*.js'), recursive=True))
def _rel(p): return os.path.relpath(p, R)
def _css_textos():
    T = {}
    for f in CSS:
        p = os.path.join(R, f)
        if not os.path.exists(p): continue
        t = open(p, encoding='utf-8').read()
        if f.endswith('.html'): t = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', t, re.S))
        T[f] = t
    return T
def _sem_root(t): return re.sub(r':root\s*\{[^}]*\}', '', t)
def mede():
    js = _js(); M = {}
    # 1 definidas 2×: função no começo da linha (global) e ACT.x / window.x = …
    defs = collections.defaultdict(list)
    for p in js:
        for k, l in enumerate(open(p, encoding='utf-8'), 1):
            for n in re.findall(r'^function\s+([A-Za-z_$][\w$]*)\s*\(', l) + re.findall(r'\b((?:ACT|window)\.[A-Za-z_$][\w$]*)\s*=\s*(?:function|\(|async|[A-Za-z_$][\w$]*\s*=>)', l):
                defs[n].append('%s:%d' % (_rel(p), k))
    M['duplas'] = {n: v for n, v in sorted(defs.items()) if len(v) > 1}
    # 2 !important · 4 cor/px soltos
    T = _css_textos()
    M['important'] = {f: t.count('!important') for f, t in T.items()}
    M['soltos'] = {f: len(re.findall(r'#[0-9a-fA-F]{3,8}\b', _sem_root(t))) + len(re.findall(r'(?<![\w.-])\d+(?:\.\d+)?px\b', _sem_root(t))) for f, t in T.items()}
    # 3 arquivos
    M['arquivos'] = sorted(_rel(p) for p in js)
    # 5a seletor em mais de um bloco (fora de @media: cada bloco conta; o mesmo seletor numa @media é variação, não cópia)
    sel = {}
    for f, t in T.items():
        t2 = re.sub(r'/\*.*?\*/', '', t, flags=re.S); t2 = re.sub(r'@(media|supports|container)[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}', '', t2)
        c = collections.Counter(s.strip() for bloco in re.findall(r'([^{}]+)\{[^{}]*\}', t2) for s in bloco.split(',') if s.strip() and not s.strip().startswith('@'))
        sel[f] = {s: n for s, n in sorted(c.items()) if n > 1}
    M['seletores'] = sel
    # 5b a mesma frase da tela (aspas, 3+ palavras com letras) em 2+ arquivos
    fr = collections.defaultdict(set)
    for p in js:
        for s in re.findall(r"'([^'\n]{12,80})'|\"([^\"\n]{12,80})\"", open(p, encoding='utf-8').read()):
            s = (s[0] or s[1]).strip()
            if len(re.findall(r'[A-Za-zÀ-ú]{2,}', s)) >= 3 and not re.search(r'[<>{}=;()\[\]/\\]|https?:|\.\w{2,4}$|\d+px|serif', s): fr[s].add(_rel(p))
    M['frases'] = {s: sorted(v) for s, v in sorted(fr.items()) if len(v) > 1}
    # 5c assuntos com nome
    M['assuntos'] = {a: sorted({_rel(p) for p in js if re.search(rx, open(p, encoding='utf-8').read())}) for a, rx in ASSUNTOS.items()}
    M['assuntos_css'] = {s: sum(len(re.findall(r'(?:^|[}\s,])' + re.escape(s) + r'\s*\{', t)) for t in T.values()) for s in ('.ulin',)}
    return M
def compara(M, B):
    """Lista o que PIOROU em relação à foto B (cada item = uma frase para o relatório)."""
    P = []
    for n, v in M['duplas'].items():
        if len(v) > len(B['duplas'].get(n, [v[0]])): P.append('definida %d× (era %d×): %s — %s' % (len(v), len(B['duplas'].get(n, [1])), n, ', '.join(v)))
    for k, rot in (('important', '"!important"'), ('soltos', 'cor/px fora dos tokens')):
        for f, n in M[k].items():
            if n > B[k].get(f, 0): P.append('%s subiu em %s: %d → %d' % (rot, f, B[k].get(f, 0), n))
    for a in sorted(set(M['arquivos']) - set(B['arquivos'])):
        partes = a.split(os.sep)
        if len(partes) < 3 or partes[1] not in PASTAS_FAMILIA: P.append('arquivo novo fora de família: %s (vai em src/familias/<família>/ ou nucleo/estilo/cerebro/atualiza)' % a)
        if re.search(r'(?<![a-z])[sv]\d{3}(?!\d)', os.path.basename(a)): P.append('nome de sessão/versão no arquivo: %s' % a)
    for f, d in M['seletores'].items():
        for s, n in d.items():
            if n > B['seletores'].get(f, {}).get(s, 1): P.append('seletor %s escrito em %d blocos em %s (era %d)' % (s, n, f, B['seletores'].get(f, {}).get(s, 1)))
    for s, v in M['frases'].items():
        if len(v) > len(B['frases'].get(s, [v[0]])): P.append('a mesma frase em %d arquivos: "%s" — %s' % (len(v), s[:50], ', '.join(v)))
    for a, v in M['assuntos'].items():
        if len(v) > len(B['assuntos'].get(a, [None])): P.append('assunto "%s" decidido em %d arquivos (era %d): %s' % (a, len(v), len(B['assuntos'].get(a, [1])), ', '.join(v)))
    for s, n in M['assuntos_css'].items():
        if n > B['assuntos_css'].get(s, 1): P.append('%s escrito %d× no CSS (era %d)' % (s, n, B['assuntos_css'].get(s, 1)))
    return P
def resumo(M):
    return {'definidas 2×': len(M['duplas']), '!important': sum(M['important'].values()), 'cor/px soltos': sum(M['soltos'].values()),
            'seletores repetidos': sum(len(d) for d in M['seletores'].values()), 'frases em 2+ arquivos': len(M['frases']),
            'assuntos em 2+ arquivos': sum(1 for v in M['assuntos'].values() if len(v) > 1), '.ulin no CSS': M['assuntos_css'].get('.ulin', 0)}
def foto(M=None):
    M = M or mede(); json.dump(M, open(BASE, 'w'), ensure_ascii=False, indent=1); return M
def confere(aperta=True):
    """(pioras, resumo de hoje, melhorou?) — se nada piorou e algo melhorou, a foto desce sozinha (catraca)."""
    M = mede()
    if not os.path.exists(BASE): foto(M); return [], resumo(M), False
    B = json.load(open(BASE)); P = compara(M, B)
    rb, rm = resumo(B), resumo(M); melhor = any(rm[k] < rb[k] for k in rm)
    if aperta and not P and melhor: foto(M)
    return P, rm, melhor
# ============ 6. BORDAS INTEIRAS (dono 30/11 07:30): borda, contorno (outline) ou anel (box-shadow 0 0 0 Npx) com número quebrado ============
# Nenhuma tela desenha meio ponto (PC 1 px × celular 1,33 px). O que existia em 30/11 está em bordas_base.json (aviso até a Fila 125); o NOVO trava.
BORDAS_BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bordas_base.json')
REGRA = re.compile(r'(border(?:-[a-z]+)*|outline(?:-[a-z]+)*)\s*:\s*([^;}]*)|box-shadow\s*:\s*([^;}]*)')
def bordas_quebradas(css):
    """[(seletor, 'propriedade: valor')] com px quebrado em borda/contorno/anel."""
    out = []
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)   # comentários fora
    for bloco in re.finditer(r'([^{}]+)\{([^{}]*)\}', css):
        sel = ' '.join(bloco.group(1).split())[-80:]
        for m in REGRA.finditer(bloco.group(2)):
            if m.group(3) is not None:   # anel: box-shadow 0 0 0 Npx (sombra sem desfoque = uma borda)
                if re.search(r'(?:^|,)\s*(?:inset\s+)?0(?:px)?\s+0(?:px)?\s+0(?:px)?\s+-?\d*\.\d+px', m.group(3)): out.append((sel, 'box-shadow: ' + m.group(3).strip()))
            elif 'radius' in m.group(1) or 'spacing' in m.group(1) or m.group(1).startswith('border-image'): continue   # canto e espaço não são linha
            elif re.search(r'-?\d*\.\d+px', m.group(2)): out.append((sel, '%s: %s' % (m.group(1), m.group(2).strip())))
    return out
def confere_bordas(arquivos, base=None):
    """(novas, conhecidas): as novas TRAVAM; as conhecidas (base de 30/11) só avisam."""
    base = base or BORDAS_BASE; base = set(map(tuple, json.load(open(base)))) if os.path.exists(base) else set()
    todas = [(os.path.basename(f), s, r) for f in arquivos if os.path.exists(f) for s, r in bordas_quebradas(open(f, encoding='utf-8').read())]
    return [x for x in todas if x not in base], [x for x in todas if x in base]
def grava_base_bordas(arquivos, base=None):
    json.dump(sorted(set((os.path.basename(f), s, r) for f in arquivos for s, r in bordas_quebradas(open(f, encoding='utf-8').read()))), open(base or BORDAS_BASE, 'w'), ensure_ascii=False, indent=0)

import subprocess
# ============ 7. PALAVRAS APOSENTADAS (dono 30/11 09:16): a palavra velha virou RETRATO (a tela como está) e PROJETO (o esboço aprovado) ============
# Nenhuma volta no que é VIVO (o Argus, as regras, o mapa, a Fila, as ferramentas e os workflows). A história fica como foi escrita
# (lista viva, memória, recados, work/sNNN, obsoletos). A sessão também mudou de nome: RETRATOS (dono 30/11 14:26).
APOSENTADAS = [(re.compile(r'(?<![A-Za-zÀ-ú])(?:[Pp]lantas?|PLANTAS?)(?![A-Za-zÀ-ú])'), 'a palavra velha → retrato / projeto (dono 30/11 09:16)')]   # [aposentada]: a única linha que pode escrevê-la
# só a PALAVRA inteira (e o plural): "plantão" (o Argus de plantão, 02/12) e "plantados" (defeitos plantados) são outras palavras
VIVO = ['work/stella/robos/argus', 'CLAUDE.md', 'docs/APP-MAPA.md', 'docs/status/cabecalho.md', 'docs/status/fila', 'docs/SITE-COMO-FUNCIONA.md', 'tools', '.github']
HISTORIA = ('work/obsoletos/',)
TEXTO = ('.py', '.js', '.mjs', '.md', '.json', '.yml', '.yaml', '.sh', '.txt', '.html', '.css', '.bat')
def palavras_aposentadas(repo=R):
    """[(arquivo, linha, palavra, motivo)] — o que é vivo e ainda usa uma palavra aposentada (nome de arquivo também conta)."""
    fs = subprocess.run(['git', '-C', repo, 'ls-files'] + VIVO, capture_output=True, text=True).stdout.split(); out = []
    for f in fs:
        if f.startswith(HISTORIA): continue
        for rx, mot in APOSENTADAS:
            if rx.search(os.path.basename(f)): out.append((f, 0, rx.search(os.path.basename(f)).group(0), mot))
        if not f.endswith(TEXTO): continue
        try: T = open(os.path.join(repo, f), encoding='utf-8').read().split('\n')
        except (OSError, UnicodeDecodeError): continue
        for i, l in enumerate(T, 1):
            if '[aposentada]' in l: continue
            for rx, mot in APOSENTADAS:
                m = rx.search(l)
                if m: out.append((f, i, m.group(0), mot))
    return out

# ============ FASE 2 (dono 30/11 09:32, Parte 11a do PLANO-ARGUS): o que o commit APAGA ============
# Antes de publicar, o que sai do código entre o publicado (origin/main) e o commit (HEAD) é cruzado com:
#  a) a COBERTURA do explorador (o que RODOU no passeio do app, guardada por commit em dados/cobertura_app.json): apagar o que roda = FALHA;
#     cobertura medida SEMPRE no relógio de verdade (o tempo de mentira da foto faria o código de temporizador parecer morto)
#  b) a LISTA DE CORTES do dono: linhas da lista viva com "DONO: SAI" e os nomes entre crases — corte fora dela = FALHA (regra 12d)
#  c) o BACKUP (regra 8): um ramo backup-AAAA-MM-DD-antes-<assunto> no GitHub que contém o publicado e NÃO o corte, e que monta (build.js)
#  d) o corte não pode mexer nos Retratos (work/stella/robos/argus/retratos) no mesmo commit — senão a foto nova esconderia a diferença
#  e) o número de testes (tests/run.py e provas do Argus) só sobe (catraca na foto de hoje)
LISTA = os.path.join(R, 'docs', 'FALTA-APROVAR-15-11.md'); COB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dados', 'cobertura_app.json')
PROVAS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'provas')
FONTES = {'app': ['src', 'functions', 'www/style.css', 'www/index.html', 'www/loja'], 'site': ['.']}   # www/app.js é montado do src/ (não conta)
DEF = (re.compile(r'^\s*function\s+([A-Za-z_$][\w$]*)\s*\('), re.compile(r'\b((?:ACT|window)\.[A-Za-z_$][\w$]*)\s*=\s*(?:function|\(|async|[A-Za-z_$][\w$]*\s*=>)'))
def _git(repo, *a): return subprocess.run(['git', '-C', repo] + list(a), capture_output=True, text=True).stdout
def _nomes(texto):
    n = set()
    for l in texto.split('\n'):
        for rx in DEF: n.update(rx.findall(l))
    return n
def _arvore(repo, ref, fontes):
    """{arquivo: texto} dos .js e .css/.html das fontes no ref."""
    T = {}
    for f in _git(repo, 'ls-tree', '-r', '--name-only', ref, '--', *fontes).split():
        if f.endswith(('.js', '.css', '.html')) and not f.endswith(('www/app.js', '.min.js')): T[f] = _git(repo, 'show', '%s:%s' % (ref, f))
    return T
def _seletores(T):
    S = set()
    for f, t in T.items():
        if f.endswith('.html'): t = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', t, re.S))
        elif not f.endswith('.css'): continue
        t = re.sub(r'/\*.*?\*/', '', t, flags=re.S)
        S.update(x.strip() for b in re.findall(r'([^{}@]+)\{', t) for x in b.split(',') if x.strip() and not x.strip()[0].isdigit() and x.strip() not in ('from', 'to'))
    return S
def apagados(repo, de, ate='HEAD', setor='app'):
    """O que existia em `de` e não existe mais em `ate` (mudar de arquivo não é apagar)."""
    A_, B_ = _arvore(repo, de, FONTES[setor]), _arvore(repo, ate, FONTES[setor])
    na = {n for f, t in A_.items() if f.endswith('.js') for n in _nomes(t)}; nb = {n for f, t in B_.items() if f.endswith('.js') for n in _nomes(t)}
    st = _git(repo, 'diff', '--shortstat', de, ate, '--', *FONTES[setor]); m = re.search(r'(\d+) deletion', st)
    return {'funcoes': sorted(na - nb), 'seletores': sorted(_seletores(A_) - _seletores(B_)), 'arquivos': sorted(set(A_) - set(B_)), 'linhas': int(m.group(1)) if m else 0}
def excecao_do_dono(versao, lista=LISTA):
    """A EXCEÇÃO DO DONO para a limpeza "nada pode piorar" NUMA versão só (dono 06/12 09:12: a limpeza grande fica depois do teste
    único — "exceção só para a limpeza neste selo da v655"): a linha da lista viva com DONO + EXCEÇÃO + limpeza + vNNN. Devolve a linha
    (o selo mostra de onde veio) ou None. Vale para a versão escrita nela e mais nenhuma: a próxima volta a travar."""
    alvo = re.compile(r'\bv%d\b' % int(versao))
    for l in open(lista, encoding='utf-8'):
        if 'DONO' in l and 'EXCEÇÃO' in l.upper() and 'limpeza' in l.lower() and alvo.search(l): return l.strip()[:300]
    return None
def cortes_aprovados(lista=LISTA):
    """Os nomes entre crases das linhas da lista viva com 'DONO: SAI' (o dono disse "sai" vendo a foto de onde veio)."""
    return {n for l in open(lista, encoding='utf-8') if 'DONO: SAI' in l for n in re.findall(r'`([^`]+)`', l)}
def guarda_cobertura(rodou, commit, cob=COB):
    """A porta completa guarda o que RODOU no passeio (relógio de verdade), por commit — a FASE 2 usa a do commit publicado."""
    D = json.load(open(cob)) if os.path.exists(cob) else {}
    D[commit] = {'rodou': sorted(rodou), 'data': __import__('time').strftime('%d/%m/%Y %H:%M')}
    for k in sorted(D, key=lambda k: D[k]['data'])[:-10]: D.pop(k, None)   # guarda as 10 últimas
    json.dump(D, open(cob, 'w'), ensure_ascii=False, indent=0)
def _backup(repo, de, ate):
    """O ramo backup-AAAA-MM-DD-antes-<assunto> que tem o publicado (de) e não tem o corte (ate); monta? → (nome, problema)."""
    _git(repo, 'fetch', '-q', 'origin', '+refs/heads/backup-*:refs/remotes/origin/backup-*')
    for r in _git(repo, 'branch', '-r', '--list', 'origin/backup-*').split():
        if not re.match(r'origin/backup-\d{4}-\d{2}-\d{2}-antes-.+', r): continue
        tem_de = subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', de, r]).returncode == 0
        tem_corte = subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', ate, r]).returncode == 0
        if tem_de and not tem_corte:
            if os.path.exists(os.path.join(repo, 'build.js')):   # confere que o backup MONTA (abre e roda: o mesmo build.js do app)
                c = '/tmp/argus_backup_' + r.split('/')[-1]; subprocess.run(['rm', '-rf', c]); os.makedirs(c)
                tem = [x for x in ('src', 'www', 'lib', 'build.js') if _git(repo, 'ls-tree', '--name-only', r, x).strip()]; ar = subprocess.run(['git', '-C', repo, 'archive', r] + tem, capture_output=True)
                subprocess.run(['tar', '-x', '-C', c], input=ar.stdout)
                if subprocess.run(['node', 'build.js'], cwd=c, capture_output=True).returncode: return r, 'o backup %s não monta (build.js falhou)' % r
            return r, None
    return None, 'falta o ramo backup-AAAA-MM-DD-antes-<assunto> com o publicado (%s) e sem o corte (regra 8)' % de[:9]
def provas_n(pasta=PROVAS): return sum(open(f, encoding='utf-8').read().count('ok(') for f in glob.glob(os.path.join(pasta, '*.py')))
def confere_fase2(setor='app', repo=None, de='origin/main', ate='HEAD', testes=None, lista=LISTA, cob=COB, base=None, aperta=True):
    """(falhas, resumo). testes = o total de testes do tests/run.py desta rodada (None = não rodou nesta rodada)."""
    repo = repo or (R if setor == 'app' else selo.CAT); base = base or BASE
    de_sha = _git(repo, 'rev-parse', de).strip(); ate_sha = _git(repo, 'rev-parse', ate).strip(); F = []
    # RAMO ATRÁS DO PUBLICADO (06/12 16:40, v655: o app/gravador estava 301 commits atrás e a stellaMesa "sumiu"): o que o ramo não tem
    # parece apagado, e a mensagem pedia "DONO: SAI" de código vivo. Antes de qualquer corte: o ramo tem de conter o publicado.
    if de_sha and ate_sha and subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', de_sha, ate_sha]).returncode != 0:
        return ['o ramo está atrás do main publicado (%s): traga o main antes (git merge origin/main) — sem isso o que o ramo não tem parece '
                'apagado; nada de "DONO: SAI" aqui' % de_sha[:9]], {'funcoes': [], 'seletores': [], 'arquivos': []}
    C = apagados(repo, de_sha, ate_sha, setor); cortou = C['funcoes'] or C['seletores'] or C['arquivos']
    if cortou:
        ok = cortes_aprovados(lista); D = json.load(open(cob)) if os.path.exists(cob) else {}
        rodou = set(D.get(de_sha, {}).get('rodou', [])) if setor == 'app' else None
        for n in C['funcoes']:
            if n in ok: continue   # o dono disse "sai" vendo de onde veio: vale mesmo que rodasse (o tema claro rodava até sair, 06/12 09:12)
            if setor != 'app': F.append('apagou %s, e o site ainda não tem cobertura do explorador (não dá para saber se roda; fatia 11a-2)' % n)
            elif de_sha not in D: F.append('apagou %s, e não há cobertura do commit publicado %s (rode a completa nele) — não dá para saber se roda' % (n, de_sha[:9]))
            elif rodou is not None and n in rodou: F.append('apagou código que RODA: %s (rodou no passeio do commit publicado)' % n)
            F.append('corte fora da lista do dono: %s (falta a linha "DONO: SAI `%s`" na lista viva)' % (n, n))
        for n in C['seletores'] + C['arquivos']:
            if n not in ok: F.append('corte fora da lista do dono: %s (falta "DONO: SAI `%s`")' % (n, n))
        b, prob = _backup(repo, de_sha, ate_sha)
        if prob: F.append(prob)
        mexe = [f for f in _git(repo, 'diff', '--name-only', de_sha, ate_sha).split() if f.startswith('work/stella/robos/argus/retratos/')]
        if mexe: F.append('o corte mexe nos Retratos no mesmo commit (%d arquivos de work/stella/robos/argus/retratos/) — foto nova esconderia a diferença' % len(mexe))
    B = json.load(open(base)) if os.path.exists(base) else {}; T = dict(B.get('testes', {}))
    agora = {'provas': provas_n()} | ({'run': testes} if testes is not None else {})
    for k, v in agora.items():
        if v < T.get(k, 0): F.append('o número de testes caiu: %s %d → %d (só pode subir)' % ('tests/run.py' if k == 'run' else 'provas do Argus', T.get(k, 0), v))
    if aperta and not F and any(v > T.get(k, 0) for k, v in agora.items()) and os.path.exists(base):
        B['testes'] = T | {k: max(v, T.get(k, 0)) for k, v in agora.items()}; json.dump(B, open(base, 'w'), ensure_ascii=False, indent=1)
    return F, C

if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['foto']: M = foto(); print('foto de hoje gravada:', resumo(M))
    else:
        P, r, m = confere(aperta=False); print(r); print('\n'.join(P) or 'nada piorou')
