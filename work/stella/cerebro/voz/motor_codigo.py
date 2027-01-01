"""QUE CÓDIGO O MOTOR DA VOZ RODA: o plantão só aceita o motor do código de hoje, e o próprio motor sai sozinho quando o dele muda ou some. Os dois perguntam aqui."""
import hashlib, os

VIZINHAS = (('..', 'intelecto', 'voz'), ('..', 'ouvido'))        # as outras pastas que o motor usa (as de lugares): mudou qualquer uma, o motor é outro


def codigo(pasta):
    """a pasta da voz → doze letras que mudam com qualquer .py dela e das vizinhas; '' se ela não existe mais"""
    if not os.path.isdir(pasta): return ''
    h = hashlib.sha1(); base = os.path.dirname(os.path.abspath(pasta))
    for d in [pasta] + [os.path.join(pasta, *v) for v in VIZINHAS]:
        for raiz, dirs, arqs in os.walk(d):
            dirs[:] = sorted(x for x in dirs if x != '__pycache__')
            for a in sorted(arqs):
                if not a.endswith('.py'): continue
                p = os.path.join(raiz, a); h.update(os.path.relpath(os.path.abspath(p), base).replace('\\', '/').encode())
                with open(p, 'rb') as f: h.update(f.read().replace(b'\r\n', b'\n'))
    return h.hexdigest()[:12]
