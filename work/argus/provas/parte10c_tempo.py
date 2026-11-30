# ARGUS · prova da Parte 10c (dono 30/11 08:30): o TEMPO DE MENTIRA da foto
#  1 na foto o relógio só anda quando o Argus manda: avançar 1 s = exatamente 1 s (Date e performance)
#  2 a página que mexe sozinha (Mochi que pisca, contagem da Black Friday) sai IGUAL em duas aberturas
#  3 nos testes de tempo e toque NÃO há tempo de mentira: o relógio anda de verdade
#  4 as medidas do Argus (vigia/parou) usam o relógio de verdade mesmo na foto (não travam)
import os, sys, json, time
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import abrir, retrato, compara
from playwright.sync_api import sync_playwright
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
with sync_playwright() as pw:
    b, pg = abrir.abre(pw, foto=True)
    d = pg.evaluate("()=>{const a=[Date.now(),performance.now()];__argusTempo.avanca(1000);return [Date.now()-a[0],performance.now()-a[1]]}")
    ok('foto: avançar 1 s = 1 s exato (relógio e performance)', d == [1000, 1000], str(d))
    t = time.time(); pg.evaluate("()=>window.__argus.vigia()"); ms = pg.evaluate("()=>window.__argus.parou()")
    ok('foto: vigia/parou do Argus usam o relógio de verdade (não travam)', time.time() - t < 16, '%.1f s, %s ms' % (time.time() - t, ms)); b.close()
    b, pg = abrir.abre(pw)
    d = pg.evaluate("async()=>{const a=Date.now();await new Promise(r=>setTimeout(r,300));return [!!window.__argusTempo, Date.now()-a]}")
    ok('tempo e toque: sem tempo de mentira, o relógio anda de verdade', d[0] is False and d[1] >= 250, str(d)); b.close()
    for id_, tema in (('site-descubra-o-grau', 'natal'), ('site-inicio', 'bf-quase')):
        pl = json.load(open(os.path.join(A, 'retratos', 'site', id_ + '.json'))); tela = retrato.tela_de(pl); L = []
        for vez in (1, 2):
            b, pg = retrato._abre_tela(pw, tela, tema, None, foto=True); abrir.pronta_para_foto(pg); L.append(pg.evaluate(retrato.COLETA)); b.close()
        D = compara.compara(L[0], L[1]); ok('foto: %s (%s) igual em duas aberturas' % (id_, tema), not D, '; '.join('%s %s' % x[:2] for x in D[:3]))
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
