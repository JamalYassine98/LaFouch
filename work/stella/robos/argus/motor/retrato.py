import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · o RETRATO de uma tela (Parte 1). O retrato é o que o dono aprovou, guardado por dentro:
#  · as peças que APARECEM (texto, caixa, letra, cor, fundo, borda, desenho do ícone) — pelo que se vê, não pelo nome do código;
#  · nos modos de cor do setor (app: claro e escuro; site: as temáticas e sem temática); os dados (cenário), o relógio, o caminho
#    até a tela (no site, também o endereço) e o nome dela;
#  · as LIGAÇÕES: o que cada toque faz (sai para · abre a janela de baixo · abre o menu · abre ali · troca a escolha · mostra aviso ·
#    nada) — gravado com o DEDO de verdade (motor/dedo.py).
# Retrato só vale com a linha de aprovação na lista viva (docs/FALTA-APROVAR-15-11.md). Ajuste aprovado → a anterior vai para
# work/obsoletos/argus-retratos/ (só a última aprovada vale).
import os, sys, json, re, time, shutil
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz(); sys.path.insert(0, os.path.join(A, 'motor'))
import abrir, loja, aparelhos, aovivo
P_APP = os.path.join(A, 'retratos', 'app'); P_SITE = os.path.join(A, 'retratos', 'site'); OBS = os.path.join(R, 'work', 'obsoletos', 'argus-retratos'); LISTA = os.path.join(R, 'docs', 'FALTA-APROVAR-15-11.md')
from js import js
COLETA = js('retrato')                                   # as peças que aparecem (motor/js/retrato.js)
TITULO = "()=>window.__argus.titulo()"                  # nome da tela = título + a tela em que o app diz estar (o Início não tem título)
TOCAVEIS = js('tocaveis')
ATRAVESSA = "()=>window.__argus.atravessa()"   # texto que aparece através de outro (motor/js/base.js)
VERSAO = js('versao')   # a versão do app (dado, não desenho)
ORIGEM = js('origem')   # de qual commit (e esboço) veio a página fotografada — o carimbo de quem montou a cópia (esboco.carimba)
import perigo, dedo
def precos(k):
    """O caminho até um setor de Preços (regras, ofertas, atacado, ferr, hist): um lugar só para todas as provas e retratos."""
    return ["()=>__LF.inicioGo('prec')", "()=>document.querySelector('[data-act=tiAbre][data-id=%s]').click()" % k]
# Um setor = como abrir a tela e quais são os seus modos de cor. tema_base = o modo em que as ligações são tocadas.
def _site(): sys.path.insert(0, os.path.join(A, 'setor_site')); import lfsite; return lfsite
SETORES = {'app': {'temas': aparelhos.MODOS['app']['tema'], 'tema_base': 'escuro', 'pasta': 'P_APP'},
           'site': {'temas': aparelhos.MODOS['site']['tematica'], 'tema_base': 'sem', 'pasta': 'P_SITE'}}   # pasta: o nome da variável (as provas a trocam)
def setor(t): return SETORES[t.get('setor', 'app')]
def tela_de(pl):
    """A tela guardada numa retrato: o nome, o caminho, os dados (e no site, o setor e o endereço) — um lugar só para quem confere."""
    return {k: pl[k] for k in ('setor', 'rota') if k in pl} | {'nome': pl['tela'], 'passos': pl['passos'], 'cenario': pl['cenario']}
