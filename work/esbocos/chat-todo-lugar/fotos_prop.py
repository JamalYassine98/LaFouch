# ESBOCO 08/12 — UM CHAT SÓ, EM TODO LUGAR: a PROPOSTA desenhada por cima do app de hoje (a mesma base do fotos_hoje.py, porta 8891).
# Desenho (não é o montável): as peças usam as classes REAIS da conversa (.cvz, .tvPainel, .tvB, .cvRosto) — o mesmo componente de hoje.
#   python3 fotos_prop.py   (com o fotos_hoje.py já servindo a base na 8891)
import sys, os
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import loja, aparelhos, sim
from playwright.sync_api import sync_playwright
OUT = '/tmp/chattodo'; os.makedirs(OUT, exist_ok=True)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]


def abre(pw):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8891/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    return b, pg


# o estilo das peças NOVAS (só o que não existe hoje): o rosto no topo, o aviso que desce do topo, as fichas de quem
CSS = """
#pxRosto{position:fixed;z-index:60;width:44px;height:44px;border-radius:50%;border:1px solid var(--line);background:var(--panel);padding:0;overflow:visible}
#pxRosto img{width:100%;height:100%;border-radius:50%;object-fit:cover;display:block}
#pxRosto i{position:absolute;top:-2px;right:-2px;width:12px;height:12px;border-radius:50%;background:var(--ok);border:2px solid var(--bg)}
#pxRosto.ouve{box-shadow:0 0 0 4px color-mix(in srgb,var(--accent-fg) 45%,transparent),0 0 24px var(--accent-fg)}
#pxAviso{position:fixed;left:16px;right:16px;z-index:61;display:flex;gap:8px;align-items:flex-start;padding:8px 16px;border-radius:16px;background:var(--panel);border:1px solid var(--line);box-shadow:0 8px 24px rgba(0,0,0,.45)}
#pxAviso img{width:32px;height:32px;border-radius:50%;object-fit:cover;flex:none}
#pxAviso p{margin:0;font-size:15px;line-height:1.4;color:var(--fg)} #pxAviso small{display:block;font-size:12px;color:var(--mute)}
.pxFichas{display:flex;gap:8px;overflow-x:auto;padding:0 0 8px;scrollbar-width:none}
.pxFichas button{flex:none;display:flex;align-items:center;gap:8px;height:36px;padding:0 16px 0 4px;border-radius:18px;border:1px solid var(--line);background:none;color:var(--fg);font-size:14px}
.pxFichas button.on{background:color-mix(in srgb,var(--accent-fg) 22%,var(--panel));border-color:var(--accent-fg)}
.pxFichas button.so{padding:0 16px}
.pxFichas img{width:28px;height:28px;border-radius:50%;object-fit:cover}
#pxOuve{position:fixed;left:16px;right:16px;z-index:9990;text-align:left;padding:8px 24px;border-radius:24px;min-height:56px;box-sizing:border-box;background:var(--panel);border:1px solid var(--accent-fg);color:var(--fg);font-size:15px}
#pxOuve small{display:block;color:var(--mute);font-size:12px}
"""
IMG = 'img/stella/%s.jpg'
MSGS = [('dono', '', 'Titan, quantas peças estão acabando?'),
        ('titan', 'Titan · 08:41', 'Três: Lote Kazwini, Óculos de leitura de acetato e o redondo dourado.'),
        ('dono', '', 'Argus, olha a tela de Peças comigo'),
        ('argus', 'Argus · 08:42', 'Estou vendo, senhor. O botão de filtro está certo.'),
        ('', 'Claude · ESBOCO · 08:42', 'Desenho pronto: um chat só, em todo lugar.')]

