import math
COR={'verde':'#3fb950','amarela':'#d29922','vermelha':'#f85149','apagado':'#4a5058'}
LUZ='#e9d9a6'; PIOR={'vermelha':3,'amarela':2,'verde':1,'apagado':0}
def raio(n,cor,w):
    a=((n-2)*60-90)*math.pi/180
    return '<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%s" stroke-linecap="round"/>'%(12+7.8*math.cos(a),12+7.8*math.sin(a),12+11.8*math.cos(a),12+11.8*math.sin(a),cor,w)
def curtos():
    return ''.join('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-opacity=".55" stroke-width="1.2" stroke-linecap="round"/>'%(12+8.6*math.cos(a),12+8.6*math.sin(a),12+10.4*math.cos(a),12+10.4*math.sin(a),LUZ) for a in [((n-1.5)*60-90)*math.pi/180 for n in range(6)])
def simb(est,px,modo):
    w='3.2' if px<40 else '1.6'; pior=max(est,key=lambda e:PIOR[e])
    circ=COR[pior] if modo=='circulo' or (modo=='dois' and pior=='vermelha') else LUZ
    raios=[COR[e] for e in est] if modo!='circulo' else ([LUZ if e!='apagado' else COR['apagado'] for e in est])
    s='<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" style="flex:none">'%(px,px)
    s+='<circle cx="12" cy="12" r="5.8" stroke="%s" stroke-width="%s"/>'%(circ,'2.2' if px<40 else '1.5')
    s+='<path d="M12 8.7v6.6M9.7 11h4.6" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/>'
    return s+''.join(raio(n,raios[n],w) for n in range(6))+curtos()+'</svg>'
A=['apagado']*5
CASOS=[('Tudo em ordem',A+['verde']),('Argus trabalhando',A+['amarela']),('Argus travado',A+['vermelha']),('Futuro: Titan estudando, Laulinet travada',['verde','amarela','verde','verde','vermelha','verde'])]
MODOS=[('raio','A · Raio por robô','cada raio com a cor do seu robô; o círculo fica sempre na cor da luz'),('circulo','B · Círculo inteiro','o círculo toma a cor do pior estado; os raios ficam na cor da luz'),('dois','C · Os dois','raios por robô; e só quando alguém trava (vermelho) o círculo também fica vermelho')]
col=''
for m,tit,sub in MODOS:
    linhas=''.join('<div class="caso"><div class="nome">%s</div><div class="ic"><span class="bar">%s%s</span>%s</div></div>'%(n,simb(e,16,m),simb(e,24,m),simb(e,88,m)) for n,e in CASOS)
    col+='<div class="col"><h2>%s</h2><p>%s</p>%s</div>'%(tit,sub,linhas)
html='''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{margin:0;background:#1b1f24;color:#e8e8e8;font-family:"Segoe UI",Inter,sans-serif}
.t{padding:24px 32px 0;font-size:15px;color:#9aa4b0}.t b{color:#e8e8e8}
.tela{display:flex;gap:32px;padding:16px 32px 32px}.col{width:300px}
h2{font-size:16px;margin:0 0 8px}p{font-size:12px;color:#9aa4b0;line-height:1.5;margin:0 0 16px;min-height:54px}
.caso{border-top:1px solid #2f353c;padding:16px 0}.nome{font-size:13px;margin-bottom:8px}
.ic{display:flex;align-items:center;gap:24px}.bar{display:flex;align-items:center;gap:16px;background:#202428;border:1px solid #2f353c;border-radius:8px;padding:8px 16px}
</style></head><body><div class="t">Escudinho da Stella — <b>como mostrar o estado</b> · em cada caso: <b>16 px e 24 px (tamanho real, ao lado do relógio)</b> e de perto</div><div class="tela">%s</div></body></html>'''%col
open('/home/claude/lafouch/work/esbocos/central-pc/app/escudinho_opcoes.html','w').write(html)
