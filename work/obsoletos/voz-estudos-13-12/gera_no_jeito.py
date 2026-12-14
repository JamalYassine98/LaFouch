# O GERADOR · FALAS ILIMITADAS NO PC, NO JEITO DE UM MODELO (dono 10/12 13:50: "você me deu uma voz nova que é do Argus… eu AMEI o
# resultado, agora só precisamos de uma forma de gerar falas ilimitadas"). As falas novas do Argus (a fala de um paraguaio com o timbre
# dele, geracao/troca.py) viram o ÁUDIO-MODELO; o Chatterbox multilíngue (MIT, roda na placa, grátis) diz QUALQUER frase no jeito do
# modelo, em várias tomadas — a régua escolhe e o dono julga. É a mesma peça de geracao/chatterbox_fala.py, rodada como estudo no python
# das vozes (o venv próprio dela nunca terminou de se instalar no PC: o pkuseg, do chinês, não se monta no Windows).
#   python3 gera_no_jeito.py <pedido.json dentro da escola>
#   pedido = {"modelo": "argus-ilimitado/argus-novo-modelo.wav", "lingua": "es", "tomadas": 3, "semente": 11, "exagero": 0.5, "cfg": 0.5,
#             "saida": "argus-ilimitado/t1", "frases": ["…", "…"]}        (caminhos relativos à escola)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, json, time
P = json.load(open(casa.pc_escola(sys.argv[1]), encoding='utf-8'))
saida = casa.pc_escola(P['saida']); os.makedirs(saida, exist_ok=True)
import torch
try:
    import chatterbox; print('chatterbox', getattr(chatterbox, '__version__', '?'), 'em', os.path.dirname(chatterbox.__file__), flush=True)
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
except Exception as e:
    print('NÃO DEU: o Chatterbox multilíngue não abre neste python: %s: %s' % (type(e).__name__, e), flush=True); sys.exit(2)
import torchaudio as ta
t0 = time.time(); m = ChatterboxMultilingualTTS.from_pretrained(device='cuda' if torch.cuda.is_available() else 'cpu')
print('modelo carregado em %.0f s (%s)' % (time.time() - t0, 'placa' if torch.cuda.is_available() else 'CPU'), flush=True)
R = []
for i, frase in enumerate(P['frases'], 1):
    for k in range(int(P.get('tomadas', 3))):
        arq = 'f%02d-t%d.wav' % (i, k + 1); torch.manual_seed(int(P.get('semente', 1)) + k); t = time.time()
        try:
            w = m.generate(frase, language_id=P.get('lingua', 'es'), audio_prompt_path=casa.pc_escola(P['modelo']),
                           exaggeration=float(P.get('exagero', 0.5)), cfg_weight=float(P.get('cfg', 0.5)))
            ta.save(os.path.join(saida, arq), w.cpu() if hasattr(w, 'cpu') else w, m.sr)
            R.append({'arquivo': arq, 'frase': frase, 'segundos': round(time.time() - t, 1)}); print('ok %s (%.1f s) %s' % (arq, time.time() - t, frase), flush=True)
        except Exception as e: print('não gerou %s: %s: %s' % (arq, type(e).__name__, e), flush=True)
json.dump(R, open(os.path.join(saida, 'indice.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('PRONTO %d falas em %s' % (len(R), saida), flush=True)
