/* IDEIAS 25c · ficha de foto para o Semp: desenha por cima de cada foto do mosaico e do Feminino|Masculino onde ficam o rosto/óculos e onde fica o nome (o véu). Elementos próprios (lx-*) para o estilo do site não pegar. */
window.LXGUIA=()=>{const st=document.createElement('style');st.textContent=`
lx-g{position:absolute;inset:0;pointer-events:none;z-index:5;display:block}
lx-z{position:absolute;left:8%;right:8%;top:8%;bottom:36%;border:2px dashed #fff;border-radius:6px;box-shadow:0 0 0 1px #0005;display:block}
lx-v{position:absolute;left:0;right:0;bottom:0;height:33%;background:repeating-linear-gradient(135deg,#ffffff40 0 6px,#ffffff12 6px 12px);border-top:2px solid #fff;display:block}
lx-t{position:absolute;font:600 11px/1.25 Inter,sans-serif;color:#fff;text-shadow:0 1px 3px #000c;display:block}
lx-m{position:absolute;right:6px;top:6px;font:600 10px/1 Inter,sans-serif;color:#2A1F27;background:#F9F6F5;padding:4px 6px;border-radius:4px;display:block}`;document.head.appendChild(st);
document.querySelectorAll('#home .lxo-uso>a.lfx-ft, #home .lfx-gen>a.lfx-ft').forEach(a=>{const r=a.getBoundingClientRect();const g=document.createElement('lx-g');
 const peq=r.width<150;g.innerHTML=`<lx-z><lx-t style="left:6px;top:6px">${peq?'rosto e óculos<br>bem FECHADO':'rosto e óculos'}</lx-t></lx-z><lx-v><lx-t style="right:8px;top:6px;text-align:right">nome + véu<br>fundo calmo</lx-t></lx-v><lx-m>${Math.round(r.width)}×${Math.round(r.height)}</lx-m>`;
 a.style.position='relative';a.appendChild(g)})};
