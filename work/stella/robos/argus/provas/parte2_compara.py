# ARGUS · prova da Parte 2 (o comparador):
#  1 app × a próprio retrato = 0 diferenças (sem alarme falso), nos dois temas · 2 autoprova: cada estrago colocado numa CÓPIA do retrato
#  tem de aparecer (posição, tamanho, cor, fundo, borda, letra, texto, ícone, peça a mais, peça a menos) · 3 cascata vira UMA diferença
#  4 ruído vira "não conferido", nunca some · 5 esboço demo-iva × app de hoje = o comparador mostra o que falta implementar
import os, sys, json, copy, shutil
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import retrato, compara, esboco
retrato.P_APP = '/tmp/argus_retratos_teste'; retrato.OBS = '/tmp/argus_obsoletos_teste'
from playwright.sync_api import sync_playwright
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
REG = __import__('retrato').precos('regras')
TELAS = {'precos-regras': {'nome': 'Preços › Regras', 'passos': REG, 'cenario': 'normal'},
         'fornecedores': {'nome': 'Fornecedores', 'passos': ["()=>__LF.inicioGo('lotes')"], 'cenario': 'normal'},
         'inicio': {'nome': 'Início', 'passos': [], 'cenario': 'normal'}}
with sync_playwright() as pw:
    PL = {}
    for id_, t in TELAS.items():
        pl = retrato.grava(pw, 'hoje-' + id_, t, com_ligacoes=False); PL[id_] = pl
        d = compara.confere(pw, pl)
        for tema, D in d.items(): ok('app × a próprio retrato = igual · %s · %s' % (t['nome'], tema), not D, '; '.join('%s %s' % (x[0], x[1]) for x in D[:3]))
    # 2 autoprova
    app = PL['precos-regras']['temas']['escuro']['pecas']
    txt = [i for i, p in enumerate(app) if p['tipo'] == 'texto' and p['texto'] and not p['fixo']]
    ic = [i for i, p in enumerate(app) if p['tipo'] == 'icone']
    cx = [i for i, p in enumerate(app) if p['borda'] or p['fundo']]
    k = txt[len(txt) // 2]
    def est(nome, f, espera):
        pl = copy.deepcopy(app); f(pl); D = compara.compara(pl, app)
        ok('autoprova pega: ' + nome, any(espera in x[1] for x in D), '; '.join('%s %s' % (x[0], x[1]) for x in D[:2]) if D else 'NÃO viu')
    est('peça 2 px fora do lugar', lambda pl: pl[k]['caixa'].__setitem__(0, pl[k]['caixa'][0] + 2), 'posição')
    est('peça 1 ponto fora do lugar', lambda pl: pl[k]['caixa'].__setitem__(0, pl[k]['caixa'][0] + 1), 'posição')
    est('tamanho 3 px diferente', lambda pl: pl[k]['caixa'].__setitem__(2, pl[k]['caixa'][2] + 3), 'tamanho')
    est('cor do texto', lambda pl: pl[k].__setitem__('cor', 'rgb(1, 2, 3)'), 'cor')
    est('tamanho da letra', lambda pl: pl[k].__setitem__('letra', ['17px'] + pl[k]['letra'][1:]), 'letra')
    est('texto trocado', lambda pl: pl[k].__setitem__('texto', pl[k]['texto'] + ' x'), 'falta')
    est('peça que o app tem a mais', lambda pl: pl.pop(k), 'sobra')
    est('peça que o app não tem', lambda pl: pl.append(dict(copy.deepcopy(pl[k]), texto='Peça do retrato', caixa=[10, 10, 50, 20])), 'falta')
    est('desenho do ícone', lambda pl: pl[ic[0]]['icone'].__setitem__('geo', pl[ic[0]]['icone']['geo'] + '|circle:cx=1'), 'desenho do ícone')
    est('traço do ícone', lambda pl: pl[ic[0]]['icone'].__setitem__('traco', '3px'), 'traço')
    est('borda/fundo de uma caixa', lambda pl: pl[cx[0]].__setitem__('borda', '2px rgb(9, 9, 9) / 2px rgb(9, 9, 9)') if pl[cx[0]]['borda'] else pl[cx[0]].__setitem__('fundo', 'rgb(9, 9, 9)'), 'borda' if app[cx[0]]['borda'] else 'fundo')
    # 3 cascata
    pl = copy.deepcopy(app); y0 = app[k]['caixa'][1]
    for p in pl:
        if p['caixa'][1] >= y0 and not p['fixo']: p['caixa'][1] -= 20
    D = compara.compara(pl, app); cas = [x for x in D if 'a partir daqui' in x[1]]
    ok('cascata: tudo que desce 20 px vira UMA diferença', len(cas) == 1 and len([x for x in D if 'posição' in x[1]]) <= 1, cas[0][0] + ' · ' + cas[0][1] if cas else str(D[:3]))
    # 4 ruído
    b2 = copy.deepcopy(app); b2[k]['texto'] = b2[k]['texto'] + ' 2'
    D = compara.compara(app, app, compara.ruido(app, b2))
    ok('ruído vira "não conferido", não some', any('não conferido' in x[1] for x in D), '; '.join(x[0] + ' ' + x[1] for x in D[:2]))
    # 5 esboço × hoje
    www = esboco.prepara('demo-iva'); porta = esboco.serve(www, 8831)
    e = retrato.grava(pw, 'demo-iva', TELAS['precos-regras'], porta=porta, com_ligacoes=False)
    D = compara.compara(e['temas']['escuro']['pecas'], app)
    tem = lambda t, o: any(o in x[1] and any(p['texto'] == t for p in x[2] or x[3]) for x in D if isinstance(x[2] or x[3], list))
    ok('esboço × app de hoje: mostra o que falta implementar', tem('IVA', 'falta') and tem('10%', 'falta') and tem('IVA · 10%', 'sobra'), '; '.join(x[0] + ' ' + x[1] for x in D[:4]))
# a peça SEM texto leva o texto mais perto (dono 14/12 08:16: o Argus dizia "caixa sobrando, ícone sobrando")
_t = lambda tx, cx: {'tipo': 'texto', 'texto': tx, 'caixa': cx}
_A = [_t('Notificações', [20, 100, 120, 20]), _t('Chame pelo nome…', [40, 600, 200, 20]),
      {'tipo': 'icone', 'texto': '', 'caixa': [10, 600, 20, 20], 'icone': {'geo': 'g', 'traco': 1, 'cor': 'c'}}, {'tipo': 'caixa', 'texto': '', 'caixa': [0, 590, 300, 40]}]
_D = compara.compara(_A[:1], _A); _N = {compara._nome(p, _A) for p in _A}
ok('peça sem texto: "ícone perto de …" e "caixa em volta de …" (o texto mais perto na mesma tela)', {'“Chame pelo nome…”', 'ícone perto de “Chame pelo nome…”', 'caixa em volta de “Chame pelo nome…”'} <= _N, str(_N))
ok('o que entrou junto é UMA coisa (a barra, com o campo e o ícone)', len(_D) == 1 and len(_D[0][3]) == 3, str([x[:2] for x in _D]))
# a mesma coisa em várias telas se diz uma vez, e a tela em que ela é quase igual aparece com a medida (dono 01/01)
_B = copy.deepcopy(_A); _B[1]['cor'] = 'rgb(230, 240, 251)'; _C = copy.deepcopy(_A); _C[2]['caixa'][0] += 1
_J = compara.junta({'Uma': compara.compara(_A[:1], _A), 'Duas': compara.compara(_A[:1], _A), 'Cor': compara.compara(_A[:1], _B), 'Ponto': compara.compara(_A[:1], _C)})
ok('a mesma coisa em 4 telas: uma linha, com a cor quase igual e o 1 ponto à parte', len(_J) == 1 and _J[0][2] == ['Uma', 'Duas'] and 'cor' in _J[0][3]['Cor'] and '+1.0 px' in _J[0][3]['Ponto'], str(_J))
json.dump(R, open('/tmp/argus_p2.json', 'w'), ensure_ascii=False, indent=1)
print('\n%d de %d ok' % (sum(1 for x in R if x[1]), len(R)))
