"""A FALA ANIMADA (esboço work/esbocos/animacao, dono 06/12 11:45–11:49 — camada 2 das animações "infinitas"): o retrato do robô fala o
ÁUDIO da resposta — boca e cabeça nascidas da voz — pelo ditto-talkinghead (antgroup, Apache-2.0, sobre o LivePortrait), no caminho
PyTorch, na placa do PC do dono. Grátis. Mede junto o que só o PC responde: segundos de geração por segundo de vídeo e a memória de
vídeo no pico (a placa inteira, amostrada pelo nvidia-smi: o ditto usa torch E onnxruntime).
LICENÇA (06/12): código e pesos do ditto Apache-2.0; os dois detectores auxiliares (det_10g, 2d106det) são do InsightFace = só pesquisa.
Antes de chegar à loja, o detector troca pelo MediaPipe (Apache-2.0) — o mesmo que já vale para o LivePortrait do gesto.
Roda com o python do venv do ditto (casa.pc_ferramenta('gesto', 'ditto-talkinghead')). Uso: fala.py retrato.jpg fala.wav saida.mp4"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, json, math, time, threading, subprocess
DITTO = os.environ.get('ARGUS_DITTO') or casa.pc_ferramenta('gesto', 'ditto-talkinghead')


def vram_mb():
    try:
        r = subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=10)
        return int(r.stdout.split()[0])
    except Exception: return None


def fala(retrato, audio, saida):
    sys.path.insert(0, DITTO); os.chdir(DITTO)
    import librosa, numpy as np
    from stream_pipeline_offline import StreamSDK
    import imageio_ffmpeg
    base = vram_mb() or 0; pico = [base]; vivo = [True]
    def mede():
        while vivo[0]:
            v = vram_mb()
            if v: pico[0] = max(pico[0], v)
            time.sleep(0.2)
    threading.Thread(target=mede, daemon=True).start()
    t0 = time.time()
    sdk = StreamSDK(os.path.join(DITTO, 'checkpoints', 'ditto_cfg', 'v0.4_hubert_cfg_pytorch.pkl'), os.path.join(DITTO, 'checkpoints', 'ditto_pytorch'))
    t_carga = time.time() - t0; t1 = time.time()
    tmp = saida[:-4] + '_mudo.mp4'
    sdk.setup(retrato, tmp)
    y, _ = librosa.load(audio, sr=16000); n = math.ceil(len(y) / 16000 * 25)
    sdk.setup_Nd(N_d=n, fade_in=-1, fade_out=-1, ctrl_info={})
    sdk.audio2motion_queue.put(sdk.wav2feat.wav2feat(y)); sdk.close()
    t_gera = time.time() - t1; vivo[0] = False
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-loglevel', 'error', '-y', '-i', sdk.tmp_output_path, '-i', audio, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', saida], check=True)
    seg = len(y) / 16000
    return {'video': saida, 'segundos_video': round(seg, 2), 'quadros': n, 'carga_s': round(t_carga, 1), 'geracao_s': round(t_gera, 1),
            'geracao_por_s_video': round(t_gera / seg, 2), 'vram_pico_mb': pico[0], 'vram_antes_mb': base,
            'vram_torch_pico_mb': round(__import__('torch').cuda.max_memory_allocated() / 2 ** 20)}


if __name__ == '__main__':
    print(json.dumps(fala(*[os.path.abspath(a) for a in sys.argv[1:4]]), ensure_ascii=False))
