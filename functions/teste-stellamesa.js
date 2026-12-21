// Prova (06/12/2026; 21/12: a sala não liga mais a nuvem): o molde da Stella — o escritório só liga na nuvem com o PC do robô ausente,
// um trabalho por robô, se couber na cota.
'use strict';
const M = require('./stellamesa');
let falhas = 0, n = 0; const ok = (c, t) => { n++; console.log((c ? '  ok  ' : ' FALHA ') + t); if (!c) falhas++; };

const T = Date.UTC(2026, 11, 6, 3, 0, 0), H = 3600e3;
const conv = (o) => Object.assign({ para: 'argus', acao: 'conversa', dados: { texto: 'Oi, Argus', lugar: 'sala' } }, o);
function nuvem({ pc = false, usado = 0 } = {}) {
  const db = { ligou: [] };
  db.io = {
    pcOn: async (r) => { db.pcPerguntado = r; return pc; }, usado: async (m) => { db.mes = m; return usado; },
    liga: async (r, c, ...mais) => db.ligou.push([c, mais.length, r]),
    escritorio: async (r, ate) => { const v = db.esc[r] || 0; db.esc[r] = ate; return !(v > db.agora); },
    recusa: async (t) => db.recusas.push(t),
  };
  db.esc = {}; db.recusas = []; db.agora = T;
  return db;
}

(async () => {
  // A SALA NÃO LIGA MAIS A NUVEM (dono 21/12): o sala_entra é o corpo do Argus no app, só do PC
  let db = nuvem(), r = await M.atende(db.io, { para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: T + H } }, T);
  ok(r.faz === 'nada' && db.ligou.length === 0, 'sala_entra com o PC ausente: nada liga na nuvem');
  ok((await M.atende(db.io, conv({ acao: 'voz_gera' }), T)).faz === 'nada' && (await M.atende(db.io, conv({ para: 'hal' }), T)).faz === 'nada', 'outros pedidos (voz, robô desconhecido): nada');
  // O ESCRITÓRIO (UMA Stella, dono 07/12 05:04): a conversa com o PC desligado é atendida pela nuvem — o mesmo atendimento, um trabalho só
  db = nuvem(); r = await M.atende(db.io, conv(), T);
  ok(r.faz === 'liga' && db.ligou.length === 1 && db.ligou[0][0] === M.ESCR && db.ligou[0][1] === 0 && db.ligou[0][2] === 'argus', 'conversa com o PC desligado: liga o escritório só com o robô e "escritorio"');
  ok(db.mes === '2026-12', 'pergunta ao livro do mês certo (AAAA-MM)');
  db.agora = T + 30e3; r = await M.atende(db.io, conv(), T + 30e3);
  ok(r.faz === 'ja' && db.ligou.length === 1 && db.esc.argus === T + 30e3 + M.JANELA, 'a 2ª conversa com o trabalho valendo: não liga outro e renova a marca');
  db.agora = T + 30e3 + M.JANELA + 1; r = await M.atende(db.io, conv(), db.agora);
  ok(r.faz === 'liga' && db.ligou.length === 2, 'passou a janela sem conversa: a próxima liga um novo trabalho');
  db = nuvem({ pc: true }); r = await M.atende(db.io, conv({ dados: { texto: 'Oi', lugar: 'mesa' } }), T);
  ok(r.faz === 'pc' && db.ligou.length === 0, 'conversa com o PC presente: a ponte do PC atende, a nuvem não liga nada (um de cada)');
  db = nuvem({ usado: M.COTA.limite - 10 }); r = await M.atende(db.io, conv(), T);
  ok(r.faz === 'cota' && db.ligou.length === 0 && db.recusas[0] === M.textoFora('argus'), 'cota cheia: não liga e responde a conversa com "Argus fora…"');
  db = nuvem({ usado: M.COTA.limite - M.ESCRITORIO * M.VCPU }); ok((await M.atende(db.io, conv(), T)).faz === 'liga', 'cabe exatamente: liga');
  db = nuvem(); ok((await M.atende(db.io, conv({ dados: { texto: 'x', lugar: 'cozinha' } }), T)).faz === 'nada', 'conversa de lugar inventado: nada');
  // O GRAVADOR DE BORDO (12/12): o relatório novo do app acorda o escritório do Argus pela MESMA decisão da conversa
  const rel = { para: 'argus', acao: 'relatorio', dados: {} };
  db = nuvem(); r = await M.atende(db.io, rel, T);
  ok(r.faz === 'liga' && db.ligou.length === 1 && db.ligou[0][0] === M.ESCR && db.ligou[0][2] === 'argus', 'relatório do gravador com o PC desligado: acorda o escritório');
  db = nuvem({ pc: true }); r = await M.atende(db.io, rel, T);
  ok(r.faz === 'pc' && db.ligou.length === 0, 'relatório com o PC presente: é da ponte do PC, a nuvem não liga');
  ok(M.JANELA / 1000 < 180, 'a janela da marca é menor que a espera do trabalho (lugar.ESPERA_ESCRITORIO = 180 s): nenhuma conversa fica órfã');
  // o molde da Stella: qualquer robô
  db = nuvem(); r = await M.atende(db.io, conv({ para: 'semp' }), T);
  ok(r.faz === 'liga' && db.pcPerguntado === 'semp' && db.ligou[0][2] === 'semp', 'o Semp: pergunta a presença DELE e liga o escritório com o nome dele');
  db = nuvem({ usado: Infinity }); await M.atende(db.io, conv({ para: 'titan' }), T);
  ok(db.recusas[0] === 'Titan fora: PC desligado e a cota do mês acabou.', 'cota cheia: o aviso sai com o nome do robô');
  console.log(falhas ? falhas + ' FALHA(S)' : 'stellamesa: ' + n + ' testes ok');
  process.exit(falhas ? 1 : 0);
})();
