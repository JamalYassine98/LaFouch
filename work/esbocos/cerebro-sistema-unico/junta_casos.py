# UMA VEZ SÓ (dono 14/12 00:31: "sim" — a gaveta CONVERSAS, um caderno só): os casos antigos de stellaAprendizado/casos entram na
# CONVERSA (stellaMemoria/<robô>), dentro da fala do robô no mesmo momento. Roda no PC (o crachá da casa da Stella mora lá).
# 1. BACKUP: a cópia do PC e o que a nuvem tem, dos dois cadernos, em <central>/backup-2026-12-14-casos/.
# 2. Junta: o caso vai à fala do robô com o MESMO momento (em); sem a fala, entra o par (o pedido do dono + a resposta) com o caso.
# 3. Confere: a contagem antes e depois — todo caso antigo tem de aparecer em aprende.casos(). Nada é apagado: o caderno velho fica
#    até o dono conferir. Rodar de novo não duplica (o caso que já está na conversa, pelo id, é pulado).
# Depois de rodar e conferido: este arquivo vai para work/obsoletos/.
import sys, os, json, shutil, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.memoria()]; import guarda, conversa, aprende

ANTIGO = casa.pc_central('aprendizado', 'casos.jsonl')
CAMPOS = ('id', 'tela', 'acao', 'resultado', 'veredito', 'porque', 'degrau', 'estudar', 'juntou')

C = [c for c in guarda.le('stellaAprendizado', 'casos', ANTIGO) if isinstance(c, dict)]
robos = sorted({c.get('robo') or 'argus' for c in C})
bk = casa.pc_central('backup-2026-12-14-casos'); NOVO = not os.path.isdir(bk); os.makedirs(bk, exist_ok=True)   # o backup é o de ANTES: rodar de novo nunca o sobrescreve
if NOVO: json.dump(C, open(os.path.join(bk, 'casos-nuvem.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if NOVO and os.path.exists(ANTIGO): shutil.copy2(ANTIGO, os.path.join(bk, 'casos-copia-pc.jsonl'))
antes = {}
for r in robos:
    L = conversa._todas(r); antes[r] = (len(L), len(conversa.casos(r)))
    if NOVO: json.dump(L, open(os.path.join(bk, 'conversa-%s-nuvem.json' % r), 'w', encoding='utf-8'), ensure_ascii=False)
    if NOVO and os.path.exists(conversa._arq(r)): shutil.copy2(conversa._arq(r), os.path.join(bk, 'conversa-%s-copia-pc.jsonl' % r))
print('BACKUP em %s · casos antigos: %d · %s' % (bk, len(C), ' · '.join('%s: %d falas, %d casos na conversa' % (r, *antes[r]) for r in robos)))

for r in robos:
    with guarda._TRAVA:
        L = conversa._todas(r); ja = {(x.get('caso') or {}).get('id') for x in L}
        fala = {}
        for x in L:
            if x.get('de') == r: fala.setdefault(x.get('em'), x)
        juntou = novos = 0
        for c in (c for c in C if (c.get('robo') or 'argus') == r):
            if c.get('id') in ja: continue
            k = {n: c[n] for n in CAMPOS if c.get(n) is not None}
            x = fala.get(c.get('em'))
            if x is not None and not x.get('caso'): x['caso'] = k; juntou += 1
            else:
                L += [{'em': c.get('em'), 'robo': r, 'lugar': None, 'de': 'dono', 'texto': c.get('pedido') or ''},
                      {'em': c.get('em'), 'robo': r, 'lugar': None, 'de': r, 'texto': c.get('resposta') or '', 'caso': k}]; novos += 1
        L = sorted(L, key=lambda x: x.get('em') or '')   # estável: o dono antes do robô no mesmo momento
        guarda.grava('stellaMemoria', r, conversa._arq(r), L)
    aprende.PASTA = None
    depois = {c['id'] for c in aprende.casos(r)}
    faltam = [c.get('id') for c in C if (c.get('robo') or 'argus') == r and c.get('id') not in depois]
    print('%s: juntados na fala %d · entraram como par %d · falas %d → %d · casos na conversa %d → %d · FALTAM %d %s'
          % (r, juntou, novos, antes[r][0], len(L), antes[r][1], len(depois), len(faltam), faltam[:5]))
    if faltam: sys.exit('PAROU: algum caso antigo não aparece na conversa — nada mais a fazer; o backup está em %s' % bk)
print('OK: todos os casos antigos estão na conversa. O caderno stellaAprendizado/casos FICA até o dono conferir.')
