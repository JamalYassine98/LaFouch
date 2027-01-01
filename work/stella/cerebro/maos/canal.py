"""O CANAL: a sessão da cabeça, no PC, é outro processo (o Claude Code), e pede os gestos à ponte, onde o corpo mora, por uma ligação nesta máquina (olho.py). A resposta volta na mesma
ligação: sem arquivo deixado, e sem relógio. Cada foto vai para um arquivo ao lado, e a resposta diz qual."""
import json, os, socket, threading, time
import casa

PASTA = os.path.join(os.path.expanduser('~'), '.stella', 'olhos')
QUEM = ('ARGUS', *casa.OLHOS_TODOS)      # de quem podem ser as mãos
ATENDE = []                      # não vazio: este processo é o da ponte
LOG = [print]                    # o registro dela: quem pede um gesto sem dizer onde anotar escreve nele


def _endereco(): return os.path.join(PASTA, 'canal')


def _liga(pedido, le=True):
    with socket.socket(socket.AF_UNIX) as c: c.connect(_endereco()); c.sendall((json.dumps(pedido, ensure_ascii=False) + '\n').encode('utf-8')); return c.makefile('r', encoding='utf-8').readline() if le else ''


def atendem():
    """a ponte está de pé, e atende?"""
    try: _liga({}, le=False); return True
    except OSError: return False


def manda(quem, gesto):
    """→ o que aconteceu, ou por que não deu para pedir"""
    try: l = _liga({'quem': quem, 'gesto': gesto})
    except OSError: return 'a ponte do PC não está atendendo agora (o plantão está desligado?): sem o aparelho'
    try: return json.loads(l)['r']
    except (ValueError, KeyError): return 'a ponte fechou a ligação sem responder'


def atende(log=print):
    """do lado da ponte, numa linha só dela: cada ligação traz um gesto, e anda na sua linha (os olhos trabalham ao mesmo tempo)"""
    os.makedirs(PASTA, exist_ok=True); ATENDE.append(1); LOG[0] = log
    try: os.remove(_endereco())
    except OSError: pass
    porta = socket.socket(socket.AF_UNIX); porta.bind(_endereco()); porta.listen(16)
    while True:
        try: c, _ = porta.accept()
        except OSError: return
        threading.Thread(target=_um, args=(c, log), daemon=True).start()


def _um(c, log):
    import gestos
    with c:
        try: p = json.loads(c.makefile('r', encoding='utf-8').readline() or '{}')
        except ValueError: return
        if not p: return      # (só queriam saber se alguém atende)
        quem = str(p.get('quem') or '').upper(); r = gestos.pede(quem, p.get('gesto') or {}, log) if quem in QUEM else 'olho desconhecido: %s' % p.get('quem')
        r = _em_arquivos(r, os.path.join(PASTA, '%s-%d' % (quem.lower() or 'olho', int(time.time() * 1000))))
        try: c.sendall((json.dumps({'r': r}, ensure_ascii=False, default=str) + '\n').encode('utf-8'))
        except OSError: pass


def _em_arquivos(r, nome):
    """a resposta, com o caminho no lugar de cada foto: a da tela (jpg), e as três de cada defeito (tres)"""
    import gestos; foto = gestos.guarda_foto(r, nome + '.jpg')
    if foto: r = dict(r, jpg=foto)
    if isinstance(r, dict) and r.get('tres'): r = dict(r, tres=[gestos.guarda_foto({'jpg': b}, '%s-%d.png' % (nome, i)) for i, b in enumerate(r['tres'], 1)])
    return r
