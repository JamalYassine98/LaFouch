import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A VEZ DE GRAVAR NA NUVEM DE VERDADE, CONFERIDA (18/12): a nuvem recusa mesmo a página que mudou depois de lida? As regras da nuvem só
# aceitam os cadernos da memória (uma página de rascunho deu 403), então a conferência usa o caderno "casos" (parado desde 14/12: os casos
# moram na conversa) e regrava nele EXATAMENTE O MESMO conteúdo: se a nuvem recusar a hora velha, nada é gravado; se aceitar, grava o que já
# estava. Nenhuma linha muda. Pedido "estuda" (matéria intelecto).
sys.path[:0] = [casa.memoria(), casa.base()]
import json, urllib.error, guarda
nv = guarda.Firestore(); col, doc = 'stellaAprendizado', 'casos'
antes = nv.le(col, doc); h = nv.horas(col, [doc])[0]; print('o caderno "casos": %d linhas · a hora da página: %s' % (len(antes), h))
try: r = nv.grava(col, doc, antes, se='2020-01-01T00:00:00.000000Z'); print('1) ERRO: com uma hora VELHA a nuvem ACEITOU (a hora nova: %s) — a vez não protege' % r)
except guarda.OutroGravou as e: print('1) com uma hora VELHA a nuvem recusou e a guarda entendeu (OutroGravou: %s) — CERTO' % e)
except urllib.error.HTTPError as e: print('1) a nuvem recusou, mas com um aviso que a guarda NÃO reconhece: HTTP %s · %s' % (e.code, (e.read() or b'')[:400]))
try: r = nv.grava(col, doc, antes, se=h); print('2) com a hora CERTA a nuvem aceitou · a hora nova: %s — CERTO' % r)
except Exception as e: print('2) ERRO: com a hora certa a nuvem recusou: %s: %s' % (type(e).__name__, (e.read() if hasattr(e, 'read') else str(e))[:400]))
depois = nv.le(col, doc); print('3) o caderno ficou igual: %s (%d linhas)' % (depois == antes, len(depois)))
