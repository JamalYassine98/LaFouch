// Prova (06/12/2026): B8 — o Argus da nuvem só liga com o PC ausente, uma vez por sala, se a mesa couber na cota do mês.
'use strict';
const M = require('./mesanuvem');
let falhas = 0, n = 0; const ok = (c, t) => { n++; console.log((c ? '  ok  ' : ' FALHA ') + t); if (!c) falhas++; };

const T = Date.UTC(2026, 11, 6, 3, 0, 0), H = 3600e3;
const ped = (o) => Object.assign({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: T + H } }, o);
function nuvem({ pc = false, usado = 0 } = {}) {
  const db = { marcas: new Set(), falas: [], ligou: [] };
  db.io = {
    pcOn: async () => pc, usado: async (m) => { db.mes = m; return usado; },
    marca: async (c) => { if (db.marcas.has(c)) return false; db.marcas.add(c); return true; },
    fala: async (c, m) => db.falas.push([c, m]), liga: async (c, v) => db.ligou.push([c, v]),
  };
  return db;
}

(async () => {
  let db = nuvem();
  let r = await M.atende(db.io, ped(), T);
  ok(r.faz === 'liga' && db.ligou.length === 1 && db.ligou[0][0] === '398614' && db.ligou[0][1] === Math.floor((T + H) / 1000), 'PC ausente: liga o trabalho com o código e o prazo da sala (em segundos)');
  ok(db.falas.length === 1 && db.falas[0][1].pensando === true && db.falas[0][1].texto === '' && db.falas[0][1].sessao === 'ARGUS' && db.falas[0][1].de === 'claude', 'escreve o "pensando…" do Argus na conversa da sala');
  ok(db.mes === '2026-12', 'pergunta ao livro do mês certo (AAAA-MM)');
  r = await M.atende(db.io, ped(), T + 1000);
  ok(r.faz === 'ja' && db.ligou.length === 1, 'o mesmo código de novo: não liga um segundo Argus (um trabalho só por sala)');
  db = nuvem({ pc: true });
  r = await M.atende(db.io, ped(), T);
  ok(r.faz === 'pc' && db.ligou.length === 0 && db.falas.length === 0, 'PC presente: o PC pega, a nuvem não faz nada');
  db = nuvem({ usado: M.COTA.limite - 3000 });
  r = await M.atende(db.io, ped(), T);
  ok(r.faz === 'cota' && db.ligou.length === 0 && db.falas[0][1].texto === M.TEXTO_FORA && !db.falas[0][1].pensando, 'a mesa não cabe na cota: não liga e a sala recebe "Argus fora: PC desligado e a cota do mês acabou."');
  db = nuvem({ usado: M.COTA.limite - 3600 });
  ok((await M.atende(db.io, ped(), T)).faz === 'liga', 'cabe exatamente: liga');
  db = nuvem();
  ok((await M.atende(db.io, ped({ dados: { codigo: '398614', vence: T - 1 } }), T)).faz === 'vencida' && db.ligou.length === 0, 'pedido com a sala já vencida: não liga');
  ok((await M.atende(db.io, ped({ acao: 'conversa' }), T)).faz === 'nada' && (await M.atende(db.io, ped({ para: 'semp' }), T)).faz === 'nada', 'outros pedidos (conversa, outro robô): não é com esta função');
  ok((await M.atende(db.io, ped({ dados: { codigo: '12ab', vence: T + H } }), T)).faz === 'nada' && db.ligou.length === 0, 'código fora do formato: nada');
  ok((await M.atende(db.io, ped({ dados: { codigo: '111111', vence: { toMillis: () => T + H } } }), T)).faz === 'liga', 'vence como Timestamp do Firestore também serve');
  console.log(falhas ? falhas + ' FALHA(S)' : 'mesanuvem: ' + n + ' testes ok');
  process.exit(falhas ? 1 : 0);
})();
