# ARGUS · prova da Parte 10d (dono 30/11 09:11): refotografar um retrato troca SÓ as peças e as fotos — aprovação, conhecidos,
# ligações e o resto ficam (só a data da refotografia muda — 30/11 11:4x); os outros temas não mudam; o site de hoje × o retrato refotografado = 0 diferenças
import sys, json, shutil, os
sys.path.insert(0,'/home/claude/lafouch/work/stella/robos/argus/motor')
import retrato, compara
retrato.P_SITE = '/tmp/argus_retratos_site_teste'; retrato.OBS='/tmp/argus_obs_teste'
shutil.rmtree('/tmp/argus_retratos_site_teste', ignore_errors=True); os.makedirs('/tmp/argus_retratos_site_teste')
src='/home/claude/lafouch/work/stella/robos/argus/retratos/site/site-descubra-o-grau'
for f in os.listdir(os.path.dirname(src)):
    if f.startswith('site-descubra-o-grau'): shutil.copy(os.path.join(os.path.dirname(src),f), '/tmp/argus_retratos_site_teste/')
pl=json.load(open('/tmp/argus_retratos_site_teste/site-descubra-o-grau.json'))
from playwright.sync_api import sync_playwright
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
with sync_playwright() as pw:
    n=retrato.refotografa(pw, pl, temas=['sem'])
    keep=[k for k in pl if k not in ('temas','refotografada') and pl[k]!=n.get(k)]; ok('fora as peças e fotos, nada mudou (aprovação, conhecidos, ligações)', not keep, str(keep))
    ok('os outros temas não mudaram', all(n['temas'][t]==pl['temas'][t] for t in pl['temas'] if t!='sem'))
    r=compara.confere(pw, json.load(open(retrato.caminho(n))), temas=['sem']); ok('site de hoje × retrato refotografado = 0 diferenças', not r['sem'], str(len(r['sem'])))
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
