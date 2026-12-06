// Prova (05/12/2026): a porta mesaEntra — chave certa + mesa aberta + sessão chamada = o código da sala; o resto não.
'use strict';
const crypto = require('crypto');
const Mesa = require('./mesa');
let falhas = 0, n = 0; const ok = (c, t) => { n++; console.log((c ? '  ok  ' : ' FALHA ') + t); if (!c) falhas++; };
const falha = async (p) => { try { await p; return null; } catch (e) { return e.motivo || e.message; } };

// uma chave de mentira, com a impressão posta só durante a prova
const K = 'chave-de-mentira-para-a-prova-0123456789';
Mesa.DIGITAIS.RETRATOS = crypto.createHash('sha256').update(K).digest('hex');

function nuvem(mesas, salas) {
  const db = { erros: [] };
  db.io = {
    transacao: async (fn) => { let e = null; const r = await fn({ bloqueio: async () => db.erros.slice(), marcaErro: (l) => { e = l; } }); if (e) db.erros = e; return r; },
    mesas: async () => mesas,
    sala: async (c) => salas[c] || null,
  };
  return db;
}

(async () => {
  const T = 1_000_000_000_000, H = 3600e3;
  const aberta = { codigo: '398614', vence: T + H, chama: ['RETRATOS', 'ESBOCO'], quando: T - 60e3 };
  const ligada = { '398614': { estado: 'ligada', criada: T - 60e3 } };
  let db = nuvem([aberta], ligada);
  const r = await Mesa.entra(db.io, { sessao: 'retratos', chave: K }, T);
  ok(r.ok && r.codigo === '398614' && r.sessao === 'RETRATOS' && r.vence === T - 60e3 + H, 'chave certa + mesa aberta + chamada: devolve o código e até quando vale');
  ok(await falha(Mesa.entra(db.io, { sessao: 'RETRATOS', chave: K + 'x' }, T)) === 'chave' && db.erros.length === 1, 'chave errada: recusa e conta o erro');
  ok(await falha(Mesa.entra(db.io, { sessao: 'APP', chave: K }, T)) === 'chave', 'a chave de uma sessão não serve para outra');
  ok(await falha(Mesa.entra(db.io, { sessao: 'CHATGPT', chave: K }, T)) === 'sessao', 'sessão fora da lista: 400');
  db = nuvem([Object.assign({}, aberta, { chama: ['ESBOCO'] })], ligada);
  ok(await falha(Mesa.entra(db.io, { sessao: 'RETRATOS', chave: K }, T)) === 'sem-mesa', 'mesa aberta, mas a sessão não foi chamada: sem-mesa');
  db = nuvem([Object.assign({}, aberta, { vence: T - 1 })], ligada);
  ok(await falha(Mesa.entra(db.io, { sessao: 'RETRATOS', chave: K }, T)) === 'sem-mesa', 'pedido já vencido: sem-mesa');
  db = nuvem([aberta], { '398614': { estado: 'esperando', criada: T - 60e3 } });
  ok((await Mesa.entra(db.io, { sessao: 'RETRATOS', chave: K }, T)).codigo === '398614', 'sala aberta pelo dono e ninguém entrou ainda (nem o Argus): a sessão chamada recebe o código (dono 06/12 17:59)');
  db = nuvem([aberta], { '398614': { estado: 'parada', criada: T - 60e3 } });
  ok(await falha(Mesa.entra(db.io, { sessao: 'RETRATOS', chave: K }, T)) === 'sem-mesa', 'sala parada: sem-mesa');
  db = nuvem([aberta], { '398614': { estado: 'terminada', criada: T - 60e3 } });
  ok(await falha(Mesa.entra(db.io, { sessao: 'RETRATOS', chave: K }, T)) === 'sem-mesa', 'sala terminada: sem-mesa');
  db = nuvem([aberta], { '398614': { estado: 'ligada', criada: T - H - 1 } });
  ok(await falha(Mesa.entra(db.io, { sessao: 'RETRATOS', chave: K }, T)) === 'sem-mesa', 'sala de mais de 1 h: sem-mesa');
  db = nuvem([aberta, { codigo: '111111', vence: T + H, chama: ['RETRATOS'], quando: T - 10e3 }], Object.assign({ '111111': { estado: 'ligada', criada: T - 10e3 } }, ligada));
  ok((await Mesa.entra(db.io, { sessao: 'RETRATOS', chave: K }, T)).codigo === '111111', 'duas mesas: vale a mais nova');
  db = nuvem([aberta], ligada);
  for (let i = 0; i < 5; i++) await falha(Mesa.entra(db.io, { sessao: 'RETRATOS', chave: 'errada-errada-errada-' + i }, T + i));
  ok(await falha(Mesa.entra(db.io, { sessao: 'RETRATOS', chave: K }, T + 10)) === 'bloqueado', '5 chaves erradas em 10 min: bloqueia (nem a certa passa)');
  ok((await Mesa.entra(db.io, { sessao: 'RETRATOS', chave: K }, T + 4 + 10 * 60e3 + 1)).ok, 'passados 10 min: desbloqueia');
  delete Mesa.DIGITAIS.RETRATOS;
  ok(Object.values(Mesa.DIGITAIS).every((d) => /^[0-9a-f]{64}$/.test(d)), 'aqui só há impressões digitais (sha256), nunca a chave');
  console.log(falhas ? falhas + ' FALHA(S)' : 'mesa: ' + n + ' testes ok');
  process.exit(falhas ? 1 : 0);
})();
