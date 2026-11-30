# ARGUS · prova da origem num lugar só (dono 30/11 11:38; recado PLANTAS 11:15 (B)): quem monta a cópia carimba de qual commit
# (e esboço) ela nasceu; cada foto do Retrato guarda a origem lida da PRÓPRIA página fotografada; página sem carimbo = None (não
# inventa); refotografar um modo troca só a origem dele; nenhum lote grava origem por conta própria.
import sys, json, shutil, os, subprocess, re
M = '/home/claude/lafouch/work/argus/motor'; sys.path[:0] = [M, os.path.join(os.path.dirname(M), 'setor_site')]
import planta, esboco, lfsite
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
def carimbo(p): f = os.path.join(p, esboco.ORIGEM); return json.load(open(f)) if os.path.exists(f) else None
# 1 · as cópias carimbadas
head = subprocess.run(['git', '-C', esboco.R, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
c = carimbo(esboco.hoje()); ok('app de hoje carimbado com o commit montado', c and c['setor'] == 'app' and c['commit'] == head and c['esboco'] is None, str(c))
sc = lfsite.commit_de(); s = carimbo(lfsite.monta(sc)); ok('site carimbado com o commit do catalogo', s and s['setor'] == 'site' and s['commit'] == sc, str(s))
# 2 · a foto guarda a origem da página que fotografou (site, um modo) · refotografar um modo troca só a dele
planta.P_SITE = '/tmp/argus_plantas_site_origem'; planta.OBS = '/tmp/argus_obs_origem'
shutil.rmtree(planta.P_SITE, ignore_errors=True); os.makedirs(planta.P_SITE)
src = os.path.join(os.path.dirname(M), 'plantas', 'site')
for f in os.listdir(src):
    if f.startswith('site-descubra-o-grau'): shutil.copy(os.path.join(src, f), planta.P_SITE)
pl = json.load(open(os.path.join(planta.P_SITE, 'site-descubra-o-grau.json')))
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    n = planta.refotografa(pw, pl, temas=['sem'])
    ok('a foto refotografada guarda a origem lida da página', (n['temas']['sem'].get('origem') or {}).get('commit') == sc, str(n['temas']['sem'].get('origem')))
    ok('os outros modos ficam com a origem que tinham', all(n['temas'][t].get('origem') == pl['temas'][t].get('origem') for t in pl['temas'] if t != 'sem'))
    ok('a origem fica gravada no Retrato salvo', json.load(open(planta.caminho(n)))['temas']['sem']['origem']['commit'] == sc)
    # 3 · página sem carimbo = None (não inventa)
    d = '/tmp/argus_sem_carimbo'; shutil.rmtree(d, ignore_errors=True); shutil.copytree(lfsite.monta(sc), d); os.remove(os.path.join(d, esboco.ORIGEM))
    p = lfsite.serve(d, 8871); b, pg = planta._abre_tela(pw, planta.tela_de(pl), 'sem', p)
    o = pg.evaluate(planta.ORIGEM); b.close(); ok('página sem carimbo = origem None', o is None, str(o))
# 4 · nenhum lote grava origem por conta própria (o motor é o lugar só)
L = os.path.join(os.path.dirname(M), 'plantas', 'lotes'); achou = []
for r, _, fs in os.walk(L):
    for f in fs:
        if f.endswith('.py') and re.search(r"\[['\"](site_commit|commit|origem)['\"]\]\s*=", open(os.path.join(r, f)).read()): achou.append(f)
ok('nenhum lote escreve commit/origem no Retrato', not achou, str(achou))
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
