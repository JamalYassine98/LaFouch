// FAXINA DA MESA por lógica, sem relógio (dono 05/12 22:01; só no lafouch-teste): quando uma mesa NOVA abre (a 1ª entrada liga a sala),
// as salas anteriores já fechadas são limpas — mensagens, ordens, respostas e fotos — MENOS o que ficou pendente, que passa para a
// sala nova: a mensagem do dono que ninguém respondeu e a ordem sem resposta. Sala viva nunca é tocada.
'use strict';
const Sala = require('./sala');

// viva = existe, não parou nem terminou, e está dentro de 1 h de 'criada' (a mesma conta das regras)
const viva = (doc, agora) => !!doc && ['esperando', 'ligada'].includes(doc.estado) && doc.criada + Sala.DURA > agora;

// salas: [{ codigo, doc: {estado, criada}|null (null = o documento já sumiu e sobraram as subcoleções),
//           mensagens: [{id, de, t (ms em que foi gravada), dados}], ordens: [{id, dados}], respostas: [id] }]
// devolve { limpar: [códigos], mensagens: [{id, dados}], ordens: [{id, dados}] } — o que vai para a sala nova
function plano(agora, nova, salas) {
  const fechadas = salas.filter((s) => s.codigo !== nova && !viva(s.doc, agora))
    .sort((a, z) => ((a.doc && a.doc.criada) || 0) - ((z.doc && z.doc.criada) || 0)); // da mais velha para a mais nova
  const mensagens = [], ordens = new Map();
  for (const s of fechadas) {
    // mensagem do dono sem resposta = as do dono depois da última fala do Claude nessa sala
    const ultClaude = Math.max(-1, ...s.mensagens.filter((m) => m.de === 'claude').map((m) => m.t));
    for (const m of s.mensagens) if (m.de === 'dono' && m.t > ultClaude) mensagens.push({ id: m.id, dados: m.dados, t: m.t });
    const resp = new Set(s.respostas);
    for (const o of s.ordens) if (!resp.has(o.id)) ordens.set(o.id, o.dados); // mesmo nome em duas salas: fica a da mais nova
  }
  mensagens.sort((a, z) => a.t - z.t);
  return { limpar: fechadas.map((s) => s.codigo), mensagens: mensagens.map(({ id, dados }) => ({ id, dados })),
    ordens: [...ordens].map(([id, dados]) => ({ id, dados })) };
}

// io.salas() → a lista acima (todas, inclusive as que só sobraram em subcoleções)
// io.move(nova, plano) → grava as pendências na sala nova · io.limpa(código) → apaga a sala, subcoleções e fotos
async function faz(io, nova, agora) {
  const p = plano(agora, nova, await io.salas());
  if (p.mensagens.length || p.ordens.length) await io.move(nova, p); // primeiro passa as pendências, depois limpa
  for (const c of p.limpar) await io.limpa(c);
  return { limpas: p.limpar.length, mensagens: p.mensagens.length, ordens: p.ordens.length };
}

module.exports = { viva, plano, faz };
