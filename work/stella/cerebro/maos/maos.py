# ARGUS · AS MÃOS no aparelho DELE (Mesa parte 3, ESBOCO-MAOS.md; dono 05/12 15:27 "o conferidor fazia o trabalho extremamente lento").
# O aparelho = o LaFouch Teste aberto num navegador (Playwright) no endereço lafouch-teste. Mãos LIVRES (ir, voltar, aba pelo nome,
# tocar por PARTE do nome, rolar, digitar, ler, foto); as TRAVAS ficam só nas bordas, num lugar só (trava()):
#   · só o endereço lafouch-teste (nunca o oficial, nunca o site real)
#   · nunca os botões perigosos de sempre (motor/perigo.py: apagar, vender, salvar, publicar, pagar, sair…)
#   · nunca o gatilho do vazamento ("Este é o aparelho principal" / syncbase), nunca "Fechar mesa" (tvParar)
# Medido 05/12: uma olhada (ir + ler + foto) ≈ 0,75 s; pela sala eram 20 s a 1 min.
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, re, time
sys.path.insert(0, casa.robo('argus', 'motor'))   # o perigo (os botões que nunca se tocam) ainda mora na conferência do Argus
import perigo
from urllib.parse import urlparse

CASA = 'lafouch-teste'
MESA_NOME = re.compile(r'aparelho principal|este é o principal|fechar mesa|trocar a base', re.I)
MESA_ACAO = re.compile(r'^(syncbase|tvParar|apApaga|apaprova)', re.I)
QUIETO = "()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1))))"
# o que é "visível e tocável": botões, links e linhas com data-act/data-vai; o texto e o data-act de cada um vão para a trava
ALVOS = """(p)=>{const v=e=>{const r=e.getBoundingClientRect();return e.offsetParent!==null&&r.width>0&&r.height>0&&r.bottom>0&&r.top<innerHeight};
  const q=[...document.querySelectorAll('button,a,[role=button],[data-act],[data-vai]')].filter(v);
  const n=s=>(s||'').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
  return q.map((e,i)=>({i,nome:(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\\s+/g,' ').slice(0,80),act:e.dataset.act||e.dataset.vai||''}))
    .filter(t=>n(t.nome).includes(n(p)))}"""
# A MÃO ANDA ATÉ O BOTÃO (dono 06/12 23:42: "o mouse dele pula diretamente para o botão em vez de mover até lá"): o OLHO do
# PRÓPRIO app (Fila 145: o mesmo .tvOlho das ordens do laboratório — anda, vira a seta, a onda e só então toca, e volta a ser olho)
# — no vídeo da tela dele aparece o caminho inteiro. App de antes da Fila 145: o ponteiro redondo (__tvRato). Sem nenhum (fora do
# Teste), toca como antes.
ANDA_E_TOCA = """async e=>{e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2;
  if(window.__tvOlho) await window.__tvOlho.toca(e,'ARGUS');
  else { if(window.__tvRato) await window.__tvRato(cx,cy,'ARGUS'); e.click(); }
  return {x:Math.round(cx/innerWidth*100),y:Math.round(cy/innerHeight*100)}}"""
CLICA = """async ([p,i])=>{const v=e=>{const r=e.getBoundingClientRect();return e.offsetParent!==null&&r.width>0&&r.height>0&&r.bottom>0&&r.top<innerHeight};
  const e=[...document.querySelectorAll('button,a,[role=button],[data-act],[data-vai]')].filter(v)[i];return (""" + ANDA_E_TOCA + """)(e)}"""


def cerca(contexto, barrados=None):
    """a cerca do aparelho (uma vez, no contexto do navegador): só sai pedido para lafouch-teste/127.0.0.1 e para as nuvens do
    PROJETO DE TESTE; todo o resto é barrado e anotado (nunca o oficial, nunca o site real)"""
    # o login do teste (identitytoolkit/securetoken com a chave PÚBLICA do teste) também passa: é por ele que o crachá vira login
    PODE = re.compile(r'^https?://(lafouch-teste|127\.0\.0\.1|localhost)[:/]|lafouch-teste|^data:|^https://(identitytoolkit|securetoken)\.googleapis\.com/')
    def f(r):
        if PODE.search(r.request.url): return r.continue_()
        if barrados is not None: barrados.append(r.request.url)
        r.abort()
    contexto.route('**/*', f)


