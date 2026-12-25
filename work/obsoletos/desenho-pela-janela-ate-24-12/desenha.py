# A mao de desenhista da Stella no PC do dono (24/12 01:04 "claro que pode"): Qwen-Image-Edit 2511 pelo stable-diffusion.cpp. So biblioteca do Python.
# 1) tira as ferramentas de animacao que sairam (so com o S do dono)  2) baixa e confere  3) desenha o teste  4) com a janela aberta, atende os pedidos do Claudinho (so desenho).
# Tudo o que acontece fica em saida\registro.txt.
import glob, hashlib, json, os, re, shutil, stat, subprocess, sys, time, urllib.request, zipfile
AQUI = os.path.dirname(os.path.abspath(__file__)); FERR = r'D:\LaFouch\Stella\ferramentas'; CASA = os.path.join(FERR, 'desenho'); PROG = os.path.join(CASA, 'programa'); MOD = os.path.join(CASA, 'modelos')
CAIXA = r'D:\LaFouch\Stella\central'; PAUSA = os.path.join(CAIXA, 'pausa.json'); POR = 'desenho da Stella'; HUB = r'D:\huggingface\hub'
SAIDA = os.path.join(AQUI, 'saida'); PEDIDOS = os.path.join(AQUI, 'pedidos'); PLANTAO = '[v]env/bin/python .*(plantao|central)/plantao[.]py$'   # o mesmo do escudinho: saiu, ele religa na hora
for p in (PROG, MOD, SAIDA, PEDIDOS): os.makedirs(p, exist_ok=True)
REG = open(os.path.join(SAIDA, 'registro.txt'), 'a', encoding='utf-8')
H = 'https://huggingface.co/'
MODELOS = {   # arquivo: (endereco, tamanho em GB, a conta que prova que chegou inteiro)
    'qwen-image-edit-2511-Q4_K_M.gguf': (H + 'unsloth/Qwen-Image-Edit-2511-GGUF/resolve/main/qwen-image-edit-2511-Q4_K_M.gguf', 12.84, '07951f61941a81e236cbd4a9b6f250d49626b3ba518f260135bf2e01a87cf1c8'),
    'Qwen2.5-VL-7B-Instruct.Q4_K_M.gguf': (H + 'mradermacher/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/Qwen2.5-VL-7B-Instruct.Q4_K_M.gguf', 4.68, '0f00a930ba3108b6861ddadf74d8ebbd82e257c63eba728e62c3e8970f5eed94'),
    'Qwen2.5-VL-7B-Instruct.mmproj-Q8_0.gguf': (H + 'mradermacher/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/Qwen2.5-VL-7B-Instruct.mmproj-Q8_0.gguf', .85, '2185ca0adf339f96845318c7b666f5d242f86bbace5657a89cb834785d0cea57'),
    'qwen_image_vae.safetensors': (H + 'Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/vae/qwen_image_vae.safetensors', .25, 'a70580f0213e67967ee9c95f05bb400e8fb08307e017a924bf3441223e023d1f'),
    'rapido.safetensors': (H + 'lightx2v/Qwen-Image-Edit-2511-Lightning/resolve/main/Qwen-Image-Edit-2511-Lightning-8steps-V1.0-bf16.safetensors', .85, 'a9e81a58a78f260f67b337a6f615e8fa4cd3bc79847c77b7d61a581b789b1ba8'),
    'angulos.safetensors': (H + 'fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA/resolve/main/qwen-image-edit-2511-multiple-angles-lora.safetensors', .3, '42426ded4e25fd22879d9e198b857556445ef4ca56e8da3246d0345155bb6765')}
TESTE = [dict(nome='cima-pelo-pedido', base='stella-frente.png', texto='The same girl tilts her head back and looks up at the ceiling, chin raised, the underside of the jaw visible, both eyes looking up. Keep the same character, face, hairstyle, moon and star hair clip, white blouse, clean anime line art, flat cel shading and plain gray background.'),
         dict(nome='cima-pela-camera', base='stella-frente.png', texto='<sks> front view low-angle shot close-up', angulos=.9)]

def diz(*a):
    t = time.strftime('%d/%m %H:%M:%S ') + ' '.join(str(x) for x in a); print(' ' + t, flush=True); REG.write(t + '\n'); REG.flush()

def cmd(*a):
    try: return (subprocess.run(a, capture_output=True, timeout=60).stdout or b'').decode('utf-8', 'replace').strip()
    except Exception as e: return 'falhou: %r' % e

def livre():
    try: return int(cmd('nvidia-smi', '--query-gpu=memory.free', '--format=csv,noheader,nounits').splitlines()[0])
    except Exception: return -1

# ---------- 1) o que sai
def peso(d): return sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs if os.path.exists(os.path.join(r, f)) and not os.path.islink(os.path.join(r, f))) / 1e9

