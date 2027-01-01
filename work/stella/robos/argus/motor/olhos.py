"""OS OITO OLHOS DO ARGUS, UM GRUPO SÓ (argus.iguais): iguais, sem nome e sem ofício. O número só diz qual é a câmera.

    quem põe um olho para trabalhar o senta numa cadeira livre: a cabeça (central/cabeca/registro_da_cabeca), a conferência (motor/fila) e a tela que se confere (setor_app/confere_tela)

A cadeira ocupada fica presa por um arquivo desta máquina, e se solta sozinha quando o programa acaba, mesmo se ele cair: nunca trabalham mais de oito, e duas câmeras nunca são a mesma."""
import fcntl, os
import casa

PASTA = os.path.join(os.path.expanduser('~'), '.argus', 'cadeiras')
MINHAS = {}                      # a cadeira → o arquivo que a prende, neste programa


def senta(cadeiras=None):
    """ocupa a primeira livre, na ordem dada → qual; None = nenhuma livre"""
    os.makedirs(PASTA, exist_ok=True)
    for c in cadeiras or casa.OLHOS_TODOS:
        if c in MINHAS: continue
        f = open(os.path.join(PASTA, c), 'w')
        try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); MINHAS[c] = f; return c
        except OSError: f.close()


def levanta(cadeira):
    f = MINHAS.pop(cadeira, None); f and f.close()


def livres():
    """quantas cadeiras estão vazias agora"""
    L = []
    while (c := senta()): L.append(c)
    for c in L: levanta(c)
    return len(L)
