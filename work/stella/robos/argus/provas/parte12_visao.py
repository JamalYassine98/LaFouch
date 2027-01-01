"""A VISÃO SE PÕE À PROVA (visao.prova): estragos de propósito numa página, e ela tem de ver todos, e dizer onde; e a página sã, com dobra, botão, tela que entra e enfeite vivo, não pode ser acusada de nada.
    roda(pw, nav) → (viu tudo?, [(o que foi provado, visto?)]), como a autoprova do Argus: um escapou, nada do que ela diz vale"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os
sys.path[:0] = [casa.kit(), casa.robo('argus', 'motor')]
import visao

W, H = 407, 832
PAGINA = """<!doctype html><meta name=viewport content="width=device-width"><style>*{margin:0;box-sizing:border-box}body{background:#0d0d10;color:#eee;font:16px sans-serif;height:832px;overflow:hidden;position:relative}
.c{position:absolute;left:16px;width:375px;height:80px;border-radius:16px;background:#1a1a1e;padding:16px}#ic{position:absolute;right:16px;top:12px;width:12px;height:12px;background:#c2185b}
#m{position:absolute;left:16px;top:330px;width:120px;height:44px;border:0;border-radius:22px;background:#c2185b;color:#fff;transition:transform .1s}#m:active{transform:scale(.94)}
#d{position:absolute;left:16px;top:400px;width:375px}#t{height:40px}#f{overflow:hidden;height:0;transition:height .3s ease}#f.a{height:150px}#f p,#r p{height:30px}
#v{position:absolute;left:16px;top:660px;width:375px;height:60px;background:#1a1a1e}@keyframes entra{from{transform:translateX(28px);opacity:0}}@keyframes pisca{0%,94%{opacity:1}95%,100%{opacity:0}}@keyframes cai{to{transform:translateY(900px)}}
.o{position:absolute;top:740px;left:200px;width:14px;height:14px;border-radius:7px;background:#8fdcff;animation:pisca 1.1s steps(1) infinite}.n{position:absolute;top:-10px;width:6px;height:6px;border-radius:3px;background:#fff;animation:cai 4s linear infinite}</style>
<div class=c id=a style="top:40px">Cartão A</div><div class=c id=b style="top:130px">Cartão B</div><div class=c id=e style="top:220px">Cartão C</div><div id=ic></div><button id=m onclick="f.classList.toggle('a')">Abrir</button>
<div id=d><div id=t>Título da dobra</div><div id=f><p>Primeira linha</p><p>Segunda linha</p><p>Terceira linha</p></div><div id=r><p>Impressora</p><p>Segurança</p><p>Sons e avisos</p></div></div><div id=v>A tela</div>ENFEITE
<script>const q=requestAnimationFrame,um=(el,k,v)=>q(()=>{const a=el.style[k];el.style[k]=v;q(()=>{el.style[k]=a})})</script>"""
ENFEITE = '<i class=o></i>' + ''.join('<i class=n style="left:%dpx;animation-delay:-%.1fs"></i>' % (30 + 60 * k, .7 * k) for k in range(6))
# o estrago · o que a visão tem de dizer · dentro de que lugar · quem o faz · é logo depois de um gesto?
ESTRAGOS = [('um cartão pisca um quadro', 'piscou', (16, 40, 375, 80), "()=>um(a,'background','#fff')", True), ('a tela inteira pisca um quadro', 'piscou', (0, 0, W, H), "()=>um(document.body,'background','#fff')", True),
            ('um ícone de 12 pontos pisca um quadro', 'piscou', (379, 12, 12, 12), "()=>um(ic,'background','#00ff88')", True), ('um cartão pisca numa cor quase igual', 'piscou', (16, 130, 375, 80), "()=>um(b,'background','#1e1e23')", True),
            ('o título some um quadro, com a dobra abrindo', 'piscou', (16, 400, 375, 40), "()=>{f.classList.add('a');setTimeout(()=>um(t,'visibility','hidden'),120)}", True),
            ('o quadro inteiro fica preto', 'apagou', (0, 0, W, H), "()=>{const d=document.createElement('div');d.style.cssText='position:fixed;inset:0;background:#000;z-index:9';document.body.append(d);setTimeout(()=>d.remove(),60)}", True),
            ('um botão anda 1 ponto', 'pulou', (14, 328, 124, 49), "()=>{m.style.top='331px'}", False), ('a lista desce 20 pontos de uma vez', 'pulou', (14, 398, 380, 160), "()=>{d.style.top='420px'}", False),
            ('o toque fica 3 segundos sem resposta', 'travou', (0, 0, W, H), "()=>1", True), ('a tela não para de mudar', 'não parou', (0, 200, W, 120), "()=>setInterval(()=>{e.style.left=16+Math.random()*9+'px'},30)", True)]


def _abre(nav, enfeite=''):
    c = nav.new_context(viewport={'width': W, 'height': H}, has_touch=True, is_mobile=True); pg = c.new_page(); pg.set_content(PAGINA.replace('ENFEITE', enfeite)); pg.wait_for_timeout(200); return c, pg, visao.Visao(W, H).assiste(pg)


def _dentro(v, r, folga=3): return v[0] >= r[0] - folga and v[1] >= r[1] - folga and v[0] + v[2] <= r[0] + r[2] + folga and v[1] + v[3] <= r[1] + r[3] + folga


def roda(pw, nav=None):
    import sim
    R, n = [], nav or sim.navegador(pw)
    for nome, o_que, onde, faz, gesto in ESTRAGOS:
        c, pg, ve = _abre(n); ve.marca('a página'); pg.evaluate("()=>{v.style.background='#222228'}"); ve.assenta()
        if gesto: ve.marca(nome)
        else: pg.wait_for_timeout(600)
        pg.evaluate(faz); pg.wait_for_timeout(500); ve.assenta(); V = ve.viu(); ve.fecha(); c.close()
        R.append(('a visão vê: %s%s' % (nome, '' if V else ' (não disse nada)'), any(v.o_que == o_que and _dentro(v.onde, onde) for v in V) and all(v.o_que in (o_que, 'travou') for v in V)))
    for nome, enfeite in (('', ''), (', com enfeite vivo', ENFEITE)):
        c, pg, ve = _abre(n, enfeite); D = []
        for passo in ('abre', 'fecha'): ve.marca(passo); pg.touchscreen.tap(76, 352); levou = ve.assenta(); D += [v.o_que for v in ve.viu()] + ([] if levou and levou < 1.5 else ['levou %s' % levou])
        ve.marca('a tela entra'); pg.evaluate("()=>{v.textContent='Outra tela, com outro texto';v.style.animation='entra .36s ease-out'}"); D += [] if ve.assenta() else ['não assentou']; D += [v.o_que for v in ve.viu()]; ve.fecha(); c.close()
        R.append(('a visão não acusa a página sã%s%s' % (nome, D and ' (acusou: %s)' % ', '.join(D) or ''), not D))
    if nav is None: n.close()
    return all(v for _, v in R), R


if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw: ok, R = roda(pw)
    for nome, v in R: print(('ok    ' if v else 'FALHA ') + nome)
    print('RESULTADO: %d/%d' % (sum(v for _, v in R), len(R))); sys.exit(not ok)
