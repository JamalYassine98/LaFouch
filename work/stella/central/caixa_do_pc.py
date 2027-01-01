"""OS PEDIDOS DA CAIXA DO PC: conferir o app ou o site, gravar a voz, estudar. Quem os põe lá: o senhor (o escudinho, a Central), a conversa e a escola.

    <caixa>/pedidos/<id>.json, do mais velho para o mais novo
    → ◇ é para parar os estudos? para já · ◇ não se lê? sai para ilegiveis/, e quem pediu fica sabendo · ◇ está pausado? espera · ◇ é igual a um que já espera? vai para repetidos/
    → ◇ é um estudo? roda ao lado, e ninguém espera por ele (estuda)
    → é feito → resultados/<id>/ → vai para feitos/, e quem esperava por ele é avisado

PARADOS, e guardados: criar a voz de um robô (07/12) e o gesto (03/12). É a caixa OS PEDIDOS DA CAIXA da página "O PLANTÃO" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, shutil, subprocess, threading, time
import aviso, commit_a_parte, estuda, montagem, no_windows, pausa, saude, estudo_da_folha
from voz import banco_da_voz, motor_quente

CONFERIR = os.path.join(os.path.expanduser('~'), '.argus', 'conferir')      # onde o commit a conferir é montado
ESCREVEM = 5                                                                # segundos: o pedido mexido há menos que isto ainda está sendo escrito
DO_GESTO = ['onnxruntime-gpu==1.18.0', 'requests']                          # o que o LivePortrait usa, e a lista dele não diz


def faz_os_pedidos(CX, atualiza, log=print):
    """UM DE CADA VEZ, na linha ao lado do plantão; a caixa é relida a cada um: o que chegou enquanto isso entra na vez. atualiza() = o PC pega o código de hoje antes de cada um.
    → quantos fez"""
    for d in ('pedidos', 'resultados', 'feitos'): os.makedirs(os.path.join(CX, d), exist_ok=True)
    quantos, tentados = 0, set()
    while True:
        da_vez = next(((arq, p) for arq, p in _a_fila(CX, log) if arq not in tentados and not _parado(CX, p)), None)
        if not da_vez: return quantos
        arq, p = da_vez; tentados.add(arq); nome = os.path.basename(arq)
        if p.get('acao') == 'estuda': saude.parte('o estudo %s' % nome, lambda: _um_estudo(CX, arq, log), log); continue
        r = {}; saude.parte('o pedido %s' % nome, lambda: r.update(faz(CX, arq, atualiza)), log); log('pedido %s → %s' % (nome, r.get('estado', 'não rodou')))
        quantos += r.get('estado') != 'pausado'
        with aviso.FEITO: aviso.FEITO.notify_all()


def _a_fila(CX, log):
    """os que esperam, do mais velho para o mais novo; o igual a um que já espera sai, e o que não se lê também. O de parar os estudos não está na fila: vale já (para_os_estudos)"""
    fila, vistos = [], set()
    for arq, p in _na_caixa(CX):
        if p is None: _nao_se_le(CX, arq, log); continue
        if p.get('acao') == 'para_estudos': continue
        qual = None if p.get('acao') == 'estuda' else repr(_o_mesmo(p))
        if qual in vistos: _vai(CX, arq, 'repetidos'); log('pedido %s → repetido' % os.path.basename(arq)); continue
        if qual: vistos.add(qual)
        fila.append((arq, p))
    return fila


def _na_caixa(CX):
    """→ [(o arquivo, o pedido)], do mais velho para o mais novo; None no lugar do que não se lê"""
    L = []
    for arq in glob.glob(os.path.join(CX, 'pedidos', '*.json')):
        try: quando = os.path.getmtime(arq); p = json.load(open(arq, encoding='utf-8-sig'))
        except FileNotFoundError: continue                                                   # (saiu agora mesmo)
        except (OSError, ValueError): p = None
        L.append((quando, arq, p if isinstance(p, dict) else None))
    return [(arq, p) for _, arq, p in sorted(L, key=lambda x: x[:2])]


def _nao_se_le(CX, arq, log):
    """O QUE NÃO SE LÊ não prende os outros. Mexido agora mesmo: ainda o escrevem, e o plantão olha de novo. Senão sai da caixa, e quem o pediu fica sabendo"""
    try: pronto = os.path.getmtime(arq) + ESCREVEM
    except OSError: return
    if time.time() < pronto: aviso.na_hora('o pedido que ainda escrevem', pronto + 1); return
    pid = os.path.basename(arq)[:-5]; saida = os.path.join(CX, 'resultados', pid); os.makedirs(saida, exist_ok=True)
    saude.grava(os.path.join(saida, 'resultado.json'), {'id': pid, 'estado': 'não rodou', 'motivo': 'o pedido chegou pela metade: não se lê', 'fim': time.strftime('%Y-%m-%d %H:%M:%S')})
    _vai(CX, arq, 'ilegiveis'); log('pedido %s → não se lê (está em ilegiveis/)' % pid)
    with aviso.FEITO: aviso.FEITO.notify_all()


def _parado(CX, p):
    """◇ ESTÁ PAUSADO? Ele fica na caixa, e espera"""
    return pausa.pausado('estudo') or estudo_da_folha.pausado(CX) if p.get('acao') == 'estuda' else pausa.pausado(p.get('setor', 'app'))


_ESTUDO = threading.Lock()      # um estudo começa, ou para: nunca as duas coisas ao mesmo tempo


def _um_estudo(CX, arq, log):
    with _ESTUDO: estado = estuda.comeca(CX, arq, motor_quente.python())
    log('estudo %s → %s' % (os.path.basename(arq), estado))
    if estado == 'rodando': motor_quente.confere(CX, sys.stdout, dar_a_placa=True)


def para_os_estudos(CX, log=print):
    """PARAR VALE JÁ, mesmo com um pedido comprido no meio: a ordem de parar, e a pausa do dono (esta devolve o estudo à caixa). O plantão pergunta a cada volta"""
    with _ESTUDO:
        for arq in [a for a, p in _na_caixa(CX) if p and p.get('acao') == 'para_estudos']: log('para os estudos: %s' % estuda.para(CX)); _vai(CX, arq, 'feitos')
        if estuda.rodando() and estudo_da_folha.pausado(CX): log('o dono pausou o estudo: parei %s' % estuda.para(CX, 'o dono pausou o estudo', volta=True))


def fazendo():
    """o pedido que é feito agora, ou ''"""
    return str((saude.contou().get('fazendo') or {}).get('pedido') or '')


def _vai(CX, arq, onde):
    os.makedirs(os.path.join(CX, onde), exist_ok=True)
    try: shutil.move(arq, os.path.join(CX, onde, os.path.basename(arq)))
    except FileNotFoundError: pass      # (já saiu)


def _o_mesmo(p):
    """◇ É IGUAL A UM QUE JÁ ESPERA? (dois toques, o escudinho e a Central ao mesmo tempo): o mesmo setor, o mesmo modo, o mesmo commit. Cada pedido de
    voz ou de gesto traz os seus arquivos: nunca é o mesmo"""
    return (p['setor'], p.get('id')) if p.get('setor') in ('voz', 'gesto') else (p.get('setor', 'app'), p.get('modo', 'rapida'), p.get('commit') or 'origin/main')


def faz(CX, arq, atualiza=lambda: None):
    """um pedido, do começo ao fim → o resultado. Pausado no meio: ele fica na caixa, e continua de onde parou"""
    p = json.load(open(arq, encoding='utf-8-sig')); pid = p.get('id') or os.path.basename(arq)[:-5]; setor, modo = p.get('setor', 'app'), p.get('modo', 'rapida')
    saida = os.path.join(CX, 'resultados', pid); os.makedirs(saida, exist_ok=True); hora = lambda: time.strftime('%Y-%m-%d %H:%M:%S')
    r = {'id': pid, 'pedido': p, 'inicio': hora()}
    try:
        atualiza()                       # (antes de ele contar como começado: o plantão ainda pode recomeçar com o código novo, e o pedido está na caixa)
        saude.conta(CX, pausa.pausado(), etapa={'app': 'conferindo o app', 'site': 'conferindo o site'}.get(setor, setor), fazendo={'pedido': pid, 'setor': setor, 'modo': modo, 'desde': time.time()})
        if setor == 'voz' and p.get('tira'): r.update(banco_da_voz.tira(CX, p['tira']['robo'], p['tira']['etiquetas'], lambda t: print(t, flush=True)))
        elif setor == 'voz': r.update(_o_setor(setor, saida, lambda log: motor_quente.faz(CX, p, pid, saida, log)))
        elif setor == 'gesto': r.update(_o_setor(setor, saida, lambda log: _gesto(CX, p, pid, saida, log)))
        else: r.update(_confere(p, setor, modo, saida))
    except Exception as e: r.update(estado='não rodou', motivo=str(e) if isinstance(e, ValueError) else '%s: %s' % (type(e).__name__, e))
    r['fim'] = hora(); saude.grava(os.path.join(saida, 'resultado.json'), r)
    if r['estado'] != 'pausado': _vai(CX, arq, 'feitos')
    saude.conta(CX, pausa.pausado(), etapa='esperando pedidos', fazendo=None); return r


def _confere(p, setor, modo, saida):
    """o app, ou o site, num commit: ele é montado à parte, e quem confere é sempre o Argus de hoje, nunca o que o commit carregava"""
    d, commit = commit_a_parte.monta(p.get('commit') or 'origin/main', CONFERIR, casa.raiz()); montagem.argus_de_hoje(d)
    r = dict(montagem.roda_porta(d, setor, modo, saida, env={'ARGUS_PAUSA': pausa.PAUSA}), commit=commit)
    return dict(r, estado='pausado') if pausa.pausado() else r


def _o_setor(nome, saida, roda):
    """roda um setor que devolve resultado.json → o que ele devolveu; ou por que não rodou (roda → como saiu, ou o motivo)"""
    t = time.time()
    with open(os.path.join(saida, 'rodada.log'), 'w') as log: saiu = roda(log)
    r = {'minutos': round((time.time() - t) / 60, 1), 'saiu': 1 if isinstance(saiu, str) else saiu}; devolveu = os.path.join(saida, 'resultado.json')
    if isinstance(saiu, str): return dict(r, estado='não rodou', motivo=saiu)
    if not os.path.exists(devolveu): return dict(r, estado='não rodou', motivo='o setor %s não devolveu resultado (ver rodada.log)' % nome)
    v = json.load(open(devolveu, encoding='utf-8')); return dict(r, estado=v['estado'], **{nome: v})


def _gesto(CX, p, pid, saida, log):
    """um robô fazendo um gesto (o LivePortrait, no Windows): o retrato e a referência ficam em <caixa>/gesto/<id>/"""
    base = os.path.join(CX, 'gesto', pid); os.makedirs(base, exist_ok=True); pedido = os.path.join(base, 'pedido.json'); json.dump(p, open(pedido, 'w', encoding='utf-8'), ensure_ascii=False)
    pasta = casa.pc_ferramenta('gesto', 'LivePortrait'); lista = [l.strip() for l in open(os.path.join(pasta, 'requirements_base.txt')) if l.strip() and not l.startswith('gradio')] + DO_GESTO
    try: py = no_windows.venv(pasta, lista, log)
    except subprocess.CalledProcessError as e: return 'preparar o LivePortrait falhou (ver rodada.log): %s' % e
    return subprocess.run([py, no_windows.caminho(casa.ferramenta('gesto', 'porta.py')), no_windows.caminho(pedido), no_windows.caminho(saida)], stdout=log, stderr=subprocess.STDOUT).returncode
