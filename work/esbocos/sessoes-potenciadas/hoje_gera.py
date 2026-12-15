# O CÓDIGO DA STELLA COMO É HOJE — o desenho NASCE do código (dono 15/12 14:59: "Estuda o codigo, e baseado nele faz o fluxograma de como
# é atualmente, depois pega o circuito e use como referencia, dali ajuste o circuito de como deveria ser"). Nada aqui é escrito à mão:
# cada arquivo .py de work/stella é lido (quem ele importa), posto na CAIXA onde ele mora hoje, e os fios entre as caixas são contados.
# Fio "trocado" = uma caixa de baixo que precisa de uma de cima (o desenho do circuito diz o contrário) ou duas caixas que precisam uma da
# outra. As provas (work/stella/provas, robos/argus/provas, retratos/lotes) ficam fora: são conferência do código, não o sistema.
#   python3 hoje_gera.py [--png]   → hoje.html (+ hoje.png)
import ast, os, sys, html, json, collections, pathlib
RAIZ = next(q for q in pathlib.Path(__file__).resolve().parents if (q / 'work/stella/casa.py').is_file())
S = str(RAIZ / 'work/stella'); AQUI = os.path.dirname(os.path.abspath(__file__))

# a caixa de cada arquivo: (nome que se lê, andar — 0 em cima)
def caixa(r):
    if r.startswith('provas') or '/provas/' in r or 'retratos/lotes' in r: return None
    if r == 'casa.py': return 'CASA'
    if r.startswith('base/'): return 'BASE'
    if r.startswith('memoria/'): return 'MEMÓRIA'
    if r.startswith('escola/'): return 'ESCOLA'
    if r.startswith('ferramentas/gesto'): return 'GESTO'
    if r.startswith('central/'): return 'CENTRAL'
    if r.startswith('cerebro/maos'): return 'MÃOS'
    if r.startswith('cerebro/fonte'): return 'FONTE'
    if r.startswith(('cerebro/voz', 'cerebro/ouvido', 'cerebro/intelecto/voz')): return 'VOZ e OUVIDO'
    if r.startswith('cerebro/intelecto'): return 'INTELECTO'
    if r.startswith('cerebro/'): return 'ESCADA'
    if r.endswith('motor/pede_stella.py'): return 'A CONVERSA'
    if r.endswith('setor_app/ao_vivo.py'): return 'O LABORATÓRIO'
    if r.startswith('robos/argus/') and r.count('/') == 2: return 'O ARGUS'   # o que é dele sem ser conferência (a bateria das sessões dele)
    if r.endswith('motor/casos.py'): return 'OS CASOS'
    if r.startswith('robos/argus'): return 'A CONFERÊNCIA'
    return None

