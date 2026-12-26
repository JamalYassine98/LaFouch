# AS AULAS DA ELIA, para o dono ler no celular: a Bíblia inteira, aula por aula, as dúvidas que ela responde e a ficha dela. Nada se escreve aqui: as aulas são as de
# work/stella/robos/elia/aulas/*.json, os versículos vêm da fonte dela (cerebro/fonte/biblia.py), as dúvidas da folha (escola/intelecto/folha/*/elia-duvidas.jsonl), a ficha é a que ela lê para falar
# (identidade/PERSONALIDADE-ELIA.md) e as fontes, FONTES.md.   python3 pagina.py <pasta>: grava <pasta>/index.html e <pasta>/livros/<livro>.json (um por livro, uma aula por linha)
import base64, glob, html, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); STELLA = os.path.join(AQUI, '..', '..', 'stella'); sys.path[:0] = [STELLA, os.path.join(STELLA, 'cerebro')]
from fonte import biblia
le = lambda *n: open(os.path.join(AQUI, *n), encoding='utf-8').read()
foto = lambda *n: 'data:image/%s;base64,' % n[-1].rsplit('.', 1)[1].replace('jpg', 'jpeg') + base64.b64encode(open(os.path.join(AQUI, *n), 'rb').read()).decode()
def tx(s): return re.sub(r'\*(.+?)\*', r'<i>\1</i>', re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(r'"([^"]*)"', r'“\1”', html.escape(' '.join(s.split()), quote=False))))
def cita(r): return [r, ' '.join(t for _, t in biblia._trecho(r))]


def aula(a):
    x = {k: a[k] for k in ('id', 'titulo', 'trecho', 'lembra', 'explica', 'palavras', 'pergunta', 'boa', 'resposta', 'ajuda', 'depois', 'amanha', 'cuidado') if a.get(k)}
    if (cada := [[int(r.rsplit(':', 1)[1]), biblia._explicados()[r]] for r, _ in biblia._trecho(a['trecho']) if r in biblia._explicados()]): x['cada'] = cada   # o que ela diz de cada versículo (Romanos: biblia/explica.txt)
    return dict(x, hoje=cita(a['hoje']), versos=[[int(r.rsplit(':', 1)[1]), t] for r, t in biblia._trecho(a['trecho']) if t], liga=cita(a['liga']), mais=[{'se': m['se'], 'versiculo': cita(m['versiculo']), 'diz': m['diz']} for m in a.get('mais') or ()])


def ficha():
    out = ['<h2>A ficha dela</h2><p class="ou">É por ela que a Elia se guia em cada fala. Já vale no LaFouch Teste: o que o senhor quiser mudar, é só me dizer</p>']
    for bloco in re.split(r'\n(?=##+ )', le('..', '..', 'stella', 'robos', 'elia', 'identidade', 'PERSONALIDADE-ELIA.md'))[1:]:
        L = bloco.split('\n'); t = L[0].lstrip('# ').split(' (')[0]; corpo = [x for x in L[1:] if x.strip()]
        if t in ('Para falar', 'Sem motor'): continue
        out.append('<h3>%s</h3>' % html.escape(t))
        out += ['<p class="li">%s</p>' % tx(re.sub(r'^- |,? ?(?:VERSICULO|PERGUNTA)\{…\},?|\(\d\d/\d\d\) ?', '', x)) for x in corpo]
    return ''.join(out)


def duvidas():   # de cada dúvida, a versão mais nova da folha, em português
    D = {}
    for p in sorted(glob.glob(os.path.join(STELLA, 'escola', 'intelecto', 'folha', '*', 'elia-duvidas.jsonl'))):
        for l in open(p, encoding='utf-8'):
            x = json.loads(l) if l.strip() else {}
            if x.get('lingua') == 'pt': D[x['situacao']] = x
    fala = lambda s: ''.join('<blockquote><p>%s</p><cite>%s · Bíblia Livre</cite></blockquote>' % (html.escape(cita(p)[1], quote=False), p) if i % 2 else '<p>%s</p>' % tx(p) if p.strip(' .') else '' for i, p in enumerate(re.split(r'VERSICULO\{([^}·]+)[^}]*\}', s)))
    cap = lambda s: s[:1].upper() + s[1:]
    return '<h2>As dúvidas</h2><p class="ou">%d perguntas que ela responde na hora, sem motor. Cada uma tem mais de um jeito de responder</p><div class="du">%s</div>' % (len(D), ''.join(
        '<details><summary>%s</summary>%s</details>' % (tx(cap(x['jeitos'][0])), '<hr>'.join(fala(r) for r in x['respostas'])) for x in D.values()))


