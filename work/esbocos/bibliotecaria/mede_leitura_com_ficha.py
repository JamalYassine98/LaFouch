import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A RÉGUA DA CERTEZA DO INTELECTO, COM A FICHA NA MESA (TRACO, 19/12; o Intelecto um só, parte 2) — SÓ LEITURA: nada é gravado e o código da
# conversa não muda (lê pelo maior.usa, direto: nem a leitura guardada da parte 1 recebe estas linhas).
# Relê as últimas frases do dono como a conversa lê HOJE (a ficha do robô na frente, a aula mais nova) e mostra, de cada uma: a ficha que
# ele escolhe, o "bate", a CERTEZA dele, a nota do juiz de antes — e o que a conversa guardou como verdade (quem respondeu e a ficha do caso).
# Serve para ver onde a certeza separa o certo do errado, antes de escolher a régua (dono: aprovado em 19/12; "medir antes de escolher").
#   python3 mede_leitura_com_ficha.py [quantas frases, do fim para trás: 28]
import json, os
sys.path[:0] = [casa.memoria(), casa.cerebro()]; import aprende, bibliotecaria
from intelecto import maior
n = int(sys.argv[1]) if len(sys.argv) > 1 else 28
arq = os.path.join(casa.pc_central('memoria'), 'argus.jsonl')   # só lido
L = sorted((json.loads(l) for l in open(arq, encoding='utf-8') if l.strip()), key=lambda x: x.get('em', ''))
D = [(x['texto'], next((y.get('caso') or {} for y in L[k + 1:k + 2] if y.get('de') == 'argus'), {})) for k, x in enumerate(L) if x.get('de') == 'dono' and x.get('texto')][-n:]
if not maior.vivo(): print('O MAIOR NÃO ESTÁ LIGADO — nada lido'); sys.exit(0)
quem = bibliotecaria.quem('argus'); livro, forma0 = maior.aula('situacao'); N = maior.DO_CATALOGO
print('a ficha completa: %d letras · %d frases · a régua do juiz de antes: 0,42\n' % (len(quem), len(D)))
T = []
for frase, caso in D:
    C = aprende.mesa(frase, 'argus', 'dono')[:N]; cands = [aprende.candidata(f) for f in C]
    verdade = str(caso.get('gaveta') or '').split(' (')[0]
    print('"%s"\n   na conversa: %s · a ficha do caso: %s' % (frase[:100], caso.get('degrau'), verdade or '—'))
    if not cands: print('   (sem candidata)\n'); continue
    forma = dict(forma0, properties=dict(forma0['properties'], mais_proxima={'type': 'string', 'enum': [str(k + 1) for k in range(len(cands))]}))
    corpo = maior.na_mesa(quem) + 'CONVERSA:\ncliente: ' + frase + '\n\nSITUAÇÕES CANDIDATAS:\n' + '\n'.join('[%d] %s — %s' % (k + 1, a, b) for k, (a, b) in enumerate(cands))
    f, seg, _n, _t = maior.usa(maior.PORTA)(livro, corpo, forma, 300, forcas={'mais_proxima': r'\d'}, estado=True)
    m = str(f.get('mais_proxima') or ''); c = ((f.get('_forca') or {}).get('mais_proxima') or [None])[0]; e = (f.get('_estado') or [None])[0]
    j = maior.duvida_nota(e, c and c[0]); nome = cands[int(m) - 1][0] if m.isdigit() else '?'; cz = c[0] if c else None
    igual = 'IGUAL' if verdade and nome == verdade else ('OUTRA' if verdade else 'sem ficha no caso')
    print('   agora: %-46s bate: %-3s · a certeza: %s · o juiz de antes: %s · %.1f s · %s\n' % (nome[:46], f.get('bate'), ('%.2f' % cz) if cz is not None else '?', ('%.2f' % j[0]) if j else '?', seg, igual))
    T.append((cz, f.get('bate'), igual, j and j[0]))
print('RESUMO (só as que ele disse que BATE):')
for r in ('IGUAL', 'OUTRA', 'sem ficha no caso'):
    X = sorted(round(c, 2) for c, b, i, _ in T if b == 'sim' and i == r and c is not None)
    print('   %-18s %2d · as certezas: %s' % (r, len(X), X))
print('   disse "não bate": %d' % sum(1 for _, b, _, _ in T if b != 'sim'))
