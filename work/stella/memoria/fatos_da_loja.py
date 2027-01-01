"""▤ OS FATOS DA LOJA (o prazo, a troca, o pagamento): quem os diz é o dono, e cada um mora num lugar só, na ficha do assunto dele. A resposta pronta aponta para ele ({troca}) em vez
de o copiar: mudou o fato, troca-se aqui, e nada se reestuda. O que ele ainda não sabe fica escrito como “ainda não sei”, e ninguém inventa."""
import time
import atendimento, fichas
from intelecto import chave


def guarda(nome, valor=None):
    """um fato, na ficha do assunto dele: a que o nome do fato acha, ou uma com esse nome. None = ainda não sei → (a ficha, o nome do fato)"""
    a = next(iter(atendimento.do_assunto(nome)), None) or nome; feito = []
    def na_ficha(A):
        f = fichas.acha(A, a) or fichas.nasce(A, a.strip()[:60]); F = f.setdefault('fatos', {})
        k = next((n for n in F if chave(n) == chave(nome)), nome.strip().lower()[:60]); feito[:] = f, k
        F[k] = {'valor': (str(valor).strip()[:300] or None) if valor is not None else None, 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}; return A
    fichas.muda(na_ficha); return tuple(feito)


def da_pergunta(pergunta, robo=None, quem=None):
    """os fatos dos assuntos de que a pergunta fala → {o nome: o valor, ou None: ainda não sei}"""
    C = fichas.mapa()['chave']
    return {n: v.get('valor') for a in atendimento.do_assunto(pergunta, robo, quem) for f in [C.get(chave(a))] if f for n, v in (f.get('fatos') or {}).items()}
