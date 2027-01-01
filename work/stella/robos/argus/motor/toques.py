# ARGUS · O PASSEIO POR UMA TELA (porta.toque): abre uma vez, a mão toca em cada botão com a visão olhando, e de cada toque sai tudo: o que ele
# fez (as LIGAÇÕES, contra as do retrato aprovado), o que piscou ou travou, e as regras de toque (CLAUDE.md 15–16, valem para app e site):
# › sai para outra tela e o voltar traz de volta ao MESMO ponto · ⌄ abre ali e fecha no 2º toque, e toques rápidos não a deixam pela metade ·
# a janela de baixo não tem × nem "Fechar", fecha com Esc, tocando fora e arrastando para baixo, e pergunta "Sair sem salvar?" se algo mudou.
# Nunca toca em botão de perigo (motor/perigo.py).
# ANDA SEM ABRIR O APP DE NOVO (porta.passeio, 01/01/2027: antes cada botão era aberto do zero, ao menos 4 vezes): depois de cada toque a
# tela volta ao ponto de partida pelo caminho mais curto, e confere-se que voltou.
import json, os, re, sys, time
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import retrato, sim, dedo, perigo, visao
from js import js
from playwright.sync_api import Error as Quebrou
ALT = "(i)=>window.__argus.altura(i)"; JANELA = "()=>window.__argus.janelaInfo()"; SAIR_SEM = "()=>window.__argus.sairSemSalvar()"
VOLTA = js('voltar')
APROVADO = 'regra × aprovado (o dono decide): '
NOME = lambda n: re.sub(r'\d[\d.,]*', '#', n or '')   # números mudam com os dados e a versão; o botão é o mesmo (28/11, versão 5.60.0 × 5.61.0)
def chaves(L):
    """Cada botão é reconhecido pelo que APARECE (o nome), e pela ordem quando o nome se repete — nunca pelo nome do código."""
    vistos, out = {}, []
    for l in L: n = NOME(l['nome']); k = vistos[n] = vistos.get(n, 0) + 1; out.append(n if k == 1 else '%s (%dª)' % (n, k))
    return out


