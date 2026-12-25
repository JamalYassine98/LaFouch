# AS AULAS DA ELIA, para o dono ler no celular: a primeira semana e o rascunho da ficha, com a cara aprovada em 25/12 (mudanca.patch). Nada se escreve aqui: o texto é o de
# PRIMEIRA-SEMANA.md e FICHA-rascunho.md, e os versículos, os de work/stella/robos/elia/biblia/livre.txt.   python3 pagina.py <onde gravar o .html>
import base64, html, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); le = lambda *n: open(os.path.join(AQUI, *n), encoding='utf-8').read()
T = dict(l.split('\t') for l in le('..', '..', 'stella', 'robos', 'elia', 'biblia', 'livre.txt').split('\n') if l)
foto = lambda *n: 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(AQUI, *n), 'rb').read()).decode()
def tx(s): return re.sub(r'\*(.+?)\*', r'<i>\1</i>', re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(r'"([^"]*)"', r'“\1”', html.escape(' '.join(s.split()), quote=False))))
def ponto(r): return re.sub(r'(\d)-(\d)', r'\1–\2', r)
def cartao(t, r): return '<blockquote><p>%s</p><cite>%s · Bíblia Livre</cite></blockquote>' % (html.escape(t, quote=False), r)
def trecho(r):
    l, c, a, b = re.fullmatch(r'(.+) (\d+):(\d+)-(\d+)', r).groups()
    return ''.join('<p><sup>%d</sup>%s</p>' % (v, html.escape(T['%s %s:%d' % (l, c, v)], quote=False)) for v in range(int(a), int(b) + 1))


def aula(titulo, corpo):
    nome, r = titulo.split(' — '); n, nome = nome.split(' · ', 1)
    P = [p for p in re.split(r'\n(?=- |> |\n)|\n\n', corpo) if p.strip()]; V, I, S, ontem = [], {}, [], ''
    for p in (' '.join(p.split()) for p in P):
        m = re.fullmatch(r'> (.+) — \*(.+?)\*', p)
        if m: assert T[m[2]] == m[1], m[2]; V.append((m[1], m[2])); S.append(('v', cartao(*V[-1])))
        elif p.startswith('- **'): k, v = re.fullmatch(r'- \*\*(.+?):\*\* (.+)', p).groups(); I[k] = v
        elif p.startswith('*Ontem'): ontem = p.strip('*')
        else: S.append(('p', p))
    de = lambda *ks: ''.join('<p><b>%s</b>%s</p>' % (k, tx(I[k])) for k in ks if k in I)
    falta = next((k for k in I if k.startswith('Se ')), None)
    depois, E = '', []   # o que vem depois da pergunta: o versículo que liga e o "amanhã"; o que começa em negrito ("e as obras?", a NVI) abre num toque, com o que vem a seguir
    for q, s in S[1:]:
        m = re.match(r'\*\*(Se .+?):\*\* ?(.*)', s) if q == 'p' else None
        if m: E.append([m[1].replace('Se vier a pergunta ', 'E se o senhor perguntar ').replace('Se abrir', 'E se o senhor abrir'), '<p>%s</p>' % tx(m[2][:1].upper() + m[2][1:])])
        else:
            h = s if q == 'v' else '<p>%s</p>' % tx(s)
            if E: E[-1][1] += h
            else: depois += h
    livre = I['A pergunta'].split(' *(')
    return ('Antes' if n.startswith('Antes') else n), '''<h2>%s</h2><p class="ou">%s</p>%s
<ol class="ps"><li>Ler</li><li>Entender</li><li>Conversar</li></ol>
%s<details><summary>Ler o trecho inteiro</summary><div class="tr">%s</div></details>
<h3>Ela explica</h3><div class="ex"><img src="ROSTO" alt=""><div>%s</div></div>
<h3>Ela pergunta</h3><div class="ba"><b>Elia</b><p>%s</p></div>%s%s
<h3>E mostra outro versículo</h3>%s%s''' % (tx(nome), ponto(r), '<p class="on">%s</p>' % tx(ontem) if ontem else '', cartao(*V[0]), trecho(r),
        de('Quem fala', 'O que acontecia', 'O que ele quer dizer', 'A palavra do dia', 'As palavras do dia', 'O cuidado'), tx(livre[0]),
        '<details><summary>O que ela espera ouvir</summary><ul>%s</ul></details>' % ''.join('<li>%s</li>' % tx(x[:1].upper() + x[1:].rstrip('.')) for x in I['Uma boa resposta tem'].split(' · ')) if 'Uma boa resposta tem' in I else '<p class="mu">Aqui não há resposta errada: ela só ouve e guarda.</p>',
        '<details><summary>%s, ela diz</summary><p>%s</p></details>' % (falta, tx(I[falta])) if falta else '', depois, ''.join('<details><summary>%s</summary>%s</details>' % (tx(k), v) for k, v in E))


