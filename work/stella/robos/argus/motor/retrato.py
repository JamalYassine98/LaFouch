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
PROJETOS = os.path.join(A, 'projetos'); MAPA = os.path.join(R, 'docs', 'APP-MAPA.md')   # o PROJETO: a tela como vai ficar, do esboço aprovado e ainda não feito (dono 30/11 09:16)
from js import js
COLETA = js('retrato')                                   # as peças que aparecem (motor/js/retrato.js)
TITULO = "()=>window.__argus.titulo()"                  # nome da tela = título + a tela em que o app diz estar (o Início não tem título)
TOCAVEIS = js('tocaveis')
ATRAVESSA = "()=>window.__argus.atravessa()"   # texto que aparece através de outro (motor/js/base.js)
VERSAO = js('versao')   # a versão do app (dado, não desenho)
ORIGEM = js('origem')   # de qual commit (e esboço) veio a página fotografada — o carimbo de quem montou a cópia (esboco.carimba)
DADO = "([de,para])=>{scrollTo(0,0);if(!de||!para||de===para)return;const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(w.nextNode())if(w.currentNode.data.includes(de))w.currentNode.data=w.currentNode.data.replaceAll(de,para)}"
import perigo, dedo
def le(pg, pl=None):
    """AS PEÇAS DA TELA ABERTA, do topo. A versão do app é dado, como a loja e o relógio: com o retrato na mão, o número dele entra na página antes de medir, e quem dá a
    largura, a ele e a quem está ao lado, é o navegador. Um número errado na tela continua aparecendo como diferença"""
    pg.evaluate(DADO, [pg.evaluate(VERSAO), (pl or {}).get('versao_app')]); return pg.evaluate(COLETA)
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
def _fotografa(pw, id_, tela, tema, porta):
    """UMA foto: as peças, o título, a origem e a imagem da tela, no tempo de mentira (dono 30/11 08:30) → (o que vai em temas, a versão do app)"""
    from PIL import Image
    b, pg = _abre_tela(pw, tela, tema, porta, foto=True)
    try:
        abrir.pronta_para_foto(pg); f = '/tmp/argus_foto_%s_%s.jpg' % (id_, tema); png = '/tmp/_pl_%d.png' % os.getpid()
        x = {'titulo': pg.evaluate(TITULO), 'pecas': le(pg), 'origem': pg.evaluate(ORIGEM), '_foto': f}; v = pg.evaluate(VERSAO)   # a origem de CADA foto, lida da página fotografada (dono 30/11 11:38)
        pg.screenshot(path=png, full_page=True)
    finally: b.close()
    Image.open(png).convert('RGB').save(f, quality=82); os.remove(png); return x, v   # a foto fica de lado até salva(): só entra no lugar depois que o retrato anterior saiu
def grava(pw, id_, tela, porta=None, aprovacao=None, com_ligacoes=True, temas=None):
    """tela = {'nome', 'passos', 'cenario'} (+ no site: 'setor': 'site', 'rota') · porta = cópia de esboço (None = o de hoje) ·
    aprovacao = trecho da linha na lista viva."""
    pl = {'id': id_, 'tela': tela['nome'], 'passos': tela['passos'], 'cenario': tela['cenario'], 'data': loja.DATA,
          'aparelho': aparelhos.DONO, 'aprovacao': aprovacao, 'temas': {}} | {k: tela[k] for k in ('setor', 'rota') if k in tela}
    for tema in (temas or setor(tela)['temas']): pl['temas'][tema], pl['versao_app'] = _fotografa(pw, id_, tela, tema, porta)   # temas = só alguns modos (as provas, para andar depressa)
    if com_ligacoes: import toques; pl['titulo'], pl['ligacoes'] = toques.ligacoes(pw, tela, porta)
    return pl
def pasta(pl): return globals()[setor(pl)['pasta']]
def caminho(pl): return os.path.join(pasta(pl), pl['id'] + '.json')
def refotografa(pw, pl, temas=None, porta=None, aprovacao=None):
    """GRAVA DE NOVO um retrato que já existe: as peças, o título e a foto de cada tema. Com a aprovação mais nova do dono, também o que cada toque faz, e o carimbo. O resto (os
    defeitos conhecidos, o lugar no mapa) fica. O anterior vai para obsoletos (salva). → o retrato novo"""
    if aprovacao and (carimbo(aprovacao) is None or carimbo(aprovacao) < (carimbo(pl.get('aprovacao')) or 0)): raise SystemExit('%s: a aprovação não está na lista viva, ou é mais velha que a do retrato' % pl['id'])
    novo = json.loads(json.dumps(pl)); tela = tela_de(pl)
    for tema in (temas or list(pl['temas'])):
        x, v = _fotografa(pw, pl['id'], tela, tema, porta); novo['temas'][tema] = dict(pl['temas'].get(tema, {}), **x); novo['versao_app'] = v or pl.get('versao_app')
    if aprovacao: import toques; novo['aprovacao'] = aprovacao; novo['titulo'], novo['ligacoes'] = toques.ligacoes(pw, tela, porta)
    novo['refotografada'] = time.strftime('%d/%m/%Y %H:%M') + ' (tempo de mentira da foto)'
    salva(novo); return novo
