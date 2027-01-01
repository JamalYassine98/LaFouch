"""O AVISO: o plantão dorme até alguém ter trabalho para ele, sem relógio. Vale dentro do programa dele, no PC (a ponte e a cabeça moram lá): quem deixa um
pedido na caixa, recebe um controle do dono, ou vê acabar um programa que ele abriu, acende este aviso, e ele faz uma volta (central/plantao)."""
import threading

PLANTAO = threading.Event()
FEITO = threading.Condition()    # um pedido da caixa ficou pronto: quem espera o resultado acorda


def acorda(): PLANTAO.set()


def acorda_quando_sair(programa):
    """→ o mesmo programa: quando ele acabar, o plantão acorda"""
    threading.Thread(target=lambda: (programa.wait(), PLANTAO.set()), daemon=True).start(); return programa
