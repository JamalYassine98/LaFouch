// Prova (05/12/2026): a porta mesaEntra — chave certa + mesa aberta + sessão chamada = o código da sala; o resto não.
'use strict';
const crypto = require('crypto');
const Mesa = require('./mesa');
let falhas = 0, n = 0; const ok = (c, t) => { n++; console.log((c ? '  ok  ' : ' FALHA ') + t); if (!c) falhas++; };
const falha = async (p) => { try { await p; return null; } catch (e) { return e.motivo || e.message; } };

// uma chave de mentira, com a impressão posta só durante a prova
const K = 'chave-de-mentira-para-a-prova-0123456789';
const DE_VERDADE = Mesa.DIGITAIS.CLAUDINHO; // a prova usa uma chave de mentira na cadeira da sessão e devolve a de verdade no fim
Mesa.DIGITAIS.CLAUDINHO = crypto.createHash('sha256').update(K).digest('hex');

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
  const T = 1_000_000_000_000, H = require('./sala').DURA /* a sala esquecida: 30 dias parada (até 15/12: 1 h) */;
  const aberta = { codigo: '398614', vence: T + H, chama: ['CLAUDINHO', 'ARGUS'], quando: T - 60e3 };
  const ligada = { '398614': { estado: 'ligada', criada: T - 60e3 } };
  let db = nuvem([aberta], ligada);
  const r = await Mesa.entra(db.io, { sessao: 'claudinho', chave: K }, T);
  ok(r.ok && r.codigo === '398614' && r.sessao === 'CLAUDINHO' && r.vence === T - 60e3 + H, 'chave certa + mesa aberta + chamada: devolve o código e até quando vale');
  ok(await falha(Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K + 'x' }, T)) === 'chave' && db.erros.length === 1, 'chave errada: recusa e conta o erro');
  ok(await falha(Mesa.entra(db.io, { sessao: 'OLHO1', chave: K }, T)) === 'chave', 'a chave da sessão não serve para um olho (os olhos não têm chave: não entram por esta porta)');
  ok(await falha(Mesa.entra(db.io, { sessao: 'CHATGPT', chave: K }, T)) === 'sessao', 'sessão fora da lista: 400');
  db = nuvem([Object.assign({}, aberta, { chama: ['ARGUS'] })], ligada);
  ok(await falha(Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T)) === 'sem-mesa', 'mesa aberta, mas a sessão não foi chamada: sem-mesa');
  // MESA SEM PRAZO (dono 06/12 23:40): o 'vence' do pedido não conta; vale a sala viva (mexida na última hora)
  db = nuvem([Object.assign({}, aberta, { vence: T - 1 })], { '398614': { estado: 'ligada', criada: T - 5 * H, ativa: T - 60e3 } });
  const lg = await Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T);
  ok(lg.codigo === '398614' && lg.vence === T - 60e3 + H, 'mesa aberta há 5 h com gente trabalhando: continua valendo (o prazo conta da última atividade)');
  db = nuvem([aberta], { '398614': { estado: 'ligada', criada: T - 3 * H, ativa: T - H - 1 } });
  ok(await falha(Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T)) === 'sem-mesa', 'mesa esquecida (parada mais que Sala.DURA): sem-mesa');
  db = nuvem([aberta], { '398614': { estado: 'esperando', criada: T - 60e3 } });
  ok((await Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T)).codigo === '398614', 'sala aberta pelo dono e ninguém entrou ainda (nem o Argus): a sessão chamada recebe o código (dono 06/12 17:59)');
  db = nuvem([aberta], { '398614': { estado: 'parada', criada: T - 60e3 } });
  ok(await falha(Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T)) === 'sem-mesa', 'sala parada: sem-mesa');
  db = nuvem([aberta], { '398614': { estado: 'terminada', criada: T - 60e3 } });
  ok(await falha(Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T)) === 'sem-mesa', 'sala terminada: sem-mesa');
  db = nuvem([aberta], { '398614': { estado: 'ligada', criada: T - H - 1 } });
  ok(await falha(Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T)) === 'sem-mesa', 'sala esquecida (criada há mais que Sala.DURA, ninguém entrou): sem-mesa');
  db = nuvem([aberta, { codigo: '111111', vence: T + H, chama: ['CLAUDINHO'], quando: T - 10e3 }], Object.assign({ '111111': { estado: 'ligada', criada: T - 10e3 } }, ligada));
  ok((await Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T)).codigo === '111111', 'duas mesas: vale a mais nova');
  db = nuvem([aberta, { codigo: '111111', chama: ['CLAUDINHO'], quando: T - 10e3 }], Object.assign({ '111111': { estado: 'terminada', criada: T - 10e3 } }, ligada));
  ok(await falha(Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T)) === 'sem-mesa', 'a mais nova acabou: NUNCA devolve a antiga que ainda vive (06/12 23:29)');
  db = nuvem([aberta, { codigo: '111111', chama: ['ARGUS'], quando: T - 10e3 }], Object.assign({ '111111': { estado: 'ligada', criada: T - 10e3 } }, ligada));
  ok(await falha(Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T)) === 'sem-mesa', 'a mais nova não chamou esta sessão: não cai na antiga');
  db = nuvem([aberta], ligada);
  for (let i = 0; i < 5; i++) await falha(Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: 'errada-errada-errada-' + i }, T + i));
  ok(await falha(Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T + 10)) === 'bloqueado', '5 chaves erradas em 10 min: bloqueia (nem a certa passa)');
  ok((await Mesa.entra(db.io, { sessao: 'CLAUDINHO', chave: K }, T + 4 + 10 * 60e3 + 1)).ok, 'passados 10 min: desbloqueia');
  Mesa.DIGITAIS.CLAUDINHO = DE_VERDADE;
  ok(Object.values(Mesa.DIGITAIS).every((d) => /^[0-9a-f]{64}$/.test(d)), 'aqui só há impressões digitais (sha256), nunca a chave');
  console.log(falhas ? falhas + ' FALHA(S)' : 'mesa: ' + n + ' testes ok');
  process.exit(falhas ? 1 : 0);
})();
