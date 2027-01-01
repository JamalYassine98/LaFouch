# ARGUS · prova do MAPA DO APP (setor_app/mapa_do_app.py, dono 01/01). Duas partes: o que o dono aprovou (docs/APP-MAPA.md §6, de 29/11), e que
# telas uma mudança no código alcança: cada estrago é posto de propósito numa cópia do app, e o mapa tem de acusar as telas certas, e só elas.
# Usa o mapa desta máquina; onde nenhum olho andou, anda por quatro telas primeiro (uns 20 s). Não escreve em lugar nenhum fora de /tmp.
import os, sys, json, tempfile, shutil
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.path.join(A, 'motor'), os.path.join(A, 'setor_app')]
import mapa_do_app as mapa, retrato
R = []
def ok(nome, cond, diz=''): R.append((nome, bool(cond))); print(('ok    ' if cond else 'FALHA ') + nome + (' · %s' % (diz,) if diz and not cond else ''))


def o_aprovado():
    ids = sorted(f[:-5] for f in os.listdir(retrato.P_APP) if f.endswith('.json')); P = [json.load(open(os.path.join(retrato.P_APP, i + '.json'))) for i in ids]; D = mapa.desvios()
    ok('há uma linha para cada retrato do app (%d)' % len(ids), not set(ids) - set(D), set(ids) - set(D)); ok('a tabela não tem retrato que não existe', not set(D) - set(ids), set(D) - set(ids))
    ok('Caixa guardou o D03 (o "+ Novo objetivo")', D['app-caixa'] == ['D03']); ok('Dashboard sem desvio', D['app-dashboard-dia'] == [])
    av = mapa.avisos(P, set(), D); av2 = mapa.avisos(P, {('app-caixa', 'escuro'), ('app-dashboard-dia', 'escuro')}, D)
    ok('aviso de desvio aberto para cada retrato com D', len([a for a in av if 'desvio aberto' in a]) == sum(1 for i in ids if D[i])); ok('sem diferença = não diz que a tela mudou', not any('MUDOU' in a for a in av))
    ok('Caixa diferente do retrato = aviso de conserto a conferir', any(a.startswith('Caixa:') and 'MUDOU' in a for a in av2)); ok('tela diferente SEM desvio não vira aviso (continua só a FALHA do comparador)', not any(a.startswith('Dashboard') for a in av2))
    t = open(mapa.DESVIOS[0], encoding='utf-8').read(); d = tempfile.mkdtemp(prefix='argus-mapa-')
    def com(a, b): f = os.path.join(d, 'm.md'); open(f, 'w', encoding='utf-8').write(t.replace(a, b)); return f
    try:
        ok('D fechado no mapa → o retrato deixa de ter desvio', mapa.desvios(com('| app-caixa | Caixa | D03 |', '| app-caixa | Caixa | — |'))['app-caixa'] == [])
        ok('retrato novo sem linha no mapa é visto', any('app-vendas' in a for a in mapa.avisos(P, set(), mapa.desvios(com('| app-vendas | Vendas | — |\n', '')))))
        try: mapa.desvios(com(mapa.DESVIOS[1], '## 6. Outra coisa')); ok('mapa sem a seção 6 para a rodada', False)
        except SystemExit: ok('mapa sem a seção 6 para a rodada', True)
    finally: shutil.rmtree(d)


