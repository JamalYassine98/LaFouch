"""DÁ VOZ À RESPOSTA: o som de cada frase, gravado uma vez só.

    a resposta vira frases, e cada uma tem a sua etiqueta (o robô, a versão da voz, a língua e a frase) → ◇ pode ter voz? não: fica só no texto
    → ◇ falta gravar alguma? pede ao estúdio (geracao/estudio, pela caixa do PC) → guarda no banco: o som na nuvem (stellaVozes/<robô>/<etiqueta>.mp3), a linha no PC

O texto vai na hora: a conversa não espera a voz. O app toca as frases uma atrás da outra, pela lista das etiquetas."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import hashlib, json, os, re, shutil, subprocess, threading, time, urllib.error, urllib.parse
import aviso, cracha, intelecto

VERSAO = {}            # a versão da voz de cada robô que fala: sobe quando a voz melhora, e o banco regrava sozinho. Vazio: a voz está desligada, e a resposta fica só no texto (para religar: {'argus': 1})
FALA_MAX = 240         # letras: frase maior fica só no texto
FRASES_MAX = 6         # resposta com mais frases do que isso, também
LIGA, LETRA, CONFERE = 30, 1.0, 30   # segundos: ligar o motor da voz · cada letra da frase (ela gera no processador) · conferir uma tomada
_GRAVANDO = set()
_NA_NUVEM = 'https://firebasestorage.googleapis.com/v0/b/%s.firebasestorage.app/o' % casa.ESCRITORIO


# ── ligar e desligar (os Controles da Central) ─────────────────────────────────────────────────────────────

def pausa(CX): return os.path.join(CX, 'pausa-voz.json')   # a pausa só da gravação: o que já está no banco continua tocando
def ligada(CX): return not os.path.exists(pausa(CX))


def liga(CX, sim):
    """do jeito das outras pausas da caixa: um arquivo; tirar é voltar"""
    if not sim: json.dump({'desde': int(time.time()), 'por': 'dono (Central)'}, open(pausa(CX), 'w', encoding='utf-8'))
    elif not ligada(CX): os.remove(pausa(CX))
    return ligada(CX)


# ── a etiqueta de cada frase ──────────────────────────────────────────────────────────────────

def lingua_da(frase):
    """em que língua a frase está: quem conta as marcas é o Intelecto; no empate, português"""
    return intelecto.lingua(frase) or 'pt'


def frases(texto):
    """a resposta em frases (corta depois de . ! ? … seguidos de espaço; "9.40" e "¿…?" ficam inteiros)"""
    return [f for f in re.split(r'(?<=[.!?…])\s+', ' '.join(str(texto or '').split())) if f]


def etiquetas(robo, texto, lingua=None):
    """as etiquetas das frases da resposta, na ordem. None: uma delas não pode ter voz, e a resposta inteira fica só no texto (meia resposta
    falada confunde). A língua é a da resposta inteira: uma frase curta sozinha não tem palavras que cheguem para decidir."""
    F = frases(texto)
    if not F or len(F) > FRASES_MAX: return None
    L = lingua or lingua_da(texto); E = [etiqueta(robo, f, L) for f in F]
    return E if all(E) else None


def etiqueta(robo, frase, lingua='pt'):
    """o nome da fala no banco (40 letras e números). A mesma escrita dita em outra língua é outra fala. None: ele ainda não tem voz, a frase é
    comprida demais, ou tem um bloco para copiar"""
    v = VERSAO.get(robo); f = ' '.join(str(frase or '').split())
    if not v or not f or len(f) > FALA_MAX or '```' in f: return None
    return hashlib.sha1(('%s|%d|%s|%s' % (robo, v, lingua, f.lower())).encode('utf-8')).hexdigest()


# ── o banco ──────────────────────────────────────────────────────────────────────────

def _arquivo(CX): return os.path.join(CX, 'voz', 'banco-falas.json')


def le(CX):
    try: return json.load(open(_arquivo(CX), encoding='utf-8'))
    except (OSError, ValueError): return {}


def _escreve(CX, B):
    f = _arquivo(CX); json.dump(B, open(f + '.tmp', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(f + '.tmp', f)


def grava(CX, robo, resposta, log=print):
    """depois de a resposta ir ao dono: as frases que faltam no banco o estúdio grava, na ordem, noutra linha. Cada fala com a voz de quem a disse"""
    if not ligada(CX): return None
    B = le(CX); falta = []
    for x in [resposta] + list(resposta.get('mais') or []):
        E = x.get('falas') or []; F = frases(x.get('texto')); L = x.get('lingua') or resposta.get('lingua') or lingua_da(x.get('texto'))
        if E and len(E) == len(F): falta += [(x.get('de') or robo, e, f, L) for e, f in dict(zip(E, F)).items() if e not in _GRAVANDO and e not in B]
    if not falta: return None
    _GRAVANDO.update(e for _, e, _, _ in falta)
    t = threading.Thread(target=lambda: [grava_uma(CX, *x, log) for x in falta], daemon=True); t.start(); return t


def grava_uma(CX, robo, et, frase, lingua, log):
    """UMA FRASE: o estúdio grava, o som sobe à nuvem, e a linha entra no banco. Não deu: nada fica guardado, e ela é tentada outra vez quando a frase voltar"""
    try:
        import ffmpeg; pid = 'fala-%s-%d' % (et[:12], int(time.time()))
        g = no_estudio(CX, {'id': pid, 'setor': 'voz', 'fala': {'frase': frase, 'lingua': lingua, 'robo': robo, 'tentativas': 3, 'semente': 1}})
        if g.get('estado') != 'FALA PRONTA': raise RuntimeError(g.get('estado') or 'o estúdio não respondeu')
        wav, mp3 = (os.path.join(CX, 'resultados', pid, 'fala.' + x) for x in ('wav', 'mp3'))
        subprocess.run([ffmpeg.ffmpeg(), '-loglevel', 'error', '-y', '-i', wav, '-b:a', '96k', mp3], check=True)
        cracha.chama('POST', '%s?uploadType=media&name=%s' % (_NA_NUVEM, _som(robo, et)), robo=robo, cab={'Content-Type': 'audio/mpeg'}, cru=open(mp3, 'rb').read())
        _escreve(CX, dict(le(CX), **{et: {'robo': robo, 'versao': VERSAO.get(robo), 'frase': frase, 'lingua': lingua, 'quando': time.strftime('%Y-%m-%d %H:%M:%S'), 'segundos': g.get('segundos'), 'pedido': pid}}))
        log('banco da voz: gravei "%s" (%s, %s s)' % (frase[:60], et[:8], g.get('segundos')))
    except Exception as e: log('banco da voz (segue, a conversa fica só no texto): %s' % str(e)[:200])
    finally: _GRAVANDO.discard(et)


def _som(robo, et): return urllib.parse.quote('stellaVozes/%s/%s.mp3' % (robo, et), safe='')


def no_estudio(CX, pedido):
    """o pedido vai à caixa do PC, o plantão o faz, e avisa quando termina (aviso.FEITO): ninguém olha de tempo em tempo"""
    json.dump(pedido, open(os.path.join(CX, 'pedidos', pedido['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False); aviso.acorda()
    r = os.path.join(CX, 'resultados', pedido['id'], 'resultado.json')
    with aviso.FEITO: aviso.FEITO.wait_for(lambda: os.path.exists(r))
    return json.load(open(r, encoding='utf-8')).get('voz') or {}


def teto(fala):
    """quanto o estúdio pode levar numa fala (segundos): é uma conta pela frase. Passou disso, o motor travou, e o plantão o desliga (motor_quente.faz)"""
    return LIGA + int(fala.get('tentativas', 3)) * (len(str(fala.get('frase') or '')) * LETRA + CONFERE)


def tira(CX, robo, ets, log=print):
    """TIRA UMA FALA ERRADA: o som sai da nuvem e a linha sai do banco, com cópia do registro antes. Se ele precisar dela de novo, é gravada de
    novo. → {estado, tiradas: [as frases], falhou: [os motivos]}"""
    B = le(CX); tiradas, falhou = [], []; shutil.copyfile(_arquivo(CX), _arquivo(CX)[:-5] + '.antes-%s.json' % time.strftime('%Y%m%d-%H%M%S'))
    for et in ets:
        if et not in B: falhou.append('%s: não está no registro' % et[:8]); continue
        try: cracha.chama('DELETE', '%s/%s' % (_NA_NUVEM, _som(robo, et)), robo=robo)
        except urllib.error.HTTPError as e:
            if e.code != 404: falhou.append('%s: a nuvem respondeu %d' % (et[:8], e.code)); continue   # (404: o som já não existia — conta como tirado)
        tiradas.append(B.pop(et).get('frase')); log('banco da voz: tirei "%s"' % str(tiradas[-1])[:60])
    _escreve(CX, B)
    return {'estado': 'FALAS TIRADAS' if tiradas and not falhou else 'não tirou tudo' if tiradas else 'não tirou', 'tiradas': tiradas, 'falhou': falhou}
