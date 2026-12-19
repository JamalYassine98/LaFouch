import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# UMA FRASE LIDA DUAS VEZES PELO INTELECTO (TRACO, 19/12; conflito 4, o passo pequeno que o dono aprovou) — SÓ LEITURA, nada é gravado:
# 1) como hoje: a conversa só com a frase do dono · 2) a MESMA mesa de fichas, com a fala do Argus de antes na frente da frase.
# A fala de antes vem do caso guardado (central/memoria/argus.jsonl). O (2) é montado AQUI, só para medir: o código da conversa não muda.
#   python3 le_com_antes.py "um pedaço da frase do dono"
import json, os
sys.path[:0] = [casa.memoria(), casa.cerebro()]; import aprende, intelecto
from intelecto import maior
pedaco = (sys.argv[1] if len(sys.argv) > 1 else 'suas próprias ferramentas').lower()
arq = os.path.join(casa.pc_central('memoria'), 'argus.jsonl')   # só lido
L = sorted((json.loads(l) for l in open(arq, encoding='utf-8') if l.strip()), key=lambda x: x.get('em', ''))
i = next(k for k, x in enumerate(L) if x.get('de') == 'dono' and pedaco in (x.get('texto') or '').lower())
frase = L[i]['texto']; antes = next(x['texto'] for x in reversed(L[:i]) if x.get('de') == 'argus')
print('A FALA DE ANTES (Argus): %s\nA FRASE DO DONO: %s\n' % (antes, frase))
n = maior.DO_CATALOGO; livro, forma0 = maior.aula('situacao')
def mesa(nome, texto):
    C = aprende.mesa(texto, 'argus', 'dono')[:n]; cands = [aprende.candidata(f) for f in C]
    print('\n#### A MESA — %s: %d fichas (com veredito: %d)' % (nome, len(C), sum(1 for f in C if f.get('veredito'))))
    for k, f in enumerate(C): print('  [%d] %s — %s%s' % (k + 1, cands[k][0], cands[k][1][:70], '   ← veredito: %s' % f['veredito'] if f.get('veredito') else ''))
    return cands
def le(nome, conversa, cands):
    forma = dict(forma0, properties=dict(forma0['properties'], mais_proxima={'type': 'string', 'enum': [str(k + 1) for k in range(len(cands))]}))
    lista = '\n\nSITUAÇÕES CANDIDATAS:\n' + '\n'.join('[%d] %s — %s' % (k + 1, a, b) for k, (a, b) in enumerate(cands))
    f, seg, _n, _t = maior.usa(maior.PORTA)(livro, 'CONVERSA:\n' + conversa + lista, forma, 300, forcas={'mais_proxima': r'\d'}, estado=True)
    m = str(f.get('mais_proxima') or ''); c = ((f.get('_forca') or {}).get('mais_proxima') or [None])[0]; e = (f.get('_estado') or [None])[0]
    j = maior.duvida_nota(e, c and c[0])
    print('== %s (%.1f s)\n   entendeu: %s\n   assunto: %s\n   escolheu: [%s] %s · bate: %s · o juiz: %s' % (nome, seg, f.get('interpretacao'), f.get('assunto_do_pedido'), m,
          cands[int(m) - 1][0] if m.isdigit() else '?', f.get('bate'), ('%.2f (a régua %.2f)' % j) if j else 'não julgou'))
if not maior.vivo(): print('O MAIOR NÃO ESTÁ LIGADO — nada lido'); sys.exit(0)
so, conv = 'cliente: ' + frase, 'robô: %s\ncliente: %s' % (antes, frase)
A = mesa('1ª peça só com a FRASE (hoje)', frase)
try: print('   (a 1ª peça lê até %s pedaços de texto)' % intelecto.ligado()['m'].max_seq_length)
except Exception as e: print('   (não li o limite da 1ª peça: %s)' % e)
le('hoje: a frase, mesa da frase', so, A)
B = mesa('1ª peça com a CONVERSA (robô + dono)', conv)
le('a conversa nas DUAS peças', conv, B)
B2 = mesa('1ª peça com a CONVERSA, a frase do dono primeiro', '%s (em resposta a: %s)' % (frase, antes))
le('a conversa nas duas peças (mesa da frase primeiro)', conv, B2)
