"""O ESTÚDIO: UMA FALA PRONTA, NA VOZ NOVA DO ROBÔ (dono 10/12 14:10–14:11: "implementamos e ela vai melhorando graças à escola"; "mal
espero ver isso no laboratório de testes"). Junta num pedido só o que em 10/12 foi feito peça por peça e aprovado pelo ouvido do dono
("literalmente um humano"; "os áudios estão muito bons"):
  1. O LOCUTOR grava: o Chatterbox multilíngue (MIT, na placa, grátis) diz a frase NO JEITO DO ÁUDIO-MODELO do robô
     (robos/<robô>/voz/<robô>-novo.wav — a fala de um paraguaio com o timbre dele, geracao/troca.py; a voz antiga não é apagada).
  2. O EDITOR corta a SOBRA: este gerador termina a frase e não para (segue fazendo som sem palavra até ser forçado a encerrar — o dono
     ouviu "um barulho estranho" do segundo 2 ao 5; medido: 0,3 a 2,6 s em todas as tomadas, pior nas frases curtas). A fala acaba na
     última palavra do TEXTO: depois de ela começar (a hora que o ouvido do Intelecto dá), a 1ª PAUSA DE VERDADE (0,20 s) é o fim; o que vem
     depois não é fala. (O silêncio curto do "t"/"p"/"k" dentro da palavra não é pausa — 10/12 14:17, o dono: cortava "cuaren|ta".)
  3. O DIRETOR confere as PALAVRAS (a própria Voz: o Ouvido escuta — sons.ouvir — e conferencia/dito.texto_ok dá a mesma nota de sempre): trocou
     palavra → grava de novo.
  4. Só a que passou vai ao ar: UMA fala (fala.wav), com o acabamento do perfil (pontas, volume, pico).
  3b. O INTELECTO confere a ENTONAÇÃO que a escola ensinou (24/12: intelecto/voz/aprendido.soou; só fala quando a matéria passou da trava dela): era
     pergunta e soou afirmação → grava de novo; se nenhuma tomada acertar o tom, vai a primeira com as palavras certas.
Uma tomada por vez — a 2ª só existe se a 1ª não passar (em 10/12, 10 de 12 passaram de primeira). Quando a escola ensinar mais ao
Intelecto (identidade, soar humano), eles entram no passo 3 e a escolha melhora sem mexer no resto.
Pedido: {"setor": "voz", "id": "...", "fala": {"frase": "…", "lingua": "es", "robo": "argus", "tentativas": 3, "semente": 1}}
  ("modelo": "x.wav" na pasta do pedido troca o áudio-modelo; "exagero" e "cfg" = os do Chatterbox. O ESTÚDIO É O ÚNICO GERADOR no jeito de
  um modelo (13/12: o chatterbox_fala, de venv próprio que nunca se instalou, e o estudo gera_no_jeito, o atalho, foram para work/obsoletos;
  falas ilimitadas = um pedido "fala" por frase))
Sai: fala.wav + resultado.json {escolhida, falas: [{arquivo, ok, nota_texto, ouviu, sobra_cortada_s, segundos}], segundos, estado}."""
import os, sys, json, time, shutil
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import cache, lugares   # o modelo na RAM (motor quente)
QUEDA_DB, PAUSA_S, FOLGA_S, APAGA_S = 35.0, 0.20, 0.08, 0.06   # silêncio = 35 dB abaixo do pico; PAUSA de verdade = 0,20 s seguidos (ver fim_da_fala)


def _modelo():
    # A VOZ GERA NA RAM E NO PROCESSADOR (dono 16/12 19:50: "o gerador de voz PODE usar RAM e processador, eu não ligo, até pq ele vai ficar
    # gerando sem parar e é uma só vez"): a placa de vídeo fica para o Intelecto maior. Medido no PC do dono (16/12): uma fala curta em
    # 16–25 s (na placa: 6–8 s), sem tocar na placa. Cada fala é gravada uma vez e mora no banco de falas.
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    return ChatterboxMultilingualTTS.from_pretrained(device='cpu')


def ultima_palavra(frase, ts):
    """a hora em que COMEÇA a última palavra do TEXTO, pelas horas que o ouvido deu ([(palavra, começo, fim)]). O ouvido pode escrever
    a sobra como palavras a mais: conta só as do texto (ele às vezes junta duas numa — por isso nunca passa do que ele ouviu)."""
    if not ts: return None
    import dito; n = len(dito._norm(frase)); return float(ts[min(n, len(ts)) - 1][1])   # as palavras como a conferência as conta (um lugar só)


