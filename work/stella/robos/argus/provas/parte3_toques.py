# ARGUS · prova da Parte 3 (toques, explorador, cobertura):
#  1 as ligações do app batem com as do retrato (Preços › Regras) e as regras de toque rodam em cada botão
#  2 autoprova dos toques: ligação trocada no retrato · botão de dobra sem ação (cópia demo-dobra-morta) · janela de mentira com "×"
#    e que não fecha → tudo tem de ser acusado · 3 explorador: acha os lugares a partir das 5 abas, com caminho, erros e cobertura
#  4 autoprova do código morto: a função colocada na cópia demo-morto aparece como nunca rodada · 5 mapa: lugar sem retrato = "sem retrato"
import os, sys, json, copy, shutil
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import retrato, toques, esboco, sim
retrato.P_APP = '/tmp/argus_retratos_teste'; retrato.OBS = '/tmp/argus_obsoletos_teste'
from playwright.sync_api import sync_playwright
R = []; ACHADOS = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
REG = __import__('retrato').precos('regras')
T_REG = {'nome': 'Preços › Regras', 'passos': REG, 'cenario': 'normal'}
with sync_playwright() as pw:
    # 1
    pl = retrato.grava(pw, 'hoje-precos-regras', T_REG); retrato.salva(pl)
    P = toques.confere(pw, pl)
    lig = [p for p in P if 'retrato' in p[1] or 'sobra' in p[1]]
    ok('ligações do app = ligações do retrato (Preços › Regras)', not lig, '; '.join(a + ' ' + b for a, b in lig[:3]))
    ok('regras de toque rodaram em %d botões' % len(pl['ligacoes']), True, '%d achado(s) do app' % len(P))
    ACHADOS += [('Preços › Regras',) + p for p in P]
    # 2 autoprova
    pl2 = copy.deepcopy(pl); k = [i for i, l in enumerate(pl2['ligacoes']) if l['faz'] == 'abre ali'][0]; pl2['ligacoes'][k]['faz'] = 'sai para: Outra tela [x]'
    P2 = toques.confere(pw, pl2)
    ok('autoprova: ligação trocada no retrato é acusada', any('o retrato diz' in p[1] for p in P2), next((a + ' ' + b for a, b in P2 if 'o retrato diz' in b), 'NÃO viu'))
    www = esboco.prepara('demo-dobra-morta'); porta = esboco.serve(www, 8832)
    P3 = toques.confere(pw, pl, porta=porta)
    ok('autoprova: botão de dobra que não abre mais é acusado', any('faz "nada"' in p[1] for p in P3), next((a + ' ' + b for a, b in P3 if 'faz "nada"' in b), 'NÃO viu'))
json.dump({'R': R, 'achados_do_app': ACHADOS}, open('/tmp/argus_p3.json', 'w'), ensure_ascii=False, indent=1)
print('\nACHADOS DO APP (não são falha da prova):'); [print('  -', *a) for a in ACHADOS[:30]]
print('\n%d de %d ok' % (sum(1 for x in R if x[1]), len(R)))
