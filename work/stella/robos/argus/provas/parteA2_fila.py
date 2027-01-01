# ARGUS NOVO · prova da Fase A2 + A3 (motor/fila.py): olhos em paralelo, cada item gravado, retomar de onde parou, item que quebra
# não derruba os outros, o navegador de um olho que cai é aberto de novo, pausa termina o item e retoma depois.
import os, sys, json, time, shutil, tempfile
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('ARGUS_ESTADO', tempfile.mkdtemp(prefix='argus_fila_'))   # um estado só da prova (os olhos herdam o do pai: o spawn roda este começo de novo)
sys.path[:0] = [os.path.join(A, 'motor'), os.path.join(A, 'provas')]
import fila, pausa as da_caixa
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
if __name__ == '__main__':
    I = [(['dorme', n], '_fila_ajuda:dorme', [n, 2.0]) for n in range(6)]
    t = time.time(); r = fila.roda('prova', 'c' * 12, I, olhos=3, aviso=lambda *a: None); dt = time.time() - t
    pids = {x['resultado']['pid'] for x in r.values()}
    ok('6 itens de 2 s com 3 olhos: em paralelo (bem menos que 12 s)', len(r) == 6 and dt < 11, '%.1f s · %d olhos diferentes' % (dt, len(pids)))
    ok('cada item ficou gravado com o commit', all(fila.feito('prova', 'c' * 12, k) for k, _, _ in I))
    t = time.time(); r2 = fila.roda('prova', 'c' * 12, I, olhos=3, aviso=lambda *a: None); dt2 = time.time() - t
    ok('rodar de novo no MESMO commit não refaz nada (retoma)', dt2 < 2 and r2 == r, '%.1f s' % dt2)
    t = time.time(); r3 = fila.roda('prova', 'd' * 12, I[:2], olhos=2, aviso=lambda *a: None)
    ok('commit diferente = faz de novo', len(r3) == 2 and all(x['commit'] == 'd' * 12 for x in r3.values()), '%.1f s' % (time.time() - t))
    # pausa no meio: o olho termina o item e para; continuar faz só o que faltou
    J = [(['p', n], '_fila_ajuda:dorme', [n, 1.0]) for n in range(6)]; vistos = []
    def pausa(): vistos.append(1); return len(vistos) >= 2
    rp = fila.roda('prova', 'e' * 12, J, olhos=1, pausa=pausa, aviso=lambda *a: None)
    ok('pausar: para depois do item em curso, com o que fez gravado', 0 < len(rp) < 6, '%d de 6 feitos' % len(rp))
    t = time.time(); rc = fila.roda('prova', 'e' * 12, J, olhos=2, aviso=lambda *a: None)
    ok('continuar: faz só o que faltou e chega aos 6', len(rc) == 6 and time.time() - t < 6 - len(rp) + 3, '%.1f s para %d itens' % (time.time() - t, 6 - len(rp)))
    # item que quebra não derruba os outros e vira "não conferido"
    K = [(['q', 0], '_fila_ajuda:quebra', [0]), (['q', 1], '_fila_ajuda:dorme', [1, 0.1])]
    rq = fila.roda('prova', 'f' * 12, K, olhos=1, aviso=lambda *a: None)
    q0 = rq[json.dumps(['q', 0])]; q1 = rq[json.dumps(['q', 1])]
    ok('item que quebra = "não conferido" (nunca "igual") e o próximo segue', not q0['ok'] and 'não conferido' in q0['erro'] and q1['ok'], q0.get('erro', '')[:80])
    # o navegador do olho caiu: o próximo item abre outro
    N = [(['n', 0], '_fila_ajuda:derruba', [0]), (['n', 1], '_fila_ajuda:navega', [1])]
    rn = fila.roda('prova', 'g' * 12, N, olhos=1, aviso=lambda *a: None)
    ok('o navegador do olho caiu e o item seguinte abriu outro', rn[json.dumps(['n', 1])].get('resultado') == '1', str(rn[json.dumps(['n', 1])])[:100])
    # o plantão: o arquivo de pausa (o ícone do relógio)
    da_caixa.pausa(); a = da_caixa.pausado(); da_caixa.continua(); b = da_caixa.pausado(); da_caixa.pausa(horas=-1); c = da_caixa.pausado()
    ok('ícone: Pausar · Continuar · "por 1 hora" acaba sozinho', a and not b and not c)
    pr = json.load(open(os.path.join(fila.pasta('prova', 'e' * 12), 'progresso.json')))
    ok('o progresso fica para a Sala (total, feitos, estado)', pr['total'] == 6 and pr['feitos'] == 6 and pr['estado'] == 'pronta', str(pr))
    shutil.rmtree(os.environ['ARGUS_ESTADO'], ignore_errors=True)
    print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
