# ARGUS · os toques (Parte 3). Confere se cada botão faz o que o retrato aprovado diz (as LIGAÇÕES) e as regras de toque do motor
# (CLAUDE.md 15–16, valem para app e site): › sai para outra tela e o voltar traz de volta ao MESMO ponto · ⌄ abre ali e fecha no
# 2º toque, e toques rápidos não deixam pela metade · a janela de baixo não tem × nem "Fechar", fecha com Esc, tocando fora e
# arrastando para baixo, e pergunta "Sair sem salvar?" se algo mudou. Nunca toca em botão de perigo (motor/perigo.py).
import os, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import retrato, sim, aparelhos, dedo
ALT = "(i)=>window.__argus.altura(i)"; JANELA = "()=>window.__argus.janelaInfo()"; SAIR_SEM = "()=>window.__argus.sairSemSalvar()"
from js import js
VOLTA = js('voltar')
def _passa(pg, passos):
    for js in passos: pg.evaluate(js); pg.wait_for_timeout(1000)
def _abre(pw, nav, tela, porta, extra=()):
    b, pg = retrato._abre_tela(pw, tela, retrato.setor(tela)['tema_base'], porta, navegador=nav)
    for i in extra:
        dedo.toque(pg, i); pg.wait_for_timeout(1000)
    return b, pg
import re as _re
NOME = lambda n: _re.sub(r'\d[\d.,]*', '#', n or '')   # números mudam com os dados e a versão; o botão é o mesmo (28/11, versão 5.60.0 × 5.61.0)
ROTULO = lambda n: 'botão "%s"' % NOME(n)[:40]   # um jeito só de nomear o botão num achado: primeiro tira os números, depois corta (29/11)
def confere(pw, pl, porta=None):
    """Grava as ligações do app e compara com as do retrato; depois roda as regras de toque. Devolve a lista de problemas."""
    tela = retrato.tela_de(pl)
    tit0, lig = retrato.ligacoes(pw, tela, porta)
    P = []
    def chaves(L):   # o botão é reconhecido pelo que APARECE (o nome), e pela ordem quando o nome se repete — nunca pelo nome do código
        vistos = {}; out = {}
        for l in L:
            n = NOME(l['nome']); vistos[n] = vistos.get(n, 0) + 1; out[('', '', n if vistos[n] == 1 else '%s (%dª)' % (n, vistos[n]))] = l['faz']
        return out
    def chave_de(L, i):
        n = NOME(L[i]['nome']); k = sum(1 for x in L[:i + 1] if NOME(x['nome']) == n); return ('', '', n if k == 1 else '%s (%dª)' % (n, k))
    app = chaves(lig); pla = chaves(pl.get('ligacoes') or [])
    for k, faz in pla.items():
        if k not in app: P.append((ROTULO(k[2]), 'falta no app (o retrato tem: %s)' % faz))
        elif app[k] != faz: P.append((ROTULO(k[2]), 'faz "%s"; o retrato diz "%s"' % (app[k], faz)))
    for k, faz in app.items():
        if k not in pla: P.append((ROTULO(k[2]), 'sobra no app (faz: %s)' % faz))
    nav = sim.navegador(pw)
    try:
        for i, l in enumerate(lig): P += regras(pw, nav, tela, porta, l, tit0, aprovado=pla.get(chave_de(lig, i)) == l['faz'])   # o aprovado faz o mesmo: a regra vira aviso ao dono
        P += abas(lig, pla)
        P += gestos(pw, nav, tela, porta, lig)
    finally: nav.close()
    return P
APROVADO = 'regra × aprovado (o dono decide): '
# ESPERAR PELA TELA, nunca por relógio (06/12, porta da v655: com a máquina carregada, 900 ms não bastaram para a Impressora ⌄, as
# Pendências e o título da Stella ao voltar). Um jeito só: vigiar antes do toque e esperar a tela PARAR de mudar (base.js: vigia/parou,
# 150 ms quieta, no máximo 4 s aqui); o título, que pode chegar depois, ganha até 3 s para aparecer.
def quieta_antes(pg): pg.evaluate("()=>window.__argus.vigia()")
def quieta(pg): pg.evaluate("()=>window.__argus.parou(4000)")   # 4 s no máximo: tela que nunca para (animação) não prende o exame
def titulo(pg, espera=None):
    """o título da tela; com <espera>, dá até 3 s para o título esperado chegar (ele pode vir depois da tela)"""
    if espera:
        try: pg.wait_for_function("(e)=>(%s)()===e" % retrato.TITULO, arg=espera, timeout=3000)
        except Exception: pass
    return pg.evaluate(retrato.TITULO)
