// Prova (06/12/2026): o molde da Stella — um robô só liga na nuvem com o PC dele ausente, uma vez por sala e robô, se a mesa couber na cota.
'use strict';
const M = require('./stellamesa');
let falhas = 0, n = 0; const ok = (c, t) => { n++; console.log((c ? '  ok  ' : ' FALHA ') + t); if (!c) falhas++; };

const T = Date.UTC(2026, 11, 6, 3, 0, 0), H = 3600e3;
const ped = (o) => Object.assign({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: T + H } }, o);
function nuvem({ pc = false, usado = 0, naNuvem = false } = {}) {
  const db = { marcas: new Set(), falas: [], ligou: [] };
  db.io = {
    pcOn: async (r) => { db.pcPerguntado = r; return pc; }, nuvem: async () => naNuvem, usado: async (m) => { db.mes = m; return usado; },
    marca: async (c, r) => { const k = c + '-' + r; if (db.marcas.has(k)) return false; db.marcas.add(k); return true; },
    fala: async (c, id, m) => db.falas.push([c, m, id]), liga: async (r, c, ...mais) => db.ligou.push([c, mais.length, r]),
    escritorio: async (r, ate) => { const v = db.esc[r] || 0; db.esc[r] = ate; return !(v > db.agora); },
    recusa: async (t) => db.recusas.push(t),
  };
  db.esc = {}; db.recusas = []; db.agora = T;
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
  ok((await M.atende(db.io, ped({ acao: 'voz_gera' }), T)).faz === 'nada' && (await M.atende(db.io, ped({ para: 'hal' }), T)).faz === 'nada', 'outros pedidos (voz, robô que não existe): não é com esta função');
  // O ESCRITÓRIO (UMA Stella, dono 07/12 05:04): a conversa com o PC desligado é atendida pela nuvem — o mesmo atendimento, um trabalho só
  const conv = (o) => ped(Object.assign({ acao: 'conversa', dados: { texto: 'Oi, Argus', lugar: 'sala' } }, o));
  db = nuvem(); r = await M.atende(db.io, conv(), T);
  ok(r.faz === 'liga' && db.ligou.length === 1 && db.ligou[0][0] === M.ESCR && db.ligou[0][2] === 'argus' && db.falas.length === 0, 'conversa com o PC desligado: liga o stella-mesa no escritório (argus, escritorio), sem "pensando…" na sala');
  db.agora = T + 30e3; r = await M.atende(db.io, conv(), T + 30e3);
  ok(r.faz === 'ja' && db.ligou.length === 1 && db.esc.argus === T + 30e3 + M.JANELA, 'a 2ª conversa com o trabalho valendo: não liga outro e renova a marca');
  db.agora = T + 30e3 + M.JANELA + 1; r = await M.atende(db.io, conv(), db.agora);
  ok(r.faz === 'liga' && db.ligou.length === 2, 'passou a janela sem conversa: a próxima liga um novo trabalho');
  db = nuvem({ pc: true }); r = await M.atende(db.io, conv({ dados: { texto: 'Oi', lugar: 'mesa' } }), T);
  ok(r.faz === 'pc' && db.ligou.length === 0, 'conversa com o PC presente: a ponte do PC atende, a nuvem não liga nada (um de cada)');
  db = nuvem({ usado: M.COTA.limite - 10 }); r = await M.atende(db.io, conv(), T);
  ok(r.faz === 'cota' && db.ligou.length === 0 && db.recusas[0] === M.textoFora('argus'), 'cota cheia: não liga e responde a conversa com "Argus fora…"');
  db = nuvem(); ok((await M.atende(db.io, conv({ dados: { texto: 'x', lugar: 'cozinha' } }), T)).faz === 'nada', 'conversa de lugar inventado: nada');
  // UM ARGUS PARA A MESA E O CHAT (dono 12/12 17:00): com a mesa aberta na nuvem (presenca/argus/nuvem), a conversa é dele — nada se liga
  db = nuvem({ naNuvem: { on: true, desde: T - 600e3, visto: T - 20e3 } }); r = await M.atende(db.io, conv(), T);
  ok(r.faz === 'nuvem' && db.ligou.length === 0 && db.recusas.length === 0, 'conversa com o Argus já na nuvem (a mesa): ele atende, o escritório não é ligado');
  db = nuvem({ naNuvem: { on: true, desde: T - 600e3, visto: T - 20e3 }, pc: true }); ok((await M.atende(db.io, conv(), T)).faz === 'pc', 'o PC presente continua na frente da nuvem');
  // A MARCA VIVA (dono 12/12 19:12: fora da mesa o Argus ficava "pensando…" sem fim): a máquina derrubada deixou on:true sem renovar
  db = nuvem({ naNuvem: { on: true, desde: T - 3600e3, visto: T - M.VIVO - 1 } }); r = await M.atende(db.io, conv(), T);
  ok(r.faz === 'liga' && db.ligou.length === 1, 'a marca da nuvem velha (não renovada): não confia, liga o escritório');
  db = nuvem({ naNuvem: { on: true, desde: T - 3600e3 } }); ok((await M.atende(db.io, conv(), T)).faz === 'liga', 'a marca sem "visto" (a antiga): liga o escritório');
  db = nuvem({ naNuvem: { on: false, desde: T, visto: T } }); ok((await M.atende(db.io, conv(), T)).faz === 'liga', 'a marca apagada: liga o escritório');
  // O GRAVADOR DE BORDO (12/12): o relatório novo do app acorda o escritório do Argus pela MESMA decisão da conversa
  const rel = { para: 'argus', acao: 'relatorio', dados: {} };
  db = nuvem(); r = await M.atende(db.io, rel, T);
  ok(r.faz === 'liga' && db.ligou.length === 1 && db.ligou[0][0] === M.ESCR && db.ligou[0][2] === 'argus', 'relatório do gravador com o PC desligado: acorda o escritório do Argus');
  db = nuvem({ pc: true }); r = await M.atende(db.io, rel, T);
  ok(r.faz === 'pc' && db.ligou.length === 0, 'relatório com o PC presente: é da ponte do PC, a nuvem não liga');
  db = nuvem();   // as provas seguintes contam com o PC desligado
  ok(M.JANELA / 1000 < 180, 'a janela da marca é menor que a espera do trabalho (lugar.ESPERA_ESCRITORIO = 180 s): nenhuma conversa fica órfã');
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
