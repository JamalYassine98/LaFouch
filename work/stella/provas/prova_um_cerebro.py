import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# PROVA · UM CÉREBRO SÓ (dono 27/12 03:50-03:56): o intelecto, a memória e a vontade da Stella ligados de ida e volta. Em 26/12 a porta dela para o próprio caderno (minha_vida) saiu do código sem ninguém notar: se um fio
# for cortado outra vez, esta prova acusa. Sem o modelo e sem internet: só olha se cada um chama o outro.
import inspect
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]
import livre, aprende, bibliotecaria, vigia
from intelecto import maior
FIOS = {'a vontade vai à memória, no meio do pensamento': 'busca(quis)' in inspect.getsource(maior.quer), 'conversando, quem busca é ela': '_busca(q)' in inspect.getsource(livre.responde),
        'sozinha, é o mesmo': 'busca=_busca' in inspect.getsource(livre._vive), 'o que ela viveu chega pela ficha que o Intelecto apontou': 'bibliotecaria.apontada(frase)' in inspect.getsource(livre.responde) and 'guarda_contado(' in inspect.getsource(aprende._do_intelecto) and 'ouve_dela()' in inspect.getsource(aprende._do_intelecto),
        'o intelecto entende com a memória e com o que ela quer': 'para_entender(' in inspect.getsource(aprende._do_intelecto) and '_QUER' in inspect.getsource(livre.para_entender) and 'ENTENDEU' in inspect.getsource(bibliotecaria.fio) and "c['entendeu']" in inspect.getsource(aprende.caso),
        'o que ela guardou para o senhor chega com a fala dele': 'esperam(paginas(CX))' in inspect.getsource(livre.responde) and 'esperar' in livre.PODE,
        'ela pensa antes de querer, e desenvolve antes da fala': all(x in inspect.getsource(maior.quer) for x in ("'penso'", "P['desenvolve']", "trama=F['trama']")),
        'o que ela pensou fica com a fala, e volta': "q['pensou']" in inspect.getsource(livre.responde) and "c['pensou']" in inspect.getsource(aprende.caso) and 'PENSOU' in inspect.getsource(bibliotecaria.fio) and 'pensou=' in inspect.getsource(vigia),
        'o que ela guardou, ela relê antes de querer de novo': 'for g in tinha]' in inspect.getsource(livre._vive), 'do que ela gostou fica no diário': "q.get('gostei')" in inspect.getsource(livre._vive),
        'o que ela lembrou chega à mão': "q.get('lembrou')" in inspect.getsource(livre._vive) and "q.get('lembrou')" in inspect.getsource(livre.desenha)}
for n, ok in FIOS.items(): print('ok ' if ok else 'FIO CORTADO', n)
sys.exit(0 if all(FIOS.values()) else 1)