def fim_da_fala(y, sr, comeco_ultima):
    """onde cortar (em segundos): depois de a última palavra COMEÇAR, a fala acaba na primeira PAUSA DE VERDADE (PAUSA_S seguidos de
    silêncio) — e uma folga. NÃO no primeiro silêncio (dono 10/12 14:17: o corte comia o fim da frase, "cuaren|ta"): o "t", o "p" e o
    "k" são 30–120 ms de silêncio DENTRO da palavra; a sobra do gerador vem depois de uma pausa de 0,3 s ou mais (medido nas 12 tomadas).
    E não a partir do FIM que o ouvido dá para a palavra: ele erra esse fim para menos (o "ta" ficava de fora) e para mais."""
    import numpy as np
    total = len(y) / sr
    if comeco_ultima is None or comeco_ultima >= total: return total
    passo = max(int(sr * 0.01), 1); jan = max(int(sr * 0.025), 1)
    E = np.array([np.sqrt(np.mean(np.square(y[i:i + jan]))) for i in range(0, max(len(y) - jan, 1), passo)]); dB = 20 * np.log10(E + 1e-6)
    mudo = dB <= dB.max() - QUEDA_DB; precisa = int(PAUSA_S * 100); seguidos = 0
    for k in range(int(comeco_ultima * 100), len(mudo)):
        seguidos = seguidos + 1 if mudo[k] else 0
        if seguidos >= precisa: return min((k - seguidos + 1) / 100 + FOLGA_S, total)
    return total   # não houve pausa depois da última palavra: não há sobra separada — não corta no escuro


def corta_sobra(arq, frase, ts):
    """corta o áudio onde a fala acaba, com a voz se apagando em APAGA_S. Volta os segundos cortados."""
    import numpy as np, soundfile as sf
    y, sr = sf.read(arq)
    if y.ndim > 1: y = y.mean(1)
    total = len(y) / sr; corte = fim_da_fala(y, sr, ultima_palavra(frase, ts))
    if total - corte < 0.05: return 0.0
    y = y[:int(corte * sr)].astype(np.float32); n = min(int(APAGA_S * sr), len(y))
    if n: y[-n:] *= np.linspace(1.0, 0.0, n, dtype=np.float32)
    sf.write(arq, y, sr); return round(total - corte, 2)


def roda(pedido, saida, base='.'):
    import torch, torchaudio as ta
    import sons, dito, prosodia
    d = pedido['fala']; os.makedirs(saida, exist_ok=True); t0 = time.time()
    frase, lg = d['frase'], d.get('lingua', 'es')
    modelo = os.path.join(base, d['modelo']) if d.get('modelo') else os.path.join(lugares.casa.robo_voz(d.get('robo', 'argus')), '%s-novo.wav' % d.get('robo', 'argus'))
    res = {'setor': 'voz', 'fala': d, 'falas': [], 'escolhida': None, 'selo': False}
    with cache.modelo('chatterbox-mtl', _modelo, troca=False) as m:   # na RAM, uma vez por motor; não vai à placa (troca=False)
        for k in range(int(d.get('tentativas', 3))):
            arq = 'tomada-%02d.wav' % (k + 1); cam = os.path.join(saida, arq); t = time.time(); f = {'arquivo': arq, 'ok': False, 'problemas': []}
            try:
                torch.manual_seed(int(d.get('semente', 1)) + k)
                w = m.generate(frase, language_id=lg, audio_prompt_path=modelo, exaggeration=float(d.get('exagero', 0.5)), cfg_weight=float(d.get('cfg', 0.5)))
                ta.save(cam, w.cpu() if hasattr(w, 'cpu') else w, m.sr); f['gerar_s'] = round(time.time() - t, 1)
                _, ouviu, _ = sons.ouvir(cam, lg); ts = list(sons._cache.get('ts') or [])
                n = len(dito._norm(frase)); so_texto = ' '.join(w_ for w_, _, _ in ts[:n]) if ts else ouviu   # sem as "palavras" da sobra
                f['ouviu'] = ouviu; f['nota_texto'] = round(max(dito.texto_ok(frase, ouviu), dito.texto_ok(frase, so_texto)), 2)
                f['sobra_cortada_s'] = corta_sobra(cam, frase, ts)
                prosodia.acabamento(cam)   # as pontas, o volume e o pico do perfil
                f['soou'] = sons.lingua_ouvida(cam)   # a REDE (11/12): pediu-se uma língua e a fala soou na outra → não vai ao ar, grava de novo
                f['ok'] = f['nota_texto'] >= dito.NOTA_TEXTO and f['soou'] == lg
                if f['nota_texto'] < dito.NOTA_TEXTO: f['problemas'].append('palavras: ouviu "%s"' % ouviu)
                if f['soou'] != lg: f['problemas'].append('língua: pedi %s e soou %s' % (lg, f['soou']))
            except Exception as e: f['problemas'].append('não gravou: %s: %s' % (type(e).__name__, e))
            f['segundos'] = round(time.time() - t, 1); res['falas'].append(f)
            if f['ok']:
                try: import aprendido; tom = aprendido.soou(cam, frase, lg)
                except Exception as e: tom = None; f['tom'] = 'não julgou: %s: %s' % (type(e).__name__, str(e)[:120])
                if tom: f['tom'] = 'soou %s; a frase pede %s' % tom
                if not tom or tom[0] == tom[1]: res['escolhida'] = arq; break
                res['escolhida'] = res['escolhida'] or arq   # as palavras estão certas, o tom não: guarda esta e tenta outra
    if res['escolhida']: shutil.copyfile(os.path.join(saida, res['escolhida']), os.path.join(saida, 'fala.wav'))
    res['estado'] = 'FALA PRONTA' if res['escolhida'] else 'SEM FALA BOA'; res['segundos'] = round(time.time() - t0, 1); res['minutos'] = round((time.time() - t0) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
