# PROVA DA ENTRADA DA ESCOLA (escola/entrada.py, 19/12): a regra que espera na folha só entra na memória depois de provada — e a prova
# pergunta SÓ os casos que a regra toca, não paga o "antes" duas vezes e não cai na sorte do motor (2 de 3). Tudo de mentira: a memória,
# o banco de casos e quem responde.   python3 prova_entrada.py
import os, sys, json, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
T = tempfile.mkdtemp(prefix='prova_entrada_'); os.environ['STELLA_PC'] = T   # nunca a Central de verdade
sys.path[:0] = [L + '/work/stella', L + '/work/stella/escola', L + '/work/stella/memoria', L + '/work/stella/base']
import casa, guarda, aprende, estudo, placar, entrada
aprende.PASTA = os.path.join(T, 'mem', 'aprendizado'); estudo.PASTA = os.path.join(T, 'mem', 'aprendizado'); placar.ARQ = os.path.join(T, 'mem', 'placar.jsonl')
casos = []; ok = 0
def caso(nome, cond, det=''):
    global ok; ok += bool(cond); casos.append(('ok    ' if cond else 'FALHA ') + nome + ('' if cond else ' — %s' % (det,)))
BANCO = {'argus': [{'id': 'mae', 'erro': 'apresentar', 'msg': 'Argus, quero te apresentar a minha mãe'},
                   {'id': 'conta', 'erro': 'conta', 'msg': 'Argus, quantas telas faltam das 27?'},
                   {'id': 'botao', 'erro': 'tela', 'msg': 'Argus, para que serve o botão redondo?'}]}
entrada.banco = lambda a: BANCO.get(a, [])
def item(i, texto, area='argus', **novo):
    return {'id': i, 'area': area, 'pergunta': 'p ' + i, 'dificuldade': 'medio', 'prioridade': 1, 'estado': 'folha', 'tentativas': 0,
            'novo': dict({'tipo': 'regra', 'de': 'stella', 'texto': texto, 'fonte': 'a ficha', 'toca': []}, **novo)}
MAE = 'Quando o dono apresentar a mãe, cumprimente a mãe com calor.'
PERG = []
def resp(certo):   # quem responde de mentira: certo(área, caso, a memória tem a lição da mãe?) → acertou?
    def r(a, c):
        tem = MAE in aprende.licoes(a, c['msg'], quem='dono'); PERG.append((c['id'], tem)); return bool(certo(c, tem)), 'disse %s' % c['id']
    return r
def poe(*itens): aprende._muda('licoes.jsonl', lambda _: []); estudo.muda(lambda _: list(itens)); PERG.clear()

