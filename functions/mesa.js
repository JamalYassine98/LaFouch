// A porta da MESA para as sessões (dono 05/12 19:47 e 21:04; só no lafouch-teste): chamar é MANUAL — o dono abre a mesa
// (o pedido sala_entra ao Argus, com a lista 'chama') e diz "vem"; a sessão chama mesaEntra(sessao, chave) e recebe o CÓDIGO
// da sala vigente, com o qual entra pela salaEntra como sempre.
// A chave mora só no Cofre de cada sessão; aqui fica só a IMPRESSÃO DIGITAL (sha256), que chega por recado de cada sessão.
// Devolve o código só se: a impressão bate E a mesa MAIS NOVA está aberta (sala viva — esperando ou ligada, não esquecida — Sala.viva) E a sessão está no 'chama'.
// Chave errada conta erro; 5 erros em 10 min bloqueiam (a mesma regra da salaEntra, que mora em sala.js).
'use strict';
const crypto = require('crypto');
const { Falha } = require('./falha');
const Sala = require('./sala');

// a impressão digital da chave da sessão (só sha256; a chave nunca entra aqui). Sessão sem impressão não entra: desde 20/12 a sessão do
// Claude é uma só, o CLAUDINHO (dono 15/12 03:58: a única com chave, na cadeira DELA) — os olhos do Argus não têm chave nem entram por
// esta porta (28/12: sem nome; cada um entra na sala pelo PC, com o código que o corpo do Argus já tem — salaEntra)
const DIGITAIS = {
  CLAUDINHO: '29e6e3ab7b8ad7127b6878ca40e359228e3621de18c5e33607031ebf951ad727',
};

const digital = (k) => crypto.createHash('sha256').update(String(k)).digest('hex');
function confere(sessao, chave) {
  const d = DIGITAIS[sessao];
  if (!d || typeof chave !== 'string' || chave.length < 20) return false;
  return crypto.timingSafeEqual(Buffer.from(digital(chave)), Buffer.from(d));
}

// io.transacao(fn): fn recebe { bloqueio() → [ms], marcaErro(lista) }
// io.mesas() → [{ codigo, chama: [..], quando (ms) }] — os pedidos sala_entra ao Argus mais recentes (o 'vence' do pedido não conta mais)
// io.sala(codigo) → { estado, criada (ms), ativa? (ms) } | null
async function entra(io, b, agora) {
  const sessao = String((b && b.sessao) || '').toUpperCase();
  if (!Sala.SESSOES.includes(sessao)) throw new Falha('sessao', 400);
  const r = await io.transacao(async (tx) => {
    const janela = agora - Sala.BLOQUEIO.janelaMin * 60e3;
    const erros = (await tx.bloqueio()).filter((t) => t > janela);
    if (erros.length >= Sala.BLOQUEIO.erros) return { erro: 'bloqueado' };
    if (!confere(sessao, b && b.chave)) { tx.marcaErro(erros.concat([agora])); return { erro: 'chave' }; }
    return { ok: true };
  });
  if (r.erro === 'bloqueado') throw new Falha('bloqueado', 429);
  if (r.erro) throw new Falha('chave', 403);
  // a mesa é SÓ a mais nova que o dono abriu (dono 06/12 23:40: nunca devolver uma antiga quando a nova acaba); ela vale enquanto a
  // sala viver (sem prazo: fecha só pelo dono; esquecida 30 dias, o relógio varre — Sala.viva) e esta sessão estiver no 'chama'
  const m = (await io.mesas()).filter((x) => Sala.CODIGO.test(x.codigo)).sort((a, z) => z.quando - a.quando)[0];
  if (m && Array.isArray(m.chama) && m.chama.includes(sessao)) {
    const s = await io.sala(m.codigo);
    if (Sala.viva(s, agora)) return { ok: true, sessao, codigo: m.codigo, vence: Sala.fim(s) };
  }
  throw new Falha('sem-mesa', 404);
}

module.exports = { DIGITAIS, digital, confere, entra };
