// ARGUS · põe a loja de teste no armazenamento do app (o caminho de verdade de um usuário), antes de o app abrir.
// MUNDO FIXO (motor/mundo.py, Fase A1): antes de pôr a loja, faz o INVENTÁRIO do que a origem do app já guardava (localStorage,
// sessionStorage, bancos IndexedDB, caches, cookies) e o devolve — numa abertura limpa (aparelho novo) a lista é VAZIA; qualquer
// coisa nela é vazamento da abertura anterior e a rodada daquela tela não vale (mundo.confere). Depois apaga e põe a loja.
async ([k,ls,big])=>{const tem=[];
 for(let i=0;i<localStorage.length;i++)tem.push('localStorage:'+localStorage.key(i));
 for(let i=0;i<sessionStorage.length;i++)tem.push('sessionStorage:'+sessionStorage.key(i));
 try{for(const d of await indexedDB.databases())tem.push('IndexedDB:'+d.name)}catch(e){}
 try{for(const c of await caches.keys())tem.push('cache:'+c)}catch(e){}
 if(document.cookie)tem.push('cookie:'+document.cookie.split(';').map(s=>s.split('=')[0].trim()).join(','));
 localStorage.clear();sessionStorage.clear();localStorage.setItem(k,JSON.stringify(ls));
 await new Promise((ok,no)=>{const r=indexedDB.open('lafouch-fotos',2);r.onupgradeneeded=()=>{const d=r.result;['fotos','hq','estado'].forEach(n=>{if(!d.objectStoreNames.contains(n))d.createObjectStore(n)})};
  r.onsuccess=()=>{const d=r.result,ns=[...d.objectStoreNames];const t=d.transaction(ns,'readwrite');ns.forEach(n=>t.objectStore(n).clear());if(big)t.objectStore('estado').put(big,'big');t.oncomplete=()=>{d.close();ok()};t.onerror=()=>no(t.error)};r.onerror=()=>no(r.error)});
 return tem}
