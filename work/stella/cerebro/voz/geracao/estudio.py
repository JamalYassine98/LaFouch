"""O ESTÚDIO: uma frase vira som, na voz do robô.

    a frase → o áudio-modelo do robô → grava a frase inteira no jeito dele → corta a sobra → o acabamento
    → ◇ está boa? (as palavras, a língua e o tom) não: grava outra, até acabarem as tentativas → fala.wav

O gerador é o Chatterbox, na memória e no processador do PC: a placa de vídeo é do Intelecto.
Pedido: {"fala": {"frase": "…", "lingua": "es", "robo": "argus", "tentativas": 3, "semente": 1}}; se quiser, "modelo": "x.wav" (outro áudio-modelo, na pasta do pedido),
"exagero" (quanta expressão) e "cfg" (quanto seguir o modelo)"""
import json, os, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import cache, lugares

QUEDA_DB, PAUSA_S, FOLGA_S, APAGA_S = 35.0, 0.20, 0.08, 0.06        # silêncio = 35 dB abaixo do pico · a pausa de verdade · a folga depois da fala · o tempo em que a voz se apaga
PONTAS_MS = (35, 75)                                                # o respiro antes e depois
LUFS, PICO = -19.0, 0.5                                             # o volume, e o pico sem estouro


def pedido(p, saida, base): return grava(p['fala'], saida, base)


def grava(d, saida, base='.'):
    """UMA FALA (d = o que o pedido diz dela) → o que se ouviu em cada tentativa, e a escolhida"""
    t0 = time.time(); falas, escolhida = tomadas(d, audio_modelo(d, base), saida)
    return entrega({'fala': d, 'falas': falas, 'escolhida': escolhida}, saida, t0)


def audio_modelo(d, base):
    """gente de verdade falando, com o timbre do robô por cima: o da pasta dele, ou o que o pedido trouxe"""
    robo = d.get('robo', 'argus')
    return os.path.join(base, d['modelo']) if d.get('modelo') else os.path.join(lugares.casa.robo_voz(robo), '%s-novo.wav' % robo)


def tomadas(d, modelo, saida):
    """GRAVA ATÉ PASSAR, uma de cada vez. As palavras certas e o tom não: guarda a primeira assim, e tenta outra → (o que se ouviu em cada uma, a escolhida ou None)"""
    frase, lingua, falas, escolhida = d['frase'], d.get('lingua', 'es'), [], None
    with cache.modelo('chatterbox-mtl', _chatterbox, troca=False) as m:
        for k in range(int(d.get('tentativas', 3))):
            arq = 'tomada-%02d.wav' % (k + 1); cam = os.path.join(saida, arq); t = time.time(); f = {'arquivo': arq, 'ok': False, 'problemas': []}; falas.append(f)
            try: locutor(m, d, modelo, k, cam); f['gerar_s'] = round(time.time() - t, 1); _depois_de_gravar(f, cam, frase, lingua)
            except Exception as e: f['problemas'].append('não gravou: %s: %s' % (type(e).__name__, e))
            f['segundos'] = round(time.time() - t, 1)
            if not f['ok']: continue
            escolhida = escolhida or arq
            if tom_certo(f, cam, frase, lingua): escolhida = arq; break
    return falas, escolhida


def _chatterbox():
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    return ChatterboxMultilingualTTS.from_pretrained(device='cpu')


def locutor(m, d, modelo, k, cam):
    """GRAVA A FRASE INTEIRA, no jeito do áudio-modelo. Cada tentativa (k) é outro sorteio: sai diferente"""
    import torch, torchaudio as ta
    torch.manual_seed(int(d.get('semente', 1)) + k)
    w = m.generate(d['frase'], language_id=d.get('lingua', 'es'), audio_prompt_path=modelo, exaggeration=float(d.get('exagero', 0.5)), cfg_weight=float(d.get('cfg', 0.5)))
    ta.save(cam, w.cpu() if hasattr(w, 'cpu') else w, m.sr)


def _depois_de_gravar(f, cam, frase, lingua):
    """o ouvido escuta, a sobra sai, o acabamento entra, e os juízes dizem. f = a ficha desta gravação"""
    import dito, sons
    _, f['ouviu'], _ = sons.ouvir(cam, lingua); ts = sons.horas()
    so_texto = ' '.join(w for w, _, _ in ts[:len(dito._norm(frase))]) if ts else f['ouviu']        # sem as "palavras" que o ouvido escreve na sobra
    f['nota_texto'] = round(max(dito.texto_ok(frase, f['ouviu']), dito.texto_ok(frase, so_texto)), 2)
    f['sobra_cortada_s'] = corta_sobra(cam, frase, ts); acabamento(cam); juizes(f, cam, lingua)


# ── a sobra: o gerador termina a frase e segue fazendo som sem palavra ──────────────────────────────────

def corta_sobra(arq, frase, ts):
    """corta onde a fala acaba, com a voz se apagando → os segundos que saíram. ts = [(palavra, começo, fim)], as horas que o ouvido deu"""
    import numpy as np, soundfile as sf
    y, sr = sf.read(arq); y = y.mean(1) if y.ndim > 1 else y
    total = len(y) / sr; corte = fim_da_fala(y, sr, ultima_palavra(frase, ts))
    if total - corte < 0.05: return 0.0
    y = y[:int(corte * sr)].astype(np.float32); n = min(int(APAGA_S * sr), len(y))
    if n: y[-n:] *= np.linspace(1.0, 0.0, n, dtype=np.float32)
    sf.write(arq, y, sr); return round(total - corte, 2)


