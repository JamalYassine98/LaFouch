// Teste da PORTA DO OFICIAL (stellaAplica, aplica.js · passo 4 da casa da Stella): sem o sim da digital nada muda; o sim é de uso único,
// vale 5 min, é só daquele pedido; desfazer volta ao estado anterior. Roda com um banco de mentira e, com FIRESTORE_EMULATOR_HOST
// (firebase emulators:exec --only firestore), também no EMULADOR do Firestore com o io de verdade (ioFirestore).
'use strict';
const A = require('./aplica');

let ok = 0, falhas = 0;
const t = (nome, cond) => { if (cond) ok++; else { falhas++; console.log('FALHOU: ' + nome); } };
const motivo = async (f) => { try { await f(); return null; } catch (e) { return e.motivo || String(e); } };
const AGORA = 1_800_000_000_000;
const PED = { caminho: 'produtos/OC123', muda: { preco: 250000 }, antes: { preco: 290000 }, por: 'argus' };

// o banco de mentira: a loja (docs) e a casa (pedidos), com a mesma cara do ioFirestore
function falso(digitalBoa = 'assinado') {
  const loja = { 'produtos/OC123': { preco: 290000, nome: 'Aviador' }, 'produtos/XX': { preco: 1 } }, sims = {}, regs = {};
  const casa = { p1: JSON.parse(JSON.stringify(PED)), p2: { caminho: 'produtos/XX', muda: { preco: 2 }, antes: { preco: 1 } },
    fora: { caminho: 'clientes/c1', muda: { tel: 'x' }, antes: { tel: 'y' } } };
  let n = 0;
  return { loja, sims, regs, casa, io: {
    pedido: async (id) => (casa[id] ? JSON.parse(JSON.stringify(casa[id])) : null),
    nonce: () => 'sim' + (++n),
    criaSim: async (s, d) => { sims[s] = d; },
    confereDigital: async (dig, sim) => dig === digitalBoa + ':' + sim,
    transacao: async (fn) => {
      const w = [];
      const r = await fn({ sim: async (s) => sims[s] || null, registro: async (id) => regs[id] || null, doc: async (c) => (loja[c] ? Object.assign({}, loja[c]) : null),
        atualiza: (c, campos) => w.push(() => Object.assign(loja[c], campos)), poeRegistro: (id, d) => w.push(() => { regs[id] = d; }),
        gastaSim: (s) => w.push(() => { sims[s].usado = true; }) });
      w.forEach((f) => f()); return r;
    } } };
}

async function casos(B, rotulo) {
  const io = B.io, preco = async () => (await io.transacao((x) => x.doc('produtos/OC123'))).preco;
  t(rotulo + 'sem sim → recusa e nada muda', (await motivo(() => A.aplica(io, { pedido: 'p1', digital: 'assinado:simX' }, AGORA))) === 'sim' && (await preco()) === 290000);
  const d = await A.desafio(io, { pedido: 'p1' }, AGORA);
  t(rotulo + 'o desafio dá um sim de 5 min', d.ok && d.ate === AGORA + 5 * 60e3 && d.tipo === 'aplica');
  t(rotulo + 'digital falsa → recusa', (await motivo(() => A.aplica(io, { pedido: 'p1', sim: d.sim, digital: 'outra:' + d.sim }, AGORA))) === 'digital');
  t(rotulo + 'digital de OUTRO sim → recusa', (await motivo(() => A.aplica(io, { pedido: 'p1', sim: d.sim, digital: 'assinado:outro' }, AGORA))) === 'digital');
  t(rotulo + 'sim vencido (mais de 5 min) → recusa', (await motivo(() => A.aplica(io, { pedido: 'p1', sim: d.sim, digital: 'assinado:' + d.sim }, AGORA + 5 * 60e3 + 1))) === 'sim-vencido' && (await preco()) === 290000);
  t(rotulo + 'sim deste pedido usado em OUTRO pedido → recusa', (await motivo(() => A.aplica(io, { pedido: 'p2', sim: d.sim, digital: 'assinado:' + d.sim }, AGORA))) === 'sim-outro');
  t(rotulo + 'sim de aplicar usado para desfazer → recusa', (await motivo(() => A.aplica(io, { pedido: 'p1', sim: d.sim, digital: 'assinado:' + d.sim, desfazer: true }, AGORA))) === 'sim-outro');
  const r = await A.aplica(io, { pedido: 'p1', sim: d.sim, digital: 'assinado:' + d.sim }, AGORA + 60e3);
  t(rotulo + 'com o sim e a digital → aplica SÓ a mudança', r.ok && (await preco()) === 250000);
  t(rotulo + 'sim reusado → recusa', (await motivo(() => A.aplica(io, { pedido: 'p1', sim: d.sim, digital: 'assinado:' + d.sim }, AGORA + 61e3))) === 'sim-usado');
  const d2 = await A.desafio(io, { pedido: 'p1' }, AGORA + 70e3);
  t(rotulo + 'aplicar de novo (sim novo) → recusa: já aplicado', (await motivo(() => A.aplica(io, { pedido: 'p1', sim: d2.sim, digital: 'assinado:' + d2.sim }, AGORA + 71e3))) === 'ja-aplicado');
  t(rotulo + 'desfazer sem sim → recusa', (await motivo(() => A.aplica(io, { pedido: 'p1', desfazer: true, digital: 'x' }, AGORA))) === 'sim');
  const dd = await A.desafio(io, { pedido: 'p1', desfazer: true }, AGORA + 80e3);
  const rd = await A.aplica(io, { pedido: 'p1', sim: dd.sim, digital: 'assinado:' + dd.sim, desfazer: true }, AGORA + 81e3);
  const doc = await io.transacao((x) => x.doc('produtos/OC123'));
  t(rotulo + 'desfazer volta ao estado anterior (e não toca no resto)', rd.ok && doc.preco === 290000 && doc.nome === 'Aviador');
  const dd2 = await A.desafio(io, { pedido: 'p1', desfazer: true }, AGORA + 90e3);
  t(rotulo + 'desfazer duas vezes → recusa', (await motivo(() => A.aplica(io, { pedido: 'p1', sim: dd2.sim, digital: 'assinado:' + dd2.sim, desfazer: true }, AGORA + 91e3))) === 'nada-a-desfazer');
  t(rotulo + 'coleção fora da lista (clientes) → recusa já no desafio', (await motivo(() => A.desafio(io, { pedido: 'fora' }, AGORA))) === 'caminho');
  t(rotulo + 'pedido que não existe → recusa', (await motivo(() => A.desafio(io, { pedido: 'nada' }, AGORA))) === 'pedido');
}

