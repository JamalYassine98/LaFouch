import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# UMA FRASE DE HOJE PELA MONTAGEM, O FORMULÁRIO INTEIRO (TRACO, 19/12; o dono aprovou o passo) — SÓ LEITURA, nada é gravado.
# Mostra o que a montagem preenche por dentro (o que entendeu, o assunto, serve?, as peças, a fala, o tipo): 1) como hoje, só a última
# frase · 2) as MESMAS peças, com a conversa de antes escrita como o livro da aula ensina (cliente · robô · cliente). O (2) é montado AQUI,
# só para ver: o código da conversa não muda.      python3 ve_montagem.py "um pedaço da frase do dono" <situação>
import json, os
sys.path[:0] = [casa.memoria(), casa.cerebro()]; import aprende, intelecto
from intelecto import maior
pedaco = (sys.argv[1] if len(sys.argv) > 1 else 'o que significa essa giria').lower(); sit = sys.argv[2] if len(sys.argv) > 2 else 'robo-entende-girias'
L = sorted((json.loads(l) for l in open(os.path.join(casa.pc_central('memoria'), 'argus.jsonl'), encoding='utf-8') if l.strip()), key=lambda x: x.get('em', ''))   # só lido
i = max(k for k, x in enumerate(L) if x.get('de') == 'dono' and pedaco in (x.get('texto') or '').lower())
frase = L[i]['texto']; antes = [x for x in L[:i] if x.get('lugar') == L[i].get('lugar')][-2:]; disse = next((x['texto'] for x in L[i + 1:i + 3] if x.get('de') == 'argus'), '')
f = next(f for f in aprende.fichas() if f.get('situacao') == sit and f.get('lingua') in (None, 'pt') and aprende._para(f, 'dono'))
R = [l['resposta'] for l, _P in aprende._mapa_licoes('argus')['resp'].get(aprende._chave(f['assunto']), ())]
print('A FRASE DO DONO: %s\nO QUE O ARGUS DISSE NA MESA: %s\nA FICHA: %s — %s\nTODAS AS RESPOSTAS DELA (%d):' % (frase, disse, sit, f.get('em_palavras'), len(R)))
for r in R: print('   · ' + r)
pecas = ([r for r in R if r == disse] + [r for r in R if r != disse])[:maior.PECAS]   # a que ele disse + as duas primeiras: as mesmas peças nos dois jeitos
livro, forma = maior.aula('montar-frase'); mem = '\n\nMEMÓRIA:\n[1] situação: %s\n    respostas: %s' % (sit, ' | '.join(pecas))
def ve(nome, conversa):
    g, seg, _n, _t = maior.usa(maior.PORTA)(livro, 'CONVERSA:\n' + conversa + mem, forma, 300)
    print('\n== %s (%.1f s)\n   a conversa que ela leu:\n      %s' % (nome, seg, conversa.replace('\n', '\n      ')))
    for c in ('interpretacao', 'situacao_do_pedido', 'serve', 'pecas', 'fala', 'tipo'): print('   %s: %s' % (c, g.get(c)))
if not maior.vivo(): print('O MAIOR NÃO ESTÁ LIGADO — nada lido'); sys.exit(0)
print('\nAS PEÇAS DADAS (as mesmas nos dois jeitos): ' + ' | '.join(pecas))
ve('1 · COMO HOJE (só a última frase)', 'cliente: ' + frase)
ve('2 · COM A CONVERSA DE ANTES', '\n'.join('%s: %s' % ('cliente' if x.get('de') == 'dono' else 'robô', x['texto']) for x in antes) + '\ncliente: ' + frase)
