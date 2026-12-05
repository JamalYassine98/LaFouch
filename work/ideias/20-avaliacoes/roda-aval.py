# IDEIAS 20 · Avaliações — PARTE B: página da peça (base = B1 v21 aprovada: luxo/peca-v6.js) + avaliacoes.js por cima.
# Uso: python3 roda-aval.py <estado>   estados: pagina · filtro · todas · poucas
import sys,base64,json
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A); import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'; AQ='/home/claude/lafouch/work/ideias/20-avaliacoes/'
def u(p,m='image/png'): return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FR=base64.b64encode(open('/home/claude/lafouch/work/stella/robos/argus/motor/letras/site/fraunces-latin-600-normal.woff2','rb').read()).decode()
L=P+'luxo/'
base={'nome':'Lucien','frase':'Sol no rosto, calma no olhar.','estudio':u(A+'/semp/SL2290-recorte.png'),'rosto':u(A+'/semp/visto-modelo-SL2290-rosto.jpg','image/jpeg'),'esfera':u(A+'/atendente-esfera/botao-final-parado-224.webp','image/webp'),
 'cor':'Âmbar','cores0':[{'n':'Âmbar','f':'url("%s")'%u(L+'mini-ambar.png'),'g':u(A+'/semp/SL2290-recorte.png')},{'n':'Ônix','f':'url("%s")'%u(L+'mini-onix.png'),'g':u(L+'lucien-onix-simulada.png')}],
 'sel':0,'galeria':0,'abre':'','sacola':2,'video':u(A+'/semp/visto-modelo-SL2290.jpg','image/jpeg'),
 'relCores':{'SL2300':['#7a3f22','#1f1a1d'],'SL2260':['#1f1a1d','#e4dcd6','#7a3f22']},
 'historia':'Lucien vem de <i>lux</i>, luz. Acetato tartaruga e lentes âmbar com proteção UV400. (texto provisório, o Semp escreve)'}
AT=open(A+'/atendente.js').read(); i=AT.find("\n(()=>{const st=document.createElement('style')")
# avaliações de EXEMPLO (o site ainda não tem nenhuma de verdade; nunca avaliação inventada no ar)
EX=json.load(open(AQ+'exemplo.json'))
def pagina(pw,estado):
  b,pg=roda.abre(pw)
  pg.route('**/avaliacao*',lambda r:r.fulfill(status=200,content_type='application/json',body=json.dumps({'ok':True,'n':0})))
  pg.goto('http://localhost:8811/?kit=1&ref=SL2290'); pg.wait_for_timeout(3000)
  pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[:i]); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[i:]); pg.wait_for_timeout(400); pg.evaluate(roda.FORCA)
  pg.evaluate("f=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 600;src:url(data:font/woff2;base64,'+f+')}';document.head.appendChild(s)}",FR)
  pg.evaluate("F=>("+open(L+'peca-v6.js').read().split('*/',1)[1].strip()+")(F)",base); pg.wait_for_timeout(600)
  pg.evaluate("([F,E])=>("+open(AQ+'avaliacoes.js').read().split('*/',1)[1].strip()+")(F,E)",[{'estado':estado,'nome':'Lucien'},EX]); pg.wait_for_timeout(500)
  return b,pg
if __name__=='__main__':
  est=sys.argv[1]
  with sync_playwright() as pw:
    b,pg=pagina(pw,est)
    if est=='todas':
      pg.screenshot(path=f'/tmp/inv/av-{est}.png')
    else:
      h=pg.evaluate("document.querySelector('.scrim.pg .pgm').scrollHeight"); pg.set_viewport_size({'width':390,'height':h+80}); pg.wait_for_timeout(700)
      r=pg.evaluate("(()=>{const a=(document.querySelector('.lx-video')||document.querySelector('.lx-linhas')).getBoundingClientRect(),b=document.querySelector('.lx-av-sec').getBoundingClientRect();return [a.top,b.bottom]})()"); json.dump(r,open(f'/tmp/inv/faixa-{est}.json','w'))
      pg.screenshot(path=f'/tmp/inv/av-{est}.png')
    print(pg.evaluate("window.__avMedidas||null"))
    sys.path.insert(0,'/home/claude/lafouch/work/kit'); import mede
    m=mede.mede(pg); json.dump(m,open(f'/tmp/inv/mede-{est}.json','w'),ensure_ascii=False,default=str)
    b.close()
