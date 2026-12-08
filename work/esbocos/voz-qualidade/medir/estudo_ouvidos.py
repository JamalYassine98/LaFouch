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
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import numpy as np, collections
import estuda_gabarito as eg
from estudo_ouvidos_base import whisper, nova


W, S = [], []
for a, lg in zip(eg.A, eg.LG):
    w, s = whisper(a, lg); W.append(w); S.append(s)
W = np.array(W); np.save(casa.pc_escola('whisper_W.npy'), W); print('o ouvido do Whisper ouviu %d pedaços' % len(W), flush=True)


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
