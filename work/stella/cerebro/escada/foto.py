"""A FOTO QUE VAI COM A PERGUNTA: o caminho de um arquivo, ou a própria foto."""
import base64, os


def crua(foto): return open(foto, 'rb').read() if isinstance(foto, str) else foto
def tipo(foto): return 'image/jpeg' if crua(foto)[:3] == b'\xff\xd8\xff' else 'image/png'
def em_letras(foto): return base64.b64encode(crua(foto)).decode()


def em_arquivo(foto, pasta, k):
    """→ onde ela ficou, para o Claude Code abrir"""
    f = os.path.join(pasta, 'foto-%d-%d.%s' % (os.getpid(), k, 'jpg' if tipo(foto) == 'image/jpeg' else 'png'))
    with open(f, 'wb') as a: a.write(crua(foto))
    return f