# O PLANO (dono 15/12 14:59: "pega o circuito e use como referencia, dali ajuste o circuito de como deveria ser"): cada arquivo que muda
# de CAIXA e o fio que isso conserta. Com --deve o MESMO código é contado de novo com estas mudanças: o desenho mostra o que sobra de fio
# trocado — nada é prometido à mão. (arquivo de hoje → (caixa nova, o lugar novo, por quê))
PLANO = {
    'central/ciclo_':                       None,
    'cerebro/ciclo.py':                     ('CENTRAL', 'central/ciclo.py', 'o ciclo manda estudar e pedir trabalho: é de quem recebe e reparte, não da escada'),
    'central/video.py':                     ('MÃOS', 'cerebro/maos/video.py', 'é o vídeo do aparelho das mãos'),
    'central/quem.py':                      ('INTELECTO', 'cerebro/intelecto/quem.py', 'ler a quem a frase fala é ler a frase'),
    'robos/argus/motor/pede_stella.py':     ('A CONVERSA', 'cerebro/responde.py', 'responder a frase é do cérebro, não da conferência do Argus (conversa.py já existe na memória)'),
    'robos/argus/setor_app/ao_vivo.py':     ('CENTRAL', 'central/laboratorio.py', 'a porta do laboratório é da mesa (central/sala.py)'),
    'robos/argus/motor/casos.py':           ('O ARGUS', 'robos/argus/casos.py', 'ler os erros do app é ofício do Argus, não peça do motor da conferência'),
    'escola/placar.py':                     ('MEMÓRIA', 'memoria/placar.py', 'o placar é um caderno: a escola, a escada e a voz anotam nele'),
    'ferramentas/gesto/porta.py':           ('VOZ e OUVIDO', 'cerebro/gesto/gesto.py', 'ferramenta da placa, irmã da voz'),
    'ferramentas/gesto/detalhe.py':         ('VOZ e OUVIDO', 'cerebro/gesto/detalhe.py', 'idem'),
    'ferramentas/gesto/regua.py':           ('VOZ e OUVIDO', 'cerebro/gesto/mede_video.py', 'idem (ninguém a chama: só à mão)'),
}
PLANO.pop('central/ciclo_')
# peças que saem de um arquivo para outro (não mudam o arquivo inteiro): escritas aqui para o desenho dizer, e conferidas à mão no código
PECAS = [('o crachá e o falar com a nuvem do teste', 'central/ponte_stella.py + 9 cópias', 'base/nuvem.py', 'hoje escrito em 10 arquivos; a base e a conferência sobem à central só por causa do crachá'),
         ('olhar a foto (olha_foto, frase)', 'robos/argus/motor/pede_stella.py', 'cerebro/visao.py', 'a conferência chama a conversa só para isto'),
         ('quem sou (quem_sou)', 'central/vigia.py', 'casa.py', 'a ferramenta "onde estou" sobe à central só para isto'),
         ('as palavras da frase (palavras)', 'fonte/confere.py · memoria/indice.py · voz · escola', 'cerebro/intelecto/porta.py', 'a mesma função em 5 arquivos; a memória chama a fonte só para isto'),
         ('o perigo (os botões que nunca se tocam)', 'robos/argus/motor/perigo.py', 'cerebro/maos/perigo.py', 'é a regra das mãos; a conferência a usa de lá')]
DEVE = '--deve' in sys.argv
ANDAR = {'CENTRAL': 0, 'A CONVERSA': 1, 'O LABORATÓRIO': 1, 'ESCADA': 2, 'FONTE': 2, 'INTELECTO': 2, 'MÃOS': 2, 'VOZ e OUVIDO': 2,
         'MEMÓRIA': 3, 'ESCOLA': 3, 'A CONFERÊNCIA': 4, 'GESTO': 4, 'O ARGUS': 4, 'OS CASOS': 4, 'BASE': 5, 'CASA': 6}
O_QUE = {'CENTRAL': 'o plantão, a ponte, o vigia, a sala, a sessão de trabalho', 'A CONVERSA': 'um arquivo: pede_stella.py',
         'O LABORATÓRIO': 'um arquivo: ao_vivo.py', 'ESCADA': 'escolhe o motor · o ciclo · a visão', 'FONTE': 'ferramentas · caminhos · confere',
         'INTELECTO': 'lê a frase (o menor: desligado)', 'MÃOS': 'tocar · o aparelho · o olho', 'VOZ e OUVIDO': 'gerar a fala, julgar, escutar',
         'MEMÓRIA': 'aprende · estudo · planos · caderno', 'ESCOLA': 'treinar e medir', 'A CONFERÊNCIA': 'retrato, comparador, toques, porta, selo',
         'GESTO': 'o rosto que se move (placa)', 'O ARGUS': 'o que é só dele: a bateria das sessões', 'OS CASOS': 'os erros do app', 'BASE': 'cotas · guarda', 'CASA': 'o endereço de tudo'}