def ficha():
    out = ['<h2>A ficha dela</h2><p class="ou">Rascunho · o que está marcado é ideia minha: mude ou risque</p>']
    for bloco in re.split(r'\n(?=##+ )', le('FICHA-rascunho.md').split('\n## ', 1)[1]):
        L = bloco.split('\n'); t = L[0].lstrip('# ').split(' (')[0]; corpo = [x for x in L[1:] if x.strip()]
        geral = '(proposta)' in L[0]
        if t == 'Para falar': continue
        out.append('<h3>%s</h3>' % html.escape('Três perguntas para o senhor' if t.startswith('Perguntas') else t))
        for x in corpo:
            p = geral or '(proposta)' in x; x = re.sub(r' \((?:proposta|[^)]*\d\d/\d\d[^)]*)\)', '', x)
            out.append('<p class="li%s">%s</p>' % (' pr' if p and not t.startswith('Perguntas') else '', tx(re.sub(r'^(- |\d+\. )', '', x))))
    return ''.join(out)


C = le('PRIMEIRA-SEMANA.md').split('\n## '); A = [aula(*c.split('\n', 1)) for c in C[1:] if not c.startswith('De onde')]
fontes = ''.join('<p>%s</p>' % re.sub(r'(https://[^\s)]+[^\s).])', r'<a href="\1">\1</a>', tx(re.sub(r', `[^`]+`', '', l[2:]))) for l in C[-1].split('\n')[1:] if l.startswith('- '))
V = [('aula-%s' % (n.lower()), n, h) for n, h in A] + [('ficha', 'A ficha', ficha())]
PAG = '''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>As aulas da Elia</title>
<meta name="claude:search" content="Uma amostra de aulas curtas sobre a carta aos Romanos, uma por dia: o trecho para ler, a explicação em três partes, uma pergunta e outro versículo. Fundo escuro, letra de livro e um fio dourado ao lado dos versículos. No fim, o rascunho de como a professora fala. Também chamada de plano de leitura ou estudo bíblico da semana.">
<style>:root{color-scheme:dark;--bg:#040a15;--pa:#0b1a30;--li:#16304d;--fg:#e6f0fb;--mu:#8fa5c1;--ou:#e6c98a}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--fg);font:17px/27px 'Segoe UI',system-ui,-apple-system,sans-serif;overflow-x:clip;overflow-wrap:break-word}
main,header,nav,footer{max-width:600px;margin:0 auto;padding:0 20px}p{margin:0 0 16px;text-wrap:pretty}h1,h2{margin:0;font:400 34px/40px Georgia,'Times New Roman',serif;text-wrap:balance}h2{font-size:30px;line-height:37px}
h3{margin:40px 0 16px;font-size:15px;line-height:20px;font-weight:600;color:var(--mu)}.ou{margin:6px 0 0;font-size:14px;line-height:20px;color:var(--ou)}.on{margin:20px 0 0;font-style:italic;color:var(--mu)}.mu{color:var(--mu)}
header{position:relative}header img{display:block;width:calc(100% + 40px);margin:0 -20px;aspect-ratio:16/8.4;object-fit:cover;object-position:62% 62%;--m:linear-gradient(#000 74%,transparent 98%),radial-gradient(58% 74% at 54% 54%,#000 44%,transparent 100%);-webkit-mask:var(--m);-webkit-mask-composite:source-in;mask:var(--m);mask-composite:intersect}
nav{display:flex;gap:8px;overflow-x:auto;margin-top:24px;margin-bottom:32px;scrollbar-width:none}nav a{flex:none;min-width:44px;height:44px;padding:0 14px;border:1px solid var(--li);border-radius:22px;display:grid;place-items:center;font-size:15px;color:var(--mu);text-decoration:none}nav a[aria-current]{border-color:var(--ou);color:var(--fg);font-weight:600}
.ps{display:flex;gap:8px;margin:28px 0 24px;padding:0;list-style:none}.ps li{flex:1;padding-top:8px;border-top:3px solid var(--ou);font-size:13px;line-height:18px;color:var(--mu)}
blockquote{margin:0 0 16px;padding-left:16px;border-left:2px solid var(--ou)}blockquote p{margin:0;font:400 22px/33px Georgia,'Times New Roman',serif}cite{display:block;margin-top:8px;font-size:13px;line-height:18px;font-style:normal;color:var(--ou)}
details{border-top:1px solid var(--li)}details+details{margin-top:0}details:last-of-type{border-bottom:1px solid var(--li)}summary{display:flex;align-items:center;min-height:52px;cursor:pointer;list-style:none;font-size:16px;line-height:22px}summary::-webkit-details-marker{display:none}summary::after{content:"⌄";margin-left:auto;padding-left:16px;color:var(--mu)}details[open]>summary::after{content:"⌃"}
.tr p,details ul{padding-bottom:0}details ul{margin:0 0 16px;padding-left:20px}details li{margin-bottom:4px}
.tr p{font:400 19px/30px Georgia,'Times New Roman',serif}.tr sup{margin-right:8px;font:600 12px/1 system-ui,sans-serif;color:var(--ou)}
.ex{display:flex;gap:12px}.ex img{flex:none;width:32px;height:32px;border-radius:50%}.ex p b{display:block;margin-bottom:2px;font-size:13px;line-height:18px;font-weight:600;color:var(--ou)}
.ba{margin-bottom:20px;padding:12px 16px;border-radius:12px;background:var(--pa)}.ba b{font-size:13px;line-height:18px;color:var(--mu)}.ba p{margin:2px 0 0;font-size:19px;line-height:28px}
.li{padding-left:16px;border-left:2px solid var(--li)}.pr{border-color:var(--ou)}.pr::after{content:"ideia minha";display:block;margin-top:2px;font-size:13px;line-height:18px;color:var(--ou)}
.pe{display:flex;gap:12px;margin:48px 0 0}.pe a{flex:1;display:grid;place-items:center;min-height:52px;padding:8px 12px;border:1px solid var(--li);border-radius:26px;color:var(--fg);text-align:center;text-decoration:none;font-size:15px;line-height:20px;font-weight:600}.pe a:last-child{border-color:var(--ou)}
footer{margin-top:56px;padding-bottom:48px;font-size:14px;line-height:21px;color:var(--mu)}footer a{color:inherit;overflow-wrap:anywhere}a:focus-visible,summary:focus-visible{outline:2px solid var(--ou);outline-offset:2px}section[hidden]{display:none}</style></head><body>
<header><img src="RETRATO" alt="A Elia lendo a Bíblia"><h1>As aulas da Elia</h1><p class="ou">A primeira semana, em amostra · ela ainda não fala: é o que ela vai ensinar</p></header>
<nav aria-label="As aulas">NAV</nav><main>SECOES</main>
<footer><details><summary>De onde veio cada coisa</summary>FONTES</details><p style="margin-top:24px">O texto: Bíblia Livre, © 2018 Diego Santos, Mario Sérgio e Marco Teles, licença Creative Commons Atribuição 3.0 Brasil, com erros de tecla corrigidos.</p></footer>
<script>{const S=[...document.querySelectorAll('main>section')],N=[...document.querySelectorAll('nav a')];
const abre=rola=>{const k=location.hash.slice(1),i=Math.max(0,S.findIndex(s=>s.dataset.k===k));S.forEach((s,j)=>s.hidden=j!==i);N.forEach((a,j)=>j===i?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
const n=N[i].parentNode;n.scrollLeft=N[i].offsetLeft-n.offsetLeft-(n.clientWidth-N[i].offsetWidth)/2;if(rola)n.scrollIntoView()};
addEventListener('hashchange',()=>abre(true));abre(!!location.hash)}</script></body></html>'''
nav = ''.join('<a href="#%s">%s</a>' % (k, n) for k, n, _ in V); secs = ''
for i, (k, n, h) in enumerate(V):
    antes = '<a href="#%s">‹ %s</a>' % (V[i - 1][0], 'Antes' if V[i - 1][1] == 'Antes' else 'Aula ' + V[i - 1][1]) if i else ''
    prox = '<a href="#%s">%s ›</a>' % (V[i + 1][0], V[i + 1][1] if V[i + 1][1] == 'A ficha' else 'Aula ' + V[i + 1][1]) if i + 1 < len(V) else ''
    secs += '<section data-k="%s"%s>%s<div class="pe">%s%s</div></section>' % (k, ' hidden' if i else '', h, antes, prox)
PAG = PAG.replace('NAV', nav, 1).replace('SECOES', secs, 1).replace('FONTES', fontes, 1).replace('RETRATO', foto('elia-169.jpg'), 1).replace('ROSTO', foto('rosto.jpg'))
open(sys.argv[1], 'w', encoding='utf-8').write(PAG); print(len(A), 'aulas ·', len(PAG) // 1024, 'KB')
