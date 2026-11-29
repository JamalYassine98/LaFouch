import sys,base64
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b,pg=roda.abre(pw)
    r=pg.request.get(pg.url.split('/',3)[0]+'//'+pg.url.split('/')[2]+'/dados/f/AC1055_263376725.jpg') if pg.url.startswith('http') else None
    print(pg.url, r and r.status)
    if r and r.ok: open('/tmp/inv/ac1055.jpg','wb').write(r.body())
    b.close()
