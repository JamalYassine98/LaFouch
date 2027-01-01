// O MOLDE DA STELLA — o escritório na nuvem (B8 aprovada 05/12 23:54; dono 06/12 11:28: "isso é a Stella, não o Argus"; só no lafouch-teste):
// a conversa do dono com o robô (pedido 'conversa', sala|mesa) — ou o relatório do gravador de bordo — com o PC ausente liga o trabalho
// stella-mesa (Cloud Run, 1 vCPU / 2 GiB) com [robô, 'escritorio']: o MESMO atendimento do PC (conversa_na_nuvem.atende → caminho_da_mensagem.atende). Um
// trabalho de escritório por robô: a marca escritorio-<robô> vale JANELA depois da última conversa (o trabalho espera mais que isso antes
// de sair, e quem pega o pedido primeiro — PC ou nuvem — atende: pedido_do_app.pega, de uma vez).
// A SALA NÃO LIGA MAIS A NUVEM (dono 21/12 16:50, work/esbocos/vigia): o sala_entra é o corpo do Argus no app; na nuvem ele vai junto com o
// escritório quando ele acorda (conversa_na_nuvem), sem ligar máquina só para ele.
// TRAVA DAS COTAS (dono 06/12 00:12): antes de ligar, pergunta ao livro único (stellaCotas/<AAAA-MM>) se cabe no grátis.
'use strict';

// o grátis do Cloud Run por mês (o mesmo número da tabela das cotas, work/esbocos/cotas/ESBOCO.md)
const COTA = { campo: 'cloudrun_vcpu_s', limite: 240000 };
const VCPU = 1;                 // o trabalho da mesa: 1 vCPU (2 GiB) — a conta em vCPU-segundos é a que acaba primeiro
const ESCRITORIO = 300;         // o escritório: conta-se 5 min ao ligar (a conversa + os 3 min de espera do trabalho; ele soma o real no livro)
const JANELA = 120e3;           // a marca do escritório vale 2 min depois da última conversa (o trabalho só sai depois de 3 min parado)
const ESCR = 'escritorio';      // o 2º argumento do trabalho
const textoFora = (robo) => robo[0].toUpperCase() + robo.slice(1) + ' fora: PC desligado e a cota do mês acabou.';
const ROBOS = require('./stella').ROBOS;     // os seis robôs da Stella (um lugar só: stella.js)

const mes = (ms) => new Date(ms).toISOString().slice(0, 7);   // AAAA-MM (UTC, o mesmo do livro)

// p = o pedido; pcOn = presenca/<robô>/pc.on; usado = o que o livro já somou no mês
// devolve: { faz: 'nada' | 'pc' | 'cota' | 'liga', robo, codigo ('escritorio'), custo (vCPU-s) }
function decide(p, pcOn, usado) {
  if (!p || !ROBOS.includes(p.para) || !p.dados) return { faz: 'nada' };
  if (!(p.acao === 'conversa' || p.acao === 'relatorio')) return { faz: 'nada' };   // o relatório do gravador de bordo (12/12) acorda o escritório como a conversa
  if (p.acao === 'conversa' && !['sala', 'mesa'].includes(p.dados.lugar)) return { faz: 'nada' };
  const robo = p.para, codigo = ESCR, custo = ESCRITORIO * VCPU;
  if (pcOn === true) return { faz: 'pc', robo, codigo };
  if ((+usado || 0) + custo > COTA.limite) return { faz: 'cota', robo, codigo, custo };
  return { faz: 'liga', robo, codigo, custo };
}

// io: pcOn(robo) · usado(mes) · liga(robo, 'escritorio') · escritorio(robo, ate) → true se não havia trabalho de escritório valendo (e
// renova a marca até 'ate') · recusa(texto) → responde o pedido de conversa como 'falhou' (a cota acabou)
async function atende(io, p, agora) {
  const quem = p && ['conversa', 'relatorio'].includes(p.acao) && ROBOS.includes(p.para) ? p.para : null;
  const d = decide(p, quem ? await io.pcOn(quem) : null, await io.usado(mes(agora)));
  if (d.faz === 'nada' || d.faz === 'pc') return d;
  if (d.faz === 'cota') { await io.recusa(textoFora(d.robo)); return d; }
  if (!(await io.escritorio(d.robo, agora + JANELA))) return Object.assign(d, { faz: 'ja' });
  await io.liga(d.robo, ESCR);
  return d;
}

module.exports = { COTA, VCPU, ESCRITORIO, JANELA, ESCR, textoFora, mes, decide, atende };
