# ESBOCO 08/12 — Fila 146: a busca pisca ao digitar. HOJE (v668) × PROPOSTA (mudanca.patch) — o mesmo digitar "Kazwini" em Peças,
# lado a lado, e a MEDIDA (quantas vezes o brilho da grade cai de repente = o cartão sumindo e reentrando).
#   python3 work/esbocos/busca-pisca/video.py → esboco_busca.mp4 + medida.json
import sys, os, subprocess, shutil, time, json, glob
L = '/home/claude/lafouch'; D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageStat
esboco.serve(esboco._monta('/tmp/rn_hoje', '0047d68df'), 8895); esboco.serve(esboco._monta('/tmp/b146_prop', '0047d68df', D + '/mudanca.patch'), 8896)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
out = {}
with sync_playwright() as pw:
    for lado, porta in (('hoje', 8895), ('prop', 8896)):
        V = '/tmp/b146v_' + lado; shutil.rmtree(V, ignore_errors=True)
        b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
        c = b.new_context(viewport={'width': W, 'height': Hh}, device_scale_factor=1, is_mobile=bool(toque), has_touch=bool(toque), locale='pt-BR', color_scheme='dark', service_workers='block', record_video_dir=V, record_video_size={'width': W, 'height': Hh})
        c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
        c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
        t0 = time.time(); pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
        d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
        pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
        pg.evaluate("t=>window.__LF.setView(t)", 'estoque'); pg.wait_for_timeout(1200); ini = time.time() - t0
        campo = pg.locator('#v-estoque input:not([type=file])').first
        campo.click(); pg.wait_for_timeout(300); campo.press_sequentially('Kazwini', delay=260); pg.wait_for_timeout(1500)
        v = pg.video.path(); c.close(); b.close()
        mp = '/tmp/b146_%s.mp4' % lado
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.2f' % ini, '-i', v, '-vf', 'scale=408:-2', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', mp], check=True)
        fr = '/tmp/b146f_' + lado; shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', mp, '-vf', 'fps=25,crop=iw:ih*0.5:0:ih*0.45,scale=200:-1', fr + '/%03d.png'], check=True)
        br = [ImageStat.Stat(Image.open(f).convert('L')).mean[0] for f in sorted(glob.glob(fr + '/*.png'))]
        out[lado] = {'quedas': sum(1 for i in range(1, len(br)) if br[i - 1] - br[i] > 12), 'mais_escuro': round(min(br), 1), 'normal': round(max(br), 1)}
json.dump(out, open(D + '/medida.json', 'w'), indent=1); print(out)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/b146_hoje.mp4', '-i', '/tmp/b146_prop.mp4', '-filter_complex',
    "[0:v]drawtext=text='HOJE (v668)':x=16:y=h-36:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]drawtext=text='PROPOSTA':x=16:y=h-36:fontsize=22:fontcolor=0xe8a0b4:box=1:boxcolor=black@0.6[b];[a][b]hstack=inputs=2:shortest=1",
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', D + '/esboco_busca.mp4'], check=True)
print(D + '/esboco_busca.mp4')
