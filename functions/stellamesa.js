// O MOLDE DA STELLA — a mesa na nuvem (B8 aprovada 05/12 23:54; dono 06/12 11:28: "isso é a Stella, não o Argus"; só no lafouch-teste):
// quando a mesa abre, o app manda o pedido sala_entra a QUALQUER um dos robôs. PC presente (presença ao vivo, presenca/<robô>/pc.on) →
// o PC pega. PC ausente → esta função liga o trabalho stella-mesa (Cloud Run, 1 vCPU / 2 GiB) com [robô, código] e escreve na
// conversa o "pensando…" do robô (salas/<c>/mensagens/<ROBÔ>-chegando), que o próprio robô troca pela 1ª fala.
// Lógica, não relógio: um trabalho só por sala E robô; ele sai quando a SALA acaba (mesa sem prazo, dono 06/12 23:40), não por hora.
// TRAVA DAS COTAS (dono 06/12 00:12): antes de ligar, pergunta ao livro único (stellaCotas/<AAAA-MM>) se a mesa inteira cabe no grátis.
'use strict';

// o grátis do Cloud Run por mês (o mesmo número da tabela das cotas, work/esbocos/cotas/ESBOCO.md)
const COTA = { campo: 'cloudrun_vcpu_s', limite: 240000 };
const VCPU = 1;                 // o trabalho da mesa: 1 vCPU (2 GiB) — a conta em vCPU-segundos é a que acaba primeiro
const HORA = 3600;              // a mesa não tem prazo: na hora de ligar, conta-se a 1ª hora (a menor mesa possível: 1 h parada fecha)
const textoFora = (robo) => robo[0].toUpperCase() + robo.slice(1) + ' fora: PC desligado e a cota do mês acabou.';
const ROBOS = require('./stella').ROBOS;     // os seis robôs da Stella (um lugar só: stella.js)
const chegando = (robo) => robo.toUpperCase() + '-chegando';

const mes = (ms) => new Date(ms).toISOString().slice(0, 7);   // AAAA-MM (UTC, o mesmo do livro)

// p = o pedido; pcOn = presenca/<robô>/pc.on; usado = o que o livro já somou no mês; agora em ms
// devolve: { faz: 'nada' | 'pc' | 'vencida' | 'cota' | 'liga', robo, codigo, custo (vCPU-s) }
function decide(p, pcOn, usado, agora) {
  if (!p || p.acao !== 'sala_entra' || !ROBOS.includes(p.para) || !p.dados) return { faz: 'nada' };
  const robo = p.para;
  const codigo = String(p.dados.codigo || '');
  const venceMs = p.dados.vence && p.dados.vence.toMillis ? p.dados.vence.toMillis() : +p.dados.vence || 0;
  if (!/^[0-9]{6}$/.test(codigo)) return { faz: 'nada' };
  if (pcOn === true) return { faz: 'pc', robo, codigo };
  if (venceMs <= agora) return { faz: 'vencida', robo, codigo };   // pedido velho (o app manda um novo a cada mesa)
  const custo = HORA * VCPU;
  if ((+usado || 0) + custo > COTA.limite) return { faz: 'cota', robo, codigo, custo };
  return { faz: 'liga', robo, codigo, custo };
}

// io: pcOn(robo) · usado(mes) · marca(codigo, robo) → true se foi a 1ª vez (um trabalho só por sala e robô) · fala(codigo, id, dados) · liga(robo, codigo)
async function atende(io, p, agora) {
  const quem = p && p.acao === 'sala_entra' && ROBOS.includes(p.para) ? p.para : null;
  const d = decide(p, quem ? await io.pcOn(quem) : null, await io.usado(mes(agora)), agora);
  if (d.faz === 'nada' || d.faz === 'pc' || d.faz === 'vencida') return d;
  if (!(await io.marca(d.codigo, d.robo))) return Object.assign(d, { faz: 'ja' });
  const id = chegando(d.robo), sessao = d.robo.toUpperCase();
  if (d.faz === 'cota') {
    await io.fala(d.codigo, id, { de: 'claude', sessao, texto: textoFora(d.robo), em: new Date(agora).toISOString() });
    return d;
  }
  await io.fala(d.codigo, id, { de: 'claude', sessao, texto: '', pensando: true, em: new Date(agora).toISOString() });
  await io.liga(d.robo, d.codigo);
  return d;
}

module.exports = { COTA, VCPU, textoFora, chegando, mes, decide, atende };
