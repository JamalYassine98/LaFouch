// Prova (03/12/2026, Fila 123): a porta salaEntra — código certo liga a sala e devolve o login com a marca sala=<código> até vence;
// errado, vencido ou já ligado não entra; 5 erros em 10 min bloqueia (e o erro fica gravado mesmo assim); passada a janela, desbloqueia.
'use strict';
const Sala = require('./sala');
let falhas = 0, n = 0; const ok = (c, t) => { n++; console.log((c ? '  ok  ' : ' FALHA ') + t); if (!c) falhas++; };

function nuvem(salas) {
  const db = { salas: JSON.parse(JSON.stringify(salas)), erros: [], tokens: [] };
  db.io = {
    transacao: async (fn) => {
      let liga = null, erros = null;
      const r = await fn({
        bloqueio: async () => db.erros.slice(),
        sala: async (c) => db.salas[c] || null,
        marcaErro: (l) => { erros = l; },
        liga: (c) => { liga = c; },
      });
      if (erros) db.erros = erros.slice(-20);
      if (liga) db.salas[liga].estado = 'ligada';
      return r;
    },
    criaToken: async (uid, claims) => { db.tokens.push({ uid, claims }); return 'tok-' + uid; },
  };
  return db;
}
const falha = async (p) => { try { await p; return null; } catch (e) { return e.motivo || e.message; } };

(async () => {
  const T = 1_000_000_000_000, H = 3600e3;
  // certo
  let db = nuvem({ '123456': { estado: 'esperando', criada: T } });
  const r = await Sala.entra(db.io, { codigo: '123 456' }, T);
  ok(r.ok && r.sala === '123456' && r.vence === T + H && r.token === 'tok-sala-123456', 'código certo: entra e devolve { token, vence } (contrato da sala)');
  ok(db.tokens[0].claims.sala === '123456' && db.tokens[0].claims.ate === T + H && Object.keys(db.tokens[0].claims).length === 2, 'o login leva só a marca sala e ate = vence da sala (nada mais)');
  ok(db.salas['123456'].estado === 'ligada', 'a sala fica "ligada"');
  ok(await falha(Sala.entra(db.io, { codigo: '123456' }, T + 1)) === 'codigo', 'sala já ligada: ninguém mais entra');
  // errados
  db = nuvem({ '111111': { estado: 'esperando', criada: T - H } , '222222': { estado: 'parada', criada: T } });
  ok(await falha(Sala.entra(db.io, { codigo: '111111' }, T)) === 'codigo', 'sala vencida não abre');
  ok(await falha(Sala.entra(db.io, { codigo: '222222' }, T)) === 'codigo', 'sala parada não abre');
  ok(await falha(Sala.entra(db.io, { codigo: '999999' }, T)) === 'codigo', 'código que não existe não abre');
  ok(await falha(Sala.entra(db.io, { codigo: '../x' }, T)) === 'codigo' && await falha(Sala.entra(db.io, {}, T)) === 'codigo', 'código fora do formato (6 números) nem é procurado');
  ok(db.erros.length === 5 && db.tokens.length === 0, 'cada erro fica gravado; nenhum login foi dado');
  // bloqueio
  db = nuvem({ '123456': { estado: 'esperando', criada: T } });
  for (let i = 0; i < 5; i++) await falha(Sala.entra(db.io, { codigo: '000000' }, T + i * 1000));
  ok(await falha(Sala.entra(db.io, { codigo: '123456' }, T + 6000)) === 'bloqueado', '5 erros em 10 min: bloqueia — nem o código certo entra');
  ok(db.salas['123456'].estado === 'esperando' && db.tokens.length === 0, 'bloqueado: a sala não liga e nenhum login sai');
  const r2 = await Sala.entra(db.io, { codigo: '123456' }, T + 4000 + 10 * 60e3 + 1);
  ok(r2.ok && db.salas['123456'].estado === 'ligada', 'passados 10 min do 5º erro: desbloqueia');
  ok(Sala.BLOQUEIO.erros === 5 && Sala.BLOQUEIO.janelaMin === 10 && Sala.DURA === H && String(Sala.CODIGO) === String(/^[0-9]{6}$/), 'a regra (5 erros / 10 min / 6 números / 1 h) mora num lugar só (sala.js)');
  console.log(falhas ? falhas + ' FALHA(S)' : 'sala: ' + n + ' testes ok');
  process.exit(falhas ? 1 : 0);
})();