class Recusa(Exception):
    """a trava disse não: o passo não aconteceu (a mensagem diz por quê)"""


def trava(alvo):
    """a única trava das mãos: devolve o motivo da recusa ou '' (pode). alvo = {nome, act}"""
    if MESA_NOME.search(alvo.get('nome', '')) or MESA_ACAO.search(alvo.get('act', '')): return 'botão da mesa/sincronização (só o dono)'
    if perigo.perigoso(alvo): return 'botão que muda dados (lista de sempre)'
    return ''


class Maos:
    def __init__(self, pagina, casas=(CASA,)):
        self.pg, self.casas = pagina, casas   # casas = os endereços onde estas mãos tocam (o Teste; na aba da conferência, a cópia servida aqui)
        self.passos = []   # [(passo, ms)] — o tempo de cada um, para a câmera e para medir
        self.ponto = {'x': 50, 'y': 50}   # onde o dedo dele tocou por último (% da tela): o ponteiro azul na câmera da Reunião

    def _casa(self):
        h = urlparse(self.pg.url).hostname or ''
        if h not in self.casas: raise Recusa('fora do aparelho do Argus (%s)' % h)

    def _anota(self, passo, t0):
        self.pg.evaluate(QUIETO)
        self.passos.append((passo, round((time.perf_counter() - t0) * 1000)))

    def ir(self, tela):
        self._casa(); t = time.perf_counter()
        if not re.fullmatch(r'[a-z0-9]+', tela or ''): raise Recusa('tela com nome estranho')
        self.pg.evaluate("t=>window.__LF.setView(t)", tela); self._anota('ir ' + tela, t)

    def voltar(self):
        self._casa(); t = time.perf_counter()
        self.pg.evaluate("()=>window.__nvVoltarAndroid&&window.__nvVoltarAndroid()"); self._anota('voltar', t)

    def toca(self, parte, qual=0):
        """toca o 1º (ou o qual-ésimo) alvo visível cujo nome CONTÉM a parte (sem acento, sem maiúscula)"""
        self._casa(); t = time.perf_counter()
        achados = self.pg.evaluate(ALVOS, parte)
        if len(achados) <= qual: raise Recusa('não achei "%s" na tela' % parte)
        a = achados[qual]; m = trava(a)
        if m: raise Recusa('"%s": %s' % (a['nome'], m))
        self.ponto = self.pg.evaluate(CLICA, [parte, a['i']]) or self.ponto; self._anota('toca ' + a['nome'], t)
        return a['nome']

    def aba(self, nome):   # a barra de baixo, pelo nome (Início, Vender, Peças, Dinheiro, Ajustes)
        self._casa(); t = time.perf_counter()
        b = self.pg.locator('#mainnav button, #mainnav a').filter(has_text=nome)
        if not b.count(): raise Recusa('não há a aba "%s"' % nome)
        self.ponto = b.first.evaluate(ANDA_E_TOCA) or self.ponto; self._anota('aba ' + nome, t)

    def rola(self, y):
        self._casa(); t = time.perf_counter()
        self.pg.evaluate("y=>window.scrollBy(0,y)", y); self._anota('rola', t)

    def digita(self, campo, texto):
        """escreve num campo achado pela dica ou pelo rótulo (parte do nome); nunca aperta Enter nem salva"""
        self._casa(); t = time.perf_counter()
        c = self.pg.get_by_placeholder(re.compile(re.escape(campo), re.I))
        if not c.count(): c = self.pg.get_by_label(re.compile(re.escape(campo), re.I))
        if not c.count(): raise Recusa('não achei o campo "%s"' % campo)
        c.first.fill(texto); self._anota('digita ' + campo, t)

    def ler(self):   # o texto da tela em que está (a tela toda, se não achar a dela)
        self._casa(); v = self.onde() or ''
        return self.pg.inner_text('#v-' + v) if re.fullmatch(r'[a-z0-9]+', v) and self.pg.locator('#v-' + v).count() else self.pg.inner_text('body')

    def foto(self, qualidade=70):
        self._casa(); return self.pg.screenshot(type='jpeg', quality=qualidade)

    def onde(self):   # a tela em que está (para a câmera da Reunião)
        return self.pg.evaluate("()=>window.__LF&&__LF.S.view")
