import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A VEZ DE GRAVAR NA NUVEM DE VERDADE, CONFERIDA (18/12): a nuvem recusa mesmo a página que mudou depois de lida? Usa uma página de RASCUNHO
# (stellaAprendizado/teste-da-vez), não toca em caderno nenhum da memória, e deixa o rascunho vazio no fim. Pedido "estuda" (matéria intelecto).
sys.path[:0] = [casa.memoria(), casa.base()]
import json, urllib.error, guarda
nv = guarda.Firestore(); col, doc = 'stellaAprendizado', 'teste-da-vez'
h1 = nv.grava(col, doc, [{'passo': 1}]); print('1) gravei sem condição · a hora: %s' % h1)
h2 = nv.grava(col, doc, [{'passo': 2}], se=h1); print('2) gravei dizendo a hora certa (%s): aceito · a hora nova: %s' % (h1, h2))
try: nv.grava(col, doc, [{'passo': 3}], se=h1); print('3) ERRO: a nuvem ACEITOU a hora velha — a vez não protege')
except guarda.OutroGravou as e: print('3) com a hora VELHA a nuvem recusou e a guarda entendeu (OutroGravou: %s) — CERTO' % e)
except urllib.error.HTTPError as e: print('3) a nuvem recusou, mas com um aviso que a guarda NÃO reconhece: HTTP %s · %s' % (e.code, (e.read() or b'')[:300]))
print('   o que ficou na página: %s (tem de ser o passo 2)' % json.dumps(nv.le(col, doc)))
# pela guarda inteira, num caderno de rascunho da pasta da central: dois "corpos" na mesma máquina
import os, tempfile; arq = os.path.join(casa.pc_central('aprendizado'), 'teste-da-vez.jsonl')
guarda.grava(col, doc, arq, [{'id': i} for i in range(4)])
vez = []
def no_meio(F):
    if not vez: vez.append(1); nv.grava(col, doc, [x for x in nv.le(col, doc) if x['id'] != 0])   # outro grava entre a minha leitura e a minha gravação
    return F + [{'id': 9}]
F = guarda.muda(col, doc, arq, no_meio); print('4) guarda.muda com outro gravando no meio: ficou %s (tem de ser 1, 2, 3, 9) · a nuvem: %s' % ([x['id'] for x in F], [x['id'] for x in nv.le(col, doc)]))
guarda.grava(col, doc, arq, []); print('5) o rascunho ficou vazio: %s' % (nv.le(col, doc) == []))
for f in (arq, arq + '.horas', arq + '.por-mandar'):
    try: os.remove(f)
    except OSError: pass
