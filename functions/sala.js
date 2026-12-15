// SALA do teste ao vivo no celular (Fila 123, aprovada pelo dono 03/12 17:39) — fatia 1 da NUVEM, SÓ no projeto de TESTE.
// Como fazer: work/esbocos/teste-ao-vivo/COMO-FAZER.md (parte NUVEM). O app de teste cria salas/<código> (6 números; acaba por MOTIVO — o dono para o teste ou pede um código novo; o relógio só varre a sala esquecida, 30 dias parada);
// a sessão do Claude troca o código por um login curto com a marca sala=<código> (porta salaEntra), sem chave guardada (regra 22).
// A sala vira "ligada" na 1ª entrada. Fila 125 (dono 04/12 01:14): TODAS as sessões entram na mesma sala, cada uma com o
// próprio login (marca sessao=<nome>); a mesma sessão pode entrar de novo e o login novo troca o velho (a 'geração' sobe). 5 códigos errados em 10 min = bloqueio de 10 min (o código não se adivinha por tentativa).
// Regras do banco: tools/regras-teste.py (bloco SALAS) — só o teste tem salas; a loja real recusa.
const { Falha } = require('./falha');

const CODIGO = /^[0-9]{6}$/;
const SESSOES = ['ESBOCO', 'APP', 'NUVEM', 'SITE', 'PC', 'IDEIAS', 'RETRATOS', 'CLAUDINHO', 'ARGUS', 'SEMP', 'TITAN', 'ELIA', 'LULINET', 'LAULINET']; // os robôs da Stella também entram (o molde da Stella, 06/12: qualquer um dos seis pode ser chamado à mesa) // a mesma lista das regras (teste-sala.js confere)
const BLOQUEIO = { erros: 5, janelaMin: 10 };
// MESA SEM PRAZO (dono 06/12 23:40) E SEM A HORA PARADA (dono 15/12 15:17: "Tira o limite de 1 hora" — o app em segundo plano, a tela
// apagada e a noite não fecham mais a mesa): a sala acaba por MOTIVO — "Parar o teste" ou "Novo código" no celular do dono. O relógio só
// varre a sala ESQUECIDA: DURA parada. 'ativa' = a última atividade, marcada só pela nuvem (salaAtiva no index.js, e cada entrada pela
// porta); sem 'ativa' conta 'criada'. 'vence' = ativa + DURA, só para o TTL apagar a esquecida. A mesma conta das regras (fim(), DIAS_PARADA).
const DURA = 30 * 24 * 60 * 60e3; // 30 dias sem ninguém mexer (até 15/12: 1 h)
const PASSO = 60e3;     // marca a atividade no máximo uma vez por minuto (menos gravações; a conta é de hora)
const fim = (s) => (+(s && (s.ativa || s.criada)) || 0) + DURA;
const viva = (s, agora) => !!s && ['esperando', 'ligada'].includes(s.estado) && fim(s) > agora;
// o que a nuvem grava na sala quando alguém mexe (null = nada: a sala já acabou ou foi marcada há menos de um minuto)
const renova = (s, agora) => (!viva(s, agora) || (s.ativa && agora - s.ativa < PASSO) ? null : { ativa: agora, vence: agora + DURA });

// io.bloqueio() → [ms dos erros recentes]   io.marcaErro(lista)   io.sala(c) → dados | null
// io.liga(c, agora, sessao, geracao)   io.criaToken(uid, claims) → token do Firebase        (tudo numa transação: dois pedidos juntos nunca ligam duas vezes)
async function entra(io, b, agora) {
  const c = String((b && b.codigo) || '').replace(/\s/g, '');
  const sessao = String((b && b.sessao) || '').toUpperCase();
  if (!SESSOES.includes(sessao)) throw new Falha('sessao', 400); // erro de quem chama, não tentativa de código: não conta no bloqueio
  // a transação NUNCA lança no caminho do erro: o erro precisa ficar gravado (se lançasse, o Firestore desfaria a gravação)
  const r = await io.transacao(async (tx) => {
    const janela = agora - BLOQUEIO.janelaMin * 60e3;
    const erros = (await tx.bloqueio()).filter((t) => t > janela);
    if (erros.length >= BLOQUEIO.erros) return { erro: 'bloqueado' };
    const s = CODIGO.test(c) ? await tx.sala(c) : null;
    if (!viva(s, agora)) {
      tx.marcaErro(erros.concat([agora]));
      return { erro: 'codigo' }; // não diz se não existe, venceu ou parou: só "não deu"
    }
    const ger = (+((s.sessoes || {})[sessao]) || 0) + 1; // entrar de novo troca o login velho (as regras só aceitam a geração atual)
    tx.liga(c, agora, sessao, ger); // entrar também é atividade: liga() grava ativa = agora e vence = agora + DURA
    return { ok: true, sala: c, sessao, ger, vence: agora + DURA, uid: 'sala-' + c + '-' + sessao, abriu: s.estado === 'esperando' };
  });
  if (r.erro === 'bloqueado') throw new Falha('bloqueado', 429);
  if (r.erro) throw new Falha('codigo', 403);
  // o crachá não tem hora para acabar: vale enquanto a sala viver e esta for a geração atual da sessão (as regras conferem as duas)
  const token = await io.criaToken(r.uid, { sala: r.sala, sessao: r.sessao, ger: r.ger });
  // a 1ª entrada ABRE a mesa: a faxina das salas anteriores (faxina.js) — se falhar, a entrada vale assim mesmo
  if (r.abriu && io.abriu) { try { await io.abriu(r.sala, agora); } catch (e) { console.error('faxina da mesa', e && e.message); } }
  return { ok: true, sala: r.sala, sessao: r.sessao, vence: r.vence, uid: r.uid, token };
}

module.exports = { CODIGO, SESSOES, BLOQUEIO, DURA, PASSO, fim, viva, renova, entra };
