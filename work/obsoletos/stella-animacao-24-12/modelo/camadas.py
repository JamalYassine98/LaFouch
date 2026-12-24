"""As CAMADAS de cada um dos 8 lados aprovados, com o que fica escondido pintado (o tronco atras do cabelo, a coxa sob a saia): See-through (Apache 2.0) na placa do PC do dono.
No PC: <python do see-through> camadas.py [lado ...]   -> camadas/<lado>/<camada>.png, no mesmo lugar do desenho (quadro 1024: o desenho comeca em x 212, y 12), e camadas.log
Nao mexe no Intelecto. O 4 bits quebra nesta placa: usa a troca de blocos (blockswap), que nao compacta."""
import sys, os, pathlib, subprocess, time
A = pathlib.Path(__file__).resolve().parent; S = A / 'camadas'; FERR = r'D:\LaFouch\Stella\ferramentas\pecas\see-through'
if '--dentro' not in sys.argv:   # quem chama: tenta grande e, se a memoria nao der, menor
    with open(A / 'camadas.log', 'w', encoding='utf-8') as g:
        for r in ('1024', '896', '768'):
            g.write('=== %s ===\n' % r); g.flush(); c = subprocess.run([sys.executable, '-u', __file__, '--dentro', r] + sys.argv[1:], stdout=g, stderr=subprocess.STDOUT, cwd=FERR, env={**os.environ, 'HF_HOME': r'D:\huggingface', 'PYTHONUTF8': '1', 'HF_HUB_DISABLE_PROGRESS_BARS': '1', 'HF_HUB_DISABLE_SYMLINKS_WARNING': '1', 'TQDM_MININTERVAL': '20'}).returncode
            g.write('saida %s\n' % c); g.flush()
            if c == 0: break
    print((A / 'camadas.log').read_text(encoding='utf-8')[-1500:]); sys.exit(c)
import faulthandler; faulthandler.enable(); import torch, numpy as np; from PIL import Image
i = sys.argv.index('--dentro'); RES = int(sys.argv[i + 1]); so = sys.argv[i + 2:]
livre, tudo = torch.cuda.mem_get_info(); print('livre na placa: %d de %d MiB' % (livre >> 20, tudo >> 20), flush=True); torch.cuda.set_per_process_memory_fraction(max(.3, (livre - 500 * 2 ** 20) / tudo)); x = torch.ones(8, 8, device='cuda', dtype=torch.bfloat16); (x @ x).sum().item()
sys.path[:0] = [FERR, os.path.join(FERR, 'common'), os.path.join(FERR, 'inference', 'scripts')]
import inference_psd_blockswap as B
R = 'layerdifforg/seethroughv0.0.2_layerdiff3d'; p = B.KDiffusionStableDiffusionXLPipelineBlockSwap.from_pretrained(R, trans_vae=B.TransparentVAE.from_pretrained(R, subfolder='trans_vae'), unet=B.UNetFrameConditionModel.from_pretrained(R, subfolder='unet'), scheduler=None); p.enable_blockswap(device='cuda'); p.cache_tag_embeds()
V = np.load(A / 'lados.npz'); (S / 'entrada').mkdir(parents=True, exist_ok=True)
for n in V.files:
    if so and n not in so or (S / n / 'pronto').exists(): continue
    t = time.time(); q = np.zeros((1024, 1024, 4), np.uint8); q[12:1012, 212:812] = V[n][..., [2, 1, 0, 3]]; f = S / 'entrada' / (n + '.png'); Image.fromarray(q).save(f)
    B.run_layerdiff(p, str(f), str(S), 42, 30, RES); (S / n / 'pronto').write_text(str(RES)); torch.cuda.empty_cache(); print('%s pronto em %.0f s' % (n, time.time() - t), flush=True)
