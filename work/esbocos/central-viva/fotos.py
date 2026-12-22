import sys; sys.path.insert(0,'/tmp'); from foto import abre
def f(g,novo):
    P='/tmp/fc/'+('n' if novo else 'h')
    g.add_script_tag(path='/tmp/d.js')
    def tela(k,v='central',nome=None,full=False,extra=None):
        g.evaluate("()=>window.__LF.setView('inicio')"); g.evaluate("()=>window.__LF.setView('central')"); g.evaluate("v=>window.__LF.setView(v)",v); g.wait_for_timeout(250); g.evaluate("k=>window.__stellaEsboco(D[k])",k); g.wait_for_timeout(1300)
        if extra: g.evaluate(extra); g.wait_for_timeout(700)
        if full:
            H=g.evaluate("document.documentElement.scrollHeight"); g.set_viewport_size({'width':384,'height':max(832,H)}); g.wait_for_timeout(300)
        g.screenshot(path=P+'-'+(nome or k)+'.png'); print(nome or k,g.evaluate("[document.documentElement.scrollHeight,document.documentElement.scrollWidth]")); g.set_viewport_size({'width':384,'height':832})
    if novo:
        for k in('escreve','erro','livre'): tela(k,full=True)
        tela('livre','stbol','bol',True); tela('livre','stcad','cad'); tela('livre','stmat','mat',True); tela('livre','central','ctl',extra="window.__stCtl()")
    else:
        tela('hojeProva',nome='prova'); tela('hojeLivre',nome='livre'); g.evaluate("()=>[...document.querySelectorAll('[data-act=stCtl]')].pop().click()"); g.wait_for_timeout(700); g.screenshot(path=P+'-ctl.png')
import os; os.makedirs('/tmp/fc',exist_ok=True)
abre('/tmp/cen/www',8802,lambda g:f(g,1))
if len(sys.argv)>1: abre('/tmp/hoje/www',8803,lambda g:f(g,0))
