# ENTONAÇÃO · OS PROFESSORES DE FORA (dono 10/12: "o ElevenLabs para acelerarmos o processo"; o estudo do livro inteiro mostrou que o que
# falta é PROFESSOR BOM, não quantidade de leitores). O lote: a MESMA frase dita como afirmação, pergunta e exclamação por vozes de
# atores (clones profissionais; no espanhol, três paraguaios), em <escola>/professores-eleven/ (indice.json: arquivo, frase, tipo, língua,
# voz, modelo, grupo). São vozes GERADAS: o gabarito é o que foi PEDIDO, não o que um humano ouviu — por isso:
#   1 · O OUVIDO DE HOJE (estudou só o gabarito de gente) ouve o lote: soa como o tipo pedido? (por modelo e por voz; e "qual é qual"
#       dentro da mesma frase) — o que ele não reconhece, ou a voz não fez, ou ele não sabe ouvir.
#   2 · A PROVA DE SEMPRE, DE GENTE, estudando também o lote (por modelo, por voz, tudo): subiu a nota → é bom professor; não subiu → sai.
# Nada é gravado no gabarito. A melodia de cada áudio fica guardada (retomável) em <escola>/professores-eleven/melodia_<língua>.jsonl.
#   python3 estudo_professores.py <língua: es|pt>
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, json, itertools, collections
import numpy as np, librosa
LG = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ('es', 'pt') else 'es'
import estuda_gabarito as eg, entonacao_lugar as el
from prova_extra import prova, linha, nova
PASTA = casa.pc_escola('professores-eleven'); TIPOS = eg.TIPOS; largura = eg.X.shape[1]
I = [x for x in json.load(open(os.path.join(PASTA, 'indice.json'), encoding='utf-8')) if x['lingua'] == LG]
GUARDA = os.path.join(PASTA, 'melodia_%s.jsonl' % LG)
feitos = {}
if os.path.exists(GUARDA):
    for l in open(GUARDA, encoding='utf-8'):
        z = json.loads(l); feitos[z['arquivo']] = z['m']
o = open(GUARDA, 'a', encoding='utf-8')
for x in I:
    if x['arquivo'] in feitos: continue
    try:
        a, _ = librosa.load(os.path.join(PASTA, x['arquivo']), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
        m = el.melodia_lugar(x['frase'], a, lingua=LG)
    except Exception as e: print('   (não ouvi %s: %s)' % (x['arquivo'], str(e)[:80]), flush=True); m = None
    feitos[x['arquivo']] = None if m is None else [round(float(z), 4) for z in m]
    o.write(json.dumps({'arquivo': x['arquivo'], 'm': feitos[x['arquivo']]}, ensure_ascii=False) + '\n'); o.flush()
D = [dict(x, m=feitos[x['arquivo']]) for x in I if feitos.get(x['arquivo']) is not None and len(feitos[x['arquivo']]) == largura]
print('\n===== OS PROFESSORES DE FORA · %s: %d áudios, %d com medida =====' % (LG, len(I), len(D)), flush=True)
X = np.array([x['m'] for x in D], dtype=float).reshape(-1, largura); Y = np.array([TIPOS.index(x['tipo']) for x in D], dtype=int)
MOD = np.array([x['modelo'] for x in D]); VOZ = np.array([x['voz'] for x in D]); GR = np.array([x['grupo'] for x in D])

print('-- 1 · O OUVIDO DE HOJE (só o gabarito de gente) ouve o lote: soa como o tipo pedido? --', flush=True)
s = eg.LG == LG; ouvido = nova(0.05).fit(eg.X[s], eg.Y[s]); col = {c: i for i, c in enumerate(ouvido.classes_)}
P = ouvido.predict_proba(X); K = ouvido.classes_[P.argmax(1)]
def nota(sel):
    ok = (K[sel] == Y[sel]).sum(); n = sel.sum(); tr_ok = tr_n = 0
    for g in sorted(set(GR[sel])):
        ix = np.where(sel & (GR == g))[0]; tipos = list(Y[ix])
        if len(set(tipos)) == len(tipos) >= 2 and all(t in col for t in tipos):
            melhor = max(itertools.permutations(tipos), key=lambda pm: sum(np.log(P[ix[j], col[pm[j]]] + 1e-9) for j in range(len(tipos))))
            tr_n += 1; tr_ok += list(melhor) == tipos
    por = ' · '.join('%s %d de %d' % (TIPOS[k], ((K == k) & (Y == k) & sel).sum(), ((Y == k) & sel).sum()) for k in range(len(TIPOS)))
    return '%3d de %3d (%2.0f%%) · qual é qual na mesma frase %2d de %2d (%2.0f%%) · %s' % (ok, n, 100 * ok / max(n, 1), tr_ok, tr_n, 100 * tr_ok / max(tr_n, 1), por)
for md in sorted(set(MOD)):
    print('   %-24s %s' % (md, nota(MOD == md)), flush=True)
    for v in sorted(set(VOZ)): print('      %-21s %s' % (v, nota((MOD == md) & (VOZ == v))), flush=True)

print('-- 2 · A PROVA DE SEMPRE (gente), estudando também o lote --', flush=True)
vazio = (np.zeros((0, largura)), np.zeros(0, dtype=int))
R0 = prova(eg, LG, eg.X, *vazio); linha('0 · só o gabarito (hoje)', R0, vazio[1])
for md in sorted(set(MOD)):
    sel = MOD == md; linha('+ o lote do modelo %s' % md, prova(eg, LG, eg.X, X[sel], Y[sel]), Y[sel])
    for v in sorted(set(VOZ)):
        sv = sel & (VOZ == v); linha('     só a voz %s' % v, prova(eg, LG, eg.X, X[sv], Y[sv]), Y[sv])
linha('+ o lote INTEIRO (os dois modelos)', prova(eg, LG, eg.X, X, Y), Y)
certo = K == Y   # só os áudios que o ouvido de hoje já reconhece como o tipo pedido (os que "fizeram" a entonação)
linha('+ só os que soam como o tipo pedido', prova(eg, LG, eg.X, X[certo], Y[certo]), Y[certo])
print('PRONTO estudo dos professores de fora', LG, flush=True)
