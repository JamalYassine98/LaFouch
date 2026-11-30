// ARGUS · a ORIGEM da página aberta: o carimbo que quem montou a cópia deixou (motor/esboco.py: carimba). É dado, não desenho.
// Sem carimbo (página servida por outro caminho) = null: o Retrato diz que não sabe, em vez de inventar.
async()=>{try{const r=await fetch('/argus_origem.json',{cache:'no-store'});return r.ok?await r.json():null}catch(e){return null}}
