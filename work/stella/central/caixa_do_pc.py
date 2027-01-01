"""OS PEDIDOS DA CAIXA DO PC: conferir o app ou o site, gravar a voz, estudar. Quem os põe lá: o senhor (o escudinho, a Central), a conversa e a escola.

    <caixa>/pedidos/<id>.json, do mais velho para o mais novo
    → ◇ está pausado? espera · ◇ é igual a um que já espera? vai para repetidos/ · ◇ é um estudo? roda ao lado, e ninguém espera por ele (estuda)
    → é feito → resultados/<id>/ → vai para feitos/, e quem esperava por ele é avisado

PARADOS, e guardados: criar a voz de um robô (07/12) e o gesto (03/12). É a caixa OS PEDIDOS DA CAIXA da página "O PLANTÃO" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, shutil, subprocess, time
import aviso, commit_a_parte, estuda, montagem, no_windows, pausa, saude
from voz import banco_da_voz, motor_quente

CONFERIR = os.path.join(os.path.expanduser('~'), '.argus', 'conferir')      # onde o commit a conferir é montado
DO_GESTO = ['onnxruntime-gpu==1.18.0', 'requests']                          # o que o LivePortrait usa, e a lista dele não diz


def faz_os_pedidos(CX, atualiza, log=print):
    """atualiza() = o PC pega o código de hoje antes de cada um (atualiza)"""
    for d in ('pedidos', 'resultados', 'feitos'): os.makedirs(os.path.join(CX, d), exist_ok=True)
    _o_estudo(CX, log); vistos = set()
    for arq in sorted(glob.glob(os.path.join(CX, 'pedidos', '*.json')), key=os.path.getmtime):
        try: p = json.load(open(arq, encoding='utf-8-sig')); qual = _o_mesmo(p)
        except Exception: p, qual = {}, None
        if p.get('acao') == 'para_estudos': log('para os estudos: %s' % estuda.para(CX)); _vai(CX, arq, 'feitos'); continue
        if p.get('acao') == 'estuda':
            if not pausa.pausado('estudo') and not estuda.pausado(CX):
                estado = estuda.comeca(CX, arq, motor_quente.python()); log('estudo %s → %s' % (os.path.basename(arq), estado))
                if estado == 'rodando': motor_quente.confere(CX, sys.stdout, dar_a_placa=True)
            continue
        if pausa.pausado(p.get('setor', 'app')): continue
        if qual in vistos: _vai(CX, arq, 'repetidos'); log('pedido %s → repetido' % os.path.basename(arq)); continue
        if qual: vistos.add(qual)
        log('pedido %s → %s' % (os.path.basename(arq), faz(CX, arq, atualiza)['estado']))
        with aviso.FEITO: aviso.FEITO.notify_all()


def _o_estudo(CX, log):
    """o que terminou é fechado; o que o dono pausou, para (e volta à caixa)"""
    if estuda.rodando() and estuda.pausado(CX): log('o dono pausou o estudo: parei %s' % estuda.para(CX, 'o dono pausou o estudo', volta=True))


def _vai(CX, arq, onde): os.makedirs(os.path.join(CX, onde), exist_ok=True); shutil.move(arq, os.path.join(CX, onde, os.path.basename(arq)))


def _o_mesmo(p):
    """◇ É IGUAL A UM QUE JÁ ESPERA? (dois toques, o escudinho e a Central ao mesmo tempo): o mesmo setor, o mesmo modo, o mesmo commit. Cada pedido de
    voz ou de gesto traz os seus arquivos: nunca é o mesmo"""
    return (p['setor'], p.get('id')) if p.get('setor') in ('voz', 'gesto') else (p.get('setor', 'app'), p.get('modo', 'rapida'), p.get('commit') or 'origin/main')


def faz(CX, arq, atualiza=lambda: None):
    """um pedido, do começo ao fim → o resultado. Pausado no meio: ele fica na caixa, e continua de onde parou"""
    p = json.load(open(arq, encoding='utf-8-sig')); pid = p.get('id') or os.path.basename(arq)[:-5]; setor, modo = p.get('setor', 'app'), p.get('modo', 'rapida')
    saida = os.path.join(CX, 'resultados', pid); os.makedirs(saida, exist_ok=True); hora = lambda: time.strftime('%Y-%m-%d %H:%M:%S')
    saude.conta(CX, pausa.pausado(), fazendo={'pedido': pid, 'setor': setor, 'modo': modo, 'desde': time.time()}); r = {'id': pid, 'pedido': p, 'inicio': hora()}
    try:
        atualiza(); saude.conta(CX, pausa.pausado(), etapa={'app': 'conferindo o app', 'site': 'conferindo o site'}.get(setor, setor))
        if setor == 'voz' and p.get('tira'): r.update(banco_da_voz.tira(CX, p['tira']['robo'], p['tira']['etiquetas'], lambda t: print(t, flush=True)))
        elif setor == 'voz': r.update(_o_setor(setor, saida, lambda log: motor_quente.faz(CX, p, pid, saida, log)))
        elif setor == 'gesto': r.update(_o_setor(setor, saida, lambda log: _gesto(CX, p, pid, saida, log)))
        else: r.update(_confere(p, setor, modo, saida))
    except Exception as e: r.update(estado='não rodou', motivo=str(e) if isinstance(e, ValueError) else '%s: %s' % (type(e).__name__, e))
    r['fim'] = hora(); json.dump(r, open(os.path.join(saida, 'resultado.json'), 'w'), ensure_ascii=False, indent=1)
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
