# AS CÂMERAS VEEM O OLHO ENQUANTO ELE TRABALHA (dono 26/12: "cade as cameras????", "está BUGADO"). O registro de um olho cresce megas depois
# da chamada dele; a leitura tem de continuar sabendo que ele está aberto, até a resposta dele chegar.
#   python3 work/stella/provas/prova_cameras.py
import json, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import casa
sys.path.insert(0, casa.central())
import trabalho

olho = casa.OLHOS_TODOS[2]   # a cadeira que o Argus deu a este olho no pedido (28/12: os olhos sem nome — a ficha é uma só, "olho")
arq = os.path.join(tempfile.mkdtemp(), 'x.saida')


def linha(*blocos):
    return json.dumps({'message': {'content': list(blocos)}}) + '\n'


def poe(txt):
    open(arq, 'a', encoding='utf-8').write(txt)


class Log:
    name = arq


e = {'log': Log}
chamada = linha({'type': 'tool_use', 'id': 't1', 'name': 'Agent', 'input': {'subagent_type': casa.OLHO.lower(), 'description': 'desenhando', 'prompt': 'Você é o %s. Desenhe a tela.' % olho}})
certas = []


def confere(nome, certo):
    certas.append(certo); print('%s  %s' % ('ok ' if certo else 'ERRO', nome))


poe(chamada[:20]); confere('a linha pela metade ainda não conta', trabalho._olhos_do_argus(e) == {})
poe(chamada[20:]); confere('o olho chamado aparece', trabalho._olhos_do_argus(e) == {olho: 'desenhando'})
poe(linha({'type': 'text', 'text': 'x' * 5000}) * 700)   # uns 3,5 MB de trabalho dele
confere('continua aparecendo depois de megas', trabalho._olhos_do_argus(e) == {olho: 'desenhando'})
poe(linha({'type': 'tool_result', 'tool_use_id': 't1'})); confere('some quando responde', trabalho._olhos_do_argus(e) == {})
poe(linha({'type': 'tool_use', 'id': 't2', 'name': 'Agent', 'input': {'subagent_type': casa.OLHO.lower(), 'description': 'lendo'}}))
confere('sem cadeira no pedido, a câmera é a 1ª livre depois da do próprio Argus', trabalho._olhos_do_argus(e) == {casa.OLHOS_TODOS[1]: 'lendo'})
poe(linha({'type': 'tool_use', 'id': 't3', 'name': 'Agent', 'input': {'subagent_type': 'Explore', 'description': 'buscando'}}))
confere('outro ajudante não é olho', trabalho._olhos_do_argus(e) == {casa.OLHOS_TODOS[1]: 'lendo'})
confere('as cadeiras usadas ficam guardadas até o pedido ser entregue (o cômodo do olho só fecha aí)', e.get('cadeiras') == {olho, casa.OLHOS_TODOS[1]})
print('%d de %d' % (sum(certas), len(certas))); sys.exit(0 if all(certas) else 1)
