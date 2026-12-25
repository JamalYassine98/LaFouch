# O OUVIDO DO WHISPER (um lugar só, para os estudos da entonação): a impressão do pedaço pelo ouvido já estudado (a média da fala + o
# último 0,6 s, onde mora a intenção) e o sinal que ele mesmo escreve no fim (?, ! ou .). E o aluno (a regressão) de sempre.
import numpy as np, torch
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from transformers import WhisperProcessor, WhisperForConditionalGeneration
torch.set_num_threads(2)
WP = WhisperProcessor.from_pretrained('openai/whisper-small'); WM = WhisperForConditionalGeneration.from_pretrained('openai/whisper-small').eval()
PLACA = torch.cuda.is_available()   # na placa a resposta é a mesma (medido 11/12: ouvir_placa.py), e mais rápida
if PLACA: WM = WM.half().to('cuda')


def whisper(a, lg):
    """(a impressão do pedaço pelo ouvido do Whisper: média + o último 0,6 s; o sinal que ele mesmo escreve no fim)"""
    f = WP(a, sampling_rate=16000, return_tensors='pt').input_features
    if PLACA: f = f.half().to('cuda')
    with torch.no_grad():
        h = WM.model.encoder(f).last_hidden_state[0].float().cpu().numpy()
        ids = WM.generate(f, language=lg, task='transcribe', max_new_tokens=40)
    n = max(int(len(a) / 16000 * 50), 2)   # o Whisper: 50 quadros por segundo (até 30 s)
    h = h[:n]; fim = h[-max(int(0.6 * 50), 1):]
    txt = WP.batch_decode(ids, skip_special_tokens=True)[0].strip()
    return np.concatenate([h.mean(0), fim.mean(0)]), (txt[-1:] if txt[-1:] in '?!.' else '.')


nova = lambda C: make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=5000, class_weight='balanced'))
