import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A MEMÓRIA, PARTE 2 (TRACO, 19/12; dono: "pode eliminar esses 35 e 12" — memoria/LEIA.md §7): APAGAR 47 regras.
#   12 do Estuda que VALIAM: 3 gêmeas tortas ("não repita 'Bom dia, senhor.'"), 8 que redizem os livros (o dono repetiu · fato só com
#      fonte) com casos de um dia presos dentro, 1 do Ultra (manda "confirmar" US$ 200 sem checar). FICAM 2: "'Tela*' é correção" e o Google Flow.
#   35 que já NÃO valiam e ninguém lê: 27 'aprimorada' (versões velhas do Estuda) e 8 'aposentada' dos livros.
# A cópia: aprendizado/copias/licoes-antes-apagar-regras-2026-12-19.jsonl.     python3 apaga_regras.py [ver|faz]
import os, json
sys.path.insert(0, casa.memoria()); import aprende
FICAM = ('Só afirmo que o dono pediu algo', 'Pedido de abrir o Google Flow')
regra = lambda l: not l.get('resposta')
doze = lambda l: regra(l) and l.get('de') == 'stella' and l.get('estado') == 'provada' and not (l.get('texto') or '').startswith(FICAM)
velhas = lambda l: regra(l) and l.get('de') == 'stella' and l.get('estado') == 'aprimorada'
livros = lambda l: regra(l) and l.get('de') == 'livro' and l.get('estado') == 'aposentada'
sai = lambda l: doze(l) or velhas(l) or livros(l)
L = aprende._le('licoes.jsonl'); n = [sum(1 for l in L if f(l)) for f in (doze, velhas, livros)]
fica = [l for l in L if regra(l) and l.get('de') == 'stella' and l.get('estado') == 'provada' and not doze(l)]
print('as lições: %d · saem: %d do Estuda valendo, %d aprimoradas, %d aposentadas dos livros · ficam do Estuda: %d' % (len(L), n[0], n[1], n[2], len(fica)))
if n != [12, 27, 8] or len(fica) != 2: print('NÃO SÃO AS 47 QUE EU LI (12, 27, 8; ficam 2): não mexo.'); sys.exit(1)
if sys.argv[1:] == ['faz']:
    copia = os.path.join(aprende.pasta('copias'), 'licoes-antes-apagar-regras-2026-12-19.jsonl')
    with open(copia, 'w', encoding='utf-8') as f: f.writelines(json.dumps(l, ensure_ascii=False) + '\n' for l in L)
    N = aprende._muda('licoes.jsonl', lambda A: [l for l in A if not sai(l)])
    R = [l for l in N if regra(l)]
    print('a cópia: %s (%d linhas) · depois: %d lições · regras: %d %s' % (copia, len(L), len(N), len(R), sorted({(l.get('de'), l.get('estado')) for l in R})))
    for l in R:
        if l.get('de') == 'stella': print('  fica:', l['texto'][:90])
