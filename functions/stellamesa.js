// O MOLDE DA STELLA — a mesa na nuvem (B8 aprovada 05/12 23:54; dono 06/12 11:28: "isso é a Stella, não o Argus"; só no lafouch-teste):
// quando a mesa abre, o app manda o pedido sala_entra a QUALQUER um dos robôs. PC presente (presença ao vivo, presenca/<robô>/pc.on) →
// o PC pega. PC ausente → esta função liga o trabalho stella-mesa (Cloud Run, 1 vCPU / 2 GiB) com [robô, código] e escreve na
// conversa o "pensando…" do robô (salas/<c>/mensagens/<ROBÔ>-chegando), que o próprio robô troca pela 1ª fala.
// O ESCRITÓRIO (UMA Stella, dono 07/12 05:04–05:07): a conversa do dono com o robô (pedido 'conversa', sala|mesa) com o PC ausente
// também liga o stella-mesa, com [robô, 'escritorio'] — o MESMO atendimento do PC (lugar.no_escritorio → vigia.atende). Um trabalho de
// escritório por robô: a marca escritorio-<robô> vale JANELA depois da última conversa (o trabalho espera mais que isso antes de sair,
// e quem pega o pedido primeiro — PC ou nuvem — atende: ponte_stella.pega, de uma vez).
// Lógica, não relógio: um trabalho só por sala E robô; ele sai quando a SALA acaba (mesa sem prazo, dono 06/12 23:40), não por hora.
// TRAVA DAS COTAS (dono 06/12 00:12): antes de ligar, pergunta ao livro único (stellaCotas/<AAAA-MM>) se a mesa inteira cabe no grátis.
'use strict';

// o grátis do Cloud Run por mês (o mesmo número da tabela das cotas, work/esbocos/cotas/ESBOCO.md)
const COTA = { campo: 'cloudrun_vcpu_s', limite: 240000 };
const VCPU = 1;                 // o trabalho da mesa: 1 vCPU (2 GiB) — a conta em vCPU-segundos é a que acaba primeiro
const HORA = 3600;              // a mesa não tem prazo: na hora de ligar, conta-se a 1ª hora (a menor mesa possível: 1 h parada fecha)
const ESCRITORIO = 300;         // o escritório: conta-se 5 min ao ligar (a conversa + os 3 min de espera do trabalho; ele soma o real no livro)
const JANELA = 120e3;           // a marca do escritório vale 2 min depois da última conversa (o trabalho só sai depois de 3 min parado)
const VIVO = 90e3;              // o corpo da nuvem renova presenca/<robô>/nuvem.visto a cada 30 s: mais velho que isso = caiu (12/12 19:12)
const ESCR = 'escritorio';      // o 2º argumento do trabalho no escritório (no lugar do código da sala)
const textoFora = (robo) => robo[0].toUpperCase() + robo.slice(1) + ' fora: PC desligado e a cota do mês acabou.';
const ROBOS = require('./stella').ROBOS;     // os seis robôs da Stella (um lugar só: stella.js)
const chegando = (robo) => robo.toUpperCase() + '-chegando';

const mes = (ms) => new Date(ms).toISOString().slice(0, 7);   // AAAA-MM (UTC, o mesmo do livro)

// p = o pedido; pcOn = presenca/<robô>/pc.on; usado = o que o livro já somou no mês; agora em ms; nuvem = presenca/<robô>/nuvem ({on, desde, visto})
// (o robô JÁ trabalha na nuvem: a mesa aberta — UM Argus para a mesa e o chat, dono 12/12 17:00: ele atende a conversa, nada se liga)
// devolve: { faz: 'nada' | 'pc' | 'nuvem' | 'vencida' | 'cota' | 'liga', robo, codigo (o código da sala ou 'escritorio'), custo (vCPU-s) }
// a marca da nuvem só vale VIVA: on e renovada há menos de VIVO (antes valia o 'on' solto — a máquina derrubada deixava 'on' para sempre
// e a conversa fora da mesa ficava 'pensando…' sem ninguém: dono 12/12 19:12)
const nuvemViva = (n, agora) => !!n && n.on === true && agora - (+n.visto || 0) < VIVO;
function decide(p, pcOn, usado, agora, nuvem) {
  if (!p || !ROBOS.includes(p.para) || !p.dados) return { faz: 'nada' };
  const robo = p.para;
  let codigo, custo;
  if (p.acao === 'sala_entra') {
    codigo = String(p.dados.codigo || '');
    const venceMs = p.dados.vence && p.dados.vence.toMillis ? p.dados.vence.toMillis() : +p.dados.vence || 0;
    if (!/^[0-9]{6}$/.test(codigo)) return { faz: 'nada' };
    if (pcOn === true) return { faz: 'pc', robo, codigo };
    if (venceMs <= agora) return { faz: 'vencida', robo, codigo };   // pedido velho (o app manda um novo a cada mesa)
    custo = HORA * VCPU;
  } else if (p.acao === 'conversa' || p.acao === 'relatorio') {   // o relatório do gravador de bordo (12/12) acorda o escritório como a conversa
    if (p.acao === 'conversa' && !['sala', 'mesa'].includes(p.dados.lugar)) return { faz: 'nada' };
    codigo = ESCR;
    if (pcOn === true) return { faz: 'pc', robo, codigo };
    if (p.acao === 'conversa' && nuvemViva(nuvem, agora)) return { faz: 'nuvem', robo, codigo };   // o Argus da mesa atende (lugar.na_nuvem)
    custo = ESCRITORIO * VCPU;
  } else return { faz: 'nada' };
  if ((+usado || 0) + custo > COTA.limite) return { faz: 'cota', robo, codigo, custo };
  return { faz: 'liga', robo, codigo, custo };
}

// io: pcOn(robo) · usado(mes) · marca(codigo, robo) → true se foi a 1ª vez (um trabalho só por sala e robô) · fala(codigo, id, dados) ·
// liga(robo, codigo) · escritorio(robo, ate) → true se não havia trabalho de escritório valendo (e renova a marca até 'ate') ·
// recusa(texto) → responde o pedido de conversa como 'falhou' (a cota acabou)
async function atende(io, p, agora) {
  const quem = p && ['sala_entra', 'conversa', 'relatorio'].includes(p.acao) && ROBOS.includes(p.para) ? p.para : null;
  const d = decide(p, quem ? await io.pcOn(quem) : null, await io.usado(mes(agora)), agora,
    quem && p.acao === 'conversa' && io.nuvem ? await io.nuvem(quem) : null);
  if (d.faz === 'nada' || d.faz === 'pc' || d.faz === 'nuvem' || d.faz === 'vencida') return d;
  if (d.codigo === ESCR) {   // o escritório: renova a marca a cada conversa; liga só se não há trabalho valendo
    if (d.faz === 'cota') { await io.recusa(textoFora(d.robo)); return d; }
    if (!(await io.escritorio(d.robo, agora + JANELA))) return Object.assign(d, { faz: 'ja' });
    await io.liga(d.robo, ESCR);
    return d;
  }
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

module.exports = { COTA, VCPU, ESCRITORIO, JANELA, VIVO, ESCR, textoFora, chegando, mes, decide, atende };
