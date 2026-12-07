// Prova (06/12/2026): o molde da Stella — um robô só liga na nuvem com o PC dele ausente, uma vez por sala e robô, se a mesa couber na cota.
'use strict';
const M = require('./stellamesa');
let falhas = 0, n = 0; const ok = (c, t) => { n++; console.log((c ? '  ok  ' : ' FALHA ') + t); if (!c) falhas++; };

const T = Date.UTC(2026, 11, 6, 3, 0, 0), H = 3600e3;
const ped = (o) => Object.assign({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: T + H } }, o);
function nuvem({ pc = false, usado = 0 } = {}) {
  const db = { marcas: new Set(), falas: [], ligou: [] };
  db.io = {
    pcOn: async (r) => { db.pcPerguntado = r; return pc; }, usado: async (m) => { db.mes = m; return usado; },
    marca: async (c, r) => { const k = c + '-' + r; if (db.marcas.has(k)) return false; db.marcas.add(k); return true; },
    fala: async (c, id, m) => db.falas.push([c, m, id]), liga: async (r, c, ...mais) => db.ligou.push([c, mais.length, r]),
  };
  return db;
}

(async () => {
  let db = nuvem();
  let r = await M.atende(db.io, ped(), T);
  ok(r.faz === 'liga' && db.ligou.length === 1 && db.ligou[0][0] === '398614' && db.ligou[0][1] === 0, 'PC ausente: liga o trabalho só com o robô e o código — sem prazo (mesa sem prazo, 06/12 23:40)');
  ok(db.falas.length === 1 && db.falas[0][1].pensando === true && db.falas[0][1].texto === '' && db.falas[0][1].sessao === 'ARGUS' && db.falas[0][1].de === 'claude', 'escreve o "pensando…" do Argus na conversa da sala');
  ok(db.mes === '2026-12', 'pergunta ao livro do mês certo (AAAA-MM)');
  r = await M.atende(db.io, ped(), T + 1000);
  ok(r.faz === 'ja' && db.ligou.length === 1, 'o mesmo código de novo: não liga um segundo Argus (um trabalho só por sala)');
  db = nuvem({ pc: true });
  r = await M.atende(db.io, ped(), T);
  ok(r.faz === 'pc' && db.ligou.length === 0 && db.falas.length === 0, 'PC presente: o PC pega, a nuvem não faz nada');
  db = nuvem({ usado: M.COTA.limite - 3000 });
  r = await M.atende(db.io, ped(), T);
  ok(r.faz === 'cota' && db.ligou.length === 0 && db.falas[0][1].texto === M.textoFora('argus') && !db.falas[0][1].pensando, 'a mesa não cabe na cota: não liga e a sala recebe "Argus fora: PC desligado e a cota do mês acabou."');
  db = nuvem({ usado: M.COTA.limite - 3600 });
  ok((await M.atende(db.io, ped(), T)).faz === 'liga', 'cabe exatamente: liga');
  db = nuvem();
  ok((await M.atende(db.io, ped({ dados: { codigo: '398614', vence: T - 1 } }), T)).faz === 'vencida' && db.ligou.length === 0, 'pedido com a sala já vencida: não liga');
  ok((await M.atende(db.io, ped({ acao: 'conversa' }), T)).faz === 'nada' && (await M.atende(db.io, ped({ para: 'hal' }), T)).faz === 'nada', 'outros pedidos (conversa, robô que não existe): não é com esta função');
  ok((await M.atende(db.io, ped({ dados: { codigo: '12ab', vence: T + H } }), T)).faz === 'nada' && db.ligou.length === 0, 'código fora do formato: nada');
  ok((await M.atende(db.io, ped({ dados: { codigo: '111111', vence: { toMillis: () => T + H } } }), T)).faz === 'liga', 'vence como Timestamp do Firestore também serve');
  // o molde da Stella: qualquer robô
  db = nuvem();
  r = await M.atende(db.io, ped({ para: 'semp' }), T);
  ok(r.faz === 'liga' && db.pcPerguntado === 'semp' && db.ligou[0][2] === 'semp' && db.falas[0][2] === 'SEMP-chegando' && db.falas[0][1].sessao === 'SEMP', 'o Semp: pergunta a presença DO SEMP, liga o stella-mesa com o semp e escreve SEMP-chegando');
  r = await M.atende(db.io, ped({ para: 'elia' }), T);
  ok(r.faz === 'liga' && db.ligou.length === 2, 'a Elia na MESMA sala também liga (um trabalho por sala E robô)');
  ok((await M.atende(db.io, ped({ para: 'semp' }), T)).faz === 'ja', 'o Semp de novo na mesma sala: não liga outro');
  db = nuvem({ usado: Infinity });
  await M.atende(db.io, ped({ para: 'titan' }), T);
  ok(db.falas[0][1].texto === 'Titan fora: PC desligado e a cota do mês acabou.' && db.falas[0][2] === 'TITAN-chegando', 'cota cheia: o aviso sai com o nome do robô');
  ok(M.chegando('laulinet') === 'LAULINET-chegando', 'o nome do "pensando…" é <ROBÔ>-chegando');
  console.log(falhas ? falhas + ' FALHA(S)' : 'stellamesa: ' + n + ' testes ok');
  process.exit(falhas ? 1 : 0);
})();
