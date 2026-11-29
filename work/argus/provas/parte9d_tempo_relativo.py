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
print('\n%d de %d' % (sum(RS), len(RS))); sys.exit(0 if all(RS) else 1)
