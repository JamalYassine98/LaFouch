L=[('Vendido','G$ 360.000'),('Reposição separada','G$ 116.982'),('Contas separadas','G$ 69.000'),('Colchão separado','G$ 14.040'),('Caixa de melhorias','G$ 6.000'),('Gastos extras','−G$ 0'),('Lucro livre','G$ 151.578')]
F=[ # (quantas conferidas, fala, estado, foto, carimbo)
 (0,'Boa noite. Vou fechar o dia com você: começo pelo que vendemos.','Fechando o dia','titan-vivo.jpg',0),
 (3,'Separei G$ 116.982 para repor as peças vendidas e G$ 69.000 das contas do mês. Agora o colchão…','Conferindo o colchão','titan-vivo.jpg',0),
 (7,'Fechado. Depois de separar tudo, sobraram G$ 151.578 de lucro livre. Dia bom.','Dia fechado','titan-satisfeito.jpg',1)]
CSS='''<style>:root{--bg:#070b12;--ink:#e7eef7;--dim:#8a9bb0;--olho:#5fb7ff;--ok:#35d49a;--line:#1c2a3d}
*{box-sizing:border-box;margin:0;padding:0}body{background:#f4f1ee;font:15px/1.4 Inter,system-ui,sans-serif;width:1420px;padding:32px}
h1{font:700 24px system-ui;color:#111;margin-bottom:8px}.s{color:#555;font-size:14px;margin-bottom:24px;max-width:1340px}
.row{display:flex;gap:40px}.col h2{font:600 16px system-ui;color:#943d6f;margin-bottom:12px}
.f{width:407px;height:832px;border-radius:32px;overflow:hidden;position:relative;color:var(--ink);background:radial-gradient(420px 320px at 30% 20%,#13294599 0,transparent 70%),var(--bg);padding:24px 16px 0}
.vt{font:600 12px Inter;letter-spacing:.14em;color:var(--olho)}.cab{display:flex;align-items:baseline;justify-content:space-between;margin-top:4px}
.nm{font:700 26px 'Space Grotesk',system-ui}.nums{font-size:12px;color:var(--dim)}.nums b{color:var(--ink);font-weight:600}
.bar{height:4px;border-radius:4px;background:#1a2940;margin:8px 0 16px}.bar i{display:block;height:100%;background:var(--olho);border-radius:4px}
.cena{position:relative;border-radius:20px;border:1px solid #29405e;background:#0b1522;height:584px;overflow:hidden}
.ele{position:absolute;left:0;top:0;width:150px;height:170px}
.ele img{width:100%;height:100%;object-fit:cover;object-position:50% 20%;-webkit-mask-image:linear-gradient(90deg,#000 70%,transparent),linear-gradient(#000 75%,transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,#000 70%,transparent),linear-gradient(#000 75%,transparent);mask-composite:intersect}
.rec{position:absolute;left:12px;top:12px;background:#000b;border-radius:99px;padding:3px 10px;font:600 11px Inter;display:flex;gap:6px;align-items:center}.rec i{width:7px;height:7px;border-radius:50%;background:#ff4d5e}
.fala{position:absolute;left:142px;right:12px;top:18px;background:#132a44;border:1px solid #29405e;border-radius:16px 16px 16px 4px;padding:10px 12px;font-size:13px;line-height:1.35}
.fala small{display:block;color:var(--olho);font:600 11px Inter;margin-bottom:2px}
.est{position:absolute;left:12px;top:136px;font:700 12px 'Space Grotesk',system-ui;padding:4px 12px;border-radius:99px;background:#000b;border:1px solid var(--c,var(--olho));color:var(--c,var(--olho))}
.livro{position:absolute;left:12px;right:12px;top:184px}
.livro .t{font:600 11px Inter;letter-spacing:.12em;color:var(--dim);margin-bottom:4px}
.ln{display:flex;justify-content:space-between;align-items:center;padding:9px 8px;border-bottom:1px solid var(--line);font-size:14px;border-radius:8px;position:relative}
.ln span:last-child{font-variant-numeric:tabular-nums;font-weight:600}
.ln.ok i{color:var(--ok);font-style:normal;margin-right:8px}.ln.ok{color:var(--ink)}
.ln.ag{background:#5fb7ff1a;outline:1.5px solid var(--olho)}
.ln.fu{opacity:.28}.ln.tot{font-weight:600;border-bottom:0;border-top:1px solid #35d49a66;margin-top:4px}.ln.tot span:last-child{color:var(--ok)}
.cur{position:absolute;left:58%;top:50%;margin-top:-12px;width:24px;height:24px;border-radius:50%;border:2px solid var(--olho);background:radial-gradient(circle,var(--olho) 0 3px,#5fb7ff33 4px 7px,transparent 8px);box-shadow:0 0 10px var(--olho)}
.selo{position:absolute;right:20px;bottom:14px;font:700 13px 'Space Grotesk',system-ui;letter-spacing:.1em;color:var(--ok);border:2px solid var(--ok);border-radius:10px;padding:6px 12px;transform:rotate(-6deg);background:#07130fee;text-align:center}
.selo small{display:block;font:600 11px Inter;letter-spacing:0}
.cena{border-radius:20px 20px 0 0!important;border-bottom:0!important}.duas{display:flex;border:1px solid #29405e;border-top:1px solid #1f4a66;border-radius:0 0 20px 20px;background:linear-gradient(#0e2440,#0b1b30);overflow:hidden}.duas div{flex:1;padding:12px 16px;font-size:14px;display:flex;justify-content:space-between;align-items:center;color:var(--olho)}.duas div+div{border-left:1px solid #1f4a66}.duas div span{color:var(--ink)}.duas small{display:block;color:#7fa9cf;font-size:12px}
.cx{position:absolute;left:16px;right:16px;bottom:20px;height:52px;display:flex;gap:8px}.cx .p{flex:1;border-radius:26px;border:1px solid #29405e;background:#0d1828;display:flex;align-items:center;padding:0 16px 0 20px;color:var(--dim)}.cx .p span{flex:1}.cx .e{width:52px;border-radius:50%;background:#132a44;border:1px solid #29405e;display:grid;place-items:center;color:var(--olho)}
</style>'''
MIC='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'
def fone(n,fala,est,foto,fim):
  rows=''
  for k,(a,b) in enumerate(L[:-1]):
    c='ok' if k<n else 'ag' if k==n else 'fu'
    rows+='<div class="ln %s"><span>%s%s</span><span>%s</span>%s</div>'%(c,'<i>✓</i>' if k<n else '',a,b,'<div class="cur"></div>' if k==n and not fim else '')
  rows+='<div class="ln tot%s"><span>%s</span><span>%s</span></div>'%('' if fim else ' fu',L[-1][0],L[-1][1])
  c='var(--ok)' if fim else 'var(--olho)'
  pct=int(100*min(n,6)/6)
  return f'''<div class="f"><div class="vt">‹ STELLA</div><div class="cab"><div class="nm">Titan</div><div class="nums"><b>{min(n,6)}</b>/6 linhas · <b>24/11</b></div></div>
<div class="bar"><i style="width:{max(pct,4)}%;{'background:var(--ok)' if fim else ''}"></i></div>
<div class="cena"><div class="ele"><img src="{foto}"><div class="rec"><i></i>AO VIVO</div></div><div class="est" style="--c:{c}">{est}</div>
<div class="fala"><small>Titan</small>{fala}</div>
<div class="livro"><div class="t">FECHAMENTO DO DIA</div>{rows}</div>
{'<div class="selo">DIA FECHADO<small>24/11 · G$ 151.578</small></div>' if fim else ''}</div>
<div class="duas"><div><span>Pendências<small>10 · 3 urgentes</small></span>⌄</div><div><span>Mesa de trabalho<small>Finanças</small></span>›</div></div>
<div class="cx"><div class="p"><span>Fale com o Titan…</span>{MIC}</div><div class="e">→</div></div></div>'''
T=['1 · começa','2 · conferindo, linha a linha','3 · fim, com o carimbo']
h='<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'+CSS+'</head><body><h1>Sala do Titan · ele fechando o dia com você (o trabalho é a cena)</h1><div class="s">Sem moldura nem cofre: a cena é o trabalho dele. Ele ao vivo no canto, falando com você; na frente, o Fechamento do dia (números reais do retrato aprovado, 24/11) sendo conferido linha a linha — verde = conferida, azul = a da vez com o cursor dele, apagada = ainda não. No fim, o carimbo DIA FECHADO. Embaixo, igual em todas as salas: Pendências ⌄ e Mesa de trabalho › integradas ao pé da cena, numa faixa azulada · a conversa. Três momentos do mesmo vídeo.</div><div class="row">'
for t,x in zip(T,F): h+='<div class="col"><h2>'+t+'</h2>'+fone(*x)+'</div>'
open('fechando.html','w').write(h+'</div></body></html>')