JS = r"""
([css, img, msgs, cena]) => {
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  // o sino do topo: o rosto mora no lado oposto, na mesma altura e no mesmo tamanho (o topo é reservado: não cobre nada)
  const sino = [...document.querySelectorAll('button')].find(b => b.innerHTML.includes('M6 16V11') && b.getBoundingClientRect().top < 120 && b.offsetParent);
  const r = sino ? sino.getBoundingClientRect() : {top: 32, height: 44, bottom: 76};
  if (cena === 'fechada' || cena === 'aberta' || cena === 'voz' || cena === 'voz2') {
    const t = document.createElement('button'); t.id = 'pxRosto'; t.setAttribute('aria-label', 'Conversas');
    t.style.top = (r.top + (r.height - 44) / 2) + 'px'; t.style.left = '16px';
    t.innerHTML = '<img alt="" src="' + img.replace('%s', 'titan') + '">' + (cena === 'fechada' ? '<i></i>' : '');
    if (cena === 'voz') t.classList.add('ouve');
    document.body.appendChild(t);
    // hoje: o botão redondo embaixo (tvBola) — na proposta ele sai
    document.querySelectorAll('.cvz .tvBola').forEach(b => b.style.display = 'none');
  }
  if (cena === 'fechada') {
    const a = document.createElement('div'); a.id = 'pxAviso'; a.style.top = (r.bottom + 8) + 'px';
    a.innerHTML = '<img alt="" src="' + img.replace('%s', 'titan') + '"><p><small>Titan · agora</small>Três peças estão acabando. Toque para ver.</p>';
    document.body.appendChild(a);
  }
  if (cena === 'voz' || cena === 'voz2') {
    // ajuste do dono 08/12: o que ele fala aparece EMBAIXO, no lugar da caixa do chat (a mesma da Reunião e da Stella);
    // em cima, descendo do topo, só o que o robô responde — um lugar para cada um, sem confundir
    const a = document.createElement('div'); a.id = 'pxOuve';
    const nav = document.querySelector('nav, .tabbar, #tabbar'); const nb = nav ? nav.getBoundingClientRect().top : innerHeight - 90;
    a.style.bottom = (innerHeight - nb + 8) + 'px';
    a.innerHTML = cena === 'voz' ? '<small>Ouvindo… solte para enviar</small>“Semp, separa o redondo dourado para o giro”'
                                 : '<small>Você · enviado</small>“Semp, separa o redondo dourado para o giro”';
    document.body.appendChild(a);
    if (cena === 'voz2') {
      const s = document.createElement('div'); s.id = 'pxAviso'; s.style.top = (r.bottom + 8) + 'px';
      s.innerHTML = '<img alt="" src="' + img.replace('%s', 'semp') + '"><p><small>Semp · agora</small>Separado, senhor. Já está na lista do giro.</p>';
      document.body.appendChild(s);
      document.querySelector('#pxRosto img').src = img.replace('%s', 'semp');
      document.querySelector('#pxRosto').classList.remove('ouve');
    }
  }
  if (cena === 'aberta') {
    const fala = ([de, quem, tx]) => de === 'dono' ? '<p class="tvB eu">' + esc(tx) + '</p>' :
      '<div class="cvL">' + (de ? '<img class="cvRosto" alt="" src="' + img.replace('%s', de) + '">' : '<span class="cvRosto">E</span>') +
      '<p class="tvB cl"><small class="tvQuem">' + esc(quem) + '</small>' + esc(tx) + '</p></div>';
    const fichas = '<div class="pxFichas"><button class="on so">Todos</button>' +
      [['Stella', ''], ['Argus', 'argus'], ['Semp', 'semp'], ['Titan', 'titan'], ['Elia', 'elia'], ['Lulinet', 'lulinet'], ['Laulinet', 'laulinet']]
        .map(([n, f]) => '<button' + (f ? '' : ' class="so"') + '>' + (f ? '<img alt="" src="' + img.replace('%s', f) + '">' : '') + n + '</button>').join('') +
      '<button class="so">Sessões</button></div>';
    const c = document.createElement('div'); c.className = 'cvz aberta'; c.id = 'pxConversa';
    c.innerHTML = '<div class="tvFundo"></div><section class="tvPainel"><span class="cvAlca"></span><div class="tvTopo"><b>Conversas</b>' +
      '<button type="button" class="tvFecha"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M6 9l6 6 6-6"/></svg></button></div>' +
      fichas + '<div class="tvLista"><p class="lbl">Hoje</p>' + msgs.map(fala).join('') + '</div></section>' +
      '<form class="tvCx"><span class="cvCampo"><button type="button" class="cvHist"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 5h11v8H8l-4 3zM18 9h2v8h-1v3l-4-3h-4"/></svg></button>' +
      '<input type="text" placeholder="Chame pelo nome…"><button type="button" class="cvMic"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 3a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5 11a7 7 0 0 0 14 0M12 18v3"/></svg></button></span>' +
      '<button type="submit" class="tvEnv"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button></form>';
    document.body.appendChild(c);
  }
  if (cena === 'doca') {   // Reunião e Stella: a caixa presa continua, mas é a MESMA conversa (o mesmo convite)
    document.querySelectorAll('.cvz input').forEach(i => { i.placeholder = 'Chame pelo nome…'; });
  }
}
"""
TV = [{'de': 'dono', 'texto': 'Titan, quantas peças estão acabando?'}, {'de': 'claude', 'sessao': 'ESBOCO', 'texto': 'Desenho pronto: um chat só, em todo lugar.'}]
with sync_playwright() as pw:
    for nome, view, cena in (('fechada', 'estoque', 'fechada'), ('aberta', 'estoque', 'aberta'), ('voz', 'vendas', 'voz'), ('voz2', 'vendas', 'voz2'),
                             ('reuniao', 'reuniao', 'doca'), ('mesa', 'mesa', 'doca')):
        b, pg = abre(pw); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        pg.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=L + '/work/esbocos/reuniao/img/' + r.request.url.rsplit('/', 1)[1]))
        pg.evaluate("t=>window.__LF.setView(t)", view); pg.wait_for_timeout(900)
        if view == 'reuniao':
            pg.evaluate("o=>window.__reuEsboco(o)", {'ate': '', 'chama': ['ARGUS', 'ESBOCO'], 'quem': {}})
            pg.evaluate("()=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000})"); pg.wait_for_timeout(500)
            for m in TV: pg.evaluate("m=>window.__tvMsg(m)", m)
            pg.wait_for_timeout(600)
        pg.evaluate(JS, [CSS, IMG, MSGS, cena]); pg.wait_for_timeout(700)
        pg.screenshot(path=OUT + '/prop_%s.png' % nome); print(nome, E[:2]); b.close()
