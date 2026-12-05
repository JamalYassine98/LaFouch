# ESBOCO 02/12 — o MP4 da Mesa dentro do app (a vida em repouso), quadros da tela do celular do dono → saida/mesa-app_escuro.mp4
import sys, os, time, subprocess, shutil
sys.path.insert(0, '/home/claude/lafouch/work/stella/robos/argus/motor'); import esboco, abrir, aparelhos
from playwright.sync_api import sync_playwright
P = esboco.prepara('mesa-lab'); esboco.serve(P, 8853); Q = '/tmp/eb/mlv'; shutil.rmtree(Q, ignore_errors=True); os.makedirs(Q)
SEG = float(sys.argv[1]) if len(sys.argv) > 1 else 10
with sync_playwright() as pw:
    f, pg = abrir.abre(pw, aparelhos.DONO, tema='escuro', porta=8853)
    pg.evaluate("t=>window.__LF.setView(t)", 'mesa'); pg.wait_for_timeout(3000)
    t0 = time.time(); n = 0
    while time.time() - t0 < SEG:
        pg.screenshot(path='%s/%04d.jpg' % (Q, n), type='jpeg', quality=80, scale='css'); n += 1
    fps = n / SEG; f.close()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'saida', 'mesa-app_escuro.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '%.2f' % fps, '-i', Q + '/%04d.jpg', '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '26', '-pix_fmt', 'yuv420p', '-r', '24', out], check=True)
print(n, 'quadros', round(fps, 1), 'por segundo →', out)
