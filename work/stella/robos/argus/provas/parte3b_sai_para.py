# ARGUS · prova: um toque que TROCA DE TELA é "sai para", mesmo que a tela nova tenha caixas soltas com botões (o globo da Stella).
# Achado no selo da v655 (06/12): no Início, "Stella · N coisas para olhar ›" abre a Mesa (aprovado 30/11 13:05), mas o Argus dizia
# "abre o menu" — olhava as caixas soltas ANTES de ver que a tela tinha mudado. Roda sobre uma cópia montada do app que tem a Mesa.
import os, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor')); sys.path.insert(0, os.path.join(A, '..', '..', '..', 'kit'))
import retrato, esboco
from playwright.sync_api import sync_playwright
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
BASE = os.environ.get('ARGUS_BASE_MESA', 'b958adc85')   # o app com a Mesa (v655)
www = esboco._monta('/tmp/argus_prova_sai_para', BASE); porta = 8836; esboco.serve(www, porta)
with sync_playwright() as pw:
    tit, L = retrato.ligacoes(pw, {'nome': 'Início', 'passos': ["()=>window.__argus.aba(0)"], 'cenario': 'normal'}, porta)
    st = [l for l in L if l['nome'].startswith('Stella')]
    ok('Início › Stella: o toque é "sai para" a Mesa', st and st[0]['faz'].startswith('sai para') and '[mesa]' in st[0]['faz'], st[0]['faz'] if st else 'linha da Stella não achada')
    ok('nenhum toque do Início diz "abre o menu" (o Início não tem menu)', not [l for l in L if l['faz'].startswith('abre o menu')], str([l['nome'] for l in L if l['faz'].startswith('abre o menu')]))
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