# 1 · a folha não lida pelo professor não entra
poe(item('r1', MAE))
r = entrada.entrada(responde=resp(lambda c, tem: True))
caso('1 a linha que o professor ainda não leu NÃO vai à escola', r == {'linhas': 0} and not aprende._le('licoes.jsonl') and not PERG, r)
caso('1 o professor lê: "serve" marca a linha; a folha mostra as lidas e as não lidas', estudo.leu(['r1']) == 1 and [x['id'] for x in estudo.folha(lidas=True)] == ['r1'] and estudo.folha(lidas=False) == [])
# 2 · só o caso que a regra toca é perguntado; passou: entra e a folha esvazia
r = entrada.entrada(responde=resp(lambda c, tem: True))
caso('2 SÓ O QUE A REGRA TOCA: dos 3 casos do banco, só o da mãe é perguntado (antes e no ensaio)', PERG == [('mae', False), ('mae', True)] and r['tocados'] == 1 and r['perguntas'] == 2, (PERG, r))
Li = aprende._le('licoes.jsonl'); F = estudo.le()
caso('2 passou: a regra ENTRA na memória, provada, com o carimbo e o item', len(Li) == 1 and Li[0]['texto'] == MAE and Li[0]['estado'] == 'provada' and Li[0]['de'] == 'stella' and Li[0].get('item') == 'r1', Li)
caso('2 e a linha SAI da folha (o item fica feito, sem o novo)', F[0]['estado'] == 'feito' and 'novo' not in F[0] and not estudo.folha(), F)
caso('2 o ensaio não deixou nada para trás nem tocou a memória antes da hora (a de verdade só tem a que entrou)', aprende.PASTA == os.path.join(T, 'mem', 'aprendizado') and aprende._conversa().PASTA == os.path.join(T, 'mem', 'memoria'))
# 3 · o "antes" já pago não se paga de novo
G = entrada.guardado()
caso('3 a resposta de cada caso fica guardada com a marca das lições escolhidas', ('argus', 'mae') in G and G[('argus', 'mae')]['ok'] is True and G[('argus', 'mae')]['com'] == entrada.marca(entrada.escolhidas('argus', BANCO['argus'][0])), G)
OUTRA = 'Ao apresentar a mãe do dono, diga o seu nome: Argus.'
estudo.muda(lambda _: [item('r2', OUTRA, lido='serve')]); PERG.clear(); import bibliotecaria; _junta = bibliotecaria.vizinha; bibliotecaria.vizinha = lambda *a, **k: None
r = entrada.entrada(responde=resp(lambda c, tem: True))
caso('3 O ANTES NÃO SE PAGA DUAS VEZES: a regra seguinte no mesmo caso pergunta só 1 vez (o ensaio)', [p[0] for p in PERG] == ['mae'] and r['perguntas'] == 1 and len(aprende._le('licoes.jsonl')) == 2, (PERG, r))
# 4 · piorou de verdade (2 de 3): a regra volta ao professor com o que ela errou; a outra entra
poe(item('boa', 'O botão redondo ao lado do título serve para adicionar.', lido='serve'), item('ruim', MAE, lido='serve'))
r = entrada.entrada(responde=resp(lambda c, tem: not (c['id'] == 'mae' and tem)))
Li = aprende._le('licoes.jsonl'); F = {x['id']: x for x in estudo.le()}
caso('4 PIOROU (errou 3 de 3 no ensaio): a regra culpada NÃO entra; a outra, que tocou outro caso, entra', [l['texto'] for l in Li] == ['O botão redondo ao lado do título serve para adicionar.'] and r['entram'] == 1 and r['voltam'] == 1, (Li, r))
caso('4 a culpada VOLTA AO PROFESSOR: fica na folha, sem o "lido", com o que ela errou', F['ruim']['estado'] == 'folha' and 'lido' not in F['ruim']['novo'] and F['ruim']['novo']['errou'][0]['caso'] == 'mae' and F['boa']['estado'] == 'feito', F)
caso('4 o caso da mãe foi perguntado 1 (antes) + 3 (o ensaio, 2 de 3) vezes', [p for p in PERG if p[0] == 'mae'] == [('mae', False)] + [('mae', True)] * 3, PERG)
# 5 · a sorte do motor: errou 1 vez e acertou 2 — não piorou
poe(item('sorte', MAE, lido='serve')); V = iter([False, True, True])   # (o 'antes' deste caso, com a memória vazia, já estava guardado do 4: certo)
r = entrada.entrada(responde=resp(lambda c, tem: next(V)))
caso('5 CONTRA A SORTE: certo antes, errado 1 vez no ensaio e certo nas outras 2 — entra', r['entram'] == 1 and r['voltam'] == 0 and r['perguntas'] == 3 and len(aprende._le('licoes.jsonl')) == 1, r)
# 6 · já errava antes: a regra não é culpada
poe(item('ja', MAE, lido='serve'))
r = entrada.entrada(responde=resp(lambda c, tem: False))
caso('6 o caso que JÁ ERRAVA e continua errado não barra a regra', r['entram'] == 1 and r['voltam'] == 0 and r['perguntas'] == 2, r)
# 7 · a regra que não toca nenhum caso entra sem gastar pergunta; a área sem prova fica pendente
poe(item('nada', 'Frete: Assunção nas terças.', lido='serve'), item('ti', 'O câmbio fecha às 17h.', area='titan', lido='serve'))
r = entrada.entrada(responde=resp(lambda c, tem: 1 / 0))
Li = {l['robo']: l for l in aprende._le('licoes.jsonl')}
caso('7 a regra que não toca caso nenhum: ZERO perguntas, entra provada; a da área SEM prova (Titan) entra PENDENTE para o dono', r['perguntas'] == 0 and r['entram'] == 2 and Li['argus']['estado'] == 'provada' and Li['titan']['estado'] == 'pendente', (r, Li))
# 8 · a lição do dono manda; só ver não grava
bibliotecaria.vizinha = _junta
aprende._muda('licoes.jsonl', lambda _: [{'robo': 'argus', 'texto': 'Quando o dono apresentar a mãe, cumprimente a mãe com calor e respeito.', 'de': 'dono', 'estado': 'aprovada'}]); estudo.muda(lambda _: [item('dd', MAE, lido='serve')])
r = entrada.entrada(responde=resp(lambda c, tem: True)); F = estudo.le()
caso('8 parece com uma lição do DONO: não entra, sai da folha e o item vai para o dono', len(aprende._le('licoes.jsonl')) == 1 and F[0]['estado'] == 'dono' and 'novo' not in F[0] and r['ficam'] == 1, (r, F))
poe(item('ver', MAE, lido='serve'))
r = entrada.entrada(responde=resp(lambda c, tem: True), so_ver=True)
caso('8 só ver: conta, e não grava nada (a memória e a folha ficam como estavam)', r['entram'] == 1 and not aprende._le('licoes.jsonl') and estudo.folha(lidas=True), r)
caso('8 o professor diz que NÃO serve: a linha sai da folha e não entra', estudo.leu(['ver'], serve=False) == 1 and estudo.le()[0]['estado'] == 'recusada' and not estudo.folha())
# 9 · a regra que TOCA outra área é provada também no banco dela
BANCO['titan'] = [{'id': 'cambio', 'erro': 'preço', 'msg': 'Titan, o preço da tela mudou com o câmbio?'}]
PRECO = 'Preço da tela diferente do aprovado: avise o Titan.'
poe(item('toca', PRECO, lido='serve', toca=['titan']))
r = entrada.entrada(responde=resp(lambda c, tem: c['id'] != 'cambio' or PRECO not in aprende.licoes('titan', c['msg'], quem='dono')))
caso('9 a regra do Argus que TOCA o Titan piorou o caso DELE: não entra (volta ao professor com o caso do Titan)', r['voltam'] == 1 and r['entram'] == 0 and not aprende._le('licoes.jsonl') and estudo.le()[0]['novo']['errou'][0]['caso'] == 'cambio', (r, estudo.le()))
print('\n'.join(casos)); print('prova_entrada: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
