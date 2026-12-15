# UMA VEZ SÓ (14/12, depois do junta_casos.py): os casos antigos em que o cérebro estava FORA (no caderno velho, a resposta vazia) passam a
# dizer isso — degrau 'ninguém' (aprende.NINGUEM) — e os itens que a fila do estudo ganhou deles em 14/12 01:06 ("respondi a mesma coisa
# duas vezes: não consegui pensar agora") saem: uma queda não é o que ela não sabe. Roda no PC (o crachá da casa mora lá). Lê o backup do
# junta_casos (D:\LaFouch\Stella\central\backup-2026-12-14-casos\casos-nuvem.json) para saber quais eram. Rodar de novo não muda nada.
# Depois de rodar e conferido: este arquivo vai para work/obsoletos/.
import sys, os, json, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.memoria()]; import guarda, conversa, aprende, estudo

B = json.load(open(casa.pc_central('backup-2026-12-14-casos', 'casos-nuvem.json'), encoding='utf-8'))
quedas = {c['id'] for c in B if c.get('id') and not (c.get('resposta') or '').strip()}
marcados = 0
with guarda._TRAVA:
    L = conversa._todas('argus')
    for x in L:
        c = x.get('caso')
        if isinstance(c, dict) and c.get('id') in quedas and c.get('degrau') != aprende.NINGUEM: c['degrau'] = aprende.NINGUEM; marcados += 1
    if marcados: guarda.grava('stellaMemoria', 'argus', conversa._arq('argus'), L)
F = estudo.le(); antes = len(F)
F = [x for x in F if not (str(x.get('de') or '').startswith('caso:') and str(x.get('de')).split(':')[1] in quedas and str(x.get('de')).endswith((':repetiu', ':nao_sei')))]
if len(F) != antes: estudo.grava(F)
aprende.PASTA = None
print('casos de queda (resposta vazia no caderno velho): %d · marcados agora como "%s": %d · na conversa com "%s": %d'
      % (len(quedas), aprende.NINGUEM, marcados, aprende.NINGUEM, sum(1 for c in aprende.casos('argus') if c.get('degrau') == aprende.NINGUEM)))
print('fila do estudo: %d → %d itens (saíram %d de queda)' % (antes, len(F), antes - len(F)))