# ── A TELA NA MÃO ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
PONTO = "()=>{const i=window.__argus.instante();return JSON.stringify([i.tit,i.jan,i.tela,i.cima,i.flut,Object.entries(i.est)])}"   # o nome da tela, as janelas, os menus, e cada botão com o estado dele
ESTADOS = "()=>window.__argus.tocaveis().map(window.__argus.estado)"
SUMIU = "(t)=>![...document.querySelectorAll('body *')].some(e=>window.__argus.own(e).startsWith(t)&&window.__argus.vis(e))"
class Tela:
    """UMA TELA NA MÃO. Abre uma vez; depois de cada toque volta ao ponto de partida: o gesto que desfaz o toque; se não bastou, os passos até
    a tela, no mesmo app; e só em último caso o app do zero. Que voltou, não se supõe: confere-se, botão por botão.
    visao = ela assiste a cada gesto; sem ela (a loja cheia, em que só o tempo importa), quem diz que o movimento acabou é a página."""
    def __init__(s, pw, nav, tela, porta=None, visao=True):
        s.pw, s.nav, s.tela, s.porta, s.visao, s.b, s.abriu, s.porque, s.viu = pw, nav, tela, porta, visao, None, 0, [], []
        s.abre(); s.titulo, s.botoes = s.ev(retrato.TITULO), s.ev(retrato.TOCAVEIS); s.chaves = chaves(s.botoes)
    def abre(s):
        """do zero, pelos passos do retrato. O que se vê agora é o ponto de partida"""
        s.fecha(); t = time.time(); s.b, s.pg = retrato._abre_tela(s.pw, s.tela, retrato.setor(s.tela)['tema_base'], s.porta, navegador=s.nav); s.abriu += 1; s.levou = time.time() - t
        s.m = dedo.com_visao(s.pg) if s.visao else dedo.mao(s.pg); s.y0, s.ponto, s.escolhas = s.ev('()=>scrollY'), s.ev(PONTO), s.ev(ESTADOS)
        s.onde, s.andou = {k: i for i, k in enumerate(chaves(s.ev(retrato.TOCAVEIS)))}, False
    def fecha_a_visao(s):
        """o que ela viu recolhe-se aqui, de uma vez: assim o quadro que chega atrasado, já no gesto seguinte, não se perde"""
        if s.m.visao: s.viu += s.m.visao.viu(0); s.m.visao.fecha(); s.m.visao = None
    def fecha(s):
        if s.b: b, s.b = s.b, None; s.fecha_a_visao(); b.close()
    def ev(s, codigo, arg=None): return s.pg.evaluate(codigo, arg)
    def ate_certo(s, olha, vale, espera=1.0): return dedo.ate_certo(s.m, olha, vale, espera)
    # os gestos: a visão assiste a cada um
    def assenta(s):
        try: dedo.assenta(s.m)
        except Quebrou: s.pg.wait_for_load_state(); dedo.assenta(s.m)   # o toque trocou de página no meio (o site): espera a nova
        s.m.visao and s.m.visao.viu()   # ela julga cada gesto enquanto ele é o último
    def gesto(s, o_que, f): dedo.marca(s.m, o_que); f(); s.assenta()
    def toca(s, k):
        """toca no botão k, e espera o movimento acabar → de onde se tocou; None = ele não está mais ali"""
        r = dedo.toque(s.m, s.onde[k], k) if k in s.onde else None
        if r: s.assenta()
        return r
    def esc(s): s.gesto('apertar Esc', lambda: s.pg.keyboard.press('Escape'))
    def fora(s): j = s.ev(JANELA) or {'top': 0}; s.gesto('tocar fora', lambda: dedo.toca_xy(s.m, s.pg.viewport_size['width'] / 2, max(8, j['top'] / 2)))
    def puxa(s): j = s.ev(JANELA) or {'top': 0}; s.gesto('arrastar para baixo', lambda: dedo.arrasta(s.m, s.pg.viewport_size['width'] / 2, j['top'] + 10, j['top'] + 330))
    def voltar(s):
        """o "‹" da tela; se ela não tem, o voltar do aparelho → qual foi"""
        dedo.marca(s.m, 'rolar até o voltar'); v = s.ev(VOLTA)
        s.gesto('voltar', (lambda: dedo.toca_xy(s.m, v['x'], v['y'], v['toque'])) if v else (lambda: s.pg.go_back(wait_until='load', timeout=10000)))   # (no site, o voltar do aparelho pode trocar de página)
        return 'botão ‹' if v else 'voltar do aparelho'
    def caminho(s, chegou=None):
        """os passos do retrato, no app que já está aberto. A aba de baixo lembra a última tela dela: se era esta, já se chegou; se era outra, a mesma
        aba tocada de novo volta ao começo dela"""
        for vez in (1, 2):
            try:
                for p in s.tela['passos']:
                    s.gesto('ir até a tela', lambda: s.ev(p))
                    if chegou() if chegou else s.no_ponto(0): return
                return
            except Quebrou:
                if vez == 2: raise
    def redesenha(s, muda):
        """sai da tela, por outra aba, muda o tamanho (ou o modo), e volta: ela nasce de novo, já ali. Que é ela, dizem o nome e as janelas"""
        s.gesto('sair da tela', lambda: s.ev('(k)=>window.__argus.aba(k)', 4 if 'aba(0)' in s.tela['passos'][0] else 0)); s.gesto('mudar de tamanho ou de modo', muda)
        s.caminho(lambda: json.loads(s.ev(PONTO))[:4] == json.loads(s.ponto)[:4])
    def no_ponto(s, espera):
        """a tela está como no começo? Os números podem ter andado (a hora, um valor que o app refaz sozinho): a tela é a mesma, e fica anotado"""
        dedo.marca(s.m, 'rolar até o começo'); s.ev("(y)=>scrollTo({top:y,behavior:'instant'})", s.y0); s.ev(dedo.PINTOU); igual = lambda p: NOME(p) == NOME(s.ponto); p = s.ate_certo(lambda: s.ev(PONTO), igual, espera)
        if igual(p) and p != s.ponto: s.andou = True
        return igual(p)
    def volta(s, k, *desfaz):
        """AO PONTO DE PARTIDA, pelo caminho mais curto que servir"""
        for g in (None,) + desfaz + (s.caminho,):
            try:
                if g: g()
                if s.no_ponto(1.0 if g else .4): return
            except (Quebrou, retrato.NaoAbre): pass
        s.porque.append(k); s.abre()
