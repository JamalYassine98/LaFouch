"""A FOTO QUE VAI COM A PERGUNTA: o caminho de um arquivo, ou a própria foto."""
import base64, tempfile


def crua(foto): return open(foto, 'rb').read() if isinstance(foto, str) else foto
def tipo(foto): return 'image/jpeg' if crua(foto)[:3] == b'\xff\xd8\xff' else 'image/png'
def em_letras(foto): return base64.b64encode(crua(foto)).decode()


def em_arquivo(foto, pasta):
    """→ onde ela ficou, para o Claude Code abrir: um arquivo só desta pergunta (a conferência, ao lado, leva a mesma foto no dela, e quem acaba apaga o seu)"""
    with tempfile.NamedTemporaryFile('wb', dir=pasta, prefix='foto-', suffix='.jpg' if tipo(foto) == 'image/jpeg' else '.png', delete=False) as a: a.write(crua(foto))
    return a.name
