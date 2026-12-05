"""A identidade do código do MOTOR QUENTE da voz (conserto 05/12 13:08, dono: "vamos consertar esse problema do motor quente").
Um lugar só, usado pelos dois lados: o plantão (que liga o motor e só aceita um motor do código de hoje) e o próprio motor (que
sai sozinho, mesmo parado, quando o código dele muda ou some — como na mudança da casa de 05/12, em que um motor de 04/12 ficou
rodando por um caminho que já não existia, segurando a RAM e as pastas do Qwen).
codigo(pasta) = impressão do conteúdo de todos os .py da pasta da voz; '' se a pasta não existe mais."""
import os, hashlib


def codigo(pasta):
    if not os.path.isdir(pasta): return ''
    h = hashlib.sha1()
    for raiz, dirs, arqs in os.walk(pasta):
        dirs[:] = sorted(d for d in dirs if d != '__pycache__')
        for a in sorted(arqs):
            if a.endswith('.py'):
                p = os.path.join(raiz, a)
                h.update(os.path.relpath(p, pasta).replace('\\', '/').encode())
                with open(p, 'rb') as f: h.update(f.read().replace(b'\r\n', b'\n'))
    return h.hexdigest()[:12]
