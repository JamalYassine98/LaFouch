// B8 · A MESA NO ARGUS DA NUVEM (aprovada pelo dono 05/12 23:54; só no lafouch-teste): quando o laboratório abre, o app manda o pedido
// sala_entra ao Argus. PC presente (presença ao vivo da B2: presenca/argus/pc.on) → o PC pega, como hoje. PC ausente → esta função liga
// o trabalho stella-argus-mesa (Cloud Run, 1 vCPU / 2 GiB) com o código e o prazo da sala, e escreve na conversa o "pensando…" do
// Argus (salas/<c>/mensagens/ARGUS-chegando), que o próprio Argus troca pela 1ª fala. Lógica, não relógio: um trabalho só por sala.
// TRAVA DAS COTAS (dono 06/12 00:12): antes de ligar, pergunta ao livro único (stellaCotas/<AAAA-MM>) se a mesa inteira cabe no grátis.
'use strict';

// o grátis do Cloud Run por mês (o mesmo número da tabela das cotas, work/esbocos/cotas/ESBOCO.md)
const COTA = { campo: 'cloudrun_vcpu_s', limite: 240000 };
const VCPU = 1;                 // o trabalho da mesa: 1 vCPU (2 GiB) — a conta em vCPU-segundos é a que acaba primeiro
const TEXTO_FORA = 'Argus fora: PC desligado e a cota do mês acabou.';
const ID_CHEGANDO = 'ARGUS-chegando';

const mes = (ms) => new Date(ms).toISOString().slice(0, 7);   // AAAA-MM (UTC, o mesmo do livro)

// p = o pedido; pcOn = presenca/argus/pc.on; usado = o que o livro já somou no mês; agora em ms
// devolve: { faz: 'nada' | 'pc' | 'vencida' | 'cota' | 'liga', codigo, vence (s), custo (vCPU-s) }
function decide(p, pcOn, usado, agora) {
  if (!p || p.acao !== 'sala_entra' || p.para !== 'argus' || !p.dados) return { faz: 'nada' };
  const codigo = String(p.dados.codigo || '');
  const venceMs = p.dados.vence && p.dados.vence.toMillis ? p.dados.vence.toMillis() : +p.dados.vence || 0;
  if (!/^[0-9]{6}$/.test(codigo)) return { faz: 'nada' };
  if (pcOn === true) return { faz: 'pc', codigo };
  if (venceMs <= agora) return { faz: 'vencida', codigo };
  const custo = Math.ceil((venceMs - agora) / 1000) * VCPU;   // a mesa inteira, até o prazo da sala
  if ((+usado || 0) + custo > COTA.limite) return { faz: 'cota', codigo, custo };
  return { faz: 'liga', codigo, vence: Math.floor(venceMs / 1000), custo };
}

// io: pcOn() · usado(mes) · marca(codigo) → true se foi a 1ª vez (um trabalho só por sala) · fala(codigo, dados) · liga(codigo, vence)
async function atende(io, p, agora) {
  const d = decide(p, p && p.acao === 'sala_entra' ? await io.pcOn() : null, await io.usado(mes(agora)), agora);
  if (d.faz === 'nada' || d.faz === 'pc' || d.faz === 'vencida') return d;
  if (!(await io.marca(d.codigo))) return Object.assign(d, { faz: 'ja' });
  if (d.faz === 'cota') {
    await io.fala(d.codigo, { de: 'claude', sessao: 'ARGUS', texto: TEXTO_FORA, em: new Date(agora).toISOString() });
    return d;
  }
  await io.fala(d.codigo, { de: 'claude', sessao: 'ARGUS', texto: '', pensando: true, em: new Date(agora).toISOString() });
  await io.liga(d.codigo, d.vence);
  return d;
}

module.exports = { COTA, VCPU, TEXTO_FORA, ID_CHEGANDO, mes, decide, atende };
