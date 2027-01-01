"""A CENTRAL STELLA, do lado do PC: o que ele conta à tela do senhor, e as ordens que vêm dela.

    o PC conta o que faz e desde quando, e as câmeras dos olhos (stellaMaquinas/pc) → os Controles, como estão (escola/controles) → a escola: o boletim, a
    biblioteca e o material (escola/boletim, biblioteca, material_de_estudo). Cada um só quando muda. A aula ao vivo quem conta é ela mesma (escola/aula_ao_vivo).
    a ordem do app (pausar, retomar, religar, a sala do corpo, um controle) → a caixa do PC, o mesmo que o menu do escudinho faz

É a página "A CENTRAL STELLA" do circuito. Se o PC está ligado, quem diz é a presença ao vivo (ponte_stella), e não a hora destas escritas."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, threading, time
import aviso, cracha, dono, pausa, pedido_do_app, saude, valores
from voz import banco_da_voz

ORDENS = ('pausar', 'retomar', 'religar', 'sala_entra', 'controle')
_CONTOU = {}                                       # o que já foi à tela
_UMA_CONTA, _OUTRA = threading.Lock(), threading.Event()   # a escola: uma conta por vez; quem chega durante ela pede outra, e não espera


# ── O PC CONTA ────────────────────────────────────────────────────────────────────────────

def o_que_faz(CX):
    """o que o PC faz agora: o que o plantão anotou (estado.json), com o mesmo juízo do escudinho (saude), e os olhos que trabalham ou estão com
    o aparelho aberto (as câmeras do app)"""
    try: e = json.load(open(os.path.join(CX, 'estado.json'), encoding='utf-8-sig'))
    except Exception: e = {}
    try: import registro_da_cabeca; olhos = registro_da_cabeca.olhos_agora()
    except Exception: olhos = {}
    no_navegador = sys.modules.get('confere_tela')
    if no_navegador: olhos = dict(olhos, **no_navegador.estado())      # (quem está conferindo uma tela diz isso, e não o resto)
    s, f = saude.saude(e), e.get('fazendo'); robo = pedido_do_app.ROBO
    return {'por': robo, 'olhos': olhos, 'pausado': bool(e.get('pausado')), 'saude': {k: s[k] for k in ('situacao', 'etapa', 'online', 'atualizado', 'commit', 'motivo')},
            'fazendo': {'robo': robo, 'o_que': ((e.get('etapa') or f.get('setor') or 'pedido') + ' · ' + str(f.get('pedido', '')))[:80], 'desde': {'_hora': float(f.get('desde') or time.time())}} if f else None}


def _escrita(faz):
    """o documento inteiro, com a hora do servidor (a regra da nuvem a exige)"""
    def valor(v):
        if isinstance(v, dict) and '_hora' in v: return {'timestampValue': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(v['_hora']))}
        if isinstance(v, dict): return {'mapValue': {'fields': {k: valor(x) for k, x in v.items()}}}
        return valores.para_a_nuvem(v)
    return {'update': {'name': pedido_do_app.FS.split('/v1/', 1)[1] + '/stellaMaquinas/pc', 'fields': {k: valor(v) for k, v in faz.items()}}, 'updateTransforms': [{'fieldPath': 'vivo', 'setToServerValue': 'REQUEST_TIME'}]}


def conta_o_que_faz(CX, log=print):
    """O PC CONTA o que faz e desde quando, só quando muda o que importa; e o sinal acorda o app. O que já contou fica na caixa (maquina.json):
    sobrevive a religar. → True: contou"""
    faz = o_que_faz(CX); s = faz['saude']; guardado = os.path.join(CX, 'maquina.json')
    chave = json.dumps([faz['fazendo'] and faz['fazendo']['o_que'], faz['pausado'], s['situacao'], s['online'], s['etapa'], faz['olhos']], ensure_ascii=False, sort_keys=True)
    try: antes = json.load(open(guardado, encoding='utf-8')).get('chave')
    except Exception: antes = None
    if antes == chave: return False
    pedido_do_app.escreve(_escrita(faz)); json.dump({'chave': chave, 'quando': time.time(), 'contou': faz}, open(guardado, 'w', encoding='utf-8'), ensure_ascii=False)
    log('Central: %s%s' % (s['situacao'], ' · ' + s['motivo'] if s['motivo'] else '')); pedido_do_app.sinal(); return True


def conta_os_controles(CX, log=print):
    """OS CONTROLES, como estão: o estudo da folha, e se as vozes são gravadas. Não deu (sem internet): tenta de novo na próxima volta. → True: contou"""
    import estuda
    agora = {'estudo': estuda.folha(CX).get('estado') or 'parado', 'voz': banco_da_voz.ligada(CX)}
    if agora == _CONTOU.get('controles'): return False
    try: cracha.ao_vivo('escola/controles', agora); _CONTOU['controles'] = agora; return True
    except Exception as e: log('os controles (segue): %s' % str(e)[:160]); return False


def conta_a_escola(CX=None, log=print):
    """A ESCOLA, no que muda devagar: O BOLETIM, A BIBLIOTECA e O MATERIAL DE ESTUDO, cada um quando os arquivos dele mudam. Quem chama: a ponte, a cada volta; o
    fim de um estudo (estuda); e o tempo livre dela, a cada página (vontade/diario)"""
    CX = CX or casa.pc_central(); _OUTRA.set()
    while _OUTRA.is_set() and _UMA_CONTA.acquire(blocking=False):
        try: _OUTRA.clear(); _a_escola_mudou(CX, log)
        except Exception as e: log('a tela da escola (segue): %s' % str(e)[:200])
        finally: _UMA_CONTA.release()


def _a_escola_mudou(CX, log):
    import biblioteca, boletim, estudo, material_de_estudo, materias, provas_feitas, vontade
    de = lambda *onde: tuple((f, os.path.getmtime(f)) for f in sorted(glob.glob(os.path.join(*onde))))
    provas = tuple((f, provas_feitas.hora(f)) for f in sorted(provas_feitas.todas()))
    try: folha = os.path.getmtime(estudo._arq())
    except OSError: folha = 0
    for o_que, marca, conta in (('o boletim', (provas, [de(d, '*') for d in materias.todas()]), lambda: cracha.ao_vivo('escola/boletim', boletim.de_hoje())),
                                ('a biblioteca', (provas, len(vontade.paginas(CX))), lambda: biblioteca.conta(CX, cracha.ao_vivo)),
                                ('o material', (folha, de(CX, 'aulas', '*.json'), de(casa.escola('intelecto', 'folha', '*', '*', '*.json'))), lambda: material_de_estudo.conta(CX, cracha.ao_vivo))):
        if _CONTOU.get(o_que) == marca: continue
        try: conta(); _CONTOU[o_que] = marca
        except Exception as e:                        # tenta de novo quando a ponte acordar; o mesmo erro não se repete no registro
            if _CONTOU.get('erro: ' + o_que) != str(e)[:120]: _CONTOU['erro: ' + o_que] = str(e)[:120]; log('%s não foi ao app: %s' % (o_que, str(e)[:120]))


# ── A ORDEM QUE VEM DA CENTRAL ──────────────────────────────────────────────────────────────────────

def faz(CX, pedido, log=print):
    """A CAIXA DE PEDIDOS: a ordem do app é feita, a resposta volta ao pedido, e o plantão acorda"""
    try: pedido_do_app.responde(pedido, _faz(CX, pedido))
    except Exception as e: pedido_do_app.falhou(pedido, e, log); log('a ordem da Central falhou: %s' % e)
    finally: aviso.acorda(); pedido_do_app.terminou(CX, pedido)


def _faz(CX, pedido):
    ordem, d = pedido.get('acao'), pedido.get('dados') or {}
    dono.falou(CX, 'central')                       # ele está trabalhando: o estudo sozinho espera
    if ordem == 'pausar': pausa.pausa(); return {'pausado': True}
    if ordem == 'retomar': pausa.continua(); return {'pausado': False}
    if ordem == 'religar': print('RELIGAR pedido pelo dono (Central)', flush=True); return {'religar': True}   # o escudinho lê a saída do plantão, e religa na hora
    if ordem == 'sala_entra': return _o_corpo_entra(CX, str(d.get('codigo', '')))
    if ordem == 'controle': return _um_controle(CX, d.get('que'), d.get('faz'), pedido.get('de'))
    raise ValueError('a ponte não faz "%s" pela máquina' % ordem)


def _o_corpo_entra(CX, codigo):
    """o app abriu a sala do corpo: o vigia entra (um corpo só: a sala mais nova manda, e o da antiga sai sozinho). Se ela já acabou, ela mesma recusa"""
    import vigia
    if not (codigo.isdigit() and len(codigo) == 6): raise ValueError('sala_entra sem código válido')
    os.makedirs(os.path.join(CX, 'sala'), exist_ok=True); json.dump({'codigo': codigo}, open(vigia.ultima_arq(CX), 'w'))
    if vigia.vivo(codigo): return {'vigia': 'já estava'}
    vigia.liga(codigo, CX); return {'vigia': 'ligado'}


def _um_controle(CX, que, faz, quem):
    """OS CONTROLES: a gravação das vozes (liga, desliga), a aula que espera o sim do dono, e o estudo da folha (inicia, pausa, continua, cancela)"""
    import estuda
    if que == 'voz' and faz in ('liga', 'desliga'): return {'voz': banco_da_voz.liga(CX, faz == 'liga')}
    if que == 'aula':
        import aula_da_fala
        if quem != 'dono': raise ValueError('aprovar a aula é só do dono (o pedido veio sem o carimbo dele)')
        return aula_da_fala.aprova(CX, faz)
    if que != 'estudo' or faz not in estuda.CONTROLE: raise ValueError('controle fora do combinado: %s %s' % (que, faz))
    if faz == 'cancela': import estudo; estudo.desle()       # cancelar é parar e desfazer a leitura que ainda não entrou (pausar só para)
    return {'estudo': estuda.folha(CX, estuda.CONTROLE[faz], 'dono')['estado']}
