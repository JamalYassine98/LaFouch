// SALA do teste ao vivo no celular (Fila 123, aprovada pelo dono 03/12 17:39) — fatia 1 da NUVEM, SÓ no projeto de TESTE.
// Como fazer: work/argus/esbocos/teste-ao-vivo/COMO-FAZER.md (parte NUVEM). O app de teste cria salas/<código> (6 números, vale 1 h);
// a sessão do Claude troca o código por um login curto com a marca sala=<código> (porta salaEntra), sem chave guardada (regra 22).
// A sala vira "ligada" e ninguém mais entra. 5 códigos errados em 10 min = bloqueio de 10 min (o código não se adivinha por tentativa).
// Regras do banco: tools/regras-teste.py (bloco SALAS) — só o teste tem salas; a loja real recusa.
const { Falha } = require('./falha');

const CODIGO = /^[0-9]{6}$/;
const BLOQUEIO = { erros: 5, janelaMin: 10 };
const DURA = 60 * 60e3; // a sala vale 1 h contada de 'criada' (hora do servidor) — a mesma conta das regras; 'vence' é só para o TTL apagar

// io.bloqueio() → [ms dos erros recentes]   io.marcaErro(lista)   io.sala(c) → dados | null
// io.liga(c, agora)   io.criaToken(uid, claims) → token do Firebase        (tudo numa transação: dois pedidos juntos nunca ligam duas vezes)
async function entra(io, b, agora) {
  const c = String((b && b.codigo) || '').replace(/\s/g, '');
  // a transação NUNCA lança no caminho do erro: o erro precisa ficar gravado (se lançasse, o Firestore desfaria a gravação)
  const r = await io.transacao(async (tx) => {
    const janela = agora - BLOQUEIO.janelaMin * 60e3;
    const erros = (await tx.bloqueio()).filter((t) => t > janela);
    if (erros.length >= BLOQUEIO.erros) return { erro: 'bloqueado' };
    const s = CODIGO.test(c) ? await tx.sala(c) : null;
    const vence = s && s.criada ? +s.criada + DURA : 0;
    if (!s || vence <= agora || s.estado !== 'esperando') {
      tx.marcaErro(erros.concat([agora]));
      return { erro: 'codigo' }; // não diz se não existe, venceu ou já está ligada: só "não deu"
    }
    tx.liga(c, agora);
    return { ok: true, sala: c, vence, uid: 'sala-' + c };  // contrato da sala (ESBOCO 03/12 17:43): { token, vence }
  });
  if (r.erro === 'bloqueado') throw new Falha('bloqueado', 429);
  if (r.erro) throw new Falha('codigo', 403);
  return Object.assign(r, { token: await io.criaToken(r.uid, { sala: r.sala, ate: r.vence }) });
}

module.exports = { CODIGO, BLOQUEIO, DURA, entra };
