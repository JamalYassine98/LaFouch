# PROVA · A LEITURA DOS ERROS PELO ARGUS (gravador, parte 3 — aprovado 06/12 00:32): repetidos viram UM caso com a contagem; o oficial é
# urgente desde a 1ª; a Stella só explica (grátis) e, sem certeza, fica o que as regras sabem; o caso vira Pendência e só é relido
# quando muda. Sem rede: registro e Stella de mentira.
import os, sys
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella/robos/argus/motor', L + '/work/stella/cerebro', L + '/work/stella/base']
import casos, cotas
ok = 0; res = []
def caso(n, c, d=''):
    global ok; ok += bool(c); res.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
def rel(ts, erro='Cannot read properties of undefined (reading \'nome\') #12', ponto='97-vendas.js:812', tela='vendas · venda', acao='salvarVenda Salvar', canal='teste', v='655'):
    return {'ts': '2026-12-06T%s:00Z' % ts, 'erro': erro.replace('#12', ts[-2:]), 'pilha': 'TypeError\n    at salva (http://lafouch-teste:8886/%s:7)\n    at x (http://a/b.js:1:1)' % ponto,
            'tela': tela, 'acao': acao, 'canal': canal, 'v': v, 'aparelho': 'Android 14'}
R = [rel('09:10'), rel('09:40'), rel('11:42'), rel('10:05', erro='Long task 1400 ms', ponto='98-pecas.js:44', tela='estoque', acao='')]
C = casos.agrupa(R)
caso('o mesmo erro no mesmo ponto (números diferentes) = UM caso, com a contagem', len(C) == 2 and C[0]['vezes'] == 3, [(c['id'], c['vezes']) for c in C])
caso('3 vezes = urgente e vem primeiro; 1 vez no Teste = atenção', C[0]['grave'] and not C[1]['grave'])
caso('desde / última vez certos', (C[0]['primeiro'][11:16], C[0]['ultimo'][11:16]) == ('09:10', '11:42'))
C2 = casos.agrupa([rel('08:00', ponto='98-pecas.js:44', erro='x', canal='oficial')])
caso('no app OFICIAL é urgente desde a 1ª vez (é a loja de verdade)', C2[0]['grave'])
caso('o mesmo erro no Teste e no oficial é o mesmo caso (sem o endereço do servidor)', casos.assinatura(rel('09:10')) == casos.assinatura(rel('09:10', canal='oficial')))
PERG = []
def stella(t): PERG.append(t); return {'resposta': {'titulo': 'Venda não salvou porque o cliente estava vazio e mais', 'causa': 'a venda sem cliente escolhido', 'porque': 'Em todas as 3 vezes o toque foi Salvar sem cliente.', 'certeza': 0.8}}
l = casos.le(C[0], stella)
caso('a Stella lê com o registro (erro, ponto, tela, último toque, contagem)', '97-vendas.js:812' in PERG[0] and 'salvarVenda' in PERG[0] and '"vezes": 3' in PERG[0].replace("'", '"'))
caso('o título cabe (até 28 letras: a linha da Central não encolhe a letra do grupo)', len(l['titulo']) <= 28, l)
l2 = casos.le(C[1], lambda t: {'resposta': None})
caso('Stella sem certeza: fica o que as regras sabem ("Erro em Peças", "sem causa provável ainda")', l2['titulo'] == 'Erro em Peças' and 'sem causa' in l2['causa'], l2)
l3 = casos.le(C[1], lambda t: 1 / 0)
caso('Stella fora do ar: não derruba (o mesmo de sem certeza)', l3['titulo'] == 'Erro em Peças')
p = casos.pendencia(C[0], l)
caso('a Pendência tem o que a Central e a tela do caso desenham (a hora no fuso do dono, 12/12)', p['robo'] == 'argus' and p['sub'] == '3 vezes desde %s' % casos._hora(C[0]['primeiro']) and p['grave'] and p['quem'] == 'OBRA' and p['onde'].startswith('Vendas'), p)
CAD = cotas.CadernoMemoria(); JA = {}; PERG.clear()
f1 = casos.cuida(R, CAD, stella, JA)
caso('cuida: entrega os dois casos na Central', set(f1) == set(CAD.pend) and len(CAD.pend) == 2)
f2 = casos.cuida(R, CAD, stella, JA)
caso('nada novo: não pergunta de novo à Stella (não gasta)', f2 == [] and len(PERG) == 2, (f2, len(PERG)))
f3 = casos.cuida(R + [rel('12:01')], CAD, stella, JA)
caso('o caso repetiu: atualiza a contagem no MESMO lugar (4 vezes)', f3 == [C[0]['id']] and CAD.pend[C[0]['id']]['sub'] == '4 vezes desde %s' % casos._hora(C[0]['primeiro']), CAD.pend.get(C[0]['id']))
# o caso guardado com OUTRO "quem conserta" (o nome de um olho mudou) não conta como entregue: volta a ser entregue com o nome de hoje
class _Cad:
    FS_PEND = 'https://x/v1/projects/p/databases/(default)/documents/stellaPendencias'
    def _http(self, m, u, q): return [{'document': {'name': 'x/stellaPendencias/caso-a', 'fields': {'vezes': {'stringValue': '3'}, 'quem': {'stringValue': casos.QUEM_CONSERTA}}}},
                                      {'document': {'name': 'x/stellaPendencias/caso-b', 'fields': {'vezes': {'stringValue': '2'}, 'quem': {'stringValue': 'NOME-QUE-NAO-EXISTE-MAIS'}}}}]
caso('entregue com o "quem" de hoje = já entregue; com outro nome = entrega de novo', casos.ja(_Cad()) == {'caso-a': 3}, casos.ja(_Cad()))
fonte = open(L + '/work/stella/robos/argus/motor/casos.py').read()
caso('a IA só explica: nada de selo nem de nota', 'selo' not in fonte.replace('o selo', ''))
print('\n'.join(res)); print('prova_casos: %d/%d' % (ok, len(res))); sys.exit(0 if ok == len(res) else 1)