def solta(f, p, _):   # arquivo so de leitura
    try: os.chmod(p, stat.S_IWRITE); f(p)
    except OSError as e: diz('nao saiu:', p, e)

def tira():
    vr = os.path.join(FERR, 'VRoidStudio'); alvos = [(vr, 'VRoid Studio (a boneca 3D recusada)'), (os.path.join(FERR, 'pecas'), 'See-through (separava o desenho em pecas; nunca coube na placa)')]
    alvos += [(p, 'modelo da See-through') for n in ('models--layerdifforg--seethrough*', 'models--24yearsold--seethrough*') for p in glob.glob(os.path.join(HUB, n))]
    alvos += [(p, 'modelo que recortava ela dos videos') for p in glob.glob(os.path.join(HUB, 'models--facebook--sam2.1-hiera-*'))]
    pc = os.path.join(FERR, 'pecas')
    if os.path.abspath(sys.base_prefix).lower().startswith(pc.lower()):   # este programa esta rodando no Python que mora la dentro: ele fica
        alvos = [a for a in alvos if a[0] != pc] + [(os.path.join(pc, n), 'See-through: ' + n) for n in (os.listdir(pc) if os.path.isdir(pc) else []) if n != 'python']
    alvos = [a for a in alvos if os.path.isdir(a[0])]
    if not alvos: return
    print('\n  FERRAMENTAS DE ANIMACAO QUE FICARAM OBSOLETAS:\n')
    for p, q in alvos: print('   %5.1f GB  %s\n             %s' % (peso(p), q, p))
    print('\n  Sai de vez (nao vai para a Lixeira). Da para baixar de novo se um dia precisar.\n  A boneca que o senhor fez no VRoid (Claude outputs\\stella-3d) FICA guardada.')
    if input('\n  Aperte S e Enter para tirar, ou so Enter para deixar: ').strip().lower() != 's': diz('o dono deixou as ferramentas velhas'); return
    antes = shutil.disk_usage('D:\\').free; un = os.path.join(vr, 'unins000.exe')
    if os.path.exists(un): diz('desinstalando o VRoid...', subprocess.run([un, '/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART']).returncode); time.sleep(8)
    for p, q in alvos:
        if os.path.isdir(p): shutil.rmtree(p, onerror=solta)
        diz('ficou um resto de' if os.path.exists(p) else 'saiu:', q)
    diz('espaco devolvido: %.1f GB' % ((shutil.disk_usage('D:\\').free - antes) / 1e9))

# ---------- 2) baixar e conferir
def conta(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 24), b''): h.update(b)
    return h.hexdigest()

def baixa(url, p, prova):
    if os.path.exists(p): return
    t = p + '.parte'
    for _ in range(4):   # caiu a internet: continua de onde parou
        subprocess.run(['curl.exe', '-fL', '--retry', '5', '-C', '-', '-o', t, url])
        if os.path.exists(t):
            if not prova or conta(t) == prova: os.replace(t, p); diz('chegou inteiro:', os.path.basename(p)); return
    if os.path.exists(t): os.remove(t)
    raise SystemExit('nao consegui baixar ' + os.path.basename(p))

def instala():
    if shutil.disk_usage('D:\\').free < 30e9: raise SystemExit('falta espaco no D (precisa de 30 GB livres)')
    if not glob.glob(os.path.join(PROG, '**', 'sd-cli.exe'), recursive=True):
        r = json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/leejet/stable-diffusion.cpp/releases/latest', headers={'User-Agent': 'lafouch'}), timeout=60)); diz('programa:', r['tag_name'])
        z = [a for a in r['assets'] if re.search(r'bin-win-cuda.*x64\.zip$|cudart.*win.*\.zip$', a['name'])]
        if len(z) < 2: diz('os arquivos do programa:', [a['name'] for a in r['assets']]); raise SystemExit('o programa mudou de nome')
        for a in z:
            p = os.path.join(CASA, a['name']); baixa(a['browser_download_url'], p, (a.get('digest') or '').replace('sha256:', '')); zipfile.ZipFile(p).extractall(PROG); os.remove(p)
        for d in glob.glob(os.path.join(PROG, '**', 'cu*64_*.dll'), recursive=True):   # as bibliotecas da placa ao lado do programa
            alvo = os.path.join(os.path.dirname(exe()), os.path.basename(d))
            if d != alvo: shutil.move(d, alvo)
    for n, (u, g, s) in MODELOS.items():
        if not os.path.exists(os.path.join(MOD, n)): diz('baixando', n, '(%.1f GB)' % g)
        baixa(u, os.path.join(MOD, n), s)

def exe(): return glob.glob(os.path.join(PROG, '**', 'sd-cli.exe'), recursive=True)[0]

