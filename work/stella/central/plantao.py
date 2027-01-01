"""O PLANTÃO: o coração do PC. A cada aviso, uma volta: olha tudo, e dorme de novo. É um só: o segundo que abrir, sai.

    nasce → o código de hoje chega primeiro (atualiza) → só então o resto se abre, e a ponte liga
    um aviso (aviso.acorda: um pedido na caixa, envio ao main, um controle, a cabeça que disse algo, um estudo ou o Intelecto que acabou)
    → houve envio ao main? o PC se atualiza · parar os estudos vale já · os pedidos da caixa, na linha deles (caixa_do_pc): um comprido não prende o resto · a cabeça trabalha
      (caminho_da_cabeca) · o Intelecto fica de pé
    → ◇ o que mudou? (ciclo) · o estudo da lista (ciclo) · a folha (estuda) → a ponte faz a volta dela → dorme, sem relógio

Quem o liga, com o Windows, é o escudinho, que lê a saída dele (stella.pyw). É a página "O PLANTÃO" do circuito: cada caixa dela mora no arquivo dela, e
aqui só se diz a ordem."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import fcntl, os, threading, time

CX = os.environ.get('ARGUS_CAIXA') or casa.pc_central()          # A CAIXA DO PC: os pedidos, os resultados, a pausa, o estado (a prova dá outra)
os.environ['ARGUS_PAUSA'] = os.path.join(CX, 'pausa.json')       # a pausa e a fila moram nela, também para os programas que ele abre
os.environ.setdefault('ARGUS_ESTADO', os.path.join(CX, 'rodadas'))
import atualiza, pausa, saude


def diz(t): print(t, flush=True)


def conta_o_trabalho(t):
    """o que se diz dos pedidos da cabeça vai também à caixa (trabalho.log): a saída do plantão mora no Ubuntu, onde ninguém a vê"""
    diz(t); saude.anota(os.path.join(CX, 'trabalho.log'), t, 2000)


def parte(o_que, faz, avisa=diz): return saude.parte(o_que, faz, avisa)


def um_so():
    """a trava é dele enquanto ele viver; o segundo que abrir, sai"""
    arq = os.path.join(os.path.expanduser('~'), '.argus', 'plantao.trava'); os.makedirs(os.path.dirname(arq), exist_ok=True); trava = open(arq, 'w')
    try: fcntl.flock(trava, fcntl.LOCK_EX | fcntl.LOCK_NB); return trava
    except OSError: sys.exit(0)


if __name__ == '__main__':       # O CÓDIGO DE HOJE CHEGA ANTES DE O RESTO SE ABRIR: o que estiver quebrado no disco já vem consertado
    TRAVA = um_so(); diz('o plantão ligou · a caixa: %s' % CX)
    atualiza.RECOMECA[0] = lambda: os.execv(sys.executable, [sys.executable, os.path.abspath(__file__)])
    parte('a atualização', lambda: atualiza.atualiza(CX, pausa.pausado(), lambda: ''))

import aviso, caixa_do_pc, caminho_da_cabeca, caminho_da_mensagem, ciclo, conversa_de_mesa, estuda, pedido_a_cabeca, ponte_stella, vagas, estudo_da_folha
from intelecto import de_pe
from voz import motor_quente

A_CAIXA = 'os pedidos da caixa'          # a linha ao lado em que eles correm
_BUSCA, _MOTORES = threading.Lock(), {'confere': False}      # uma busca do código de cada vez · chegou código novo: os motores da voz são conferidos


def quem_trabalha():
    """quem está no meio de alguma coisa? O código novo espera por ele, e o Intelecto só é religado com ninguém a usá-lo"""
    return 'a conversa' if conversa_de_mesa.alguem_conversa() else 'o trabalho da cabeça' if vagas.RODANDO else 'o estudo %s' % estuda.rodando() if estuda.rodando() else caixa_do_pc.fazendo() and 'o pedido %s' % caixa_do_pc.fazendo()


def o_que_cada_um_faz():
    """a luz de cada robô no escudinho: quem responde ao dono agora, e quem espera a cabeça"""
    faz = {pedido_a_cabeca.de_quem(v.p): 'trabalhando' for v in list(vagas.RODANDO.values())}
    return {**faz, **{m.de: 'conversando' for m in list(conversa_de_mesa.ABERTAS)}}


def se_atualiza():
    """o código de hoje, uma busca de cada vez; e a etapa volta a ser a de quem já trabalhava"""
    with _BUSCA:
        antes = saude.contou()['etapa']; atualiza.atualiza(CX, pausa.pausado(), quem_trabalha); saude.conta(CX, pausa.pausado(), etapa=antes)


def liga_a_ponte():
    """A PONTE mora aqui dentro, na linha dela"""
    caminho_da_mensagem.nasce(CX, log=diz)
    threading.Thread(target=ponte_stella.laco, args=(CX, diz), daemon=True).start()


def a_cabeca(do_main):
    """A CABEÇA TRABALHA: a que roda é olhada quando diz algo, ou acaba; a resposta pronta acorda a ponte, que já a entrega. Envio ao main: os pedidos do Claudinho"""
    if pausa.pausado('trabalho'): return
    if caminho_da_cabeca.anda(conta_o_trabalho): ponte_stella.ACORDA.set()
    if do_main: caminho_da_cabeca.olha(casa.raiz(), avisa=conta_o_trabalho)


def o_intelecto():
    """O INTELECTO FICA DE PÉ; a última novidade dele fica no estado, onde se vê sem procurar"""
    def novidade(t): diz(t); saude.conta(CX, pausa.pausado(), maior=time.strftime('%d/%m %H:%M:%S ') + t)
    de_pe.mantem(novidade, em_uso=lambda: pausa.pausado() or quem_trabalha(), nao_liga=lambda: pausa.pausado() or estuda.rodando())


def a_caixa():
    """A CAIXA, na linha dela. Fez algum: o plantão olha de novo, que pode haver quem esperasse por isso"""
    if _MOTORES['confere']: _MOTORES['confere'] = False; parte('os motores da voz', lambda: motor_quente.confere(CX, sys.stdout))
    feitos = []; parte(A_CAIXA, lambda: feitos.append(caixa_do_pc.faz_os_pedidos(CX, se_atualiza, diz)))
    if any(feitos): aviso.acorda()


def volta(do_main):
    """UMA VOLTA. do_main = houve envio ao main (ou ele acabou de nascer)"""
    _MOTORES['confere'] |= do_main
    saude.conta(CX, pausa.pausado(), robos=o_que_cada_um_faz(), **({} if aviso.corre(A_CAIXA) else {'etapa': 'esperando pedidos', 'fazendo': None}))
    parte('parar os estudos', lambda: caixa_do_pc.para_os_estudos(CX, diz))
    aviso.ao_lado(A_CAIXA, a_caixa)
    parte('a cabeça', lambda: a_cabeca(do_main), conta_o_trabalho)
    parte('o Intelecto', o_intelecto)
    parte('o que mudou', lambda: ciclo.olha(diz))
    parte('o estudo da lista', lambda: ciclo.a_lista(CX, diz))
    parte('a folha', lambda: estudo_da_folha.cuida(CX, diz))
    ponte_stella.ACORDA.set()    # o que acordou o plantão pode ser da ponte também: ela faz a volta dela


def laco():
    """A CADA AVISO, UMA VOLTA; e dorme até o próximo"""
    parte('os estudos de antes', lambda: estuda.arruma(CX)); parte('a ponte', liga_a_ponte); visto, do_main = None, True
    while True:
        aviso.PLANTAO.clear()     # o que avisar daqui em diante acorda a próxima volta: nada se perde no meio desta
        novo = ponte_stella.AVISO['main']
        if novo != visto or (atualiza.ESPERA[0] and not quem_trabalha()): visto, do_main = novo, True; parte('a atualização', se_atualiza)
        volta(do_main); do_main = False
        aviso.PLANTAO.wait()


if __name__ == '__main__': laco()
