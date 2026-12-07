# PROVA (dono 06/12 20:06: "não tem um jeito de não precisar religar a Stella toda hora?"): o arquivo mudou no disco → a ponte
# recarrega o módulo na próxima volta, sem religar; o que não mudou fica como está; erro no código novo não derruba a ponte.
import os, sys, time, tempfile
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(R, 'central')); import ponte_stella as P

ok_ = tot = 0
def ok(nome, cond):
    global ok_, tot
    tot += 1; ok_ += bool(cond); print(('ok   ' if cond else 'FALHA'), nome)

T = tempfile.mkdtemp(); sys.path.insert(0, T); L = []
def escreve(nome, txt, quando):
    f = os.path.join(T, nome + '.py'); open(f, 'w').write(txt); os.utime(f, (quando, quando))
agora = time.time()
escreve('licao_x', 'RESPOSTA = "Escudinho"\n', agora - 100); escreve('fica_y', 'N = 1\n', agora - 100)
import licao_x, fica_y
P._INICIO = agora - 50   # a ponte ligou depois que estes arquivos foram escritos
ok('1ª volta: só anota as horas, não recarrega nada', P.recarrega(L.append, raiz=T) == [])
escreve('licao_x', 'RESPOSTA = "Não sei a causa, senhor."\n', agora)
r = P.recarrega(L.append, raiz=T)
ok('mudou no disco → recarregado na volta seguinte: %r' % r, r == ['licao_x'] and licao_x.RESPOSTA == 'Não sei a causa, senhor.')
ok('o que não mudou não é tocado', 'fica_y' not in r and fica_y.N == 1)
ok('sem mudança, a volta seguinte não recarrega de novo', P.recarrega(L.append, raiz=T) == [])
escreve('licao_x', 'RESPOSTA = (\n', agora + 5)
ok('código novo quebrado: a ponte segue e conta no log', P.recarrega(L.append, raiz=T) == [] and any('código novo (licao_x)' in x for x in L))
ok('módulo fora da pasta da Stella nunca é recarregado (os, json…)', all(not n.startswith(('os', 'json')) for n in P.recarrega(L.append)))
escreve('nova_z', 'V = 1\n', agora - 100); import nova_z; escreve('nova_z', 'V = 2\n', agora - 10)
ok('arquivo trocado depois que a ponte ligou e antes da 1ª volta também é carregado', P.recarrega(L.append, raiz=T) == ['nova_z'] and nova_z.V == 2)
ok('a ponte chama isso no começo de cada volta', 'recarrega(log)' in open(P.__file__, encoding='utf-8').read().split('def ciclo(')[1][:300])
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