# ---------- 3) desenhar, com o Intelecto parado e religado no fim
def vivo():
    try: return b'ok' in urllib.request.urlopen('http://127.0.0.1:8137/health', timeout=3).read()
    except Exception: return False

def solta_a_placa():
    for l in cmd('netstat', '-ano', '-p', 'TCP').splitlines():
        p = l.split()
        if len(p) >= 4 and p[1].endswith(':8137') and p[2] == '0.0.0.0:0' and 'llama-server' in cmd('tasklist', '/FI', 'PID eq ' + p[-1]): cmd('taskkill', '/F', '/PID', p[-1])
    for _ in range(10):
        if not vivo(): break
        time.sleep(1)

def desenha(q):
    nome = re.sub(r'[^\w-]', '', str(q['nome']))[:60]; base = [q['base']] if isinstance(q['base'], str) else list(q['base']); m = lambda n: os.path.join(MOD, n); rap = q.get('rapido', True)
    texto = str(q['texto']) + (' <lora:rapido:1>' if rap else '') + (' <lora:angulos:%.2f>' % float(q['angulos']) if q.get('angulos') else ''); lado = str(int(q.get('lado', 1024)))
    a = [exe(), '--diffusion-model', m('qwen-image-edit-2511-Q4_K_M.gguf'), '--vae', m('qwen_image_vae.safetensors'), '--llm', m('Qwen2.5-VL-7B-Instruct.Q4_K_M.gguf'), '--llm_vision', m('Qwen2.5-VL-7B-Instruct.mmproj-Q8_0.gguf'),
         '--model-args', 'qwen_image_zero_cond_t=true', '--lora-model-dir', MOD, '--sampling-method', 'euler', '--flow-shift', '3', '--cfg-scale', '1' if rap else '2.5', '--steps', str(int(q.get('passos', 8 if rap else 20))),
         '-W', lado, '-H', lado, '--seed', str(int(q.get('semente', 42))), '--offload-to-cpu', '--max-vram', '-1', '--vae-tiling', '-p', texto, '-o', os.path.join(SAIDA, nome + '.png')]
    for b in base: a += ['-r', os.path.join(AQUI, os.path.basename(b))]
    diz('desenhando', nome, '| livre na placa:', livre(), 'MiB'); t = time.time(); fim = []
    p = subprocess.Popen(a, cwd=os.path.dirname(exe()), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    for b in p.stdout:
        l = b.decode('utf-8', 'replace').rstrip()
        if l: print('   ' + l[-150:], flush=True); fim = (fim + [l[-300:]])[-40:]
    rc = p.wait(); ok = rc == 0 and os.path.exists(os.path.join(SAIDA, nome + '.png'))
    if not ok: REG.write('\n'.join('   ' + l for l in fim) + '\n')
    diz('pronto' if ok else 'nao saiu (codigo %s)' % rc, nome, 'em %.1f min' % ((time.time() - t) / 60)); return ok

def lote(qs):
    if os.path.exists(PAUSA): diz('os robos ja estao pausados pelo senhor: nao mexo; tire a pausa e abra de novo'); return
    tinha = vivo()
    try:
        json.dump({'desde': int(time.time()), 'ate': time.time() + 3 * 3600, 'por': POR}, open(PAUSA, 'w', encoding='utf-8')); time.sleep(3); solta_a_placa(); time.sleep(3)
        for q in qs:
            try: desenha(q)
            except Exception as e: diz('pedido com defeito:', repr(e))
    finally:
        try:
            if json.load(open(PAUSA, encoding='utf-8')).get('por') == POR: os.remove(PAUSA)
        except OSError: pass
        if tinha and not vivo():
            diz('religando o Intelecto...'); cmd('wsl', '-d', 'Ubuntu', '--', 'pkill', '-f', PLANTAO)
            for _ in range(60):
                if vivo(): break
                time.sleep(3)
        diz('o Intelecto esta ligado:', vivo())

def main():
    tira(); instala(); falta = [q for q in TESTE if not os.path.exists(os.path.join(SAIDA, q['nome'] + '.png'))]
    if falta: lote(falta)
    diz('PRONTO. Avise o Claudinho. Com esta janela aberta ele pode pedir mais desenhos; feche quando quiser.')
    while True:
        for p in sorted(glob.glob(os.path.join(PEDIDOS, '*.json'))):
            try: qs = json.load(open(p, encoding='utf-8'))
            except Exception: continue   # ainda chegando
            os.replace(p, p + '.feito'); lote(qs if isinstance(qs, list) else [qs])
        time.sleep(5)

if __name__ == '__main__':
    try: main()
    except SystemExit as e: diz('PAROU:', e); raise
    except KeyboardInterrupt: pass
