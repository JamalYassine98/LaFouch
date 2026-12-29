import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# MEDE (não muda nada): a pesquisa da Stella pelo navegador do PC — sem janela (como está) × com a janela aberta de verdade. Diz o que cada site respondeu.
import os, time, glob
sys.path[:0] = [casa.cerebro(), casa.kit()]
from fonte import pesquisa; import sim
Q = 'como se faz combustível com sacola plástica'
out = ['DISPLAY=%r WAYLAND_DISPLAY=%r wslg=%s chrome=%s' % (os.environ.get('DISPLAY'), os.environ.get('WAYLAND_DISPLAY'), os.path.isdir('/mnt/wslg'), sim.EXE)]
def com_janela(pw):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS, headless=False); return b, b.new_context(viewport={'width': 1280, 'height': 800}, locale='pt-BR').new_page()
if not os.environ.get('DISPLAY') and os.path.isdir('/mnt/wslg'): os.environ['DISPLAY'] = ':0'
for nome, abre in (('SEM JANELA', pesquisa._abre), ('COM JANELA', com_janela)):
    t = time.time()
    try: r = pesquisa.responde(Q, abre=abre)
    except Exception as e: r = 'ERRO %s: %s' % (type(e).__name__, str(e)[:400])
    out.append('=== %s (%.0f s) ===\n%s' % (nome, time.time() - t, r))
d = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto'); os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'mede-navegador.txt'), 'w', encoding='utf-8').write('\n\n'.join(out) + '\n'); print('\n\n'.join(out)[:1500])