MORA_HOJE = {'A CONVERSA': 'mora em robos/argus/motor', 'O LABORATÓRIO': 'mora em robos/argus/setor_app', 'OS CASOS': 'mora em robos/argus/motor', 'GESTO': 'mora em ferramentas/ (fora do cérebro)'}

_caixa_hoje = caixa
def caixa(r): return PLANO[r][0] if DEVE and r in PLANO else _caixa_hoje(r)
MORA = {} if DEVE else MORA_HOJE
if DEVE: ANDAR['A CONVERSA'] = 2; O_QUE['A CONVERSA'] = 'responde a frase: memória → escada → fonte'
arqs = {}
for d, ds, fs in os.walk(S):
    ds[:] = [x for x in ds if x != '__pycache__']
    for f in fs:
        if f.endswith('.py'):
            r = os.path.relpath(os.path.join(d, f), S).replace(os.sep, '/')
            if caixa(r): arqs[r] = open(os.path.join(d, f), encoding='utf-8').read()
por_nome = collections.defaultdict(list)
for r in arqs: por_nome[os.path.basename(r)[:-3]].append(r)

def resolve(de, nome):
    """o arquivo que `de` importa quando escreve `import nome` (há nomes repetidos: o da mesma pasta, depois o da mesma caixa)"""
    c = por_nome.get(nome, [])
    if len(c) <= 1: return c[0] if c else None
    m = [x for x in c if os.path.dirname(x) == os.path.dirname(de)] or [x for x in c if caixa(x) == caixa(de)]
    if m: return m[0]
    fora = {'aprende': 'memoria/aprende.py', 'estudo': 'memoria/estudo.py', 'confere': 'cerebro/fonte/confere.py', 'plantao': 'central/plantao.py'}
    return fora.get(nome) if fora.get(nome) in c else None

linhas, n_arq, fios = collections.Counter(), collections.Counter(), collections.defaultdict(list)
for r, t in arqs.items():
    ca = caixa(r); linhas[ca] += t.count('\n') + 1; n_arq[ca] += 1
    nomes = set()
    for n in ast.walk(ast.parse(t)):
        if isinstance(n, ast.Import): nomes |= {x.name.split('.')[0] for x in n.names}
        elif isinstance(n, ast.ImportFrom) and n.module: nomes |= {n.module.split('.')[0]} | {x.name for x in n.names}
    for nome in sorted(nomes):
        b = resolve(r, nome)
        if b and caixa(b) != ca: fios[(ca, caixa(b))].append('%s → %s' % (os.path.basename(r)[:-3], nome))
if DEVE:   # os fios que as PEÇAS tiram (cada um aberto e lido em 15/12: guarda→cracha, aovivo→cracha, porta→olha_foto, ferramentas→quem_sou, aprende/ata→palavras)
    SAEM = {('BASE', 'CENTRAL'): ('guarda →',), ('A CONFERÊNCIA', 'CENTRAL'): ('aovivo → ponte_stella',), ('A CONFERÊNCIA', 'A CONVERSA'): ('porta → pede_stella',),
            ('FONTE', 'CENTRAL'): ('ferramentas → vigia',)}
    for k, pref in SAEM.items():
        if k in fios:
            fios[k] = [x for x in fios[k] if not x.startswith(pref)]
            if not fios[k]: del fios[k]
_nomes = collections.defaultdict(list)   # o nome de cada arquivo (no --deve: o nome novo do plano)
for r in arqs: _nomes[os.path.basename(PLANO[r][1] if DEVE and r in PLANO else r)[:-3]].append(os.path.dirname(PLANO[r][1]) + '/x' if DEVE and r in PLANO else r)
repetidos = {k: v for k, v in _nomes.items() if len(v) > 1 and k != '__init__'}

