import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A LEITURA COM A FICHA DO ROBÔ NA MESA (TRACO, 19/12) — SÓ LEITURA, nada é gravado e o código da conversa não muda.
# O fluxograma (ficha-do-robo.png) põe a ficha do robô na mesa ANTES de o Intelecto ler a frase; no código ela só chega à montagem. Antes de
# mexer na leitura: o JUIZ foi ensinado com o estado de dentro de uma leitura SEM a ficha — pôr ~2.900 letras na frente pode mudar o que ele
# mede. Esta olhada lê as MESMAS frases do dono (as últimas da conversa), com a MESMA mesa de fichas, de dois jeitos:
#   A) como era: a aula 01, sem a ficha · B) como ficou: a aula mais nova (diz o que é QUEM FALA) com a ficha completa na frente
# e mostra, de cada um: a ficha escolhida, o "bate", a nota do juiz e o tempo. (O dono, 19/12: implementar sem medo — "podemos treinar pro
# juiz se adaptar"; a olhada fica para ver o quanto ele precisa.)
#   python3 mede_leitura_com_ficha.py [quantas frases, do fim para trás: 8]
import json, os
sys.path[:0] = [casa.memoria(), casa.cerebro()]; import aprende, bibliotecaria
from intelecto import maior, juiz
n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
arq = os.path.join(casa.pc_central('memoria'), 'argus.jsonl')   # só lido
L = sorted((json.loads(l) for l in open(arq, encoding='utf-8') if l.strip()), key=lambda x: x.get('em', ''))
D = [(x['texto'], next((y.get('caso') or {} for y in L[k + 1:k + 2] if y.get('de') == 'argus'), {})) for k, x in enumerate(L) if x.get('de') == 'dono' and x.get('texto')][-n:]
if not maior.vivo(): print('O MAIOR NÃO ESTÁ LIGADO — nada lido'); sys.exit(0)
quem = bibliotecaria.quem('argus'); livro, forma0 = maior.aula('situacao'); N = maior.DO_CATALOGO
livro01 = (lambda a: a['livro'] + '\n\n' + a['pedido'])(json.load(open(casa.escola('intelecto', 'base', 'situacao', '01-qual-e-a-situacao.json'), encoding='utf-8')))
print('a ficha completa: %d letras · o livro da leitura: %d letras · %d frases\n' % (len(quem), len(livro), len(D)))
def le(livro_, frente, frase, cands):
    forma = dict(forma0, properties=dict(forma0['properties'], mais_proxima={'type': 'string', 'enum': [str(k + 1) for k in range(len(cands))]}))
    corpo = frente + 'CONVERSA:\ncliente: ' + frase + '\n\nSITUAÇÕES CANDIDATAS:\n' + '\n'.join('[%d] %s — %s' % (k + 1, a, b) for k, (a, b) in enumerate(cands))
    f, seg, _n, _t = maior.usa(maior.PORTA)(livro_, corpo, forma, 300, forcas={'mais_proxima': r'\d'}, estado=True)
    m = str(f.get('mais_proxima') or ''); c = ((f.get('_forca') or {}).get('mais_proxima') or [None])[0]; e = (f.get('_estado') or [None])[0]
    j = juiz.nota(e, c and c[0])
    return '%-44s bate: %-3s · o juiz: %s · %.1f s · "%s"' % (cands[int(m) - 1][0][:44] if m.isdigit() else '?', f.get('bate'), ('%.2f' % j[0]) if j else 'não julgou', seg, str(f.get('interpretacao'))[:70])
for frase, caso in D:
    C = aprende.mesa(frase, 'argus', 'dono')[:N]; cands = [aprende.candidata(f) for f in C]
    print('"%s"\n   na conversa: %s%s' % (frase[:110], caso.get('degrau'), ' · ' + str(caso.get('gaveta'))[:50] if caso.get('gaveta') else ''))
    if not cands: print('   (sem candidata)\n'); continue
    print('   A como era  : ' + le(livro01, '', frase, cands))
    print('   B como ficou: ' + le(livro, maior.na_mesa(quem), frase, cands) + '\n')
