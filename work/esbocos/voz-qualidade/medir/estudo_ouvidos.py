# ENTONAÇÃO · PRÁTICA OU OUVIDO? (dono 07/12 noite: "ela está aprendendo com os erros?" → "concordo com as duas coisas")
# Mesmo com mais exemplos a nota de cada pedaço parou em ~70%. Duas causas possíveis, testadas no MESMO gabarito e na MESMA prova
# (cada grupo/frase tirado do estudo; cada língua com o seu professor):
#   0 · HOJE: a melodia no lugar certo (46 números escolhidos por mim).
#   1 · O CADERNO DE ERROS: o que ela errou na 1ª rodada passa a valer 3× no estudo (a criança refaz o exercício que errou).
#   2 · UM OUVIDO JÁ ESTUDADO: o Whisper (centenas de milhares de horas de fala; ele escreve "?" sozinho quando ouve uma pergunta) —
#       a impressão do pedaço pelo ouvido dele (a média da fala + o FIM da fala, onde mora a intenção), como no sotaque.
#   3 · os dois ouvidos juntos.
#   E o Whisper "sem estudo": o que ele mesmo escreve no fim do pedaço (?, ! ou .) — o ouvido dele sem a escola.
#   python3 estudo_ouvidos.py
import numpy as np, torch, collections
import estuda_gabarito as eg
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from transformers import WhisperProcessor, WhisperForConditionalGeneration
torch.set_num_threads(2)
WP = WhisperProcessor.from_pretrained('openai/whisper-small'); WM = WhisperForConditionalGeneration.from_pretrained('openai/whisper-small').eval()


def whisper(a, lg):
    """(a impressão do pedaço pelo ouvido do Whisper: média + o último 0,6 s; o sinal que ele mesmo escreve no fim)"""
    f = WP(a, sampling_rate=16000, return_tensors='pt').input_features
    with torch.no_grad():
        h = WM.model.encoder(f).last_hidden_state[0].numpy()
        ids = WM.generate(f, language=lg, task='transcribe', max_new_tokens=40)
    n = max(int(len(a) / 16000 * 50), 2)   # o Whisper: 50 quadros por segundo (até 30 s)
    h = h[:n]; fim = h[-max(int(0.6 * 50), 1):]
    txt = WP.batch_decode(ids, skip_special_tokens=True)[0].strip()
    return np.concatenate([h.mean(0), fim.mean(0)]), (txt[-1:] if txt[-1:] in '?!.' else '.')


W, S = [], []
for a, lg in zip(eg.A, eg.LG):
    w, s = whisper(a, lg); W.append(w); S.append(s)
W = np.array(W); print('o ouvido do Whisper ouviu %d pedaços' % len(W), flush=True)
nova = lambda C: make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=5000, class_weight='balanced'))


def prova(X, peso=None, C=0.05):
    """(acertos por língua, erros) — cada grupo tirado do estudo"""
    ok = collections.Counter(); n = collections.Counter(); erros = set()
    for lg in sorted(set(eg.LG)):
        s = eg.LG == lg
        for g in sorted(set(eg.Q[s])):
            te = s & (eg.Q == g); tr = s & (eg.Q != g)
            if len(set(eg.Y[tr])) < 2: continue
            clf = nova(C).fit(X[tr], eg.Y[tr], logisticregression__sample_weight=None if peso is None else peso[tr])
            for i, k in zip(np.where(te)[0], clf.predict(X[te])):
                ok[lg] += k == eg.Y[i]; n[lg] += 1
                if k != eg.Y[i]: erros.add(i)
    return {lg: (ok[lg], n[lg]) for lg in n}, erros


def mostra(nome, r): print('%-44s %s' % (nome, ' · '.join('%s %d de %d (%.0f%%)' % (lg, a, b, 100 * a / b) for lg, (a, b) in sorted(r.items()))), flush=True)


r0, e0 = prova(eg.X); mostra('0 · hoje (a melodia, 46 números)', r0)
peso = np.ones(len(eg.Y)); peso[list(e0)] = 3.0
r1, _ = prova(eg.X, peso); mostra('1 · + o caderno de erros (o errado vale 3×)', r1)
r2, e2 = prova(W, C=0.01); mostra('2 · o ouvido do Whisper', r2)
r3, _ = prova(np.hstack([eg.X, W]), C=0.01); mostra('3 · os dois ouvidos juntos', r3)
peso2 = np.ones(len(eg.Y)); peso2[list(e2)] = 3.0
r4, _ = prova(np.hstack([eg.X, W]), peso2, C=0.01); mostra('4 · os dois ouvidos + o caderno de erros', r4)
T = {'.': 0, '?': 1, '!': 2}
for lg in sorted(set(eg.LG)):
    s = eg.LG == lg; ac = sum(T[S[i]] == eg.Y[i] for i in np.where(s)[0])
    print('o Whisper SEM escola (o sinal que ele escreve), %s: %d de %d (%.0f%%)' % (lg, ac, s.sum(), 100 * ac / s.sum()))
