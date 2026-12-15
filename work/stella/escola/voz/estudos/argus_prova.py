# A PROVA DO ARGUS NA ESCOLA DA VOZ (dono 07/12): as falas que o PC gerou com a voz dele (argus-prova/, frases.json, utmos.json) passam
# pelas matérias que já passaram na prova com nativos — cada uma com o MESMO ouvido e o MESMO corte de lá:
#   SOTAQUE ("sh" nos ll/y: o paraguaio não diz "sh") · IDENTIDADE (o timbre × a voz aprovada dele e entre tomadas) · SOM LIMPO (corte,
#   estouro; chiado e estalo com os cortes dos LIVROS LIMPOS do PC; metal pelo julgar aprendido do Intelecto) · SOAR HUMANO (UTMOS, medido no PC) ·
#   ENTONAÇÃO (o par "Buenos días." × "¿Buenos días?" × "¡Buenos días!": a subida depois da sílaba forte e a força).
#   python3 argus_prova.py
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, json, pickle, sys
import numpy as np, librosa, torch
import sheismo_exame as sx, entonacao as en, limpo_passo1 as lp
AQUI = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.join(AQUI, '..')
PROVA = os.path.join(BASE, 'argus-prova'); LIMPOS = os.path.join(BASE, 'limpos')
VOZ = casa.robo_voz('argus')   # a voz aprovada do Argus (a casa sabe onde mora; a pasta mudou para a escola em 13/12)
F = json.load(open(os.path.join(PROVA, 'frases.json'), encoding='utf-8')); U = json.load(open(os.path.join(PROVA, 'utmos.json')))
ALTO, BAIXO = 0.51, 0.16   # os cortes da identidade, escolhidos nos nativos (identidade_passo1.py)
torch.set_num_threads(2)


def carrega(arq):
    a, _ = librosa.load(arq, sr=16000); a, _ = librosa.effects.trim(a, top_db=35); return a


A = {k: carrega(os.path.join(PROVA, k + '.wav')) for k in F}
print('== SOTAQUE (o "sh" nos ll/y; o paraguaio não diz "sh")')
for k in sorted(F, key=lambda x: (int(x.rstrip('b')), x)):
    fon = ' '.join(s for s, _ in en.horas(A[k])); y, sh, nao = sx.conta(F[k], fon)
    if y: print('  %-4s ll/y %d · sh %d · y/lh/dj %d   %s' % (k, y, sh, nao, F[k]))
print('== IDENTIDADE (parecença com a voz aprovada; nativos: ≥ %.2f "é ele", ≤ %.2f "não é")' % (ALTO, BAIXO))
from speechbrain.inference.speaker import EncoderClassifier
SP = EncoderClassifier.from_hparams(source='speechbrain/spkrec-ecapa-voxceleb', savedir=casa.pc_escola('spkrec'))
def timbre(a):
    with torch.no_grad(): e = SP.encode_batch(torch.tensor(a)[None])[0, 0].numpy()
    return e / np.linalg.norm(e)
ref = timbre(carrega(os.path.join(VOZ, 'argus.wav'))); py = timbre(carrega(os.path.join(VOZ, 'paraguaio-b0be.wav')))
T = {k: timbre(a) for k, a in A.items()}
for k in sorted(T, key=lambda x: (int(x.rstrip('b')), x)):
    s = float(T[k] @ ref); v = 'é ele' if s >= ALTO else ('NÃO É' if s <= BAIXO else 'dúvida')
    print('  %-4s × Argus %.2f (%s) · × o paraguaio de referência %.2f' % (k, s, v, float(T[k] @ py)))
for a, b in (('1', '1b'), ('9', '9b'), ('10', '10b')): print('  tomadas %s × %s: %.2f' % (a, b, float(T[a] @ T[b])))
print('== SOM LIMPO')
L = [lp.pistas(carrega(os.path.join(LIMPOS, f))) for f in sorted(os.listdir(LIMPOS)) if f.endswith('.wav')]
corte = {'ruído': min(x['ruído'] for x in L) - 3, 'estalo': max(x['estalo'] for x in L) + 1}
print('  livros limpos do PC: %d gravações · chiado acusa se a voz ficar < %.1f dB acima do fundo · estalo acusa ≥ %d' % (len(L), corte['ruído'], corte['estalo'] + 1))
met = pickle.load(open(casa.pc_escola('metal.pkl'), 'rb')) if os.path.exists(casa.pc_escola('metal.pkl')) else None
if met:
    import limpo_metal as mo   # o mesmo ouvido com que o metal foi aprendido
for k in sorted(A, key=lambda x: (int(x.rstrip('b')), x)):
    p = lp.pistas(A[k]); sujo = []
    if p['corte'] >= 1: sujo.append('corte')
    if p['estouro'] > 0.001: sujo.append('estouro')
    if p['ruído'] < corte['ruído']: sujo.append('chiado')
    if p['estalo'] > corte['estalo']: sujo.append('estalo (%d)' % p['estalo'])
    m = '' if not met else ' · metal %.2f' % met.predict_proba([mo.ouve(A[k])])[0, 1]
    print('  %-4s %s · voz %.1f dB acima do fundo · UTMOS %.2f%s' % (k, ', '.join(sujo) or 'limpo', p['ruído'], U.get(k, float('nan')), m))
print('== ENTONAÇÃO (a subida depois da sílaba forte, em semitons; a força = o volume médio da fala)')
for k in ('9', '9b', '10', '10b', '11', '12'):
    a = A[k]; t0, acaba = en.nucleo(F[k], a)
    tp, fp = en.tom(a); v = fp > 0
    if t0 is None: print('  %-4s sílaba forte não achada   %s' % (k, F[k])); continue
    nuc = fp[v & (tp >= t0) & (tp < t0 + 0.08)]; dep = fp[v & (tp >= t0) & (tp <= acaba)]
    sub = 12 * np.log2(np.percentile(dep, 95) / np.median(nuc)) if len(nuc) >= 3 and len(dep) >= 5 else float('nan')
    forca = 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9)
    print('  %-4s subida %+5.1f st · força %5.1f dB · tom médio %3.0f Hz   %s' % (k, sub, forca, np.median(fp[v]), F[k]))