# três fatos, cada um contado no código (nenhum depende de opinião):
ciclos = [(a, b, fios[(a, b)], fios[(b, a)]) for (a, b) in sorted(fios) if a < b and (b, a) in fios and 'CASA' not in (a, b)]   # um precisa do outro
sobem = [(a, b, q) for (a, b), q in sorted(fios.items()) if b in ('CENTRAL', 'A CONVERSA') and ANDAR[a] > ANDAR[b] and (b, a) not in fios]   # o de baixo chama quem recebe o dono
na_conf = [(a, q) for (a, b), q in sorted(fios.items()) if b == 'A CONFERÊNCIA' and a != 'CENTRAL']   # usam peças da conferência do Argus sem ser conferência
trocados = ciclos + sobem
e = html.escape
def cx(nome):
    solto = nome in MORA
    return ('<div class="cx%s"><b>%s</b><i>%s</i><s>%d arquivo%s · %s linhas</s>%s</div>' %
            (' solto' if solto else '', e(nome), e(O_QUE[nome]), n_arq[nome], '' if n_arq[nome] == 1 else 's', format(linhas[nome], ',').replace(',', '.'),
             '<u>%s</u>' % e(MORA[nome]) if solto else ''))
andares = collections.defaultdict(list)
for nome in ANDAR:
    if n_arq[nome]: andares[ANDAR[nome]].append(nome)
ROT = {0: 'QUEM RECEBE O DONO', 1: 'FORA DO LUGAR, NO MEIO DO CAMINHO', 2: 'O CÉREBRO', 3: 'O QUE ELE SABE', 4: 'O OFÍCIO DO ARGUS e os soltos', 5: 'O CHÃO', 6: ''}
corpo = ['<h1>O código da Stella ' + ('como DEVE FICAR' if DEVE else 'como é HOJE') + '</h1><p class="sub">' + ('o mesmo código, contado com o plano de mudanças' if DEVE else 'tirado do próprio código') + ' em 15/12 · %d arquivos · %s linhas (sem as provas)</p>' %
         (sum(n_arq.values()), format(sum(linhas.values()), ',').replace(',', '.'))]
for k in sorted(andares):
    corpo.append('<div class="and"><em>%s</em><div class="fila">%s</div></div>' % (ROT[k], ''.join(cx(n) for n in andares[k])))
if DEVE:
    corpo.append('<h2>O que muda de lugar <small>(%d arquivos e %d peças) — cada mudança conserta um fio</small></h2><ul class="mud">' % (len(PLANO), len(PECAS)))
    for r, (cx_, novo, pq) in PLANO.items(): corpo.append('<li><b>%s</b> → <b>%s</b><span>%s</span></li>' % (e(r), e(novo), e(pq)))
    for nome, de, para, pq in PECAS: corpo.append('<li><b>%s</b>: %s → <b>%s</b><span>%s</span></li>' % (e(nome), e(de), e(para), e(pq)))
    corpo.append('</ul>')
corpo.append('<h2>Um precisa do outro <small>(%d pares) — não dá para mexer num sem o outro</small></h2><ol>' % len(ciclos))
for a, b, q1, q2 in ciclos:
    corpo.append('<li><b>%s</b> ⇄ <b>%s</b><span>%s</span><span>%s</span></li>' % (e(a), e(b), e(' · '.join(sorted(set(q1))[:5])), e(' · '.join(sorted(set(q2))[:5]))))
corpo.append('</ol><h2>O de baixo chamando quem recebe o dono <small>(%d)</small></h2><ol>' % len(sobem))
for a, b, q in sobem:
    corpo.append('<li><b>%s</b> precisa de <b>%s</b><span>%s</span></li>' % (e(a), e(b), e(' · '.join(sorted(set(q))[:6]))))
corpo.append('</ol><h2>Usam peças da conferência do Argus sem ser conferência <small>(%d)</small></h2><ol>' % len(na_conf))
for a, q in na_conf:
    corpo.append('<li><b>%s</b><span>%s</span></li>' % (e(a), e(' · '.join(sorted(set(q))[:8]))))
