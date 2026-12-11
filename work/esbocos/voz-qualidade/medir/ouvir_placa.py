# O OUVIR DO ORIGINAL NA PLACA — a prova ANTES × DEPOIS (dono 11/12: "não era mais fácil melhorar o completo para agir de forma mais
# rápida e eficiente?"; um ouvido só, o original, melhorado). O ouvir completo da régua (ferramentas/voz/regua/sons.py ouvir: as palavras,
# a hora de cada palavra e os sons) roda hoje no processador. Pergunta: com os MESMOS modelos na placa (sons.na_placa), a resposta é a
# MESMA — palavras, horas, sons — e quanto tempo leva de cada jeito? Só LÊ as falas que o Argus já gerou (a caixa do PC,
# resultados/fala-*/fala.wav, com a frase e a língua pedidas) e compara; não grava nada, não muda a régua nem o estúdio.
#   pedido 'estuda' → script work/esbocos/voz-qualidade/medir/ouvir_placa.py   (args: quantas falas no máximo, padrão 30)
import sys, pathlib; RAIZ = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file())
sys.path.insert(0, str(RAIZ / 'work/stella')); import casa
sys.path.insert(0, str(RAIZ / 'work/stella/ferramentas/voz')); import lugares, cache, sons
import os, json, time, glob, torch
N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
A = []
for d in sorted(glob.glob(os.path.join(casa.pc_central('resultados'), 'fala-*'))):
    try: p = json.load(open(os.path.join(d, 'resultado.json'), encoding='utf-8'))['pedido']['fala']
    except Exception: continue
    if os.path.exists(os.path.join(d, 'fala.wav')): A.append((os.path.join(d, 'fala.wav'), p['frase'], p.get('lingua', 'es')))
A = A[:N]
print('falas do Argus: %d · placa: %s' % (len(A), torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'NÃO HÁ (a prova não vale)'))
t = time.time(); sons.ouvidos(); print('carregar os dois ouvidos na RAM: %.1f s' % (time.time() - t))
def ouve(wav, lg):
    t = time.time(); _, pal, seq = sons.ouvir(wav, lg); return {'pal': pal, 'ts': list(sons._cache['ts']), 'seq': seq, 's': time.time() - t}
ANTES = [ouve(w, lg) for w, _, lg in A]                       # como é hoje: no processador
t = time.time()
with sons.na_placa():
    ida = time.time() - t; DEPOIS = [ouve(w, lg) for w, _, lg in A]; t = time.time()
volta = time.time() - t
med = lambda L: sorted(L)[len(L) // 2] if L else 0
print('TEMPO por fala — processador: mediana %.2f s, pior %.2f s · placa: mediana %.2f s, pior %.2f s · ir à placa %.1f s, voltar %.1f s' % (
    med([r['s'] for r in ANTES]), max([r['s'] for r in ANTES] or [0]), med([r['s'] for r in DEPOIS]), max([r['s'] for r in DEPOIS] or [0]), ida, volta))
iguais = {'palavras': 0, 'palavras_da_hora': 0, 'sons': 0}; maior_hora = maior_som = 0.0
for (w, frase, lg), a, b in zip(A, ANTES, DEPOIS):
    pal = a['pal'] == b['pal']; ph = [x[0] for x in a['ts']] == [x[0] for x in b['ts']]; sn = [x[0] for x in a['seq']] == [x[0] for x in b['seq']]
    iguais['palavras'] += pal; iguais['palavras_da_hora'] += ph; iguais['sons'] += sn
    dh = max([abs(x[1] - y[1]) for x, y in zip(a['ts'], b['ts'])] + [abs(x[2] - y[2]) for x, y in zip(a['ts'], b['ts'])] + [0]) if ph else None
    ds = max([abs(x[1] - y[1]) for x, y in zip(a['seq'], b['seq'])] + [abs(x[2] - y[2]) for x, y in zip(a['seq'], b['seq'])] + [0]) if sn else None
    if dh: maior_hora = max(maior_hora, dh)
    if ds: maior_som = max(maior_som, ds)
    if not (pal and ph and sn) or (dh or 0) > 0.02 or (ds or 0) > 0:
        print(' DIFERENTE · %s [%s] "%s"' % (os.path.basename(os.path.dirname(w)), lg, frase))
        if not pal: print('    palavras: processador "%s" × placa "%s"' % (a['pal'], b['pal']))
        if not ph: print('    palavras da hora: %s × %s' % ([x[0] for x in a['ts']], [x[0] for x in b['ts']]))
        if not sn: print('    sons: %s × %s' % (' '.join(x[0] for x in a['seq']), ' '.join(x[0] for x in b['seq'])))
        if dh: print('    a maior diferença na hora de uma palavra: %.3f s' % dh)
        if ds: print('    a maior diferença no tempo de um som: %.3f s' % ds)
n = len(A)
print('IGUAIS — palavras %d/%d · as palavras com hora %d/%d · os sons %d/%d · maior diferença de hora (nas iguais) %.3f s · de tempo de som %.3f s' % (
    iguais['palavras'], n, iguais['palavras_da_hora'], n, iguais['sons'], n, maior_hora, maior_som))
print('RESULTADO: %s' % ('A MESMA RESPOSTA' if n and all(v == n for v in iguais.values()) and maior_hora <= 0.02 and maior_som == 0 else 'HÁ DIFERENÇA — não ligar na placa sem o dono ver'))
