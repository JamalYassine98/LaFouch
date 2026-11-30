# IDEIAS 23 · grava a conversa inteira quadro a quadro (30 fps) → esboco-23c-conversa-lana.mp4
import os,subprocess,sys; AQ=os.path.dirname(os.path.abspath(__file__)); D='/tmp/cvf'; os.makedirs(D,exist_ok=True)
from playwright.sync_api import sync_playwright
fps=30; so=[float(x) for x in sys.argv[1:]]
with sync_playwright() as pw:
  b=pw.chromium.launch(args=['--allow-file-access-from-files']); pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
  pg.goto('file://'+AQ+'/conversa-anim.html'); pg.wait_for_timeout(800); dur=pg.evaluate('DUR')
  if so:
    for t in so: pg.evaluate('F(%f)'%t); pg.screenshot(path='/tmp/cvt-%05.1f.png'%t)
    sys.exit()
  n=int(dur*fps)
  for k in range(n): pg.evaluate('F(%f)'%(k/fps)); pg.screenshot(path=D+'/%05d.png'%k)
  b.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',D+'/%05d.png','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',AQ+'/esboco-23c-conversa-lana.mp4'],check=True)
print(os.path.getsize(AQ+'/esboco-23c-conversa-lana.mp4'))
