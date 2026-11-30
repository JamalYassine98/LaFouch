# ARGUS · prova do tempo de ABRIR relativo ao main (APP 29/11; regra da ESBOCO: só é lentidão do app se o commit conferido for
# mais de 15% mais lento que o main, na mesma máquina). Sem navegador: só a regra; a cópia do main é conferida à parte.
import os, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import tempo
RS = []
def ok(nome, cond): RS.append(bool(cond)); print(('ok    ' if cond else 'FALHA ') + nome)
ok('dentro do limite = nada', tempo.abrir_lento(4000, 5500, None) == (False, ''))
ok('passou do limite e sem main para comparar = falha', tempo.abrir_lento(12000, 5500, None)[0])
ok('passou do limite, igual ao main (a máquina) = aviso', tempo.abrir_lento(12000, 5500, 11800) == (False, tempo.abrir_lento(12000, 5500, 11800)[1]) and 'máquina' in tempo.abrir_lento(12000, 5500, 11800)[1])
ok('até 15% mais lento que o main = aviso', not tempo.abrir_lento(13700, 5500, 12000)[0])
ok('mais de 15% mais lento que o main = falha, com os dois tempos', tempo.abrir_lento(14000, 5500, 12000)[0] and '12000 ms' in tempo.abrir_lento(14000, 5500, 12000)[1])
ok('no próprio main não há comparação (porta None)', (lambda: (tempo._MAIN.update(porta=None), tempo.porta_main())[1] is None)())
# o main não chega na tela (o botão do caminho mudou no commit conferido): mede até o passo que alcança + 1 s por passo que faltou
import planta
class _B:
    def close(self): pass
chamadas = []
def _abre(pw, tela, tema, porta, navegador=None):
    chamadas.append(len(tela['passos']))
    if len(tela['passos']) >= 2: e = planta.NaoAbre('não abre (passo 2 de 2)'); e.passo = 2; raise e
    return _B(), None
_orig, planta._abre_tela = planta._abre_tela, _abre; tempo._MAIN.update(porta=8841)
ms = tempo.abrir_main(None, {'passos': ['aba', 'toca "Vendido hoje · # vendas"']}, None)
planta._abre_tela = _orig
ok('main sem o botão novo: mede até o passo 1 e soma 1 s pelo passo que faltou', chamadas == [2, 1] and 1000 <= ms < 1500)
print('\n%d de %d' % (sum(RS), len(RS))); sys.exit(0 if all(RS) else 1)