def _abre_tela(pw, tela, tema, porta, aparelho=aparelhos.DONO, navegador=None, **kw):
    if tela.get('setor') == 'site':
        b, pg = _site().abre(pw, aparelho=aparelho, tematica=tema, cenario_=tela['cenario'], rota=tela.get('rota', ''), porta=porta, navegador=navegador, **kw)
    else: b, pg = abrir.abre(pw, aparelho=aparelho, tema=tema, cenario=tela['cenario'], porta=porta, navegador=navegador, **kw)
    for k, p in enumerate(tela['passos'], 1):
        try: pg.evaluate(p)
        except Exception as e:   # a tela não chega onde o retrato diz: é FALHA da tela (quem chama decide), nunca um erro que derruba a rodada
            b.close(); raise NaoAbre('não abre como no retrato (passo %d de %d): %s' % (k, len(tela['passos']), str(e).split('\n')[0].replace('Page.evaluate: ', '').replace('Error: ', '')[:160]))
        abrir.anda(pg, 1000)   # foto: 1 s de mentira (sempre o mesmo); senão 1 s de verdade
    abrir.anda(pg, 500); aovivo.olho_viu(pg, tela); return b, pg
class NaoAbre(Exception):
    """A tela do retrato não pôde ser aberta pelos passos dela (ex.: um botão do caminho mudou de nome)."""
def abre_ok(pw, pl, porta=None):
    """None se a tela do retrato abre pelos passos; senão a frase do problema. A porta usa antes das etapas (28/11: o comparador
    quebrava com exceção em 'retrato: não achei …' em vez de marcar FALHA)."""
    tela = tela_de(pl)
    try: b, pg = _abre_tela(pw, tela, setor(tela)['tema_base'], porta); b.close(); return None
    except NaoAbre as e: return str(e)
def ligacoes(pw, tela, porta):
    """Toca com o dedo em cada botão da tela (reabrindo a tela antes de cada toque) e anota o que acontece."""
    import sim; nav = sim.navegador(pw)
    tb = setor(tela)['tema_base']; b, pg = _abre_tela(pw, tela, tb, porta, navegador=nav); tit0 = pg.evaluate(TITULO); L = pg.evaluate(TOCAVEIS); b.close(); out = []
    for t in L:
        if perigo.perigoso(t): out.append(dict(t, faz='não tocado (perigo)')); continue
        b, pg = _abre_tela(pw, tela, tb, porta, navegador=nav)
        f = dedo.faz(pg, t['i']); x = pg.evaluate(ATRAVESSA) if not f.startswith(('abre fora', 'abre outra página', 'não achado')) else []
        out.append(dict(t, faz=f, **({'atravessa': x} if x else {}))); b.close()   # texto que aparece através de outro depois do toque
    nav.close(); return tit0, out
def grava(pw, id_, tela, porta=None, aprovacao=None, com_ligacoes=True, temas=None):
    """tela = {'nome', 'passos', 'cenario'} (+ no site: 'setor': 'site', 'rota') · porta = cópia de esboço (None = o de hoje) ·
    aprovacao = trecho da linha na lista viva."""
    pl = {'id': id_, 'tela': tela['nome'], 'passos': tela['passos'], 'cenario': tela['cenario'], 'data': loja.DATA,
          'aparelho': aparelhos.DONO, 'aprovacao': aprovacao, 'temas': {}} | {k: tela[k] for k in ('setor', 'rota') if k in tela}
    for tema in (temas or setor(tela)['temas']):   # temas = só alguns modos (as provas, para andar depressa); o retrato de verdade leva todos
        b, pg = _abre_tela(pw, tela, tema, porta, foto=True)   # FOTO: tempo de mentira (dono 30/11 08:30) e animações paradas antes de olhar
        abrir.pronta_para_foto(pg)
        pl['temas'][tema] = {'titulo': pg.evaluate(TITULO), 'pecas': pg.evaluate(COLETA)}; pl['versao_app'] = pg.evaluate(VERSAO)
        pl['temas'][tema]['origem'] = pg.evaluate(ORIGEM)   # a origem de CADA foto, lida da página fotografada (dono 30/11 11:38)
        f = '/tmp/argus_foto_%s_%s.jpg' % (id_, tema); pg.screenshot(path='/tmp/_pl.png', full_page=True); b.close()
        from PIL import Image; Image.open('/tmp/_pl.png').convert('RGB').save(f, quality=82)
        pl['temas'][tema]['_foto'] = f   # a foto fica de lado até salva(): só entra no lugar depois que o retrato anterior saiu
    if com_ligacoes: pl['titulo'], pl['ligacoes'] = ligacoes(pw, tela, porta)
    return pl
