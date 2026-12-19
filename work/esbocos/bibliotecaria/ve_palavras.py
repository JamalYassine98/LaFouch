import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A OLHADA DA MONTAGEM DE PALAVRAS (TRACO, 19/12; dono: "por que você não pega algo que tá na própria memória?" · "Pode fazer a leitura, e
# dali montar de verdade") — SÓ LEITURA, nada gravado, nada do Argus muda. Duas frases do dono de hoje; na mesa do Intelecto maior vai o que
# a MEMÓRIA tem: a ficha de sempre + as PALAVRAS do dicionário de gírias e abreviações dela (cerebro/intelecto/lingua.json — hoje só usado
# para entender). Dois livros: o de hoje · o de palavras (work/esbocos/montagem-serve/solta.json: a informação da mesa, as palavras dele).
#      python3 ve_palavras.py
import json, os
sys.path[:0] = [casa.memoria(), casa.cerebro()]; from intelecto import maior, porta
hoje = maior.aula('montar-frase'); c = json.load(open(os.path.join(casa.raiz(), 'work', 'esbocos', 'montagem-serve', 'solta.json'), encoding='utf-8'))
LIVROS = [('o livro de HOJE', hoje[0], hoje[1]), ('o livro de PALAVRAS', c['livro'] + '\n\n' + c['pedido'], c['formulario'])]
if not maior.vivo(): print('O MAIOR NÃO ESTÁ LIGADO — nada lido'); sys.exit(0)
anota = maior.usa(maior.PORTA); D = porta._vocabulario()[2]
def dic(palavras):   # as entradas do dicionário da memória, como ela as guarda
    return ' | '.join('%s = %s' % (w, D[w].get('pt') or next(iter(D[w].values()))) for w in palavras if w in D)
FICHA = '[1] situação: robo-entende-girias\n    respostas: Entendo a maioria, senhor. | Sim. O senhor fala, eu acompanho. | Pego, senhor. Se não pegar, pergunto.'
CASOS = [('O que significa kd vc?', dic(['kd', 'vc'])),
         ('Poderia me dizer algumas gírias e abreviações que você conhece?', dic(list(D)[:40][::3]))]
for frase, palavras in CASOS:
    print('\n\n#### O DONO: %s\n   as palavras que a memória tem (o dicionário dela): %s' % (frase, palavras))
    corpo = 'CONVERSA:\ncliente: %s\n\nMEMÓRIA:\n%s\n[2] situação: dicionario-de-girias-e-abreviacoes\n    respostas: %s' % (frase, FICHA, palavras)
    for nome, livro, forma in LIVROS:
        g = anota(livro, corpo, forma, 300)[0]
        print('\n== %s\n   entendeu: %s\n   serve: %s · peças: %s · tipo: %s\n   FALA: %s' % (nome, g.get('interpretacao'), g.get('serve'), g.get('pecas'), g.get('tipo'), g.get('fala')))