def ultima_palavra(frase, ts):
    """a hora em que COMEÇA a última palavra da frase (a do fim, o ouvido erra). Conta só as da frase, e nunca além das que ele ouviu: ele às vezes junta duas numa, ou escreve a
    sobra como palavras. Sem as horas: None"""
    if not ts: return None
    import dito; return float(ts[min(len(dito._norm(frase)), len(ts)) - 1][1])


def fim_da_fala(y, sr, comeco_ultima):
    """onde cortar, em segundos: a primeira PAUSA DE VERDADE depois de a última palavra começar, e uma folga. O silêncio curto de um "t", "p" ou "k" não é pausa. Não houve pausa: não
    corta no escuro"""
    import numpy as np
    total = len(y) / sr
    if comeco_ultima is None or comeco_ultima >= total: return total
    passo = max(int(sr * 0.01), 1); jan = max(int(sr * 0.025), 1)
    E = np.array([np.sqrt(np.mean(np.square(y[i:i + jan]))) for i in range(0, max(len(y) - jan, 1), passo)]); dB = 20 * np.log10(E + 1e-6)
    mudo = dB <= dB.max() - QUEDA_DB; precisa = int(PAUSA_S * 100); seguidos = 0
    for k in range(int(comeco_ultima * 100), len(mudo)):
        seguidos = seguidos + 1 if mudo[k] else 0
        if seguidos >= precisa: return min((k - seguidos + 1) / 100 + FOLGA_S, total)
    return total


# ── o acabamento: as pontas e o volume, iguais em todas as falas ───────────────────────────────────────

def acabamento(arq):
    """apara as pontas; depois compressor, volume e limitador: mede e acerta, até quatro vezes. Falhou: o erro não se esconde"""
    import numpy as np, soundfile as sf
    y, sr = sf.read(arq); y = y.mean(1) if y.ndim > 1 else y
    fala = np.where(np.abs(y) > 0.02 * np.max(np.abs(y)))[0]
    if len(fala): y = y[max(0, fala[0] - int(sr * PONTAS_MS[0] / 1000)):fala[-1] + int(sr * PONTAS_MS[1] / 1000)]
    sf.write(arq, y.astype(np.float32), sr); ff, tmp, ganho = _ffmpeg(), arq[:-4] + '_ac.wav', 0.0
    for _ in range(4):
        filtro = 'acompressor=threshold=-24dB:ratio=3:attack=5:release=80,volume=%.2fdB,alimiter=limit=%.2f:level=0' % (ganho, PICO)        # level=0: sem ele, o limitador sobe a saída até o máximo, e estoura
        r = subprocess.run([ff, '-loglevel', 'error', '-y', '-i', arq, '-af', filtro, '-ar', str(sr), tmp], capture_output=True)
        if r.returncode != 0: raise RuntimeError('acabamento (ffmpeg %s) falhou: %s' % (ff, r.stderr.decode('utf-8', 'replace')[-400:]))
        m = subprocess.run([ff, '-i', tmp, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True)
        L = float(m.stderr.decode('utf-8', 'replace').rsplit('I:', 1)[1].split('LUFS')[0])
        if abs(L - LUFS) < 0.3: break
        ganho += LUFS - L
    os.replace(tmp, arq)


def _ffmpeg():
    """a ferramenta de som: a da casa, que se instala uma vez; não deu, a da máquina"""
    try: lugares.biblioteca('imageio_ffmpeg', 'imageio-ffmpeg')
    except Exception: pass
    try: import ffmpeg; return ffmpeg.ffmpeg()
    except Exception: return 'ffmpeg'


# ── ◇ está boa? ──────────────────────────────────────────────────────────────────────────────

def juizes(f, cam, lingua):
    """AS PALAVRAS E A LÍNGUA: pediu uma língua e soou a outra, não vai ao ar"""
    import dito, sons
    f['soou'] = sons.lingua_ouvida(cam); f['ok'] = f['nota_texto'] >= dito.NOTA_TEXTO and f['soou'] == lingua
    if f['nota_texto'] < dito.NOTA_TEXTO: f['problemas'].append('palavras: ouviu "%s"' % f['ouviu'])
    if f['soou'] != lingua: f['problemas'].append('língua: pedi %s e soou %s' % (lingua, f['soou']))


def tom_certo(f, cam, frase, lingua):
    """O TOM: era pergunta, e soou afirmação? Quem não tem certeza não reprova, e o juiz que falha também não"""
    try: import o_tom; tom = o_tom.soou(cam, frase, lingua)
    except Exception as e: tom = None; f['tom'] = 'não julgou: %s: %s' % (type(e).__name__, str(e)[:120])
    if tom: f['tom'] = 'soou %s; a frase pede %s' % tom
    return not tom or tom[0] == tom[1]


def entrega(r, saida, t0):
    """o som da escolhida vira fala.wav; nenhuma serviu, quem pediu fica sabendo"""
    if r['escolhida']: shutil.copyfile(os.path.join(saida, r['escolhida']), os.path.join(saida, 'fala.wav'))
    return dict(r, estado='FALA PRONTA' if r['escolhida'] else 'SEM FALA BOA', segundos=round(time.time() - t0, 1))
