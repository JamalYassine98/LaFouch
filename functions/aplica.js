// A PORTA DO OFICIAL — stellaAplica (passo 4 da CASA DA STELLA, work/esbocos/casa-stella/ESBOCO.md; regra do dono: mudar o OFICIAL só
// com o "sim" da digital). A Stella NUNCA escreve na loja: ela deixa um PEDIDO na casa dela (stellaMudancas/<id> no lafouch-stella:
// {caminho, muda, antes, por} — só a mudança, nunca a cópia inteira, e o "antes" é como desfazer). O dono vê o pedido no celular e diz
// "sim" com a digital; só então esta função (que mora no OFICIAL) aplica AQUELE pedido, uma vez, e guarda como desfazer.
//   1. desafio {pedido, desfazer?} → cria o SIM de uso único (stellaSim/<sim>, só o servidor lê e grava) preso à IMPRESSÃO do pedido
//      (sha256 do pedido inteiro + o que vai fazer), com prazo de SIM_MIN minutos. O app assina o <sim> com a passkey (a digital).
//   2. aplica {pedido, sim, digital, desfazer?} → confere a digital sobre o <sim>; numa transação: o sim existe, não foi usado, não venceu,
//      é deste pedido e desta ação e a impressão é a mesma (o pedido não mudou depois do sim); a loja ainda está como o pedido viu
//      ("antes"; senão recusa: alguém mexeu); aplica, gasta o sim e guarda o registro (stellaAplicados/<pedido>: antes, depois).
//      Desfazer = o mesmo caminho, com um sim novo, e só se a loja ainda está como ficou ("depois").
// Regra pura: o banco e a digital chegam por io (o teste usa um de mentira e o emulador do Firestore).
'use strict';
const crypto = require('crypto');
const { Falha } = require('./falha');
const { DIGITAL_MIN } = require('./stella');

const SIM_MIN = DIGITAL_MIN;           // o sim vale 5 minutos (o mesmo prazo da digital da Central, stella.js)
// onde a Stella pode pedir mudança — DECISÃO DO DONO (proposta: só o catálogo). Coleção fora daqui = recusada.
const COLECOES = ['produtos'];
const MAX_CAMPOS = 20;
const CAMPO = /^[A-Za-z0-9_]{1,40}$/;  // campo de primeiro nível (sem ponto: nada de mexer dentro de outro campo por engano)
const DOC = /^[A-Za-z0-9_-]{1,120}$/;
const ID = /^[A-Za-z0-9_-]{1,80}$/;

// JSON com as chaves em ordem: o mesmo pedido dá sempre a mesma impressão
function canon(v) {
  if (Array.isArray(v)) return '[' + v.map(canon).join(',') + ']';
  if (v && typeof v === 'object') return '{' + Object.keys(v).sort().map((k) => JSON.stringify(k) + ':' + canon(v[k])).join(',') + '}';
  return JSON.stringify(v === undefined ? null : v);
}
const impressao = (id, p, tipo) => crypto.createHash('sha256').update(canon({ id, tipo, caminho: p.caminho, muda: p.muda, antes: p.antes })).digest('hex');
const valorOk = (v) => v === null || typeof v === 'boolean' || (typeof v === 'number' && Number.isFinite(v)) || (typeof v === 'string' && v.length <= 2000);
const igual = (a, b) => canon(a === undefined ? null : a) === canon(b === undefined ? null : b);

// o pedido tem a forma certa? (só campos simples de UM documento de uma coleção permitida; muda e antes com os MESMOS campos)
function forma(p) {
  if (!p || typeof p !== 'object') throw new Falha('pedido', 404);
  const c = String(p.caminho || '').split('/');
  if (c.length !== 2 || !COLECOES.includes(c[0]) || !DOC.test(c[1])) throw new Falha('caminho', 403);
  const m = p.muda, a = p.antes;
  if (!m || typeof m !== 'object' || Array.isArray(m) || !a || typeof a !== 'object' || Array.isArray(a)) throw new Falha('mudanca');
  const km = Object.keys(m).sort(), ka = Object.keys(a).sort();
  if (!km.length || km.length > MAX_CAMPOS || canon(km) !== canon(ka)) throw new Falha('mudanca');
  if (!km.every((k) => CAMPO.test(k) && valorOk(m[k]) && valorOk(a[k]))) throw new Falha('mudanca');
  return c;
}
const tipoDe = (b) => (b && b.desfazer === true ? 'desfaz' : 'aplica');
const idDe = (b) => { const id = String((b && b.pedido) || ''); if (!ID.test(id)) throw new Falha('pedido', 404); return id; };

