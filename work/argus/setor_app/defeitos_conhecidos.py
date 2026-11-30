# ARGUS · grava os DEFEITOS CONHECIDOS de cada retrato do app (motor/conhecidos.py), pelo mesmo toque e o mesmo medidor da porta
# completa (todos os aparelhos × claro/escuro × 3 letras). Só lê o app; não muda tela nem dado.
# Uso: python3 setor_app/defeitos_conhecidos.py [id …]     (sem id = todas os retratos do app; várias de uma vez em paralelo: um id por processo)
import os, sys, json
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import retrato, toques, familia, conhecidos, sim, aparelhos, modos
APARELHOS = [aparelhos.DONO, 'celular 320', 'celular 430', 'tablet 768', 'PC 1440']
def grava(pw, pl):
    tq = sorted({conhecidos.chave(a, b) for a, b in toques.confere(pw, pl) if toques.APROVADO not in a})
    tela = retrato.tela_de(pl); md = set(); nav = sim.navegador(pw)
    try:
        for apar in APARELHOS:
            for tema in modos.TEMAS:
                for f in modos.LETRAS:
                    b, pg = retrato._abre_tela(pw, tela, tema, None, aparelho=apar, navegador=nav, letra=f)
                    for x in familia.mede_tela(pl['tela'], pg.evaluate(familia.COLETA)): md.add(conhecidos.chave(x[0], x[2], x[3] if len(x) > 3 else ''))
                    b.close()
    finally: nav.close()
    pl['conhecidos'] = {'toques': tq, 'medidor': sorted(md), 'gravado': __import__('time').strftime('%d/%m/%Y %H:%M')}
    retrato.salva(pl); return len(tq), len(md)
def grava_modos(pw, pl):
    """Só os 'outros modos' da porta (reduzir movimento, sem internet) — o mesmo medidor e o mesmo filtro da porta."""
    tela = retrato.tela_de(pl); md = set()
    b, pg = retrato._abre_tela(pw, tela, 'escuro', None, reduzir_movimento=True)
    md |= {conhecidos.chave('reduzir', x[0], x[2]) for x in familia.mede_tela(pl['tela'], pg.evaluate(familia.COLETA), True) if x[0].startswith('mexe')}; b.close()
    b, pg = retrato._abre_tela(pw, tela, 'escuro', None, sem_internet=True)
    md |= {conhecidos.chave('sem internet', x[0], x[2]) for x in familia.mede_tela(pl['tela'], pg.evaluate(familia.COLETA))}; b.close()
    pl.setdefault('conhecidos', {})['modos'] = sorted(md); retrato.salva(pl); return len(md)
if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    ids = sys.argv[1:] or sorted(f[:-5] for f in os.listdir(retrato.P_APP) if f.endswith('.json'))
    with sync_playwright() as pw:
        for id_ in ids:
            pl = json.load(open(os.path.join(retrato.P_APP, id_ + '.json')))
            if os.environ.get('SO_MODOS'): print('conhecidos (modos)', id_, '·', grava_modos(pw, pl), flush=True); continue
            n = grava(pw, pl); n2 = grava_modos(pw, pl)
            print('conhecidos', id_, '· toques %d · medidor %d · modos %d' % (n + (n2,)), flush=True)
