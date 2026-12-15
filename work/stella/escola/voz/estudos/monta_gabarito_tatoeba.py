# A CARTILHA 2 NO GABARITO (dono 07/12 noite: "Tudo é estudo, é LITERALMENTE uma escola para ela estudar" — inclusive as gravações
# "sem obra derivada": decisão do dono). O PC baixou do Tatoeba (cartilha 29–233) a MESMA pessoa dizendo a MESMA frase de 2–3 jeitos
# (espanhol: arh; português: Lemmy, Ricardo14). O PC NÃO ouviu: cada áudio passa antes pelo OUVIDO DE LÍNGUA (o VoxLingua do Intelecto) —
# o que não soar a língua dele fica fora (o dono: as aulas podem ter inglês no meio).
#   python3 monta_gabarito_tatoeba.py [--grava]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, sys, json, re
import torch, librosa
import cartilha_escola_base as cb
from speechbrain.inference.classifiers import EncoderClassifier
torch.set_num_threads(2)
L = EncoderClassifier.from_hparams(source='speechbrain/lang-id-voxlingua107-ecapa', savedir=casa.pc_escola('langid'))
GAB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gabarito_entonacao.json')
TIPO = {'afirmação': 'afirma', 'pergunta': 'pergunta', 'exclamação': 'exclama'}
g = json.load(open(GAB, encoding='utf-8')); ja = {it['audio'] for it in g['itens']}; novos = []; fora = []
for x in json.load(open(os.path.join(cb.CART, 'cartilha.json'), encoding='utf-8')):
    if x['n'] < 29 or 'cartilha:%d:todo' % x['n'] in ja: continue
    a, _ = librosa.load(os.path.join(cb.CART, x['arquivo']), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
    # a frase curta confunde as línguas vizinhas (espanhol ↔ catalão, galego): o que se procura é o INGLÊS (o aviso do dono) — fica fora
    # só se o inglês for mais provável que a língua da aula
    pr = L.classify_batch(torch.tensor(a)[None])[0][0]; ind = {k.split(':')[0]: v for k, v in L.hparams.label_encoder.lab2ind.items()}
    if float(pr[ind['en']]) > float(pr[ind[x['lingua']]]): fora.append('%d %s (soa mais a inglês)' % (x['n'], x['frase'])); continue
    novos.append({'fonte': 'professor (Tatoeba, %s)' % x.get('falante'), 'audio': 'cartilha:%d:todo' % x['n'], 'frase': x['frase'], 'lingua': x['lingua'],
                  'grupo': 'tat-%s' % x['grupo'], 'pedacos': [[' '.join(re.findall(r'[a-záéíóúüñàâêôãõç]+', x['frase'].lower())), TIPO[x['tipo']]]]})
print('entram %d · fora (a língua ouvida não bate) %d: %s' % (len(novos), len(fora), '; '.join(fora[:12])))
if '--grava' in sys.argv:
    g['itens'] += novos; json.dump(g, open(GAB, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('gravado')
