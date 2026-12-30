#!/usr/bin/env python3
"""O esboço "a Biblioteca só com o que é útil" (30/12/2026): o app de VERDADE (LaFouch Teste v815), mudando só o que o PC conta.
HOJE = o que o código do PC monta agora (os nomes de aula_ao_vivo.caderno_de; as páginas contadas no PC em 30/12 08:23).
PROPOSTA = os livros que ela lê (as matérias de escola/intelecto/base, uma página a cada 1.200 letras) + o que é dela.
uso: python3 gera.py <pasta do app (www)>"""
import sys, os, json, math, glob, subprocess, time, socket
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')); sys.path[:0] = [os.path.join(R, 'work/kit'), os.path.join(R, 'work/stella/escola'), os.path.join(R, 'work/stella')]
import sim, casa, aula_ao_vivo as A
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); WWW = sys.argv[1]; PORTA = 8831
PROVAS = {'portugues': 31269, 'espanhol': 28536, 'contas': 11527, 'programacao': 10831, 'pensar': 10511, 'duas-linguas': 10262, 'frase-elaborada': 8848, 'atendimento': 6884, 'leitura': 6500, 'biblia': 5326, 'situacao': 5023,
          'mapa-da-biblia': 4106, 'conversa': 3968, 'mundo': 3872, 'montar-frase': 3554, 'tecnologia': 2304, 'matematica': 2176, 'lingua-real': 2014, 'privacidade': 1776, 'cores': 1722, 'historia': 1452, 'geografia': 1284,
          'trabalho': 1140, 'ciencias': 671, 'marketing': 618, 'pos-venda': 588, 'convivencia': 586, 'vendas': 540, 'ingles': 494, 'optica': 366, 'ouvir': 360, 'entonacao': 302, 'vocabulario': 300, 'contexto': 270,
          'resposta-do-dono': 124, 'fala-em-linhas': 80, 'a-fala-resolve': 75, 'tempo-livre': 72, 'artes': 60}   # páginas de prova por matéria (PC, 30/12 08:23)
LIVRE = {'Diário': 144 + 51 + 50 + 22, 'Desenhos': 26}   # o que ela escreveu, anotou, perguntou e pediu · o que desenhou (central/caderno.jsonl)

def estantes(tem):
    E = [(l.split(':', 1)[0].strip(), [c.strip() for c in l.split(':', 1)[1].split('·')]) for l in open(casa.escola('ESTANTES.txt'), encoding='utf-8').read().split('\n') if ':' in l and not l.startswith('#')]
    E[-1][1].extend(sorted(set(tem) - {c for _, C in E for c in C}))
    return [{'e': e, 'c': C} for e, C in ((e, [c for c in C if c in tem]) for e, C in E) if C]

def hoje():
    n = {}
    for m, p in PROVAS.items(): c = A.caderno_de(m); n[c] = n.get(c, 0) + p
    for d in A.materias(): n.setdefault(A.caderno_de(os.path.basename(d)), 0)
    for c, p in LIVRE.items(): n[c] = n.get(c, 0) + p
    return estantes(n), n

LIVROS = [('situacao', 'O que fazer'), ('com-quem-fala', 'Com quem ele fala'), ('de-quem-e', 'De quem é'), ('o-que-ainda-vale', 'O que ainda vale'), ('saber-ou-imaginar', 'Saber ou imaginar'), ('vontade', 'A vontade dela'),
          ('fala-em-conversa', 'Fala em conversa'), ('fala-em-linhas', 'Fala em linhas'), ('resposta-do-dono', 'A resposta do senhor'), ('livro-mestre', 'Livro mestre'), ('tempo-livre', 'Tempo livre'), ('artes', 'Artes')]
def proposta():
    pg = lambda m: math.ceil(sum(len(json.load(open(f, encoding='utf-8')).get('livro', '')) for f in sorted(glob.glob(casa.escola('intelecto', 'base', m, '*.json')))[-1:]) / 1200)
    n = {nome: pg(m) for m, nome in LIVROS}; b = {'Conhecer a Bíblia': len(glob.glob(casa.escola('intelecto', 'base', 'biblia', '*.json'))), 'O mapa da Bíblia': len(glob.glob(casa.escola('intelecto', 'base', 'mapa-da-biblia', '*.json')))}
    d = {'Voz e ouvido': PROVAS['ouvir'] + PROVAS['entonacao'], **LIVRE}
    return [{'e': 'Os livros dela', 'c': list(n)}, {'e': 'A Bíblia, com a Elia', 'c': list(b)}, {'e': 'Dela', 'c': ['Voz e ouvido', 'Desenhos', 'Diário']}], dict(n, **b, **d)

def foto(pg, E, n, saida):
    pg.evaluate("""a => { var S = window.__LF.S; S.stella = { pc: null, estudo: null, material: { aulas: [], frases: {}, estantes: a[0] },
        indice: Object.keys(a[1]).filter(function (c) { return a[1][c]; }).map(function (c, i) { return { id: 'l-' + i, c: c, t: c, d: '', n: a[1][c] }; }), pags: {} }; window.__LF.setView('central'); window.__LF.setView('stbib'); }""", [E, n])
    pg.wait_for_timeout(900); h = pg.evaluate("Math.max(document.documentElement.scrollHeight, (document.getElementById('v-stbib') || {}).scrollHeight || 0) + 120")
    pg.set_viewport_size({'width': 390, 'height': int(h)}); pg.wait_for_timeout(400); pg.screenshot(path=saida); pg.set_viewport_size({'width': 390, 'height': 844})

if socket.socket().connect_ex(('127.0.0.1', PORTA)): subprocess.Popen(['python3', '-m', 'http.server', str(PORTA)], cwd=WWW, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True); time.sleep(1)
with sync_playwright() as pw:
    b = sim.navegador(pw, 'android'); c = sim.contexto(b, 390, 844, toque=True, dpr=2, lingua='pt-BR', escuro=True, movimento=False, sem_trabalhador=True); c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); pg.goto('http://localhost:%d/index.html#test' % PORTA); pg.wait_for_function('window.__LF', timeout=15000); pg.wait_for_timeout(1200)
    foto(pg, *hoje(), '/tmp/bb-hoje.png'); foto(pg, *proposta(), '/tmp/bb-proposta.png'); b.close()
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
I = [Image.open('/tmp/bb-hoje.png'), Image.open('/tmp/bb-proposta.png')]; p, top = 28, 84; W = sum(i.width for i in I) + p * 3; H = max(i.height for i in I) + top + p
B = Image.new('RGB', (W, H), '#1d2330'); d = ImageDraw.Draw(B); x = p
for i, t in zip(I, ('HOJE: provas e matérias que saíram', 'PROPOSTA: os livros dela e o que é dela')): d.text((x, 28), t, font=F(30), fill='#f1dfae'); B.paste(i, (x, top)); x += i.width + p
B.save(os.path.join(AQUI, '1-hoje-e-proposta.jpg'), quality=88); print('ok', B.size, [(e['e'], len(e['c'])) for e in hoje()[0]], [(e['e'], len(e['c'])) for e in proposta()[0]])