def titulo(pg, espera=None):
    """o título da tela; com <espera>, dá até 3 s para o título esperado chegar (ele pode vir depois da tela)"""
    if espera:
        try: pg.wait_for_function("(e)=>(%s)()===e" % retrato.TITULO, arg=espera, timeout=3000)
        except Exception: pass
    return pg.evaluate(retrato.TITULO)


# ── O PASSEIO ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def confere(pw, pl, porta=None):
    """Um passeio só pela tela do retrato. Devolve a lista de problemas [(onde, o que)] (o site, e quem grava os defeitos conhecidos)."""
    nav = sim.navegador(pw); t = None
    try: t = Tela(pw, nav, retrato.tela_de(pl), porta); return passeia(t, pl)[1]
    finally: t and t.fecha(); nav.close()
def ligacoes(pw, tela, porta=None):
    """O que cada botão de uma tela faz, para gravar um retrato → (o nome da tela, as ligações)."""
    nav = sim.navegador(pw); t = None
    try: t = Tela(pw, nav, tela, porta); return t.titulo, passeia(t)[0]
    finally: t and t.fecha(); nav.close()
def passeia(t, pl=None, vale=lambda l: True):
    """CADA BOTÃO UMA VEZ → (as ligações: o que cada um faz, os problemas). pl = o retrato aprovado: o botão que falta, sobra ou faz outra coisa.
    vale = em que botões tocar (as provas: só nos que elas puseram)."""
    pla = {k: l['faz'] for L in [(pl or {}).get('ligacoes') or []] for k, l in zip(chaves(L), L)}; P = rola(t); lig = []
    for k, l in zip(t.chaves, t.botoes):
        if not vale(l): continue
        l = dict(l); lig.append(l)
        try: P += botao(t, k, l, pla.get(k))
        except Quebrou as e:   # quebrou no meio: é defeito deste botão, com o motivo, e o resto segue
            l.setdefault('faz', 'não conferido'); P.append(('botão "%s"' % l['nome'][:40], 'não conferido: %s' % str(e).split('\n')[0][:160])); t.abre()
    t.fecha_a_visao(); t.visao = False; return lig, (compara(lig, pla) if pl else []) + P + abas(lig, pla) + o_que_viu(t)
def compara(lig, pla):
    """o que os botões fazem × o que o retrato aprovado diz"""
    app = dict(zip(chaves(lig), (l['faz'] for l in lig)))
    return [('botão "%s"' % k[:40], 'falta no app (o retrato tem: %s)' % faz if k not in app else 'faz "%s"; o retrato diz "%s"' % (app[k], faz)) for k, faz in pla.items() if app.get(k) != faz] + [
        ('botão "%s"' % k[:40], 'sobra no app (faz: %s)' % faz) for k, faz in app.items() if k not in pla]
def abas(lig, pla):
    """Abas (regra das abas, 21/11): só 2–3 vistas da mesma coisa. Grupo com mais de 3 abas é falha, a não ser que o aprovado tenha o mesmo (ex.: Atacado)."""
    P = []; G = {}
    for l in lig:
        if l.get('aba', -1) >= 0: G.setdefault(l['aba'], []).append(l['nome'])
    for g, nomes in G.items():
        if len(nomes) > 3: P.append(((APROVADO if all(n in pla for n in nomes) else '') + 'abas "%s…"' % nomes[0][:20], '%d abas (a regra é 2–3 vistas da mesma coisa)' % len(nomes)))
    return P
def cada_uma(t):
    """o que a visão viu enquanto a mão tocava. O que não respondeu nunca é “não faz nada”, e a regra do botão já diz: travou é o que respondeu, e tarde"""
    return visao.cada_uma([v for v in t.viu if not (v.o_que == 'travou' and v.antes == v.depois)])
def o_que_viu(t): return [('ao %s' % (v.de or 'abrir'), visao.frase(v, n)) for v, n in cada_uma(t)]


# ── AS REGRAS DE UM BOTÃO ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────
dobra = lambda l: l.get('sinal') in ('⌄', '⌃')
def e_voltar(nome, tit0):
    """o voltar desta tela: o "‹"/"voltar" (base.js: A.voltar) ou o botão com o NOME DA PRÓPRIA TELA, que a fecha e volta (o sino nas
    Notificações — porta da v655, 06/12); por isso não se confere voltando de novo"""
    n = (nome or '').strip()
    return bool(re.match(r'^(‹|voltar)', n, re.I)) or (bool(tit0) and n.lower() == str(tit0).strip().lower())
