"""Segue a Stella num vídeo e guarda a silhueta dela em cada quadro (SAM 2.1, na placa do PC).
Uso, no PC: <python do see-through> segue.py tv   → escreve silhueta-tv.npz ao lado deste arquivo."""
import sys, os, json, pathlib, time, subprocess, faulthandler
AQUI = pathlib.Path(__file__).resolve().parent
if len(sys.argv) < 3:   # quem chama: tenta o modelo grande e, se ele cair, o menor; tudo o que cada um disser fica em segue.log
    with open(AQUI / 'segue.log', 'w', encoding='utf-8') as g:
        for m in ('large', 'small'):
            g.write('=== %s ===\n' % m); g.flush()
            r = subprocess.run([sys.executable, '-u', __file__, sys.argv[1], m], stdout=g, stderr=subprocess.STDOUT, env={**os.environ, 'HF_DEACTIVATE_ASYNC_LOAD': '1', 'HF_HUB_DISABLE_PROGRESS_BARS': '1', 'PYTHONUTF8': '1'})
            g.write('saida %s\n' % r.returncode); g.flush()
            if r.returncode == 0: break
    print((AQUI / 'segue.log').read_text(encoding='utf-8')[-3000:]); sys.exit(r.returncode)
faulthandler.enable()
import numpy as np, cv2, torch
from transformers import Sam2VideoModel, Sam2VideoProcessor
from transformers.models.sam2 import modeling_sam2 as _a
from transformers.models.sam2_video import modeling_sam2_video as _b
for _m in (_a, _b):   # o transformers 5.0.0 do PC chama a mesma coisa por dois nomes
    _V = getattr(_m, 'Sam2VisionEncoderOutput', None) or getattr(_m, 'Sam2VideoVisionEncoderOutput', None)
    if _V and not hasattr(_V, 'fpn_position_embeddings'): _V.fpn_position_embeddings = property(lambda o: o.fpn_position_encoding)
nome = sys.argv[1]; pontos = json.loads((AQUI / 'pontos.json').read_text(encoding='utf-8'))[nome]
v = cv2.VideoCapture(str(AQUI.parent / 'desenhos' / 'cenas' / (nome + '.mp4'))); F = []
while True:
    ok, f = v.read()
    if not ok: break
    F.append(f[..., ::-1].copy())
h, w = F[0].shape[:2]
# o corte seco: a cena se divide onde o desenho muda de repente
d = np.array([0] + [float(cv2.absdiff(a[::4, ::4], b[::4, ::4]).mean()) for a, b in zip(F, F[1:])])
cortes = [0] + [int(c) for c in pontos.get('cortes', [])] + [len(F)]
print('quadros', len(F), 'maiores mudancas', sorted(((round(x, 1), i) for i, x in enumerate(d)), reverse=True)[:4], flush=True)
apar = 'cuda' if torch.cuda.is_available() else 'cpu'; tipo = torch.bfloat16 if apar == 'cuda' else torch.float32
print('aparelho', apar, 'livre MB', [round(x / 1e6) for x in torch.cuda.mem_get_info()] if apar == 'cuda' else '', flush=True)
M = 'facebook/sam2.1-hiera-' + sys.argv[2]
modelo = Sam2VideoModel.from_pretrained(M, dtype=tipo).to(apar).eval(); proc = Sam2VideoProcessor.from_pretrained(M)
S = np.zeros((len(F), h, w), np.uint8); t = time.time()
with torch.inference_mode():
    for a, b in zip(cortes, cortes[1:]):
        P = {int(k) - a: p for k, p in pontos['quadros'].items() if a <= int(k) < b}
        if not P: continue
        s = proc.init_video_session(video=F[a:b], inference_device=apar, processing_device='cpu', video_storage_device='cpu', dtype=tipo)
        for q, p in sorted(P.items()):
            proc.add_inputs_to_inference_session(inference_session=s, frame_idx=q, obj_ids=1, input_points=[[p['ela'] + p['nao']]], input_labels=[[[1] * len(p['ela']) + [0] * len(p['nao'])]])
            modelo(inference_session=s, frame_idx=q)
        for tras in (True, False):
            for o in modelo.propagate_in_video_iterator(s, start_frame_idx=min(P), reverse=tras):
                m = proc.post_process_masks([o.pred_masks], original_sizes=[[h, w]], binarize=False)[0]
                S[a + o.frame_idx] = (torch.sigmoid(m.float()).squeeze().cpu().numpy() * 255).astype(np.uint8)
np.savez_compressed(AQUI / ('silhueta-%s.npz' % nome), s=S)
print('pronto em', round(time.time() - t), 's · quadros com ela:', int((S.reshape(len(S), -1).max(1) > 127).sum()), flush=True)
