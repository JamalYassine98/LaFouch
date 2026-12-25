# A MAO DE DESENHISTA DA STELLA no PC (24/12 01:04 "claro que pode"): Qwen-Image-Edit 2511 pelo stable-diffusion.cpp. So biblioteca do Python.
#   sem nada            baixa e confere o programa e os modelos (DESENHAR.bat)
#   <pedido.json>       desenha: e um pedido 'estuda' como os outros (central/estuda.py: a fila da placa, a tela, o registro, o parar). Pega a VEZ
#                       (escola/aula_ao_vivo.a_vez: a folha espera entre uma aula e outra), tira o Intelecto da placa e o liga de novo antes de soltar a vez.
#                       O pedido: [{nome, base (caminho no projeto), texto, semente, angulos?, rapido?}]. O que sai: Claude outputs\desenho\saida.
# A janela que ficava aberta esperando pedido saiu (work/obsoletos/desenho-pela-janela-ate-24-12): pausava os robos todos e dependia do dono abrir.
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereco de tudo
import glob, hashlib, json, os, re, shutil, subprocess, time, urllib.request, zipfile
CASA = casa.pc_ferramenta('desenho'); PROG = os.path.join(CASA, 'programa'); MOD = os.path.join(CASA, 'modelos'); SAIDA = r'D:\LaFouch\Stella\Claude outputs\desenho\saida'
for p in (PROG, MOD, SAIDA): os.makedirs(p, exist_ok=True)
REG = open(os.path.join(SAIDA, 'registro.txt'), 'a', encoding='utf-8')
H = 'https://huggingface.co/'
MODELOS = {   # arquivo: (endereco, tamanho em GB, a conta que prova que chegou inteiro)
    'qwen-image-edit-2511-Q4_K_M.gguf': (H + 'unsloth/Qwen-Image-Edit-2511-GGUF/resolve/main/qwen-image-edit-2511-Q4_K_M.gguf', 12.84, '07951f61941a81e236cbd4a9b6f250d49626b3ba518f260135bf2e01a87cf1c8'),
    'Qwen2.5-VL-7B-Instruct.Q4_K_M.gguf': (H + 'mradermacher/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/Qwen2.5-VL-7B-Instruct.Q4_K_M.gguf', 4.68, '0f00a930ba3108b6861ddadf74d8ebbd82e257c63eba728e62c3e8970f5eed94'),
    'Qwen2.5-VL-7B-Instruct.mmproj-Q8_0.gguf': (H + 'mradermacher/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/Qwen2.5-VL-7B-Instruct.mmproj-Q8_0.gguf', .85, '2185ca0adf339f96845318c7b666f5d242f86bbace5657a89cb834785d0cea57'),
    'qwen_image_vae.safetensors': (H + 'Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/vae/qwen_image_vae.safetensors', .25, 'a70580f0213e67967ee9c95f05bb400e8fb08307e017a924bf3441223e023d1f'),
    'rapido.safetensors': (H + 'lightx2v/Qwen-Image-Edit-2511-Lightning/resolve/main/Qwen-Image-Edit-2511-Lightning-8steps-V1.0-bf16.safetensors', .85, 'a9e81a58a78f260f67b337a6f615e8fa4cd3bc79847c77b7d61a581b789b1ba8'),
    'angulos.safetensors': (H + 'fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA/resolve/main/qwen-image-edit-2511-multiple-angles-lora.safetensors', .3, '42426ded4e25fd22879d9e198b857556445ef4ca56e8da3246d0345155bb6765')}

def diz(*a):
    t = time.strftime('%d/%m %H:%M:%S ') + ' '.join(str(x) for x in a); print(' ' + t, flush=True); REG.write(t + '\n'); REG.flush()

def cmd(*a):
    try: return (subprocess.run(a, capture_output=True, timeout=60).stdout or b'').decode('utf-8', 'replace').strip()
    except Exception as e: return 'falhou: %r' % e

def livre():
    try: return int(cmd('nvidia-smi', '--query-gpu=memory.free', '--format=csv,noheader,nounits').splitlines()[0])
    except Exception: return -1

# ---------- baixar e conferir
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

# ---------- desenhar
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
    for b in base: c = os.path.join(SAIDA, 'base-' + os.path.basename(b)); shutil.copyfile(os.path.join(casa.raiz(), b), c); a += ['-r', c]
    diz('desenhando', nome, '| livre na placa:', livre(), 'MiB'); t = time.time(); fim = []
    p = subprocess.Popen(a, cwd=os.path.dirname(exe()), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    for b in p.stdout:
        l = b.decode('utf-8', 'replace').rstrip()
        if l: print('   ' + l[-150:], flush=True); fim = (fim + [l[-300:]])[-40:]
    rc = p.wait(); ok = rc == 0 and os.path.exists(os.path.join(SAIDA, nome + '.png'))
    if not ok: REG.write('\n'.join('   ' + l for l in fim) + '\n')
    diz('pronto' if ok else 'nao saiu (codigo %s)' % rc, nome, 'em %.1f min' % ((time.time() - t) / 60)); return ok

def lote(qs):
    sys.path[:0] = [casa.escola(), casa.cerebro()]; import aula_ao_vivo; from intelecto import maior
    with aula_ao_vivo.a_vez(log=diz):
        solta_a_placa(); time.sleep(3); certos = []
        try: certos = [q['nome'] for q in qs if desenha(q)]
        finally:   # o Intelecto de pe antes de soltar a vez: quem espera (a folha, a conversa) acha o mesmo de sempre
            maior.liga(); fim = time.time() + 240
            while not vivo() and time.time() < fim: time.sleep(2)
            diz('o Intelecto esta ligado:', vivo())
    return len(certos) == len(qs)


if __name__ == '__main__':
    if len(sys.argv) < 2: instala(); diz('tudo baixado e conferido')
    else: sys.exit(0 if lote(json.load(open(os.path.join(casa.raiz(), sys.argv[1]), encoding='utf-8'))) else 1)
