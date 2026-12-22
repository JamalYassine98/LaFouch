"""Grava a Stella com ossos no mesmo tocador do app (WebGL), quadro a quadro.   python3 grava-ossos.py pagina.html saida.mp4 segundos escala"""
import sys,base64,subprocess
from playwright.sync_api import sync_playwright
pag,sai,seg,esc=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); W,H=int(1600*esc),int(900*esc)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport=dict(width=W,height=H)); g.goto('file://'+pag); g.wait_for_timeout(2500)
    print(g.evaluate("""([W,H])=>{const e=document.querySelector('openbone-player'); document.body.replaceChildren(e); document.body.style.cssText='margin:0;padding:0;display:block'; e.style.cssText=`position:fixed;left:0;top:0;width:${W}px;height:${H}px;max-width:none;border:0;border-radius:0`; return 1}""",[W,H])); g.wait_for_timeout(3000); g.evaluate("()=>{window.P=document.querySelector('openbone-player').player;P.pause()}")
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','60','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',sai],stdin=subprocess.PIPE)
    print(g.evaluate("()=>{P.instance.play('lapis');return P.opts.canvas.width+'x'+P.opts.canvas.height+' '+!!P.gl}"))
    for i in range(int(seg*60)):
        u=g.evaluate("(d)=>{P.instance.advance(d);P.draw();return P.opts.canvas.toDataURL('image/jpeg',.95)}",0 if i==0 else 1/60); ff.stdin.write(base64.b64decode(u.split(',')[1]))
    ff.stdin.close(); ff.wait(); b.close()
