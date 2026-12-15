"""A identidade do código do MOTOR QUENTE da voz (conserto 05/12 13:08, dono: "vamos consertar esse problema do motor quente").
Um lugar só, usado pelos dois lados: o plantão (que liga o motor e só aceita um motor do código de hoje) e o próprio motor (que
sai sozinho, mesmo parado, quando o código dele muda ou some — como na mudança da casa de 05/12, em que um motor de 04/12 ficou
rodando por um caminho que já não existia, segurando a RAM e as pastas do Qwen).
codigo(pasta) = impressão do conteúdo de todos os .py que o motor usa; '' se a pasta da voz não existe mais. Desde 14/12 (os nomes do
circuito) o motor usa TRÊS pastas: a da voz (cerebro/voz) e as vizinhas que ela põe no caminho (lugares.prepara) — o Intelecto que julga
a voz (cerebro/intelecto/voz) e o Ouvido (cerebro/ouvido). Mudou qualquer uma, o motor é outro."""
import os, hashlib
VIZINHAS = (('..', 'intelecto', 'voz'), ('..', 'ouvido'))   # relativas à pasta da voz (as mesmas de lugares.JULGA e lugares.OUVIDO)


def codigo(pasta):
    if not os.path.isdir(pasta): return ''
    h = hashlib.sha1(); base = os.path.dirname(os.path.abspath(pasta))
    for d in [pasta] + [os.path.join(pasta, *v) for v in VIZINHAS]:
        for raiz, dirs, arqs in os.walk(d):
            dirs[:] = sorted(x for x in dirs if x != '__pycache__')
            for a in sorted(arqs):
                if a.endswith('.py'):
                    p = os.path.join(raiz, a)
                    h.update(os.path.relpath(os.path.abspath(p), base).replace('\\', '/').encode())
                    with open(p, 'rb') as f: h.update(f.read().replace(b'\r\n', b'\n'))
    return h.hexdigest()[:12]
