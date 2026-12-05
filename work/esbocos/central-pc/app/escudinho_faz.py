import math
ROBOS=['Semp','Titan','Elia','Lulinet','Laulinet','Argus']
COR={'verde':'#3fb950','amarela':'#d29922','vermelha':'#f85149','apagado':'#4a5058'}
def raio(n,r1,r2,cor,w):
    a=((n-2)*60-90)*math.pi/180
    return '<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%s" stroke-linecap="round"/>'%(12+r1*math.cos(a),12+r1*math.sin(a),12+r2*math.cos(a),12+r2*math.sin(a),cor,w)
def curtos():
    s=''
    for n in range(6):
        a=(n*60-60)*math.pi/180
        s+='<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="#e9d9a6" stroke-opacity=".55" stroke-width="1.2" stroke-linecap="round"/>'%(12+8.6*math.cos(a),12+8.6*math.sin(a),12+10.4*math.cos(a),12+10.4*math.sin(a))
    return s
def simbolo(est,px):
    w='3.2' if px<40 else '1.6'
    s='<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none">'%(px,px)
    s+='<circle cx="12" cy="12" r="5.8" stroke="%s" stroke-width="%s"/>'%('#f85149' if 'vermelha' in est else '#e9d9a6', '2.2' if px<40 else '1.5')
    s+='<path d="M12 8.7v6.6M9.7 11h4.6" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/>'
    s+=''.join(raio(n,7.8,11.8,COR[est[n]],w) for n in range(6))+curtos()+'</svg>'
    return s
hoje_esc='<svg width="32" height="32" viewBox="0 0 64 64"><polygon points="32,4 58,14 54,40 32,60 10,40 6,14" fill="#4078c8" stroke="#fff" stroke-width="3"/><circle cx="32" cy="32" r="8" fill="#fff"/><circle cx="32" cy="32" r="3" fill="#142850"/></svg>'
bem=['apagado']*5+['verde']; trab=['apagado']*5+['amarela']; trav=['apagado']*5+['vermelha']
futuro=['verde','amarela','verde','verde','apagado','verde']
def menu(linhas):
    return '<div class="menu">'+''.join('<div class="sep"></div>' if l=='-' else '<div class="it%s">%s</div>'%(' '+l[0] if l[0] in ('off','b') else '',l[1]) for l in linhas)+'</div>'
H=menu([('off','Argus: de plantão, esperando pedidos'),'-',('','Pausar'),('','Pausar por 1 hora'),('','Continuar'),'-',('','Conferir o app agora (rápida)'),('','Abrir a caixa (pedidos e resultados)'),'-',('','Desligar o Argus')])
P=menu([('off','Stella no PC · tudo em ordem'),'-',('off','Semp — ainda não ligado'),('off','Titan — ainda não ligado'),('off','Elia — ainda não ligado'),('off','Lulinet — ainda não ligado'),('off','Laulinet — ainda não ligado'),('off','Argus — de plantão, esperando pedidos'),'-',('b','Abrir a Central'),('','Pausar'),('','Religar'),'-',('','Desligar a Stella')])
def ex(est,txt): return '<div class="linha">%s<span>%s</span></div>'%(simbolo(est,32),txt)
html='''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Escudinho da Stella · Hoje × Proposta</title><style>
body{margin:0;background:#1b1f24;font-family:"Segoe UI",Inter,system-ui,sans-serif;color:#e8e8e8}
.tela{display:flex;gap:48px;padding:32px 40px 40px}.col{width:440px}
h2{font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:#9aa4b0;margin:0 0 8px}
.sub{font-size:13px;color:#9aa4b0;margin:0 0 16px;line-height:1.45;min-height:56px}.sub b{color:#e8e8e8}
.menu{background:#2b2b2b;border:1px solid #3d3d3d;border-radius:8px;padding:4px;box-shadow:0 8px 24px rgba(0,0,0,.5);font-size:14px}
.it{padding:8px 16px;border-radius:4px}.it.off{color:#8c8c8c}.it.b{font-weight:600}.sep{height:1px;background:#3d3d3d;margin:4px 8px}
h3{font-size:13px;color:#9aa4b0;margin:24px 0 8px;font-weight:600}
.linha svg,.bandeja svg,.grande svg{flex:none}
.linha{display:flex;align-items:center;gap:16px;font-size:13px;padding:8px 0;border-bottom:1px solid #2f353c;line-height:1.4}
.bandeja{display:flex;align-items:center;gap:16px;background:#202428;border:1px solid #2f353c;border-radius:8px;padding:8px 16px;font-size:13px;color:#9aa4b0}
.grande{display:flex;align-items:center;gap:24px;font-size:12px;color:#9aa4b0;line-height:1.6}
.nota{font-size:12px;color:#9aa4b0;margin:16px 0 0;line-height:1.5}.nota b{color:#e8e8e8}
</style></head><body><div class="tela">
<div class="col"><h2>Hoje</h2><p class="sub">O escudo do Argus. Clique: nada (só o menu, no botão direito). Só o Argus, e a primeira linha não sabia dizer "travado" (o caso de 05/12).</p>
<div class="bandeja">ao lado do relógio %s</div><h3>Menu (botão direito)</h3>%s</div>
<div class="col"><h2>Proposta</h2><p class="sub">O escudinho é <b>a Stella no PC</b>: a cruz na luz aprovada (30/11). <b>Cada raio é um robô</b> (como um relógio de seis: Elia no alto, Argus na base); a cor do raio = o estado dele; quem ainda não nasceu fica apagado até ganhar o fio; <b>se alguém trava, o círculo também fica vermelho</b> (opção C, dono 10:50). A cruz nunca muda de cor. <b>Um clique abre a Central Stella</b> (dono 09:31; um clique, dono 10:53).</p>
<div class="bandeja">tamanho real: %s 16 px · %s 24 px</div>
<h3>De perto (hoje só o Argus tem fio)</h3><div class="grande">%s<div>como um relógio de seis: 1 Semp, 2 Titan, 3 Elia no alto,<br>4 Lulinet, 5 Laulinet, 6 Argus na base (verde: esperando)</div></div>
<h3>Menu (botão direito)</h3>%s
<p class="nota"><b>Abrir a Central</b> em negrito = o clique no escudinho (botão direito = este menu). · <b>Pausar</b> vira <b>Continuar</b> (uma linha). · <b>Religar</b> e <b>Pausar</b> valem para a casa toda; o ajuste de cada robô fica na Central. · Saem do menu e moram na Central: Pausar por 1 hora, Conferir o app agora, Abrir a caixa. · Cada robô ganha a linha "ligado" quando ganhar o fio dele.</p>
<h3>O que o símbolo e a primeira linha dizem</h3>
%s%s%s%s
</div></div></body></html>'''%(hoje_esc,H,simbolo(bem,16),simbolo(bem,24),simbolo(bem,96),P,
 ex(bem,'<b>verde</b> · Stella no PC · tudo em ordem'),
 ex(trab,'<b>amarelo</b> · Argus conferindo o app (12 min) — também: sem internet, pausado'),
 ex(trav,'<b>vermelho</b> · Argus travado — "buscando o código" passou do prazo (religando)'),
 ex(futuro,'no futuro, com os seis ligados: cada raio conta o seu (aqui o Titan estudando, a Laulinet ainda sem fio)'))
open('/home/claude/lafouch/work/esbocos/central-pc/app/escudinho_menu.html','w').write(html)
