# IDEIAS 20 · Avaliações — foto do HOJE (site real no simulador do kit, página do Lucien SL2290).
# A nuvem não responde deste computador: a resposta da função 'avaliacao' é simulada com textos marcados EXEMPLO.
import sys,json; A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A); import roda
from playwright.sync_api import sync_playwright
EX={'ok':True,'n':23,'media':4.8,'dist':[19,3,1,0,0],'itens':[
 {'nome':'EXEMPLO · Cliente A','cidade':'Asunción','nota':5,'via':'loja','txt':'EXEMPLO de texto da cliente.'},
 {'nome':'EXEMPLO · Cliente B','cidade':'CDE','nota':5,'via':'delivery','txt':'EXEMPLO de texto da cliente.'},
 {'nome':'EXEMPLO · Cliente C','cidade':'Encarnación','nota':4,'via':'loja','txt':''}]}
def foto(pw,resp,out):
  b,pg=roda.abre(pw)
  pg.route('**/avaliacao*',lambda r:r.fulfill(status=200,content_type='application/json',body=json.dumps(resp)))
  pg.goto('http://localhost:8811/?kit=1&ref=SL2290'); pg.wait_for_timeout(3500); pg.evaluate(roda.FORCA)
  h=pg.evaluate("document.querySelector('.scrim.pg .pgm').scrollHeight"); pg.set_viewport_size({'width':390,'height':h+80}); pg.wait_for_timeout(700)
  r=pg.evaluate("(()=>{const e=document.querySelector('#prv');return e?[e.getBoundingClientRect().top,e.getBoundingClientRect().bottom]:null})()")
  pg.screenshot(path=out); b.close(); return h,r
with sync_playwright() as pw:
  print(foto(pw,EX,'/tmp/inv/hoje-com.png'))
  print(foto(pw,{'ok':True,'n':0},'/tmp/inv/hoje-sem.png'))
