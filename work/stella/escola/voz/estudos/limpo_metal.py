# ESCOLA DA VOZ · SOM LIMPO · o METAL se APRENDE (passo 1b, dono 07/12): a conta pensada (HNR) pegou só 3 de 30. Como no sotaque, o Intelecto
# estuda EXEMPLOS: a mesma fala limpa × refeita sem a fase (o som "de lata" de robô, Griffin-Lim) — de pessoas DIFERENTES na prova.
# O ouvido: a camada do meio do XLS-R (o mesmo do sotaque), média da fala. Separador simples (regressão logística). A prova: falas e
# pessoas que ela nunca viu, com "dúvida" no meio; e o controle: os outros estragos (ruído, estalo, corte, estouro) NÃO são metal.
#   python3 limpo_metal.py [acervo=<escola>/acervo] [livros=80] [prova=40] [--com-outros]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import csv, os, sys, random
ARGS = [x for x in sys.argv[1:] if not x.startswith('--')] if __name__ == '__main__' else []   # importado por outro estudo: os padrões
import numpy as np, torch, librosa
from sklearn.linear_model import LogisticRegression
import limpo_passo1 as lp   # os estragos num lugar só
csv.field_size_limit(10 ** 8)
AC = ARGS[0] if len(ARGS) > 0 else casa.pc_escola('acervo')
NL = int(ARGS[1]) if len(ARGS) > 1 else 80
NP = int(ARGS[2]) if len(ARGS) > 2 else 40
_M = {}


def ouve(a):
    """a impressão da fala inteira: a camada do meio do XLS-R (o mesmo ouvido do sotaque), média da fala"""
    if not _M:
        from transformers import Wav2Vec2Model, Wav2Vec2FeatureExtractor
        torch.set_num_threads(2)
        _M['fe'] = Wav2Vec2FeatureExtractor.from_pretrained('facebook/wav2vec2-xls-r-300m')
        _M['md'] = Wav2Vec2Model.from_pretrained('facebook/wav2vec2-xls-r-300m', output_hidden_states=True).eval()
    with torch.no_grad(): h = _M['md'](_M['fe'](a, sampling_rate=16000, return_tensors='pt').input_values).hidden_states
    return h[8][0].mean(0).numpy()


if __name__ == '__main__':
    rng = np.random.default_rng(9); random.seed(9)
    R = []
    for lg in ('es', 'pt'): R += [(lg, r) for r in csv.reader(open(os.path.join(AC, lg + '.tsv'), encoding='utf-8'), delimiter='\t')]
    quem = {}
    for lg, r in R: quem.setdefault((lg, r[0]), []).append((lg, r))
    pessoas = random.sample(sorted(quem), NL + NP); PL, PP = pessoas[:NL], pessoas[NL:]   # pessoas diferentes nos livros e na prova
    X, Y = [], []
    for p in PL:
        lg, r = random.choice(quem[p]); a = lp.carrega(lg, r)
        X += [ouve(lp.estraga(a, None, rng)), ouve(lp.estraga(a, 'metal', rng))]; Y += [0, 1]
        if '--com-outros' in sys.argv:   # a escola mostra também o que NÃO é metal (1ª prova: o ruído foi chamado de metal 10 de 40)
            e = ('ruído', 'estalo', 'corte', 'estouro')[len(X) // 3 % 4]; X.append(ouve(lp.estraga(a, e, rng))); Y.append(0)
    print('livros prontos', len(X), flush=True)
    clf = LogisticRegression(C=0.1, max_iter=3000).fit(np.array(X), np.array(Y))
    import pickle; pickle.dump(clf, open(casa.pc_escola('metal.pkl'), 'wb'))   # o ouvido do metal guardado (para julgar o Argus)
    ok = err = duv = 0; ctrl = {e: [0, 0] for e in ('ruído', 'estalo', 'corte', 'estouro')}
    for p in PP:
        lg, r = random.choice(quem[p]); a = lp.carrega(lg, r)
        for alvo, versao in ((0, None), (1, 'metal')):
            pr = clf.predict_proba([ouve(lp.estraga(a, versao, rng))])[0, 1]
            if 0.2 < pr < 0.8: duv += 1
            elif (pr >= 0.8) == bool(alvo): ok += 1
            else: err += 1
        for e in ctrl:
            pr = clf.predict_proba([ouve(lp.estraga(a, e, rng))])[0, 1]; ctrl[e][0] += pr >= 0.8; ctrl[e][1] += 1
    n = 2 * NP
    print('PROVA (pessoas nunca vistas, %d falas: limpas + metal): acerta %d · ERRA %d · dúvida %d' % (n, ok, err, duv))
    print('CONTROLE (outros estragos não são metal): ' + ' · '.join('%s chamado de metal %d de %d' % (e, v[0], v[1]) for e, v in ctrl.items()))