async function emulador() {
  const admin = require('firebase-admin');
  const app = admin.initializeApp({ projectId: 'demo-aplica' }, 'aplica');
  const db = app.firestore();
  await db.doc('produtos/OC123').set({ preco: 290000, nome: 'Aviador' }); await db.doc('produtos/XX').set({ preco: 1 });
  // a casa: no emulador, as mesmas coleções num prefixo (o io lê "stellaMudancas/<id>" do banco que receber)
  const casa = { doc: (c) => db.doc('casa_' + c) };
  await db.doc('casa_stellaMudancas/p1').set(PED);
  await db.doc('casa_stellaMudancas/p2').set({ caminho: 'produtos/XX', muda: { preco: 2 }, antes: { preco: 1 } });
  await db.doc('casa_stellaMudancas/fora').set({ caminho: 'clientes/c1', muda: { tel: 'x' }, antes: { tel: 'y' } });
  const io = A.ioFirestore(db, casa, async (dig, sim) => dig === 'assinado:' + sim);
  await casos({ io }, 'EMULADOR · ');
  const s = await db.collection('stellaSim').get();
  t('EMULADOR · os sims ficaram gravados na loja (stellaSim) e o registro guarda antes/depois',
    s.size === 4 && (await db.doc('stellaAplicados/p1').get()).data().antes.preco === 290000);
  // a loja mudou depois do pedido (alguém mexeu no preço): o sim não aplica por cima
  await db.doc('produtos/XX').update({ preco: 5 });
  const d = await A.desafio(io, { pedido: 'p2' }, Date.now());
  t('EMULADOR · a loja mudou desde o pedido → recusa e não pisa', (await motivo(() => A.aplica(io, { pedido: 'p2', sim: d.sim, digital: 'assinado:' + d.sim }, Date.now()))) === 'a-loja-mudou'
    && (await db.doc('produtos/XX').get()).data().preco === 5);
  await app.delete();
}

(async () => {
  await casos(falso(), '');
  t('o mesmo pedido dá sempre a mesma impressão; outro tipo, outra', A.impressao('p1', PED, 'aplica') === A.impressao('p1', JSON.parse(JSON.stringify({ antes: PED.antes, muda: PED.muda, caminho: PED.caminho })), 'aplica')
    && A.impressao('p1', PED, 'aplica') !== A.impressao('p1', PED, 'desfaz'));
  t('a mudança e o desfazer têm os MESMOS campos', (await motivo(() => A.forma({ caminho: 'produtos/a', muda: { preco: 1 }, antes: { nome: 'x' } }))) === 'mudanca');
  t('campo dentro de campo (com ponto) → recusa', (await motivo(() => A.forma({ caminho: 'produtos/a', muda: { 'a.b': 1 }, antes: { 'a.b': 2 } }))) === 'mudanca');
  t('o sim vale o mesmo prazo da digital da Central (5 min)', A.SIM_MIN === 5);
  const regras = require('fs').readFileSync(require('path').join(__dirname, '..', 'firestore.stella.rules'), 'utf8');
  const m = /caminho\.matches\('\^\(([^)]*)\)\//.exec(regras);
  t('a casa só aceita pedido nas MESMAS coleções que a stellaAplica (firestore.stella.rules × aplica.COLECOES)', m && m[1] === A.COLECOES.join('|'));
  if (process.env.FIRESTORE_EMULATOR_HOST) await emulador(); else console.log('(emulador pulado: rode dentro de firebase emulators:exec --only firestore)');
  console.log('aplica: ' + ok + ' testes ok' + (falhas ? ', ' + falhas + ' FALHARAM' : ''));
  process.exit(falhas ? 1 : 0);
})().catch((e) => { console.log('ERRO', e); process.exit(1); });
