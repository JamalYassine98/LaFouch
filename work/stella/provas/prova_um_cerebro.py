import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# PROVA · UM CÉREBRO SÓ (dono 27/12 03:50-03:56): o intelecto, a memória e a vontade da Stella ligados de ida e volta. Em 26/12 a porta dela para o próprio caderno (minha_vida) saiu do código sem ninguém notar: se um fio
# for cortado outra vez, esta prova acusa. Sem o modelo e sem internet: só olha se cada um chama o outro.
import inspect
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]
import livre, aprende, bibliotecaria, vigia
from intelecto import maior
FIOS = {'a vontade vai à memória, no meio do pensamento': 'busca(quis)' in inspect.getsource(maior.quer), 'conversando, quem busca é ela': '_busca(q)' in inspect.getsource(livre.responde),
        'sozinha, é o mesmo': 'busca=_busca' in inspect.getsource(livre._vive), 'a memória é o diário inteiro, as conversas e as aulas': all(x in inspect.getsource(livre.lembra) for x in ('ficou(paginas(', 'lembrancas(', 'estudou(')),
        'o intelecto entende com a memória e com o que ela quer': 'para_entender(' in inspect.getsource(aprende._do_intelecto) and 'ao_ouvir(' in inspect.getsource(livre.para_entender) and all(x in inspect.getsource(livre.ao_ouvir) for x in ('lembra(', '_QUER')), 'o que ela lembrou ao ouvir segue até o pensar e o querer': 'ao_ouvir(frase)[0]' in inspect.getsource(livre.responde) and 'O QUE ISTO ME FEZ LEMBRAR' in inspect.getsource(maior.quer),
        'o que ela guardou para o senhor chega com a fala dele': 'esperam(paginas(CX))' in inspect.getsource(livre.responde) and 'esperar' in livre.PODE,
        'ela pensa antes de querer, e desenvolve antes da fala': all(x in inspect.getsource(maior.quer) for x in ("'penso'", "P['desenvolve']", "trama=F['trama']")),
        'o que ela pensou fica com a fala, e volta': "q['pensou']" in inspect.getsource(livre.responde) and "c['pensou']" in inspect.getsource(aprende.caso) and 'PENSOU' in inspect.getsource(bibliotecaria.fio) and 'pensou=' in inspect.getsource(vigia),
        'o que ela guardou, ela relê antes de querer de novo': 'for g in tinha]' in inspect.getsource(livre._vive), 'o que ela pensou na conversa segue com ela, até a mão que escreve': "u['pensou']" in inspect.getsource(livre._vive) and "q.get('penso')" in inspect.getsource(livre._vive), 'a conversa é uma leitura só, também quando ela pergunta sozinha': 'fio(casa.STELLA)' in inspect.getsource(livre._duvida), 'do que ela gostou fica no diário': "q.get('gostei')" in inspect.getsource(livre._vive),
        'a procura nas conversas é uma só, para ela e para os outros': 'bibliotecaria.lembrancas(' in inspect.getsource(aprende.para_o_cerebro) and not hasattr(aprende, 'exemplos'),
        'o que ela lembrou chega à mão': "q.get('lembrou')" in inspect.getsource(livre._vive) and "q.get('lembrou')" in inspect.getsource(livre.desenha)}
for n, ok in FIOS.items(): print('ok ' if ok else 'FIO CORTADO', n)
sys.exit(0 if all(FIOS.values()) else 1)
