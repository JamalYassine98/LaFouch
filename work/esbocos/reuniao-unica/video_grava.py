import sys, json, glob, os, subprocess
from playwright.sync_api import sync_playwright
R=json.load(open(sys.argv[1])); saida=sys.argv[2]
d='/tmp/claude-0/video/rec'; [os.remove(f) for f in glob.glob(d+'/*')] if os.path.isdir(d) else None
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':1000,'height':900},record_video_dir=d,record_video_size={'width':1000,'height':900})
    pg=c.new_page(); pg.goto('file:///tmp/claude-0/video/video.html'); pg.wait_for_timeout(600)
    pg.evaluate("r=>window.roda(r)", R); pg.wait_for_function('window.__fim', timeout=240000); pg.wait_for_timeout(500)
    if len(sys.argv)>3: pg.screenshot(path=sys.argv[3])
    c.close(); b.close()
web=glob.glob(d+'/*.webm')[0]
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',web,'-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart',saida],check=True)
print('ok', saida)
