import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# O CRITÉRIO DO "SERVE" DA MONTAGEM, ANTES × DEPOIS (TRACO, 19/12; dono: "Pode fazer… leia e analise antes de implementar") — SÓ LEITURA:
# nada é gravado e o livro que VALE não muda. Dois livros lado a lado — o de hoje (escola/intelecto/base/montar-frase, o que a conversa usa)
# e o CANDIDATO (candidata.json, ao lado deste arquivo) — nas mesmas perguntas:
#   A) a mesa de hoje: cada frase do dono que a MEMÓRIA respondeu (a frase + a ficha que respondeu + 3 respostas dela, a dita primeiro);
#   B) o super teste da escola (supergerar.gerar_montar: o tipo certo por construção) — para ver se o candidato estraga o que já acerta.
#      python3 mede_serve.py [quantas do super teste]
import json, os, re
sys.path[:0] = [casa.memoria(), casa.cerebro(), casa.escola()]; import aprende, intelecto, supergerar
from intelecto import maior
N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
hoje = maior.aula('montar-frase'); c = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'candidata.json'), encoding='utf-8'))
LIVROS = [('HOJE', hoje[0], hoje[1]), ('CANDIDATO', c['livro'] + '\n\n' + c['pedido'], c['formulario'])]
if not maior.vivo(): print('O MAIOR NÃO ESTÁ LIGADO — nada lido'); sys.exit(0)
anota = maior.usa(maior.PORTA)
def tipo(g):   # a mesma conta da conversa (maior.monta): sem peça que serve → subir
    fala = str(g.get('fala') or '').strip()
    return 'SUBIR' if (g.get('serve') == 'não' or g.get('tipo') == 'subir' or not g.get('pecas') or not fala) else ('pergunta' if '?' in fala else 'resposta')
def roda(corpo): return [(lambda g: (tipo(g), g))(anota(livro, corpo, forma, 300)[0]) for _n, livro, forma in LIVROS]

print('#### A) A MESA DE HOJE — o que a memória respondeu, pelos dois livros')
L = sorted((json.loads(l) for l in open(os.path.join(casa.pc_central('memoria'), 'argus.jsonl'), encoding='utf-8') if l.strip()), key=lambda x: x.get('em', ''))   # só lido
dia = max(x['em'] for x in L)[:10]; L = [x for x in L if x.get('em', '')[:10] == dia]
RESP = aprende._mapa_licoes('argus')['resp']; F = {f['assunto']: f for f in aprende.fichas()}; k = 0
for i, x in enumerate(L):
    cs = x.get('caso') or {}
    if x.get('de') != 'argus' or cs.get('degrau') != 'Memória' or not cs.get('gaveta') or cs['gaveta'] not in F: continue
    d = next((y for y in reversed(L[:i + 1]) if y.get('de') == 'dono'), None)
    if not d: continue
    f = F[cs['gaveta']]; R = [l['resposta'] for l, _P in RESP.get(aprende._chave(f['assunto']), ())]; dita = (cs.get('licao') or [None, None])[1]
    pecas = ([r for r in R if r == dita] + [r for r in R if r != dita])[:maior.PECAS]
    if not pecas: continue
    k += 1; sit = f.get('situacao') or f['assunto']
    (t1, g1), (t2, g2) = roda('CONVERSA:\ncliente: %s\n\nMEMÓRIA:\n[1] situação: %s\n    respostas: %s' % (d['texto'], sit, ' | '.join(pecas)))
    print('\n%d) %s DONO: %s\n   a ficha: %s · na mesa ele disse: %s' % (k, d['em'][11:16], d['texto'], sit, x['texto'][:90]))
    print('   HOJE      → %-8s %s' % (t1, (g1.get('fala') or '')[:80]))
    print('   CANDIDATO → %-8s %s   [pede: %s · entrega: %s]' % (t2, (g2.get('fala') or '')[:80], str(g2.get('situacao_do_pedido'))[:50], str(g2.get('entrega'))[:60]))

print('\n\n#### B) O SUPER TESTE DA ESCOLA (%d perguntas, difícil; o tipo certo por construção)' % N)
P = supergerar.gerar_montar(N, semente=1912, dificil=True); ac = [0, 0]; por = {}
for q in P:
    if supergerar._VAZIA in q['frase']: continue   # a regra de programa: sem situação o montar nem é chamado
    certo = q['gabarito']['tipo']; r = roda(q['frase']); T = [t.lower() for t, _g in r]
    T = ['pergunta' if t != 'subir' and supergerar._PEDE.search(str(g.get('fala', ''))) else t for t, (_t, g) in zip(T, r)]   # a escola: fala que pede algo = pergunta
    for j in (0, 1):
        ac[j] += T[j] == certo; a = por.setdefault(certo, [0, 0, 0]); a[j] += T[j] == certo
    por[certo][2] += 1
    if T[0] != T[1]: print('  MUDOU (certo: %s) hoje %s → candidato %s · %s' % (certo, T[0], T[1], q['frase'].split('\n')[1][:90]))
n = sum(v[2] for v in por.values())
print('\n  NOTA: hoje %d de %d · candidato %d de %d' % (ac[0], n, ac[1], n))
for c_, v in sorted(por.items()): print('    %-9s hoje %d · candidato %d · de %d' % (c_, v[0], v[1], v[2]))
