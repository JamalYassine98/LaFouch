"""Filma a pagina de verdade, de perto, a 60 quadros, chamando nos segundos pedidos.   python3 grava-ossos.py pagina.html 3.2,9.6 fim saida.mp4 [inicio]"""
import sys,base64,subprocess,json
from playwright.sync_api import sync_playwright
CH=[float(x) for x in sys.argv[2].split(',') if x]; FIM=float(sys.argv[3]); sai=sys.argv[4]; INI=float(sys.argv[5]) if len(sys.argv)>5 else 0; W,H=2400,1350
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport=dict(width=W,height=H)); g.on('pageerror',lambda e:print('ERRO',e)); g.goto('file://'+sys.argv[1]); g.wait_for_timeout(4000)
    g.evaluate("""([W,H])=>{const e=document.querySelector('openbone-player'); document.body.append(e); e.style.cssText=`position:fixed;left:0;top:0;width:${W}px;height:${H}px;max-width:none;border:0;border-radius:0;z-index:99`; }""",[W,H]); g.wait_for_timeout(2500)
    g.evaluate("()=>{window.P=document.querySelector('openbone-player').player;P.pause();Math.random=()=>.4;window.ela=vida(P.instance,MEDIDAS)}")
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','60','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',sai],stdin=subprocess.PIPE); log=[]
    for i in range(int(FIM*60)):
        t=i/60
        if CH and t>=CH[0]: CH.pop(0); g.evaluate("()=>ela.chamar()")
        e=g.evaluate("(d)=>{P.instance.advance(d);return ela.estado()}",1/60)
        if i%30==0: log.append((round(t,1),e['mesa'],e['olhar'],e['corpo'],e['ar'],e['ritmo'],e['mao']))
        if t>=INI: ff.stdin.write(base64.b64decode(g.evaluate("()=>{P.draw();const c=P.opts.canvas,k=c.width/1600,o=window.OO||(window.OO=Object.assign(document.createElement('canvas'),{width:960,height:960}));o.getContext('2d').drawImage(c,700*k,445*k,440*k,440*k,0,0,960,960);return o.toDataURL('image/jpeg',.93)}").split(',')[1]))
    ff.stdin.close(); ff.wait(); b.close()
for l in log: print(l)