def regrava(ids, aprovacao, porta=None):
    """VÁRIAS TELAS de uma vez, com a mesma aprovação. A que não abre fica como estava, e as outras seguem → {id: o que aconteceu}"""
    from playwright.sync_api import sync_playwright
    R_ = {}
    with sync_playwright() as pw:
        for i in ids:
            try: n = refotografa(pw, de_id(i), porta=porta, aprovacao=aprovacao); R_[i] = 'gravado: %d peças, %d botões' % (len(n['temas'][list(n['temas'])[-1]]['pecas']), len(n['ligacoes']))
            except (Exception, SystemExit) as e: R_[i] = 'NÃO gravado, ficou o de antes: %s' % str(e)[:160]
            print('%s · %s' % (i, R_[i]), flush=True)
    return R_
def aposenta(id_, motivo, aprovacao):
    """A TELA SAIU DO APP: o retrato vai para obsoletos com o motivo e a linha em que o dono decidiu, e ninguém mais o cobra → a pasta onde ficou"""
    if not motivo or carimbo(aprovacao) is None: raise SystemExit('para aposentar: o motivo, e a linha da lista viva em que o dono decidiu')
    pl = de_id(id_); pl['aposentado'] = {'motivo': motivo, 'aprovacao': aprovacao, 'quando': time.strftime('%d/%m/%Y %H:%M')}
    json.dump(pl, open(caminho(pl), 'w'), ensure_ascii=False, indent=1); return substitui(pl)
def de_id(id_):
    """o retrato com este nome, do app ou do site"""
    f = next((f for p in (P_APP, P_SITE) for f in [os.path.join(p, id_ + '.json')] if os.path.exists(f)), None)
    if not f: raise SystemExit('não há retrato com o nome %s' % id_)
    return json.load(open(f))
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


def carimbo(aprovacao):
    """O CARIMBO DO DONO: onde a aprovação está na lista viva (ela só cresce: mais embaixo = mais nova), ou None"""
    i = open(LISTA, encoding='utf-8').read().find(aprovacao) if aprovacao else -1; return i if i >= 0 else None


def valida(pl):
    """'aprovada' só com o trecho da aprovação achado na lista viva; sem aprovação = 'pendente' (não trava nem libera nada)."""
    if not pl.get('aprovacao'): return 'pendente'
    return 'aprovada' if carimbo(pl['aprovacao']) is not None else 'INVÁLIDA (aprovação não está na lista viva)'


def projetos(pl):
    """O QUE FOI PROPOSTO para a tela deste retrato: os projetos dela, com o carimbo do dono, e cujo esboço o mapa dos aprovados ainda cita (o que ele já não cita foi superado)"""
    mapa = open(MAPA, encoding='utf-8').read(); pasta_ = os.path.join(PROJETOS, pl.get('setor', 'app')); P = []
    for f in sorted(os.listdir(pasta_)) if os.path.isdir(pasta_) else []:
        if f.endswith('.json'): P.append(json.load(open(os.path.join(pasta_, f))))
    return [x for x in P if (x['tela'], x.get('titulo')) == (pl['tela'], pl.get('titulo')) and valida(x) == 'aprovada' and (x.get('esboco') or '?') + '/' in mapa]


if __name__ == '__main__':
    import argparse
    a = argparse.ArgumentParser(description='os retratos: gravar de novo várias telas, ou aposentar a que saiu do app'); a.add_argument('faz', choices=('regrava', 'aposenta')); a.add_argument('ids', nargs='+')
    a.add_argument('--aprovacao', required=True, help='o trecho da linha da lista viva em que o dono aprovou'); a.add_argument('--motivo', default='')
    o = a.parse_args()
    if o.faz == 'regrava': sys.exit(any(r.startswith('NÃO') for r in regrava(o.ids, o.aprovacao).values()))
    for i in o.ids: print(i, '→', aposenta(i, o.motivo, o.aprovacao))