def o_alcance(M):
    """cada estrago numa cópia do código: que telas o mapa acusa?"""
    base, d = M['app'], tempfile.mkdtemp(prefix='argus-mapa-'); L = open(os.path.join(base, 'app.js'), encoding='utf-8').read().split('\n'); quantos = len(M['lugares'])
    parte = {p[0]: p for p in M['partida']['partes']}; f = parte['fxSerie']; M = dict(M, arquivos={}); CSS = mapa.regras(base); regra = next(r for r in CSS if r[0].startswith('.fxTop'))
    def com(**muda):
        for x in mapa.CODIGO: t = open(os.path.join(base, x), encoding='utf-8').read(); g = muda.get(x.split('.')[0]); open(os.path.join(d, x), 'w', encoding='utf-8').write(g(t) if g else t)
        mapa._LIDOS.clear(); mapa._REGRAS.clear(); return mapa.alcanca(M, d)
    def linha(i, g): return lambda t: '\n'.join(L[:i] + [g(L[i])] + L[i + 1:])
    so_cambio = lambda E: E['telas'] and not E['todas'] and all('[fx]' in n or 'desenho' not in T for n, T in E['telas'].items() if not n.startswith(('Dinheiro', ' [inicio]')))
    try:
        E = com(); ok('nada mudou: nenhuma tela', not E['telas'] and not E['todas'] and not E['ninguem'], E)
        E = com(app=lambda t: t.replace('lafouch-v', 'lafouch-v9'), index=lambda t: t); ok('só o número da versão: nenhuma tela', not E['telas'] and not E['todas'], E)
        E = com(app=linha(f[1] + 1, lambda l: l + '   // outro comentário')); ok('só um comentário: nenhuma tela', not E['telas'] and not E['todas'], E)
        E = com(app=linha(f[1] + 1, lambda l: l + ' var xx = 1;')); ok('uma linha dentro de uma função do Câmbio: o Câmbio, e não o app inteiro', 'Câmbio [fx]' in E['telas'] and so_cambio(E), list(E['telas']) + E['todas'])
        E = com(app=linha(f[1], lambda l: l + '\n    var yy = 2;')); ok('uma linha nova dentro dela: o mesmo', 'Câmbio [fx]' in E['telas'] and so_cambio(E), list(E['telas']) + E['todas'])
        E = com(app=linha(f[1], lambda l: '  function funcaoNova(a) {\n    return a + 1;\n  }\n' + l)); ok('uma função nova, que ninguém chama: nenhuma tela', not E['telas'] and not E['todas'], E)
        E = com(app=linha(f[1], lambda l: "  document.title = 'x';\n" + l)); ok('código novo que roda ao abrir: o app inteiro', E['todas'], E)
        E = com(style=lambda t: t.replace(regra[3], regra[3][:-1] + ';color:red}', 1)); ok('uma regra do desenho do Câmbio: só o Câmbio', 'Câmbio [fx]' in E['telas'] and so_cambio(E), list(E['telas']))
        E = com(style=lambda t: t + '\n.fxTop{margin:1px}\n'); ok('uma regra nova, numa classe do Câmbio: só o Câmbio', 'Câmbio [fx]' in E['telas'] and so_cambio(E), list(E['telas']))
        E = com(style=lambda t: t + '\n.classeQueNaoHa{margin:1px}\n'); ok('uma regra nova, numa classe que ninguém tem: nenhuma tela', not E['telas'], list(E['telas']))
        E = com(style=lambda t: t + '\nbody{background:#111}\n'); ok('o fundo de tudo: todas as telas', len(E['telas']) == quantos, '%d de %d' % (len(E['telas']), quantos))
        E = com(index=lambda t: t.replace('<html', '<html data-x="1"', 1)); ok('a casca do app: o app inteiro', any('casca' in x for x in E['todas']), E)
        N = json.loads(json.dumps({k: v for k, v in M.items() if k != 'app'})); N['app'] = base; com(app=linha(f[1], lambda l: '// uma linha nova em cima\n' + l)); antes = [x for x in N['partida']['partes'] if x[0] == 'fxSerie'][0][1]
        mapa.envelhece(N, d, '0'); ok('o que não mudou continua valendo, e só anda de linha', [x for x in N['partida']['partes'] if x[0] == 'fxSerie'][0][1] == antes + 1 and not any(v.get('velho') for v in N['lugares'].values()))
    finally: shutil.rmtree(d); mapa._LIDOS.clear(); mapa._REGRAS.clear()


def a_escolha(M):
    """a tela que bateu, e cujo código é o mesmo, não se abre de novo"""
    M = json.loads(json.dumps({k: v for k, v in M.items() if k != 'app'})); P = [x for x in mapa._retratos() if mapa.lugar_de(M, x)][:3]; [M['lugares'][mapa.lugar_de(M, x)].pop('igual', None) for x in P]; quais = lambda *a, **k: [r['id'] for r, _ in mapa.a_conferir(M, P, *a, **k)]
    ok('nenhuma bateu ainda: abre todas', quais() == [x['id'] for x in P]); [mapa.bateu(M, x) for x in P]; ok('todas bateram, e nada mudou: não abre nenhuma', quais() == [])
    E = {'telas': {mapa.lugar_de(M, P[1]): {'desenho': ['x']}}, 'todas': [], 'ninguem': []}; ok('mudou o código de uma: abre essa (e o Início)', P[1]['id'] in quais(E) and P[2]['id'] not in quais(E), quais(E))
    ok('o pedido diz uma: ela vai sempre', quais(None, [P[2]['tela']]) == [P[2]['id']]); ok('a mudança alcança o app inteiro: abre todas', quais({'telas': {}, 'todas': ['x'], 'ninguem': []}) == [x['id'] for x in P])
    P[0]['aprovacao'] = 'outra'; ok('o retrato aprovado mudou: confere de novo', quais() == [P[0]['id']])


if __name__ == '__main__':
    o_aprovado(); M = mapa.le()
    if not M.get('app'):
        import esboco, abrir; www = esboco.hoje(); M = {'versao': '0', 'lugares': {n: {'passos': p, 'tocaveis': []} for n, p in (('Dinheiro [grp]', [['aba', 3]]), ('Câmbio [fx]', [['aba', 3], ['toca', 'Câmbio Cotações e trocas ›', 0]]), ('Ajustes [ajustes]', [['aba', 4]]))}}
        mapa.falta = lambda M, ja=(), _f=mapa.falta: _f(M, ja, 0); mapa.passeia(www, abrir.porta_hoje(), M)
    o_alcance(M); a_escolha(M)
    n = sum(1 for _, v in R if v); print('%d de %d' % (n, len(R))); sys.exit(0 if n == len(R) else 1)
