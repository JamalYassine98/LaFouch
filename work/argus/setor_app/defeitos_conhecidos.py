# ARGUS · grava os DEFEITOS CONHECIDOS de cada planta do app (motor/conhecidos.py), pelo mesmo toque e o mesmo medidor da porta
# completa (todos os aparelhos × claro/escuro × 3 letras). Só lê o app; não muda tela nem dado.
# Uso: python3 setor_app/defeitos_conhecidos.py [id …]     (sem id = todas as plantas do app; várias de uma vez em paralelo: um id por processo)
import os, sys, json
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planta, toques, familia, conhecidos, sim, aparelhos, modos
APARELHOS = [aparelhos.DONO, 'celular 320', 'celular 430', 'tablet 768', 'PC 1440']
def grava(pw, pl):
    tq = sorted({conhecidos.chave(a, b) for a, b in toques.confere(pw, pl) if toques.APROVADO not in a})
    tela = planta.tela_de(pl); md = set(); nav = sim.navegador(pw)
    try:
        for apar in APARELHOS:
            for tema in modos.TEMAS:
                for f in modos.LETRAS:
                    b, pg = planta._abre_tela(pw, tela, tema, None, aparelho=apar, navegador=nav, letra=f)
                    for x in familia.mede_tela(pl['tela'], pg.evaluate(familia.COLETA)): md.add(conhecidos.chave(x[0], x[2], x[3] if len(x) > 3 else ''))
                    b.close()
    finally: nav.close()
    pl['conhecidos'] = {'toques': tq, 'medidor': sorted(md), 'gravado': __import__('time').strftime('%d/%m/%Y %H:%M')}
    planta.salva(pl); return len(tq), len(md)
if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    ids = sys.argv[1:] or sorted(f[:-5] for f in os.listdir(planta.P_APP) if f.endswith('.json'))
    with sync_playwright() as pw:
        for id_ in ids:
            pl = json.load(open(os.path.join(planta.P_APP, id_ + '.json'))); n = grava(pw, pl)
            print('conhecidos', id_, '· toques %d · medidor %d' % n, flush=True)
