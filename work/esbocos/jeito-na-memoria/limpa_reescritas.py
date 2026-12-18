import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A LIMPEZA DAS REESCRITAS (dono 18/12: "Concordo" — o jeito fica na memória): tira da memória as lições que nasceram da reescrita de uma
# resposta colhida por um motor (de='ficha', o caminho que saiu do código em 18/12). As colhidas originais nunca saíram: voltam a valer sozinhas.
# Roda UMA vez, no PC (pedido "estuda"), DEPOIS da cópia de licoes.jsonl (regra 8). Mostra a contagem antes e depois; rodar de novo não muda nada.
#   python3 limpa_reescritas.py          só conta e lista (não grava)
#   python3 limpa_reescritas.py limpa    tira e grava (a nuvem e a cópia do PC, pela guarda)
sys.path.insert(0, casa.memoria()); import aprende, collections
L = aprende._le('licoes.jsonl'); sai = [l for l in L if l.get('de') == 'ficha']; fica = [l for l in L if l.get('de') != 'ficha']
print('ANTES: %d lições · por estado: %s' % (len(L), dict(collections.Counter(l.get('estado') for l in L))))
print('saem %d (de=ficha): %s' % (len(sai), dict(collections.Counter(l.get('estado') for l in sai))))
for l in sai: print('  - [%s] %s | "%s" ← "%s"' % (l.get('estado'), l.get('assunto'), (l.get('resposta') or '')[:70], (l.get('de_colhida') or '')[:70]))
maes = {l.get('de_colhida') for l in sai}; tem = {l.get('texto') for l in fica if l.get('estado') in ('colhida', 'aposentada')}
print('originais guardadas: %d de %d' % (len(maes & tem), len(maes)))
if sys.argv[1:] == ['limpa'] and sai and maes <= tem:
    aprende._grava('licoes.jsonl', fica); D = aprende._le('licoes.jsonl')
    print('DEPOIS: %d lições · por estado: %s · de=ficha: %d' % (len(D), dict(collections.Counter(l.get('estado') for l in D)), sum(1 for l in D if l.get('de') == 'ficha')))
else: print('nada gravado' + ('' if maes <= tem else ' — FALTA a original de alguma: não limpo'))