def e_voltar(nome, tit0):
    """o voltar desta tela: o "‹"/"voltar" (base.js: A.voltar) ou o botão com o NOME DA PRÓPRIA TELA, que a fecha e volta (o sino nas
    Notificações — porta da v655, 06/12); por isso não se confere voltando de novo"""
    n = (nome or '').strip()
    return bool(__import__('re').match(r'^(‹|voltar)', n, __import__('re').I)) or (bool(tit0) and n.lower() == str(tit0).strip().lower())
def abas(lig, pla):
    """Abas (regra das abas, 21/11): só 2–3 vistas da mesma coisa. Grupo com mais de 3 abas é falha, a não ser que o aprovado tenha o mesmo (ex.: Atacado)."""
    P = []; G = {}
    for l in lig:
        if l.get('aba', -1) >= 0: G.setdefault(l['aba'], []).append(l['nome'])
    for g, nomes in G.items():
        if len(nomes) > 3:
            P.append(((APROVADO if all(any(k[2] == n for k in pla) for n in nomes) else '') + 'abas "%s…"' % nomes[0][:20], '%d abas (a regra é 2–3 vistas da mesma coisa)' % len(nomes)))
    return P
def regras(pw, nav, tela, porta, l, tit0, aprovado=False):
    """As regras de toque do motor para UM botão, pelo que ele faz."""
    P = []; nome = ROTULO(l['nome']); faz = l['faz']; sinal = l.get('sinal', ''); R = []   # R: regras de sinal × destino (viram aviso se o aprovado é igual)
    if faz.startswith('coberto por'): P.append((nome, 'outra coisa está por cima: o dedo pega "%s"' % faz.split(' · ')[0][13:]))
    if faz == 'nada': R.append('não faz nada (botão que não faz nada é falha; linha só de estado não pode ser botão)')
    # regra 16: o sinal tem de bater com o destino
    if sinal == '›' and not faz.startswith(('sai para', 'abre outra página', 'abre fora', 'não tocado', 'coberto')): R.append('o "›" promete outra tela, mas %s' % faz)
    if sinal in ('⌄', '⌃') and faz != 'abre ali' and not faz.startswith(('não tocado', 'coberto')): R.append('o "⌄" abre ali, mas %s' % faz)
    if faz.startswith('abre tela por cima'): R.append('%s — não existe tela por cima: ou é tela com "‹", ou janela de baixo (regra 16)' % faz)
    if l.get('aba', -1) >= 0 and faz not in ('troca a escolha', 'já é a escolha'): R.append('a aba não troca a vista ali (%s)' % faz)
    if l['nome'].strip() == '+' and not faz.startswith('abre a janela de baixo'): R.append('o "+" redondo abre a janela de baixo (regra 15), mas %s' % faz)
    for x in l.get('atravessa') or []: P.append((nome, 'depois do toque, “%s” aparece através de “%s” (camada sem fundo ou textos encavalados)' % (x['baixo'], x['cima'])))
    P += [((APROVADO if aprovado else '') + nome, r) for r in R]
    if faz.startswith('sai para') and not e_voltar(l['nome'], tit0):   # o próprio voltar (o "‹" ou o botão com o nome desta tela) não se confere voltando de novo
        b, pg = _abre(pw, nav, tela, porta); quieta_antes(pg); y0 = (dedo.toque(pg, l['i']) or {}).get('sy', 0)   # a rolagem de onde se tocou (antes de sair)
        quieta(pg); v = pg.evaluate(VOLTA); quieta_antes(pg)
        if v: dedo.toca_xy(pg, v['x'], v['y'], v['toque']); como = 'botão ‹'
        else:
            pg.go_back(wait_until='load', timeout=10000); como = 'voltar do aparelho'   # o voltar do aparelho (no site pode trocar de página)
            if sinal == '›': P.append(((APROVADO if aprovado else '') + nome, 'a tela de destino não tem "‹ voltar" em cima (regra 16)'))
        quieta(pg); t = titulo(pg, tit0); y1 = pg.evaluate('()=>scrollY'); b.close()
        if t != tit0: P.append((nome, 'o voltar (%s) foi para "%s", não para "%s"' % (como, t, tit0)))
        elif abs(y1 - y0) > 60: P.append((nome, 'o voltar não volta ao mesmo ponto (rolagem %d → %d)' % (y0, y1)))
    elif faz == 'abre ali' and sinal in ('⌄', '⌃'):   # só a dobra (⌄) tem de fechar no 2º toque (regra 16); outro botão que mostra algo ali não
        b, pg = _abre(pw, nav, tela, porta); h0 = pg.evaluate(ALT, l['i'])
        quieta_antes(pg); dedo.toque(pg, l['i']); quieta(pg); h1 = pg.evaluate(ALT, l['i'])
        quieta_antes(pg); dedo.toque(pg, l['i']); quieta(pg); h2 = pg.evaluate(ALT, l['i'])
        if abs(h2 - h0) > 4: P.append((nome, 'abre ali mas não fecha no 2º toque (%d → %d → %d px)' % (h0, h1, h2)))
        quieta_antes(pg)
        for _ in range(3): dedo.toque(pg, l['i']); pg.wait_for_timeout(120)   # os toques rápidos de propósito
        quieta(pg); h3 = pg.evaluate(ALT, l['i']); quieta_antes(pg); dedo.toque(pg, l['i']); quieta(pg); h4 = pg.evaluate(ALT, l['i']); b.close()
        if min(abs(h3 - h0), abs(h3 - h1)) > 4: P.append((nome, 'toques rápidos deixam pela metade (%d px)' % h3))
        elif abs(h4 - h3) < 4: P.append((nome, 'depois de toques rápidos o botão para de responder'))
    elif faz.startswith('abre a janela de baixo'):
        b, pg = _abre(pw, nav, tela, porta, [l['i']]); j = pg.evaluate(JANELA)
        if not j: b.close(); P.append((nome, 'a janela não ficou aberta para conferir')); return P
        if j.get('tipo') == 'meio': P.append((nome, 'abre uma caixa no meio da tela, não a janela de baixo (regra 15)'))
        if l['nome'].strip() == '+' and not j['salvar']: P.append((nome, 'a janela do "+" não tem "Salvar" (regra 15)'))
        if j['fechar']: P.append((nome, 'a janela tem %s (a regra é fechar arrastando, tocando fora ou com Esc)' % ', '.join('"%s"' % x for x in j['fechar'])))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(700)
        if pg.evaluate(JANELA): P.append((nome, 'a janela não fecha com Esc'))
        b.close(); b, pg = _abre(pw, nav, tela, porta, [l['i']]); j = pg.evaluate(JANELA)
        if j:
            dedo.toca_xy(pg, pg.viewport_size['width'] / 2, max(8, j['top'] / 2)); pg.wait_for_timeout(700)   # o dedo tocando fora
            if pg.evaluate(JANELA): P.append((nome, 'a janela não fecha tocando fora'))
        b.close(); b, pg = _abre(pw, nav, tela, porta, [l['i']]); j = pg.evaluate(JANELA)
        if j and j.get('tipo') == 'baixo':
            dedo.arrasta(pg, pg.viewport_size['width'] / 2, j['top'] + 10, j['top'] + 330); pg.wait_for_timeout(800)
            if pg.evaluate(JANELA): P.append((nome, 'a janela não fecha arrastando para baixo'))
        b.close()
        if j and j['campo']:
            b, pg = _abre(pw, nav, tela, porta, [l['i']])
            campo = pg.query_selector('input:not([type=checkbox]):not([type=hidden]):not([readonly]),textarea')
            if campo and campo.is_visible():
                q = campo.bounding_box(); dedo.toca_xy(pg, q['x'] + q['width'] / 2, q['y'] + q['height'] / 2); pg.keyboard.type('x'); pg.keyboard.press('Escape'); pg.wait_for_timeout(700)
                if not pg.evaluate(SAIR_SEM) and not pg.evaluate(JANELA): P.append((nome, 'mudou um campo e a janela fechou sem perguntar "Sair sem salvar?"'))
            b.close()
    return P