def pasta(pl): return globals()[setor(pl)['pasta']]
def caminho(pl): return os.path.join(pasta(pl), pl['id'] + '.json')
def refotografa(pw, pl, temas=None, porta=None):
    """Fotografa de novo um retrato que JÁ existe (tempo de mentira da foto, dono 30/11 08:30), trocando SÓ as peças, o título e a
    foto de cada tema — a aprovação, os defeitos conhecidos, as ligações, o lugar no mapa e o resto ficam como estão (retrato.grava
    faria o retrato do zero e perderia esses campos). A anterior vai para work/obsoletos (salva). Devolve o retrato novo."""
    novo = json.loads(json.dumps(pl)); tela = tela_de(pl)
    for tema in (temas or list(pl['temas'])):
        b, pg = _abre_tela(pw, tela, tema, porta, foto=True); abrir.pronta_para_foto(pg)
        novo['temas'][tema] = dict(pl['temas'].get(tema, {}), titulo=pg.evaluate(TITULO), pecas=pg.evaluate(COLETA), origem=pg.evaluate(ORIGEM))
        v = pg.evaluate(VERSAO)
        if v: novo['versao_app'] = v
        f = '/tmp/argus_foto_%s_%s.jpg' % (pl['id'], tema); pg.screenshot(path='/tmp/_pl.png', full_page=True); b.close()
        from PIL import Image; Image.open('/tmp/_pl.png').convert('RGB').save(f, quality=82); novo['temas'][tema]['_foto'] = f
    novo['refotografada'] = time.strftime('%d/%m/%Y %H:%M') + ' (tempo de mentira da foto)'
    salva(novo); return novo
def salva(pl):
    """Guarda o retrato; se já existe uma com o mesmo id, a anterior vai para work/obsoletos (só a última vale)."""
    os.makedirs(pasta(pl), exist_ok=True)
    if os.path.exists(caminho(pl)): substitui(pl)
    pl = json.loads(json.dumps(pl))
    for tema, t in pl['temas'].items():
        f = t.pop('_foto', None)
        if f and os.path.exists(f): shutil.copy(f, os.path.join(pasta(pl), '%s_%s.jpg' % (pl['id'], tema)))
        t['foto'] = '%s_%s.jpg' % (pl['id'], tema)
    json.dump(pl, open(caminho(pl), 'w'), ensure_ascii=False, indent=1)
def substitui(pl):
    id_ = pl['id']; d = os.path.join(OBS, '%s_%s' % (id_, time.strftime('%Y%m%d-%H%M%S'))); os.makedirs(d, exist_ok=True)
    for f in os.listdir(pasta(pl)):
        if f == id_ + '.json' or f.startswith(id_ + '_'): shutil.move(os.path.join(pasta(pl), f), os.path.join(d, f))
    return d
def validos(pasta):
    """[(retrato, 'aprovada' | 'pendente' | 'INVÁLIDA…')] de uma pasta de retratos (P_APP ou P_SITE) — um lugar só (13/12: o site e o app
    tinham cada um a sua cópia)."""
    P = []
    for f in sorted(os.listdir(pasta)) if os.path.isdir(pasta) else []:
        if f.endswith('.json'): x = json.load(open(os.path.join(pasta, f))); P.append((x, valida(x)))
    return P


def valida(pl):
    """'aprovada' só com o trecho da aprovação achado na lista viva; sem aprovação = 'pendente' (não trava nem libera nada)."""
    if not pl.get('aprovacao'): return 'pendente'
    return 'aprovada' if pl['aprovacao'] in open(LISTA, encoding='utf-8').read() else 'INVÁLIDA (aprovação não está na lista viva)'