def botao(t, k, l, certo=None):
    """UM BOTÃO: toca, diz o que ele fez (fica em l['faz']), confere as regras dele, e volta ao ponto de partida → os problemas."""
    if perigo.perigoso(l): l['faz'] = 'não tocado (perigo)'; return []
    nome, h0 = 'botão "%s"' % l['nome'][:40], t.ev(ALT, t.onde[k]) if dobra(l) and k in t.onde else 0
    r = t.toca(k) or {}; faz = dedo.fez(t.m, r, certo) if r else 'não achado'
    if faz == 'nada' and not t.no_ponto(.4):   # parecia nada, e a tela mudou: respondeu tarde; ou só o próprio botão virou outro (“Conversar falando” → “Parar de ouvir”)
        faz = t.ev(dedo.DEPOIS)
        if faz == 'nada' != certo: faz = 'troca a escolha'
    if certo and faz != certo and t.andou: t.porque.append(k); t.abre(); return botao(t, k, l, certo)   # não bate com o aprovado, e os números já tinham andado: do zero, para ter certeza
    l['faz'] = faz; fez = faz[len('coberto por: %s · ' % r['coberto']):] if r.get('coberto') else faz   # coberto: quem fez foi o que estava por cima
    if not fez.startswith(('abre fora', 'abre outra página', 'não achado')):
        x = t.ate_certo(lambda: t.ev(retrato.ATRAVESSA), lambda x: not x)
        if x: l['atravessa'] = x
    P = sinal(l, nome, faz == certo)   # o aprovado faz o mesmo: a regra vira aviso ao dono
    if faz.startswith('sai para') and not e_voltar(l['nome'], t.titulo): P += ida_e_volta(t, l, nome, r.get('sy', 0), faz == certo)   # o próprio voltar não se confere voltando de novo
    elif faz == 'abre ali' and dobra(l): P += abre_e_fecha(t, k, nome, h0)   # só a dobra (⌄) tem de fechar no 2º toque (regra 16); outro botão que mostra algo ali não
    elif faz.startswith('abre a janela de baixo'): P += janela(t, k, l, nome)
    arruma(t, k, l, fez); return P
def arruma(t, k, l, fez):
    """deixa a tela como estava antes do toque no botão k, que fez isto"""
    if fez.startswith('mostra aviso: '): t.ate_certo(lambda: t.ev(SUMIU, fez[14:]), bool, 6)   # o aviso some sozinho: até lá, ele pode cobrir o próximo botão
    if fez == 'nada' and not t.no_ponto(.4): fez = 'troca a escolha'   # só o próprio botão virou outro
    t.volta(k, *desfaz(t, k, l, fez))
def desfaz(t, k, l, fez):
    """os gestos que desfazem um toque, pelo que ele fez"""
    if fez == 'troca a escolha': return [lambda: volta_a_escolha(t, k)]
    if fez == 'abre ali' and dobra(l): return [lambda: t.toca(k)]
    if fez.startswith(('abre a janela', 'abre o menu', 'abre tela por cima')): return [t.esc, t.voltar]
    return [t.voltar] if fez.startswith(('sai para', 'abre ali')) and not e_voltar(l['nome'], t.titulo) else []
def volta_a_escolha(t, k):
    """toca na que estava escolhida no começo; se nenhuma deixou de estar, é um liga e desliga: toca nele de novo"""
    i = next((i for i, (era, e) in enumerate(zip(t.escolhas, t.ev(ESTADOS))) if era != e and re.search('true|on|marcado', era)), None)
    t.toca(next((n for n, j in t.onde.items() if j == i), k))
def sinal(l, nome, aprovado):
    """o que o botão mostra bate com o que ele faz (regra 16), e nada está por cima dele"""
    faz, s, P, R = l['faz'], l.get('sinal', ''), [], []   # R: regras de sinal × destino (viram aviso se o aprovado é igual)
    if faz.startswith('coberto por'): P.append((nome, 'outra coisa está por cima: o dedo pega "%s"' % faz.split(' · ')[0][13:]))
    if faz == 'nada': R.append('não faz nada (botão que não faz nada é falha; linha só de estado não pode ser botão)')
    if s == '›' and not faz.startswith(('sai para', 'abre outra página', 'abre fora', 'coberto')): R.append('o "›" promete outra tela, mas %s' % faz)
    if s in ('⌄', '⌃') and faz != 'abre ali' and not faz.startswith('coberto'): R.append('o "⌄" abre ali, mas %s' % faz)
    if faz.startswith('abre tela por cima'): R.append('%s — não existe tela por cima: ou é tela com "‹", ou janela de baixo (regra 16)' % faz)
    if l.get('aba', -1) >= 0 and faz not in ('troca a escolha', 'já é a escolha'): R.append('a aba não troca a vista ali (%s)' % faz)
    if l['nome'].strip() == '+' and not faz.startswith('abre a janela de baixo'): R.append('o "+" redondo abre a janela de baixo (regra 15), mas %s' % faz)
    for x in l.get('atravessa') or []: P.append((nome, 'depois do toque, “%s” aparece através de “%s” (camada sem fundo ou textos encavalados)' % (x['baixo'], x['cima'])))
    return P + [((APROVADO if aprovado else '') + nome, r) for r in R]
