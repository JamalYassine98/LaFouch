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
        liga: (c, agora, sessao, ger) => { liga = [c, sessao, ger]; },
      });
      if (erros) db.erros = erros.slice(-20);
      if (liga) { const x = db.salas[liga[0]]; x.estado = 'ligada'; x.sessoes = Object.assign({}, x.sessoes, { [liga[1]]: liga[2] }); }
      return r;
    },
    criaToken: async (uid, claims) => { db.tokens.push({ uid, claims }); return 'tok-' + uid; },
  };
  return db;
}
const falha = async (p) => { try { await p; return null; } catch (e) { return e.motivo || e.message; } };

(async () => {
  const T = 1_000_000_000_000, H = require('./sala').DURA /* a sala esquecida: 30 dias parada (até 15/12: 1 h) */;
  // certo
  let db = nuvem({ '123456': { estado: 'esperando', criada: T } });
  const r = await Sala.entra(db.io, { codigo: '123 456', sessao: 'olho1' }, T);
  ok(r.ok && r.sala === '123456' && r.vence === T + H && r.token === 'tok-sala-123456-OLHO1' && r.sessao === 'OLHO1', 'código certo: entra e devolve { token, vence } (contrato da sala)');
  ok(db.tokens[0].claims.sala === '123456' && db.tokens[0].claims.sessao === 'OLHO1' && db.tokens[0].claims.ger === 1 && Object.keys(db.tokens[0].claims).length === 3, 'o login leva só sala, sessao e ger — sem hora para acabar (mesa sem prazo, dono 06/12 23:40)');
  ok(db.salas['123456'].estado === 'ligada', 'a sala fica "ligada"');
  const r3 = await Sala.entra(db.io, { codigo: '123456', sessao: 'OLHO2' }, T + 1);
  ok(r3.ok && db.salas['123456'].sessoes.OLHO2 === 1 && db.salas['123456'].sessoes.OLHO1 === 1, 'sala já ligada: OUTRA sessão entra com o próprio login (Fila 125)');
  const r4 = await Sala.entra(db.io, { codigo: '123456', sessao: 'OLHO1' }, T + 2);
  ok(r4.ok && db.salas['123456'].sessoes.OLHO1 === 2 && db.tokens[2].claims.ger === 2, 'a mesma sessão entra de novo: o login novo troca o velho (geração 2)');
  ok(await falha(Sala.entra(db.io, { codigo: '123456', sessao: 'CHATGPT' }, T + 3)) === 'sessao' && db.erros.length === 0, 'sessão fora da lista: recusada (400), sem contar como erro de código');
  // errados
  db = nuvem({ '111111': { estado: 'esperando', criada: T - H } , '222222': { estado: 'parada', criada: T } });
  ok(await falha(Sala.entra(db.io, { codigo: '111111', sessao: 'OLHO2' }, T)) === 'codigo', 'sala vencida não abre');
  ok(await falha(Sala.entra(db.io, { codigo: '222222', sessao: 'OLHO2' }, T)) === 'codigo', 'sala parada não abre');
  ok(await falha(Sala.entra(db.io, { codigo: '999999', sessao: 'OLHO2' }, T)) === 'codigo', 'código que não existe não abre');
  ok(await falha(Sala.entra(db.io, { codigo: '../x', sessao: 'OLHO2' }, T)) === 'codigo' && await falha(Sala.entra(db.io, { sessao: 'OLHO2' }, T)) === 'codigo', 'código fora do formato (6 números) nem é procurado');
  ok(db.erros.length === 5 && db.tokens.length === 0, 'cada erro fica gravado; nenhum login foi dado');
  // bloqueio
  db = nuvem({ '123456': { estado: 'esperando', criada: T } });
  for (let i = 0; i < 5; i++) await falha(Sala.entra(db.io, { codigo: '000000', sessao: 'OLHO2' }, T + i * 1000));
  ok(await falha(Sala.entra(db.io, { codigo: '123456', sessao: 'OLHO2' }, T + 6000)) === 'bloqueado', '5 erros em 10 min: bloqueia — nem o código certo entra');
  ok(db.salas['123456'].estado === 'esperando' && db.tokens.length === 0, 'bloqueado: a sala não liga e nenhum login sai');
  const r2 = await Sala.entra(db.io, { codigo: '123456', sessao: 'OLHO2' }, T + 4000 + 10 * 60e3 + 1);
  ok(r2.ok && db.salas['123456'].estado === 'ligada', 'passados 10 min do 5º erro: desbloqueia');
  ok(Sala.BLOQUEIO.erros === 5 && Sala.BLOQUEIO.janelaMin === 10 && Sala.DURA === H && JSON.stringify(Sala.SESSOES) === JSON.stringify(require('./nomes.json').sala) && Sala.SESSOES.length === 15 && Sala.SESSOES.includes('CLAUDINHO') && Sala.SESSOES.includes('ARGUS')
    && !/SESSOES = \[/.test(require('fs').readFileSync(__dirname + '/sala.js', 'utf8'))   // a lista não é mais escrita à mão: vem da casa (functions/nomes.json, gerado e travado por tools/regras-teste.py --conferir)
    && require('./nomes.json').sala.every((x) => new RegExp("chama\\.hasOnly\\(\\[[^\\]]*'" + x + "'").test(require('fs').readFileSync(__dirname + '/../firestore.rules', 'utf8'))) && String(Sala.CODIGO) === String(/^[0-9]{6}$/)
    && new RegExp('^DIAS_PARADA = ' + Sala.DURA / 864e5 + '$', 'm').test(require('fs').readFileSync(__dirname + '/../tools/regras-teste.py', 'utf8')), 'a regra (5 erros / 10 min / 6 números / a sala esquecida: 30 dias / sessões = as das regras e o chama do sala_entra) mora num lugar só (sala.js)');
  // a 1ª entrada ABRE a mesa e chama a faxina uma vez só; erro na faxina não impede a entrada
  db = nuvem({ '888888': { estado: 'esperando', criada: T } }); const abriu = [];
  db.io.abriu = async (c) => { abriu.push(c); throw new Error('falhou de propósito'); };
  const e1 = await Sala.entra(db.io, { codigo: '888888', sessao: 'ARGUS' }, T + 1);
  await Sala.entra(db.io, { codigo: '888888', sessao: 'OLHO2' }, T + 2);
  ok(e1.ok && abriu.join() === '888888' && !('abriu' in e1), 'a 1ª entrada abre a mesa (faxina 1 vez); as seguintes não; erro na faxina não impede a entrada');
  // MESA SEM PRAZO (dono 06/12 23:40): a sala vive enquanto alguém mexe; fecha sozinha depois de 1 h parada
  db = nuvem({ '343434': { estado: 'ligada', criada: T - 6 * H, ativa: T - 59 * 60e3 } });
  ok((await Sala.entra(db.io, { codigo: '343434', sessao: 'OLHO2' }, T)).ok, 'sala aberta há 6 h, mexida há 59 min: ainda entra');
  db = nuvem({ '353535': { estado: 'ligada', criada: T - 2 * H, ativa: T - H } });
  ok(await falha(Sala.entra(db.io, { codigo: '353535', sessao: 'OLHO2' }, T)) === 'codigo', 'esquecida (parada pelo tempo todo de Sala.DURA): fechou');
  const viva = { estado: 'ligada', criada: T - 3 * H, ativa: T - 2 * 60e3 };
  const rn = Sala.renova(viva, T);
  ok(rn && rn.ativa === T && rn.vence === T + H, 'atividade: a nuvem marca ativa = agora e vence = agora + DURA');
  ok(Sala.renova(Object.assign({}, viva, { ativa: T - 30e3 }), T) === null, 'marcada há menos de 1 min: não grava de novo');
  ok(Sala.renova(Object.assign({}, viva, { estado: 'parada' }), T) === null && Sala.renova(Object.assign({}, viva, { estado: 'terminada' }), T) === null, 'sala parada ou terminada: atividade não reabre');
  ok(Sala.renova(Object.assign({}, viva, { ativa: T - H - 1 }), T) === null && Sala.renova(null, T) === null, 'sala que já acabou (ou sumiu): atividade não revive');
  ok(Sala.renova({ estado: 'esperando', criada: T - 10e3 }, T).ativa === T, 'sala nova sem ativa: conta de criada e marca');
  console.log(falhas ? falhas + ' FALHA(S)' : 'sala: ' + n + ' testes ok');
  process.exit(falhas ? 1 : 0);
})();