async function desafio(io, b, agora) {
  const id = idDe(b), p = await io.pedido(id); forma(p);
  const tipo = tipoDe(b), sim = io.nonce();
  await io.criaSim(sim, { pedido: id, tipo, impressao: impressao(id, p, tipo), ate: agora + SIM_MIN * 60e3, usado: false });
  return { ok: true, sim, tipo, ate: agora + SIM_MIN * 60e3 };
}

async function aplica(io, b, agora) {
  const id = idDe(b), tipo = tipoDe(b), p = await io.pedido(id); forma(p);
  const sim = String((b && b.sim) || '');
  if (!ID.test(sim)) throw new Falha('sim', 403);
  if (!(await io.confereDigital(b.digital, sim))) throw new Falha('digital', 401);   // a passkey do dono assinou ESTE sim
  return io.transacao(async (t) => {
    const s = await t.sim(sim);
    if (!s) throw new Falha('sim', 403);
    if (s.usado) throw new Falha('sim-usado', 403);
    if (!(s.ate > agora)) throw new Falha('sim-vencido', 403);
    if (s.pedido !== id || s.tipo !== tipo || s.impressao !== impressao(id, p, tipo)) throw new Falha('sim-outro', 403);
    const reg = await t.registro(id), atual = await t.doc(p.caminho);
    if (!atual) throw new Falha('sem-documento', 404);
    if (tipo === 'aplica') {
      if (reg) throw new Falha('ja-aplicado', 409);
      if (!Object.keys(p.antes).every((k) => igual(atual[k], p.antes[k]))) throw new Falha('a-loja-mudou', 409);
      const antes = {}; Object.keys(p.muda).forEach((k) => { antes[k] = atual[k] === undefined ? null : atual[k]; });
      t.atualiza(p.caminho, p.muda);
      t.poeRegistro(id, { estado: 'aplicado', caminho: p.caminho, antes, depois: p.muda, por: String(p.por || ''), em: agora });
    } else {
      if (!reg || reg.estado !== 'aplicado') throw new Falha('nada-a-desfazer', 409);
      if (!Object.keys(reg.depois).every((k) => igual(atual[k], reg.depois[k]))) throw new Falha('a-loja-mudou', 409);
      t.atualiza(reg.caminho, reg.antes);
      t.poeRegistro(id, Object.assign({}, reg, { estado: 'desfeito', desfeito_em: agora }));
    }
    t.gastaSim(sim);
    return { ok: true, pedido: id, tipo };
  });
}

// o io de verdade: a loja (Firestore do oficial) e a casa (Firestore do lafouch-stella, só leitura)
function ioFirestore(loja, casa, confereDigital) {
  const v = (x) => (x && x.exists ? x.data() : null);
  return {
    pedido: async (id) => v(await casa.doc('stellaMudancas/' + id).get()),
    nonce: () => crypto.randomBytes(24).toString('base64url').replace(/[^A-Za-z0-9_-]/g, '').slice(0, 32),
    criaSim: (sim, d) => loja.doc('stellaSim/' + sim).create(d),
    confereDigital,
    transacao: (fn) => loja.runTransaction(async (tx) => {
      const escreve = [];
      const r = await fn({
        sim: async (s) => v(await tx.get(loja.doc('stellaSim/' + s))),
        registro: async (id) => v(await tx.get(loja.doc('stellaAplicados/' + id))),
        doc: async (c) => v(await tx.get(loja.doc(c))),
        atualiza: (c, campos) => escreve.push(() => tx.update(loja.doc(c), campos)),
        poeRegistro: (id, d) => escreve.push(() => tx.set(loja.doc('stellaAplicados/' + id), d)),
        gastaSim: (s) => escreve.push(() => tx.update(loja.doc('stellaSim/' + s), { usado: true })),
      });
      escreve.forEach((w) => w());   // as leituras vêm antes das escritas (regra da transação do Firestore)
      return r;
    }),
  };
}

module.exports = { SIM_MIN, COLECOES, MAX_CAMPOS, canon, impressao, forma, desafio, aplica, ioFirestore };