onde = sys.argv[1]; os.makedirs(os.path.join(onde, 'livros'), exist_ok=True); L = []; n = 0
nome = {json.load(open(p, encoding='utf-8'))['livro']: p for p in glob.glob(os.path.join(STELLA, 'robos', 'elia', 'aulas', '*.json'))}
for livro in biblia._livro():   # na ordem da Bíblia
    d = json.load(open(nome[livro], encoding='utf-8')); A = sorted((aula(a) for a in d['aulas']), key=lambda a: [int(v) for v in re.findall(r'\d+', a['trecho'].rsplit(' ', 1)[1])[:2]]); arq = os.path.basename(nome[livro]); n += len(A)
    open(os.path.join(onde, 'livros', arq), 'w', encoding='utf-8').write('[\n' + ',\n'.join(json.dumps(a, ensure_ascii=False, separators=(',', ':')) for a in A) + '\n]\n')
    L.append([livro, arq[:-5], A[0]['id'].split('-')[0], [sum(a['trecho'].rsplit(' ', 1)[1].split(':')[0] == str(c) for a in A) for c in range(1, d['capitulos'] + 1)]])   # o nome · o arquivo · o começo do nome das aulas · quantas tem cada capítulo
limpa = lambda t: re.sub(r'(https://[^\s)]+[^\s).])', r'<a href="\1">\1</a>', tx(re.sub(r',? ?\(?`[^`]+`\)?', '', t)))
linhas = []
for l in le('FONTES.md').split('\n'):   # cada item inteiro numa linha
    if (s := l.strip()) and not s.startswith(('#', '- ')) and linhas and linhas[-1] and linhas[-1][0] != '#': linhas[-1] += ' ' + s
    else: linhas.append(s)