def ida_e_volta(t, l, nome, y0, aprovado):
    """saiu para outra tela: o voltar traz de volta a esta, no mesmo ponto (y0 = a rolagem de onde se tocou)"""
    P = []; como = t.voltar(); tit = titulo(t.pg, t.titulo)
    if como != 'botão ‹' and l.get('sinal') == '›': P.append(((APROVADO if aprovado else '') + nome, 'a tela de destino não tem "‹ voltar" em cima (regra 16)'))
    if tit != t.titulo: return P + [(nome, 'o voltar (%s) foi para "%s", não para "%s"' % (como, tit, t.titulo))]
    y = t.ate_certo(lambda: t.ev('()=>scrollY'), lambda y: abs(y - y0) <= 60)
    return P + ([(nome, 'o voltar não volta ao mesmo ponto (rolagem %d → %d)' % (y0, y))] if abs(y - y0) > 60 else [])
def abre_e_fecha(t, k, nome, h0):
    """a dobra: o 2º toque fecha, e três toques rápidos a deixam aberta ou fechada, nunca pela metade. Mede-se com o movimento já acabado"""
    i = t.onde[k]; h = lambda vale: t.ate_certo(lambda: t.ev(ALT, i), vale); perto = lambda *V: lambda x: any(abs(x - v) <= 4 for v in V); h1 = t.ev(ALT, i); P = []
    t.toca(k); h2 = h(perto(h0))
    if not perto(h0)(h2): P.append((nome, 'abre ali mas não fecha no 2º toque (%d → %d → %d px)' % (h0, h1, h2)))
    for _ in range(3): dedo.toque(t.m, i, k); t.pg.wait_for_timeout(120)   # os toques rápidos de propósito
    t.assenta(); h3 = h(perto(h0, h1))
    if not perto(h0, h1)(h3): return P + [(nome, 'toques rápidos deixam pela metade (%d px)' % h3)]
    t.toca(k); return P + ([(nome, 'depois de toques rápidos o botão para de responder')] if perto(h3)(h(lambda x: not perto(h3)(x))) else [])


# ── A JANELA DE BAIXO ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
CAMPO = r"""()=>{const j=window.__argus.janela(),nao=['checkbox','radio','file','range','color','hidden'].map(t=>':not([type='+t+'])').join(''),c=j&&[...j.el.querySelectorAll('input:not([readonly])'+nao+',textarea')].find(window.__argus.vis);
 if(!c)return null;c.scrollIntoView({block:'nearest'});const r=c.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2}}"""
VE_CAMPO = r"""()=>{const c=document.activeElement;if(!c||!c.matches('input,textarea'))return {foco:false};const r=c.getBoundingClientRect(),vh=(window.visualViewport?visualViewport.height:innerHeight);
 const j=window.__argus.janela();const s=j&&[...j.el.querySelectorAll('button,[role=button]')].find(b=>/^salvar$/i.test(window.__argus.nome(b)));let sv=null;if(s){const q=s.getBoundingClientRect();sv=q.top>=0&&q.bottom<=vh+1}
 return {foco:true,visivel:r.top>=0&&r.bottom<=vh+1,salvar:sv,valor:c.value}}"""