# ---- gestos (regra 18: tocar com o dedo, como no celular) ----
ROLA = r"""()=>{const n=document.querySelector('#mainnav')||document.querySelector('nav'),r0=n?n.getBoundingClientRect().top:null,y0=scrollY,alto=document.documentElement.scrollHeight>innerHeight+40;
 return {alto,y0,r0}}"""
DEPOIS_ROLA = r"""()=>{const n=document.querySelector('#mainnav')||document.querySelector('nav');return {y:scrollY,x:scrollX,r:n?n.getBoundingClientRect().top:null,largura:document.documentElement.scrollWidth}}"""   # largura comparada com a TELA do aparelho (no celular a página se alarga sozinha)
CAMPO = r"""()=>{const j=window.__argus.janela();const c=j&&[...j.el.querySelectorAll('input:not([type=checkbox]):not([type=hidden]):not([readonly]),textarea')].find(window.__argus.vis);if(!c)return null;c.focus();c.scrollIntoView({block:'nearest'});return 1}"""
VE_CAMPO = r"""()=>{const c=document.activeElement;if(!c||!c.matches('input,textarea'))return {foco:false};const r=c.getBoundingClientRect(),vh=(window.visualViewport?visualViewport.height:innerHeight);
 const j=window.__argus.janela();const s=j&&[...j.el.querySelectorAll('button,[role=button]')].find(b=>/^salvar$/i.test(window.__argus.nome(b)));let sv=null;if(s){const q=s.getBoundingClientRect();sv=q.top>=0&&q.bottom<=vh+1}
 return {foco:true,visivel:r.top>=0&&r.bottom<=vh+1,salvar:sv}}"""
