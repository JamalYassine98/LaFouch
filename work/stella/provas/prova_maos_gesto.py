# PROVA (06/12 19:15): o gesto pedido pelo cérebro passa pelas MÃOS (com as travas e o ponteiro) e a câmera não falha calada.
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'robos', 'argus', 'maos'))
import aparelho, maos, camera

ok = tot = 0
def confere(nome, cond):
    global ok, tot
    tot += 1; ok += bool(cond); print(('ok   ' if cond else 'FALHA'), nome)

class Pg:
    def __init__(s): s.view = 'inicio'
    def evaluate(s, js, *a): return s.view
    def wait_for_timeout(s, ms): pass

class Maos:
    def __init__(s, pg, recusa=None): s.pg, s.recusa, s.tocou = pg, recusa, []
    def toca(s, parte):
        if s.recusa: raise maos.Recusa(s.recusa)
        s.tocou.append(parte); s.pg.view = 'ajustes'; return 'Ajustes'

class A:
    def __init__(s, recusa=None): s.pg = Pg(); s.maos = Maos(s.pg, recusa)

a = A(); r = aparelho.faz(a, {'faz': 'toca', 'texto': 'ajustes'})
confere('o toque vai pelas mãos (maos.toca), não por clique solto', a.maos.tocou == ['ajustes'])
confere('diz de onde para onde foi: %r' % r, 'fui de inicio para ajustes' in r)
a = A('"Apagar": botão de perigo'); r = aparelho.faz(a, {'faz': 'toca', 'texto': 'apagar'})
confere('a trava das mãos vale para o gesto do cérebro: %r' % r, 'perigo' in r and not a.maos.tocou)
confere('gesto estranho: recusa', aparelho.faz(A(), {'faz': 'apaga', 'texto': 'x'}) == 'não entendi o gesto pedido')
C = camera.Camera(Maos(Pg()))
confere('a câmera guarda o último erro (para o vigia.log)', hasattr(C, 'ultimo_erro') and C.erros == [])
src = open(aparelho.__file__, encoding='utf-8').read()
confere('o laço da mesa escreve o erro da câmera no log', "log('câmera: %s'" in src)
print('RESULTADO: %d/%d' % (ok, tot)); sys.exit(0 if ok == tot else 1)