def janela(t, k, l, nome):
    """o que ela mostra, e os três jeitos de fechar; com um campo: o teclado não o esconde, e sair com mudança pergunta"""
    P = []; j = t.ev(JANELA); aberta = bool(j)
    if not j: return [(nome, 'a janela não ficou aberta para conferir')]
    if j.get('tipo') == 'meio': P.append((nome, 'abre uma caixa no meio da tela, não a janela de baixo (regra 15)'))
    if l['nome'].strip() == '+' and not j['salvar']: P.append((nome, 'a janela do "+" não tem "Salvar" (regra 15)'))
    if j['fechar']: P.append((nome, 'a janela tem %s (a regra é fechar arrastando, tocando fora ou com Esc)' % ', '.join('"%s"' % x for x in j['fechar'])))
    for como, gesto in [('com Esc', t.esc), ('tocando fora', t.fora)] + [('arrastando para baixo', t.puxa)] * (j.get('tipo') == 'baixo') + [('com um campo mudado', None)] * bool(j['campo']):
        if not aberta: t.volta(k, t.esc); t.toca(k); aberta = bool(t.ate_certo(lambda: t.ev(JANELA), bool))
        if not aberta: return P + [(nome, 'a janela não abriu de novo para conferir se fecha %s' % como)]
        if not gesto: return P + campo(t, l, nome)
        gesto(); aberta = False
        if t.ate_certo(lambda: t.ev(JANELA), lambda j: not j): P.append((nome, 'a janela não fecha %s' % como))
    return P
def campo(t, l, nome):
    """o dedo no campo: o teclado sobe (ocupa ~45% da tela do Android), e o campo e o "Salvar" continuam à vista; mudou, o Esc pergunta antes de sair"""
    dedo.marca(t.m, 'rolar até o campo'); c = t.ev(CAMPO); P = []
    if not c: return P
    W, H = t.pg.viewport_size['width'], t.pg.viewport_size['height']; t.gesto('tocar no campo', lambda: dedo.toca_xy(t.m, c['x'], c['y'])); t.pg.set_viewport_size({'width': W, 'height': int(H * 0.55)})
    v = t.ate_certo(lambda: t.ev(VE_CAMPO), lambda v: not v['foco'] or v['visivel'] and v['salvar'] is not False); t.pg.set_viewport_size({'width': W, 'height': H})
    if not v['foco']: return P
    if not v['visivel']: P.append(('janela "%s"' % l['nome'][:30], 'com o teclado aberto, o campo fica escondido'))
    if v['salvar'] is False: P.append(('janela "%s"' % l['nome'][:30], 'com o teclado aberto, o "Salvar" fica escondido'))
    for x in 'x7':   # (há campo que só aceita números)
        t.pg.keyboard.type(x)
        if t.ev(VE_CAMPO).get('valor') != v['valor']: break
    else: return P   # o campo não mudou: não há o que perguntar
    t.esc()
    if not t.ate_certo(lambda: t.ev(SAIR_SEM), bool) and not t.ev(JANELA): return P + [(nome, 'mudou um campo e a janela fechou sem perguntar "Sair sem salvar?"')]
    t.esc(); t.pg.keyboard.press('Backspace'); t.esc(); return P   # a pergunta fecha, o que se escreveu sai, e a janela fecha


# ── ROLAR (regra 18: com o dedo, como no celular) ─────────────────────────────────────────────────────────────────────────────────────────
ROLOU = r"""()=>{const n=document.querySelector('#mainnav')||document.querySelector('nav');return {y:scrollY,x:scrollX,barra:n?n.getBoundingClientRect().top:null,alta:document.documentElement.scrollHeight>innerHeight+40,largura:document.documentElement.scrollWidth}}"""   # largura comparada com a TELA do aparelho (no celular a página se alarga sozinha)
def rola(t):
    """a página rola com o dedo, a barra de baixo fica no lugar, e nada rola de lado"""
    a, W, H, P = t.ev(ROLOU), t.pg.viewport_size['width'], t.pg.viewport_size['height'], []
    t.gesto('rolar', lambda: dedo.arrasta(t.m, W // 2, int(H * 0.7), int(H * 0.2))); d = t.ev(ROLOU)   # o dedo arrastando para cima
    if a['alta'] and d['y'] <= a['y']: P.append(('a tela', 'não rola com o dedo'))
    if a['barra'] is not None and d['barra'] is not None and abs(d['barra'] - a['barra']) > 1: P.append(('a barra de abas', 'sai do lugar quando a tela rola (%+.0f px)' % (d['barra'] - a['barra'])))
    if d['x'] or d['largura'] > W + 1: P.append(('a tela', 'rola de lado (passa da largura: %d de %d px)' % (d['largura'], W)))
    t.volta('rolar'); return P
