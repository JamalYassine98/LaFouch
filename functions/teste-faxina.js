// Prova (05/12/2026): a FAXINA DA MESA — ao abrir uma mesa nova, as salas anteriores fechadas são limpas, as pendências passam
// para a nova, e sala viva nunca é tocada.
'use strict';
const Faxina = require('./faxina');
let falhas = 0, n = 0; const ok = (c, t) => { n++; console.log((c ? '  ok  ' : ' FALHA ') + t); if (!c) falhas++; };

const T = 1_000_000_000_000, H = require('./sala').DURA /* a sala esquecida: 30 dias parada (até 15/12: 1 h) */, MIN = 60e3;
const msg = (id, de, t) => ({ id, de, t, dados: { de, texto: id, em: 'x' } });
const ord = (id) => ({ id, dados: { n: +id.split('-')[1], faz: 'toca' } });
function nuvem(salas) {
  const db = { salas: JSON.parse(JSON.stringify(salas)), apagadas: [], movidas: null, ordem: [] };
  db.io = {
    salas: async () => db.salas,
    move: async (nova, p) => { db.movidas = { nova, p }; db.ordem.push('move'); },
    limpa: async (c) => { db.apagadas.push(c); db.ordem.push('limpa:' + c); },
  };
  return db;
}

(async () => {
  const salas = [
    // a sala NOVA (acabou de ligar)
    { codigo: '222222', doc: { estado: 'ligada', criada: T - MIN }, mensagens: [], ordens: [], respostas: [] },
    // a anterior, terminada: uma conversa respondida + uma mensagem do dono sem resposta; uma ordem respondida + uma sem resposta
    { codigo: '111111', doc: { estado: 'terminada', criada: T - 3 * H },
      mensagens: [msg('m1', 'dono', T - 3 * H + 1), msg('m2', 'claude', T - 3 * H + 2), msg('m3', 'dono', T - 3 * H + 3)],
      ordens: [ord('OLHO2-0001'), ord('ARGUS-0002')], respostas: ['OLHO2-0001'] },
    // uma que o TTL já apagou (só sobraram subcoleções): tudo respondido
    { codigo: '000001', doc: null, mensagens: [msg('a1', 'dono', 1), msg('a2', 'claude', 2)], ordens: [ord('OLHO2-0001')], respostas: ['OLHO2-0001'] },
    // uma sala VIVA de outro aparelho (ligada há 10 min): não se toca
    { codigo: '333333', doc: { estado: 'ligada', criada: T - 10 * MIN }, mensagens: [msg('v1', 'dono', T - 5)], ordens: [ord('OLHO2-0009')], respostas: [] },
    // uma que passou de 1 h sem ninguém parar: fechada pela hora
    { codigo: '444444', doc: { estado: 'ligada', criada: T - H - 1 }, mensagens: [], ordens: [], respostas: [] },
  ];
  let db = nuvem(salas);
  const r = await Faxina.faz(db.io, '222222', T);
  ok(db.apagadas.sort().join() === '000001,111111,444444', 'limpa as fechadas (terminada, a que o TTL apagou e a esquecida)');
  ok(!db.apagadas.includes('333333') && !db.apagadas.includes('222222'), 'sala viva nunca é tocada (nem a nova, nem a de outro aparelho)');
  ok(db.movidas && db.movidas.nova === '222222' && db.movidas.p.mensagens.map((m) => m.id).join() === 'm3', 'passa para a nova só a mensagem do dono sem resposta');
  ok(db.movidas.p.ordens.map((o) => o.id).join() === 'ARGUS-0002' && db.movidas.p.ordens[0].dados.faz === 'toca', 'passa a ordem sem resposta, com os dados dela');
  ok(db.ordem[0] === 'move', 'primeiro passa as pendências, depois limpa (nada se perde no meio)');
  ok(r.limpas === 3 && r.mensagens === 1 && r.ordens === 1, 'devolve o resumo (3 limpas, 1 mensagem, 1 ordem)');
  // nada pendente → não move nada; nenhuma fechada → não limpa nada
  db = nuvem([salas[0], salas[2]]);
  await Faxina.faz(db.io, '222222', T);
  ok(db.movidas === null && db.apagadas.join() === '000001', 'tudo respondido: só limpa, não move nada');
  db = nuvem([salas[0], salas[3]]);
  await Faxina.faz(db.io, '222222', T);
  ok(db.movidas === null && db.apagadas.length === 0, 'só salas vivas: não mexe em nada');
  // a mesma ordem pendente em duas salas velhas: fica a da mais nova
  db = nuvem([salas[0],
    { codigo: '555555', doc: { estado: 'parada', criada: T - 5 * H }, mensagens: [], ordens: [{ id: 'OLHO2-0001', dados: { n: 1, faz: 'velha' } }], respostas: [] },
    { codigo: '666666', doc: { estado: 'parada', criada: T - 2 * H }, mensagens: [], ordens: [{ id: 'OLHO2-0001', dados: { n: 1, faz: 'nova' } }], respostas: [] }]);
  await Faxina.faz(db.io, '222222', T);
  ok(db.movidas.p.ordens.length === 1 && db.movidas.p.ordens[0].dados.faz === 'nova', 'mesmo nome de ordem em duas salas: passa a da sala mais nova');
  // mensagem do dono sem nenhuma resposta na sala inteira
  db = nuvem([salas[0], { codigo: '777777', doc: { estado: 'parada', criada: T - 2 * H }, mensagens: [msg('s1', 'dono', 5), msg('s2', 'dono', 6)], ordens: [], respostas: [] }]);
  await Faxina.faz(db.io, '222222', T);
  ok(db.movidas.p.mensagens.map((m) => m.id).join() === 's1,s2', 'sala sem nenhuma fala do Claude: passam todas as do dono, na ordem');
  // a limpeza de verdade (index.js) apaga a SALA INTEIRA — documento e TODAS as subcoleções (mensagens, ordens, respostas, aqui,
  // videoPede, videoResp…) — e as fotos do prefixo da sala: nada de lista de subcoleções para esquecer uma nova (mesa em vídeo, 06/12)
  const idx = require('fs').readFileSync(__dirname + '/index.js', 'utf8');
  const limpa = idx.slice(idx.indexOf('  limpa: async (c) => {'), idx.indexOf('\n  },', idx.indexOf('  limpa: async (c) => {')));
  ok(/fsx\(\)\.recursiveDelete\(fsx\(\)\.doc\('salas\/' \+ c\)\)/.test(limpa) && /deleteFiles\(\{ prefix: 'salas\/' \+ c \+ '\/' \}\)/.test(limpa),
    'a limpeza apaga a sala inteira (recursiveDelete: leva videoPede/videoResp e qualquer subcoleção) e as fotos do prefixo');
  // MESA SEM PRAZO (dono 06/12 23:40): sala aberta há horas mas mexida na última hora está VIVA — a faxina não toca
  const pl = Faxina.plano(T, '999999', [{ codigo: '121212', doc: { estado: 'ligada', criada: T - 4 * H, ativa: T - 5 * MIN }, mensagens: [], ordens: [], respostas: [] },
    { codigo: '131313', doc: { estado: 'ligada', criada: T - 4 * H, ativa: T - H - 1 }, mensagens: [], ordens: [], respostas: [] }]);
  ok(pl.limpar.length === 1 && pl.limpar[0] === '131313', 'sala velha com gente trabalhando fica; a esquecida é limpa');
  console.log(falhas ? falhas + ' FALHA(S)' : 'faxina: ' + n + ' testes ok');
  process.exit(falhas ? 1 : 0);
})();
