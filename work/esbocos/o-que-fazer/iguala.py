import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.memoria(), casa.cerebro(), casa.raiz() + '/work/stella/base']
# UMA VEZ SÓ (26/12): até hoje cedo, a ficha mudada no lugar não chegava à nuvem (memoria/LEIA.md §9.48). Compara cada página dos cadernos daqui com a da nuvem e, com "manda", manda a daqui
# quando a nuvem ainda tem a mesma hora de quando a página foi lida (se outro a mudou depois, vale a dele). Sem "manda", só conta.   python3 iguala.py [manda]
import guarda, aprende
manda = sys.argv[1:2] == ['manda']; col = 'stellaAprendizado'
for doc in ('assuntos', 'licoes', 'estudo'):
    arq = aprende.pasta(doc + '.jsonl'); nv = guarda._nuvem(arq); guarda.le(col, doc, arq)   # em dia com a nuvem
    P, H, C = guarda._da_copia(arq); N = guarda._carimbos(nv, col, doc, 0, len(P)); difere, foram = [], 0
    for i, p in enumerate(P):
        la = nv.le(col, guarda._nome(doc, i + 1))
        if la is guarda.NAO_EXISTE or guarda._conta(la) == C[i]: continue
        a, b = {str(x.get('assunto') or x.get('id'))[:60]: x for x in la}, {str(x.get('assunto') or x.get('id'))[:60]: x for x in p}
        difere.append((i + 1, len(la), len(p), sum(a.get(k) != v for k, v in b.items()), H[i] == N[i]))
        if manda and H[i] and H[i] == N[i]: nv.grava(col, guarda._nome(doc, i + 1), p, se=N[i]); foram += 1
    print('%s: %d páginas, %d diferentes da nuvem%s' % (doc, len(P), len(difere), ', %d mandadas' % foram if manda else ''))
    for d in difere: print('   página %d: na nuvem %d linhas, aqui %d · %d linhas diferentes · a hora é a mesma: %s' % d)
