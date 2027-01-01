import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · os dados de hoje têm de abrir na versão nova. A versão publicada guarda a loja do jeito dela; a versão nova abre esses
# MESMOS dados guardados e tem de mostrar tudo: peças, vendas, clientes, contas, lotes, PIN e câmbio. Nada some, nada duplica.
import os, re, sys, subprocess
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz(); sys.path.insert(0, os.path.join(A, 'motor'))
import abrir, loja, esboco
RESUMO = "()=>{const S=__LF.S;return {pecas:(S.items||[]).length,unidades:(S.items||[]).reduce((a,i)=>a+(+i.qty||0),0),vendas:(S.sales||[]).length,clientes:(S.clientes||[]).length,contas:(S.exp||[]).length,lotes:(S.grp||[]).length,pin:!!S.pinHash,cambio:(S.fxHist||[]).length}}"
def _git(*a): return subprocess.run(['git', '-C', R, *a], capture_output=True, text=True).stdout
def _numero(c): return (re.search(r'lafouch-v(\d+)', _git('show', c + ':www/sw.js')) or [None, None])[1]
def publicada():
    """A versão de antes: a última, no caminho deste envio, com OUTRO número (www/sw.js). O número novo já vai no envio (regra 21): o commit que o subiu é o próprio envio. None = a
    história não tem outra. --first-parent: no oficial, a de antes é a do oficial, e não a do Teste que entrou junto"""
    envio = os.environ.get('ARGUS_COMMIT') or 'HEAD'; n = _numero(envio)
    return next((c for c in _git('log', '--first-parent', '--format=%H', envio, '--', 'www/sw.js').split() if _numero(c) != n), None)
def confere(pw, cenario='bloqueio', velha=None):
    """Devolve [(o que, na velha, na nova)] — vazio = tudo abriu igual."""
    velha = velha or publicada()
    if not velha: return [('não conferido', 'não achei a versão de antes na história do projeto', 'nada')], ''   # comparar o envio com ele mesmo não prova nada
    www = esboco.prepara('_migracao_velha', base=velha); pv = esboco.serve(www, 8837)
    b, pg = abrir.abre(pw, porta=pv, cenario=cenario)
    guardado = pg.evaluate(loja.LE, loja.CHAVE); antes = pg.evaluate(RESUMO); b.close()
    b, pg = abrir.abre(pw, cenario=guardado)   # a versão nova abrindo exatamente o que a velha guardou
    depois = pg.evaluate(RESUMO); b.close()
    return [(k, antes[k], depois.get(k)) for k in antes if antes[k] != depois.get(k)], velha