corpo.append('</ol><h2>O mesmo nome em arquivos diferentes <small>(%d)</small></h2><ul>' % len(repetidos))
for k, v in sorted(repetidos.items(), key=lambda x: -len(x[1])):
    corpo.append('<li><b>%s.py</b> ×%d<span>%s</span></li>' % (e(k), len(v), e(' · '.join(os.path.dirname(x) for x in sorted(v)))))
corpo.append('</ul><p class="pe">amarelo tracejado = está numa pasta que não é a dele · o desenho se refaz sozinho: python3 hoje_gera.py --png</p>')

W = 1080
PAGINA = '''<!doctype html><html lang="pt"><head><meta charset="utf-8"><title>O código da Stella como é hoje</title><style>
body{margin:0;background:#05080c;color:#e9dcb5;font-family:Inter,Roboto,Arial,sans-serif;width:%dpx}
main{padding:32px}
h1{font-size:40px;margin:0 0 8px;color:#d4a843} .sub{margin:0 0 24px;color:#8fa0b6;font-size:22px}
h2{font-size:30px;color:#d4a843;margin:40px 0 16px} h2 small{display:block;font-size:20px;color:#8fa0b6;font-weight:400;margin-top:4px}
.and{border-left:4px solid #223043;padding:8px 0 8px 16px;margin-bottom:16px} .and em{display:block;font-style:normal;font-size:18px;letter-spacing:2px;color:#8fa0b6;margin-bottom:8px}
.fila{display:flex;flex-wrap:wrap;gap:12px}
.cx{flex:1 1 300px;background:#0e1620;border:2px solid #2f4057;border-radius:14px;padding:14px 16px}
.cx b{display:block;font-size:26px;color:#fff} .cx i{display:block;font-style:normal;font-size:19px;color:#c9d3df;margin:4px 0}
.cx s{display:block;text-decoration:none;font-size:18px;color:#8fa0b6} .cx u{display:block;text-decoration:none;font-size:18px;color:#f2c94c;margin-top:6px}
.cx.solto{border:2px dashed #f2c94c}
ol,ul{margin:0;padding-left:44px} li{font-size:23px;margin-bottom:14px;color:#ff8f8f} ul li{color:#f2c94c} ul.mud li{color:#7fe0a8}
li b{color:#fff} li span{display:block;font-size:18px;color:#8fa0b6;margin-top:2px}
.pe{color:#8fa0b6;font-size:18px;margin-top:32px}
</style></head><body><main>%s</main></body></html>''' % (W, '\n'.join(corpo))
open(os.path.join(AQUI, ('deve' if DEVE else 'hoje') + '.html'), 'w', encoding='utf-8').write(PAGINA)
json.dump({'arquivos': dict(n_arq), 'linhas': dict(linhas), 'ciclos': [[a, b, sorted(set(q1)), sorted(set(q2))] for a, b, q1, q2 in ciclos], 'sobem': [[a, b, sorted(set(q))] for a, b, q in sobem], 'na_conferencia': [[a, sorted(set(q))] for a, q in na_conf], 'repetidos': repetidos,
           'fios': {'%s → %s' % k: sorted(set(v)) for k, v in fios.items()}}, open(os.path.join(AQUI, ('deve' if DEVE else 'hoje') + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if '--png' in sys.argv:
    import subprocess
    subprocess.run(['node', '-e', "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:900},deviceScaleFactor:1});await p.goto('file://%s');await p.waitForTimeout(300);await p.screenshot({path:'%s',fullPage:true});await b.close();})()" % (W, os.path.join(AQUI, ('deve' if DEVE else 'hoje') + '.html'), os.path.join(AQUI, ('deve' if DEVE else 'hoje') + '.png'))], check=True)
print('ok: %d caixas · %d pares que precisam um do outro · %d que sobem · %d nomes repetidos' % (len([n for n in n_arq if n_arq[n]]), len(ciclos), len(sobem), len(repetidos)))
