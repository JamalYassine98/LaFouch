"""O AVISO: o plantão dorme até alguém ter trabalho para ele, sem relógio. Vale dentro do programa dele, no PC (a ponte e a cabeça moram lá): quem deixa um
pedido na caixa, recebe um controle do dono, ou vê acabar um programa que ele abriu, acende este aviso, e ele faz uma volta (central/plantao).

    acorda: há trabalho para ele · na_hora: um motivo com hora marcada (a meia hora do dono, a volta do PC à conversa) acorda nela, uma vez só
    ao_lado: o que demora anda numa linha só dele, uma de cada vez, e quem pediu não espera"""
import threading, time

PLANTAO = threading.Event()
FEITO = threading.Condition()    # um pedido da caixa ficou pronto: quem espera o resultado acorda
_MARCADAS = {}                   # o nome → a hora marcada que ainda não chegou
_CORRE = {}                      # o nome → a linha que corre agora: o que ela ainda faz quando acabar, ou None
_TRAVA = threading.Lock()


def acorda(): PLANTAO.set()


def acorda_quando_sair(programa):
    """→ o mesmo programa: quando ele acabar, o plantão acorda"""
    threading.Thread(target=lambda: (programa.wait(), PLANTAO.set()), daemon=True).start(); return programa


def na_hora(nome, quando, faz=acorda):
    """UMA HORA MARCADA: quando ela chegar, faz, uma vez só; até lá ninguém pergunta. Marcou de novo com o mesmo nome: vale a nova"""
    marcada = threading.Timer(max(0, quando - time.time()), faz); marcada.daemon = True
    with _TRAVA:
        if nome in _MARCADAS: _MARCADAS[nome].cancel()
        _MARCADAS[nome] = marcada; marcada.start()


def uma_por_vez(nome, faz, outra=True):
    """UMA DE CADA VEZ. Já corre uma com este nome? outra = ela faz mais esta quando acabar; e quem pediu não espera → False"""
    with _TRAVA:
        if nome in _CORRE:
            if outra: _CORRE[nome] = faz
            return False
        _CORRE[nome] = None
    while faz:
        try: faz()
        except (Exception, SystemExit) as e: print('%s (segue): %s: %s' % (nome, type(e).__name__, str(e)[:200]), flush=True)
        with _TRAVA:
            faz, _CORRE[nome] = _CORRE[nome], None
            if not faz: del _CORRE[nome]
    return True


def ao_lado(nome, faz, outra=True):
    """a mesma coisa, numa linha ao lado → False: a de antes ainda corre"""
    if corre(nome) and not outra: return False
    threading.Thread(target=uma_por_vez, args=(nome, faz, outra), daemon=True).start(); return True


def corre(nome): return nome in _CORRE
