import sys,subprocess,time,json
from playwright.sync_api import sync_playwright
# uma pasta servida: o app + as peças do vídeo
import os
os.makedirs('srv',exist_ok=True)
for n in os.listdir('www'):
    d='srv/'+n
    if not os.path.lexists(d): os.symlink(os.path.realpath('www/'+n),d)
for n in('f','caveat-latin-500-normal.woff2','caveat-latin-700-normal.woff2','cena.js','cena2.js'):
    if not os.path.lexists('srv/'+n): os.symlink(os.path.realpath(n),'srv/'+n)
porta=int(sys.argv[2]) if len(sys.argv)>2 else 8790
s=subprocess.Popen(['python3','-m','http.server',str(porta),'-d','srv'],stdout=-3,stderr=-3); time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':384,'height':832},device_scale_factor=2.8125,color_scheme='dark').new_page()
    g.on('pageerror',lambda e:print('ERRO',e))
    g.goto('http://localhost:%d/index.html#test'%porta); g.wait_for_function('window.__LF'); g.evaluate("()=>window.__LF.setView('central')"); g.wait_for_timeout(900)
    g.add_script_tag(url='/cena2.js'); fim=g.evaluate('monta()')
    if sys.argv[1]=='fotos':
        for t in (7.4,9.75,17.4,21.0,27.0,33.0,39.0,45.6): g.evaluate('t=>vai(t)',t); g.screenshot(path='r-%04.1f.jpg'%t,type='jpeg',quality=90)
        json.dump(g.evaluate('falas()'),open('falas2.json','w'))
    else:
        a,z=map(int,sys.argv[1].split('-')); out='d-%05d.mp4'%a
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','tmp-'+out],stdin=-1)
        for k in range(a,z): g.evaluate('t=>vai(t)',k/30); ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close(); ff.wait()==0 and os.replace('tmp-'+out,out)
    b.close()
finally: s.kill()
