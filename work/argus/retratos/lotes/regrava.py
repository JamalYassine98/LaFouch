# ARGUS · regravar retratos do app a partir de um commit (28/11 tarde, pedido da IDEIAS/APP): as telas que mudaram por um
# aprovado (ex.: plural "Vendido hoje · 5 vendas", consertos do Início aprovados 26/11 12:28) ganham retrato novo do código que
# implementa o aprovado. Uso:  ARGUS_COMMIT=<commit> python3 retratos/lotes/regrava.py app-inicio app-dashboard-dia
import os, sys, json
A = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(A, 'motor'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import retrato, lote2
from playwright.sync_api import sync_playwright
LUG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lote2_lugares.json')))
with sync_playwright() as pw:
    for id_ in sys.argv[1:]:
        f = os.path.join(retrato.P_APP, id_ + '.json'); velho = json.load(open(f))
        ps = lote2.passos_de(pw, LUG[velho['lugar_mapa']]['caminho'])
        pl = retrato.grava(pw, id_, {'nome': velho['tela'], 'passos': ps, 'cenario': velho.get('cenario', 'normal')}, aprovacao=velho['aprovacao'])
        pl['lugar_mapa'] = velho['lugar_mapa']; retrato.salva(pl)   # a origem de cada foto o motor já grava (dono 30/11 11:38)
        print('regravada', id_, '·', len(pl['ligacoes']), 'ligações ·', [p.split('tocaNome(')[1].split(',')[0] for p in ps if 'tocaNome' in p], flush=True)
