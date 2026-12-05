exec(open('faz.py').read().split("T=['1")[0])
CSS2='''<style>.cena{height:516px!important}.fila{display:flex;gap:6px;margin:0 0 12px;overflow:hidden}.fila span{flex:none;font-size:12px;padding:6px 10px;border-radius:99px;border:1px solid #23354f;color:var(--dim);white-space:nowrap}.fila span.ok{color:var(--ok);border-color:#35d49a66}.fila span.on{color:var(--olho);border-color:var(--olho);background:#5fb7ff14}
.ficha{position:absolute;left:12px;right:12px;top:184px}.ficha .t{font:600 11px Inter;letter-spacing:.12em;color:var(--dim);margin-bottom:8px}
.pc{display:flex;gap:12px;align-items:center;border:1px solid var(--line);border-radius:14px;padding:10px;background:#0d1828}
.pc img{width:84px;height:76px;object-fit:cover;border-radius:10px;background:#fff}.pc b{display:block;font-size:14px}.pc small{display:block;color:var(--dim);font-size:12px}
.dp{display:flex;align-items:center;justify-content:space-between;margin-top:12px;border:1.5px solid var(--olho);border-radius:14px;padding:14px 16px;background:#5fb7ff12;position:relative}
.dp .de{color:var(--dim);text-decoration:line-through;font-size:15px}.dp .por{font:700 22px 'Space Grotesk',system-ui;color:var(--ink)}.dp .seta{color:var(--olho);font-size:20px}
.mot .ln{font-size:13px}.mot{margin-top:12px}
.btns{display:flex;gap:8px;margin-top:12px}.btns span{flex:1;text-align:center;padding:10px 0;border-radius:12px;font-size:14px;border:1px solid #29405e;color:var(--ink)}.btns span.p{border-color:var(--olho);color:var(--olho)}
</style>'''
def fila(i):
  N=['Fechar o dia','Corrigir preços','Trocar dólar?','Contas da semana']
  return '<div class="fila">'+''.join('<span class="%s">%s</span>'%('ok' if k<i else 'on' if k==i else '',n+(' ✓' if k<i else '')) for k,n in enumerate(N))+'</div>'
def precos():
  return f'''<div class="f"><div class="vt">‹ STELLA</div><div class="cab"><div class="nm">Titan</div><div class="nums"><b>3</b>/10 preços · <b>24/11</b></div></div>
<div class="bar"><i style="width:30%"></i></div>{fila(1)}
<div class="cena"><div class="ele"><img src="titan-vivo.jpg"><div class="rec"><i></i>AO VIVO</div></div><div class="est">Corrigindo preços</div>
<div class="fala"><small>Titan</small>Este não cobre o custo e as contas: com o dólar de hoje, ele precisa de pelo menos G$ 52.000. Proponho G$ 55.000.</div>
<div class="ficha"><div class="t">PREÇO 4 DE 10</div>
<div class="pc"><img src="peca.jpg"><div><b>Óculos de leitura hexagonal</b><small>SP57765 · Dourado · custo US$ 4,10</small><small>estoque 3 · vendeu 2 em 30 dias</small></div></div>
<div class="dp"><span><span class="de">G$ 45.000</span></span><span class="seta">→</span><span class="por">G$ 55.000</span><div class="cur" style="left:58%"></div></div>
<div class="mot"><div class="ln"><span>Custo + contas por peça</span><span>G$ 52.000</span></div><div class="ln" style="border-bottom:0"><span>Margem com o preço novo</span><span style="color:var(--ok)">5,8%</span></div></div>
<div class="btns"><span class="p">Aprovar</span><span>Outro preço</span><span>Pular</span></div></div></div>
<div class="duas"><div><span>Pendências<small>10 · 3 urgentes</small></span>⌄</div><div><span>Mesa de trabalho<small>Finanças</small></span>›</div></div>
<div class="cx"><div class="p"><span>Fale com o Titan…</span>{MIC}</div><div class="e">→</div></div></div>'''
def fech():
  x=fone(*F[1]); return x.replace('<div class="bar">',fila(0).replace('class="ok"','class="on"',0)+'<div class="bar">',1) if False else x.replace('</div>\n<div class="cena">','</div>\n'+fila(0)+'<div class="cena">',1)
h='<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'+CSS+CSS2+'</head><body><h1>Sala do Titan · a fila dos trabalhos dele, cada um com a sua cena</h1><div class="s">Embaixo do título, a fila dos trabalhos do dia (verde = feito, azul = o de agora). Ele passa de um para o outro sozinho e a cena muda junto, como o Argus troca de olho; tocar num trabalho = ele faz aquele com você. À esquerda o fechamento (com a fila); à direita a cena de Corrigir preços: a ficha da peça, o preço de → por com o cursor dele, o motivo em números e Aprovar · Outro preço · Pular (nada muda sem o seu sim). Números do preço = exemplo do esboço.</div><div class="row">'
h+='<div class="col"><h2>Fechar o dia (o de antes)</h2>'+fech()+'</div><div class="col"><h2>Corrigir preços (o de agora)</h2>'+precos()+'</div>'
open('trabalhos.html','w').write(h+'</div></body></html>')