def gestos(pw, nav, tela, porta, lig):
    """Rolar com o dedo (a página rola, a barra de baixo fica no lugar, nada rola de lado) e o teclado subindo (o campo e o "Salvar" continuam à vista)."""
    P = []
    b, pg = retrato._abre_tela(pw, tela, retrato.setor(tela)['tema_base'], porta, navegador=nav)
    a = pg.evaluate(ROLA); W, H = pg.viewport_size['width'], pg.viewport_size['height']
    dedo.arrasta(pg, W // 2, int(H * 0.7), int(H * 0.2))   # o dedo arrastando para cima
    pg.wait_for_timeout(700); d = pg.evaluate(DEPOIS_ROLA); b.close()
    if a['alto'] and d['y'] <= a['y0']: P.append(('a tela', 'não rola com o dedo'))
    if a['r0'] is not None and d['r'] is not None and abs(d['r'] - a['r0']) > 1: P.append(('a barra de abas', 'sai do lugar quando a tela rola (%+.0f px)' % (d['r'] - a['r0'])))
    if d['x'] or d['largura'] > W + 1: P.append(('a tela', 'rola de lado (passa da largura: %d de %d px)' % (d['largura'], W)))
    for l in lig:
        if not l['faz'].startswith('abre a janela de baixo'): continue
        b, pg = retrato._abre_tela(pw, tela, retrato.setor(tela)['tema_base'], porta, navegador=nav); dedo.toque(pg, l['i']); pg.wait_for_timeout(1000)
        if pg.evaluate(CAMPO):
            pg.set_viewport_size({'width': W, 'height': int(H * 0.55)}); pg.wait_for_timeout(600)   # o teclado do Android ocupa ~45% da tela
            v = pg.evaluate(VE_CAMPO)
            if v['foco'] and not v['visivel']: P.append(('janela "%s"' % l['nome'][:30], 'com o teclado aberto, o campo fica escondido'))
            if v['foco'] and v['salvar'] is False: P.append(('janela "%s"' % l['nome'][:30], 'com o teclado aberto, o "Salvar" fica escondido'))
        b.close()
    return P