fontes = ''.join('<h3>%s</h3>' % limpa(l[3:]) if l.startswith('## ') else '<p>%s</p>' % limpa(re.sub(r'^- ', '', l)) for l in linhas if l.startswith(('- ', '## ')) or '**' in l)   # o parágrafo comum é de quem mexe aqui; o que tem um aviso em negrito é também do dono
PAG = '''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>As aulas da Elia</title>
<meta name="claude:search" content="Aulas curtas sobre a Bíblia inteira: escolhe-se o livro e o capítulo, e cada aula traz o trecho para ler, a explicação em partes, uma pergunta e outro versículo. Há também uma lista de dúvidas com as respostas, e a ficha da professora. Fundo escuro, letra de livro e um fio dourado ao lado dos versículos. Também chamada de plano de leitura ou estudo bíblico.">
<style>:root{color-scheme:dark;--bg:#040a15;--pa:#0b1a30;--li:#16304d;--fg:#e6f0fb;--mu:#8fa5c1;--ou:#e6c98a}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--fg);font:17px/27px 'Segoe UI',system-ui,-apple-system,sans-serif;overflow-x:clip;overflow-wrap:break-word}
main,header,nav,footer,form{max-width:600px;margin:0 auto;padding:0 20px}p{margin:0 0 16px;text-wrap:pretty}h1,h2{margin:0;font:400 34px/40px Georgia,'Times New Roman',serif;text-wrap:balance}h2{font-size:30px;line-height:37px}
h3{margin:40px 0 16px;font-size:15px;line-height:20px;font-weight:600;color:var(--mu)}.ou{margin:6px 0 24px;font-size:14px;line-height:20px;color:var(--ou)}.on{font-style:italic;color:var(--mu)}.mu{color:var(--mu)}
header img{display:block;height:200px;margin:24px auto 0}header .ou{margin-bottom:0}
nav{display:flex;gap:24px;margin-top:24px;margin-bottom:24px}nav a{display:grid;align-items:center;min-height:44px;font-size:16px;color:var(--mu);text-decoration:none;border-bottom:2px solid transparent}nav a[aria-current]{border-color:var(--ou);color:var(--fg);font-weight:600}
form{display:grid;grid-template-columns:minmax(0,1fr) 128px;gap:12px}form label{display:block;font-size:13px;line-height:18px;color:var(--mu)}select{display:block;width:100%;height:48px;margin-top:4px;padding:0 12px;border:1px solid var(--li);border-radius:12px;background:var(--pa);color:var(--fg);font-family:inherit;font-size:16px}
#quais{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:8px;margin:4px 0 32px}#quais a{min-width:44px;height:44px;padding:0 14px;border:1px solid var(--li);border-radius:22px;display:grid;place-items:center;font-size:15px;color:var(--mu);text-decoration:none;font-variant-numeric:tabular-nums}#quais a[aria-current]{border-color:var(--ou);color:var(--fg);font-weight:600}
blockquote{margin:0 0 16px;padding-left:16px;border-left:2px solid var(--ou)}blockquote p{margin:0;font:400 22px/33px Georgia,'Times New Roman',serif}cite{display:block;margin-top:8px;font-size:13px;line-height:18px;font-style:normal;color:var(--ou)}
details{border-top:1px solid var(--li)}details:last-of-type{border-bottom:1px solid var(--li)}summary{display:flex;align-items:center;min-height:52px;padding:8px 0;cursor:pointer;list-style:none;font-size:16px;line-height:22px}summary::-webkit-details-marker{display:none}summary::after{content:"⌄";margin-left:auto;padding-left:16px;color:var(--mu)}details[open]>summary::after{content:"⌃"}
details ul{margin:0 0 16px;padding-left:20px}details li{margin-bottom:4px}details blockquote p{font-size:19px;line-height:29px}hr{height:1px;margin:0 0 16px;border:0;background:var(--li)}
.tr p{font:400 19px/30px Georgia,'Times New Roman',serif}.tr sup,.cv sup{margin-right:8px;font:600 12px/1 system-ui,sans-serif;color:var(--ou)}
.ex{display:flex;gap:12px}.ro{flex:none;width:32px;height:32px;border-radius:50%;background:url(ROSTO) center/cover}.ex p b{display:block;margin-bottom:2px;font-size:13px;line-height:18px;font-weight:600;color:var(--ou)}.ex small{font-size:13px;font-weight:400;color:var(--mu)}
.ba{margin-bottom:20px;padding:12px 16px;border-radius:12px;background:var(--pa)}.ba b{font-size:13px;line-height:18px;color:var(--mu)}.ba p{margin:2px 0 0;font-size:19px;line-height:28px}
.li{padding-left:16px;border-left:2px solid var(--li)}
.pe{display:flex;gap:12px;margin:48px 0 0}.pe a{flex:1;display:grid;place-items:center;min-height:52px;padding:8px 12px;border:1px solid var(--li);border-radius:26px;color:var(--fg);text-align:center;text-decoration:none;font-size:15px;line-height:20px;font-weight:600}.pe a:last-child{border-color:var(--ou)}
footer{margin-top:56px;padding-bottom:48px;font-size:14px;line-height:21px;color:var(--mu)}footer a{color:inherit;overflow-wrap:anywhere}a:focus-visible,summary:focus-visible,select:focus-visible{outline:2px solid var(--ou);outline-offset:2px}[hidden]{display:none!important}</style></head><body>
<header><img src="RETRATO" alt="A Elia lendo a Bíblia"><h1>As aulas da Elia</h1><p class="ou">A Bíblia inteira: 66 livros, QUANTAS aulas</p></header>
<nav aria-label="O que ler"><a href="#aulas" data-v="aulas">Aulas</a><a href="#duvidas" data-v="duvidas">Dúvidas</a><a href="#ficha" data-v="ficha">A ficha dela</a></nav>
<form id="onde"><label>Livro<select id="livro"></select></label><label>Capítulo<select id="cap"></select></label><div id="quais"></div></form>
<main><section id="v-aulas" aria-live="polite"><p class="mu">Abrindo…</p></section><section id="v-duvidas" hidden>DUVIDAS</section><section id="v-ficha" hidden>FICHA</section></main>
<footer><details><summary>De onde veio cada coisa</summary>FONTES</details><p style="margin-top:24px">O texto: Bíblia Livre, © 2018 Diego Santos, Mario Sérgio e Marco Teles, licença Creative Commons Atribuição 3.0 Brasil, com erros de tecla corrigidos.</p></footer>
<script>{
const L = LIVROS;   // [o nome, o arquivo, o começo do nome das aulas, [quantas aulas tem cada capítulo]]
const $ = i => document.getElementById(i), limpo = s => String(s ?? '').replace(/[&<>]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;'}[c]));
const tx = s => limpo(s).replace(/"([^"]*)"/g, '“$1”').replace(/\\*\\*(.+?)\\*\\*/g, '<b>$1</b>').replace(/\\*(.+?)\\*/g, '<i>$1</i>'), ponto = r => limpo(r).replace(/(\\d)-(\\d)/g, '$1–$2');
const cita = ([r, t]) => `<blockquote><p>${limpo(t)}</p><cite>${ponto(r)} · Bíblia Livre</cite></blockquote>`, abre = (t, h) => `<details><summary>${tx(t)}</summary>${h}</details>`, cap = s => s[0].toUpperCase() + s.slice(1);
const fica = a => a.trecho.replace(/^.* /, ''), capDe = a => +fica(a).split(':')[0], versos = a => fica(a).split(':')[1].replace('-', '–');
const aula = a => `<h2>${tx(a.titulo)}</h2><p class="ou">${ponto(a.trecho)}</p>${a.lembra ? `<p class="on">Na aula de antes: ${tx(a.lembra)}</p>` : ''}${cita(a.hoje)}
${abre('Ler o trecho inteiro', `<div class="tr">${a.versos.map(([v, t]) => `<p><sup>${v}</sup>${limpo(t)}</p>`).join('')}</div>`)}
<h3>Ela explica</h3><div class="ex"><i class="ro"></i><div>${a.explica.map(([k, t, v]) => `<p><b>${tx(k)}${v ? ` <small>· ${ponto(v)}</small>` : ''}</b>${tx(t)}</p>`).join('')}${a.palavras?.length ? `<p><b>${a.palavras.length > 1 ? 'As palavras' : 'A palavra'}</b>${a.palavras.map(([p, d]) => `<i>${limpo(p)}</i>: ${tx(d)}`).join('. ')}.</p>` : ''}</div></div>
${a.cada ? abre('O que ela diz de cada versículo', `<div class="cv">${a.cada.map(([v, t]) => `<p><sup>${v}</sup>${tx(t)}</p>`).join('')}</div>`) : ''}
<h3>Ela pergunta</h3><div class="ba"><b>Elia</b><p>${tx(a.pergunta)}</p></div>${a.boa ? abre('O que ela espera ouvir, e o que ela mostra', `<ul>${a.boa.map(b => `<li>${tx(cap(b))}</li>`).join('')}</ul><p>${tx(a.resposta)}</p>`) : '<p class="mu">Aqui não há resposta errada: ela só ouve e guarda.</p>'}${a.ajuda ? abre('Se o senhor travar, ela diz', `<p>${tx(a.ajuda)}</p>`) : ''}
<h3>E mostra outro versículo</h3>${cita(a.liga)}${a.depois ? `<p>${tx(a.depois)}</p>` : ''}${a.amanha ? `<p>Depois: ${tx(a.amanha)}</p>` : ''}${a.mais.map(m => abre('E se o senhor perguntar: ' + m.se, cita(m.versiculo) + `<p>${tx(m.diz)}</p>`)).join('')}${a.cuidado ? abre('O cuidado que ela tem aqui', `<p>${tx(a.cuidado)}</p>`) : ''}`;
const tem = {}, livro = i => tem[i] ??= fetch('livros/' + L[i][1] + '.json').then(r => { if (!r.ok) throw r.status; return r.json(); }).catch(e => { delete tem[i]; throw e; });
const monta = () => { $('livro').innerHTML = [['Antigo Testamento', 0, 39], ['Novo Testamento', 39, 66]].map(([t, de, ate]) => `<optgroup label="${t}">${L.slice(de, ate).map((l, j) => `<option value="${de + j}">${limpo(l[0])}</option>`).join('')}</optgroup>`).join(''); };
let vez = 0;
const vai = async () => {   // o endereço: #jo-1-6 (uma aula) · #duvidas · #ficha · #aulas ou nada (a última que ele leu, ou a primeira)
  let k = location.hash.slice(1), v = k === 'duvidas' || k === 'ficha' ? k : 'aulas', eu = ++vez;
  document.querySelectorAll('nav a').forEach(a => a.dataset.v === v ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  for (const x of ['aulas', 'duvidas', 'ficha']) $('v-' + x).hidden = x !== v; $('onde').hidden = v !== 'aulas';
  if (v !== 'aulas') return;
  if (!/^[a-z0-9]+-\\d+-\\d+$/.test(k)) { try { k = localStorage.getItem('elia-aula') || ''; } catch { k = ''; } }
  let i = L.findIndex(l => l[2] === k.split('-')[0]); if (i < 0) { i = 0; k = ''; }
  try {
    const A = await livro(i); if (eu !== vez) return;
    const j = Math.max(0, A.findIndex(a => a.id === k)), a = A[j], c = capDe(a);
    $('livro').value = i; $('cap').innerHTML = L[i][3].map((_, n) => `<option>${n + 1}</option>`).join(''); $('cap').value = c;
    $('quais').innerHTML = A.filter(x => capDe(x) === c).map(x => `<a href="#${x.id}"${x === a ? ' aria-current="page"' : ''} aria-label="Versículos ${versos(x)}">${versos(x)}</a>`).join('');
    const liga = async (d, x) => { let l = i, b = A[j + d]; if (!b && L[i + d]) { l = i + d; b = (await livro(l)).at(d < 0 ? -1 : 0); } return b ? `<a href="#${b.id}">${d < 0 ? '‹ ' : ''}${ponto(b.trecho)}${d > 0 ? ' ›' : ''}</a>` : ''; };
    $('v-aulas').innerHTML = aula(a) + '<div class="pe"></div>'; try { localStorage.setItem('elia-aula', a.id); } catch {}
    const p = await liga(-1) + await liga(1); if (eu === vez) document.querySelector('.pe').innerHTML = p;
  } catch { if (eu === vez) $('v-aulas').innerHTML = '<p>Não consegui abrir este livro agora. Toque de novo no nome dele.</p>'; }
};
const primeira = async (i, c) => { const A = await livro(i); location.hash = (A.find(a => capDe(a) >= c) || A[0]).id; };
monta(); $('livro').addEventListener('change', e => primeira(+e.target.value, 1).catch(vai)); $('cap').addEventListener('change', e => primeira(+$('livro').value, +e.target.value).catch(vai));
$('onde').addEventListener('submit', e => e.preventDefault());
addEventListener('hashchange', () => { vai().then(() => { if (/-\\d+-\\d+$/.test(location.hash)) $('onde').scrollIntoView(); }); }); vai();
}</script></body></html>'''
for k, v in (('DUVIDAS', duvidas()), ('FICHA', ficha()), ('FONTES', fontes), ('RETRATO', foto('divisao', 'elia-lendo.webp')), ('ROSTO', foto('rosto.jpg')), ('QUANTAS', f'{n:,}'.replace(',', '.')), ('LIVROS', json.dumps(L, ensure_ascii=False, separators=(',', ':')))): PAG = PAG.replace(k, v, 1)
open(os.path.join(onde, 'index.html'), 'w', encoding='utf-8').write(PAG); print(n, 'aulas ·', len(L), 'livros ·', len(PAG) // 1024, 'KB a página ·', sum(os.path.getsize(p) for p in glob.glob(os.path.join(onde, 'livros', '*.json'))) // 1024, 'KB os livros')
