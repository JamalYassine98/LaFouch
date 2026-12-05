from playwright.sync_api import sync_playwright
import base64
S='/home/claude/lafouch/work/ideias/18-inicio-inteiro/semp/'
fa=base64.b64encode(open(S+'fraunces-300-titulos.woff2','rb').read()).decode()
fb=base64.b64encode(open('/home/claude/lafouch/work/stella/robos/argus/motor/letras/site/fraunces-latin-600-normal.woff2','rb').read()).decode()
html=f"""<style>@font-face{{font-family:A;src:url(data:font/woff2;base64,{fa})}}@font-face{{font-family:B;src:url(data:font/woff2;base64,{fb})}}
p{{font-size:40px;margin:8px}}</style><p style="font-family:A,monospace">Céleste Medidas 48 21 145 Mais armações Élise Inès</p><p style="font-family:B,monospace">Céleste Medidas 48 21 145 Mais armações</p>"""
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':900,'height':300}); pg.set_content(html); pg.wait_for_timeout(500); pg.screenshot(path='ft.png'); b.close()
