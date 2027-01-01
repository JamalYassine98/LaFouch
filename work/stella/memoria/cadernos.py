"""▤ OS CADERNOS DA MEMÓRIA: as fichas (assuntos.jsonl) e as lições (licoes.jsonl), uma linha por coisa. É por aqui que os dois se leem e se gravam, e por mais lugar nenhum.

    ler → a cópia desta máquina, em dia com a nuvem (base/guarda.py)        mudar → pela vez: o que outro gravou no meio fica

Moram na caixa de quem atende (a central do PC, o trabalho da nuvem), ao lado da conversa."""
import os
import casa, conversa, guarda

PASTA = None        # os cadernos da caixa de quem atende; None = a central do PC


def pasta(*m):
    p = PASTA or casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, *m)


def na_caixa(CX):
    """a memória, e a conversa ao lado dela, passam a ser as da caixa de quem atende"""
    global PASTA
    if CX: PASTA = os.path.join(CX, 'aprendizado'); a_conversa()


def a_conversa():
    """a conversa guardada, NA MESMA CAIXA: <caixa>/memoria, ao lado de <caixa>/aprendizado. Quem trabalha numa caixa de mentira nunca lê nem escreve a de verdade"""
    if PASTA: conversa.PASTA = os.path.join(os.path.dirname(PASTA), 'memoria')
    return conversa


def _onde(nome): return 'stellaAprendizado', nome.replace('.jsonl', ''), pasta(nome)        # um caderno: na nuvem, e a cópia desta máquina
def le(nome): return guarda.le(*_onde(nome))
def versao(nome): return pasta(nome), guarda.versao(*_onde(nome))                           # só muda quando o caderno muda


def muda(nome, mudanca):
    """O ÚNICO JEITO DE GRAVAR: mudanca(as linhas de agora) → as novas, ou None: nada a mudar"""
    return guarda.muda(*_onde(nome), mudanca)


def soma(nome, x): muda(nome, lambda L: L + [x])
