# ajuda da prova parteA2_fila: trabalhos de mentira para os olhos da fila (dormir, quebrar, ver o navegador)
import os, time
def dorme(pw, nav, n, s=1.0): time.sleep(s); return {'n': n, 'pid': os.getpid(), 'hora': time.time()}
def quebra(pw, nav, n): raise RuntimeError('quebrou de propósito %d' % n)
def navega(pw, nav, n):
    pg = nav.new_page(); pg.set_content('<b>%d</b>' % n); t = pg.inner_text('b'); pg.close(); return t
def derruba(pw, nav, n): nav.close(); return 'derrubei'
