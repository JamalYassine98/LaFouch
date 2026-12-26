import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.memoria(), casa.cerebro(), casa.escola()]
# UMA VEZ SÓ (26/12): as situações da própria Stella voltaram todas da prova porque quem as lia era o Argus, que não vê as fichas dela (escola/entrada.py, consertado). Elas voltam a esperar a prova.
import estudo
F = [x for x in estudo.folha() if x.get('area') == casa.STELLA and x.get('tipo') == 'frase' and x['novo'].get('errou') and not x['novo'].get('lido')]
print('voltaram por engano: %d · marcadas de novo para a prova: %d' % (len(F), estudo.leu([x['id'] for x in F]) if F else 0))
