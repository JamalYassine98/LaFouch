// A MÁQUINA DA NUVEM: quando ela liga, e o que acontece se ela não vem (o corpo dela é work/stella/central/nuvem; a página do circuito, "A NUVEM"). Só no lafouch-teste.
//
//   nasceu uma fala (stellaMesa), ou um erro do app (stellaRelatorio) → ◇ o PC está aqui? é dele
//   o PC caiu (stellaCaiu) → ◇ foi só a internet dele que piscou, ou ninguém espera? nada
//   → ◇ já há uma de pé, ou a caminho? é dela → ◇ cabe no grátis do mês? não: quem espera fica sabendo
//   → liga uma, e espera ela dizer "estou aqui" → não ligou, ou não veio? quem espera fica sabendo, e a próxima fala já pode ligar outra
//
// Nenhum relógio pergunta nada: a fala, o erro, a queda e a chegada são os motivos. Quem pega o pedido primeiro, o PC ou ela, responde: nunca os dois.
'use strict';

const { ROBOS, SO_DO_DONO } = require('./stella');

const COTA = { campo: 'cloudrun_vcpu_s', limite: 240000 };   // o grátis do Cloud Run no mês (o mesmo número do livro das cotas)
const CUSTO = 300;            // o que tem de caber para ligar uma: cinco minutos do processador dela (o que gastou de verdade, ela mesma soma no livro)
const VIVA = 90e3;            // ela renova a marca a cada 30 s: calada há 90, caiu (a mesma conta de conversa_na_nuvem.MARCA e do app)
const CHEGA = 120e3;          // até quando se espera a que foi chamada
const VALE = 180;             // segundos: quanto vive a função que a chama, e por isso quanto vale a chamada dela
const PISCA = 10e3;           // a internet do PC voltou: a ligação velha cai, e a nova se marca em seguida
const RECENTE = 2 * 3600e3;   // o que o PC pegou e largou há mais que isto já não é a conversa de agora

const mes = (ms) => new Date(ms).toISOString().slice(0, 7);   // AAAA-MM (UTC, o mesmo do livro)
// ◇ COMO ESTÁ O PC? É ele que se marca (central/presenca.mjs), e a marca cai na hora em que ele cai. Fora = vivo, e o dono o tirou da conversa: a marca diz quando foi visto
const oPc = (m) => (m && m.on === true ? 'presente' : m && m.visto ? 'fora' : 'caiu');
const viva = (m, agora) => !!m && m.on === true && agora - (+m.visto || 0) < VIVA;
// ◇ É UMA CONVERSA QUE A NUVEM ATENDE? A da Elia espera o PC: a fala fica guardada até ele ligar
const conversa = (p) => !!p && !!p.dados && p.acao === 'conversa' && ['sala', 'mesa'].includes(p.dados.lugar) && !SO_DO_DONO.includes(p.dados.com);
// ◇ ELE ESPERA? a que ninguém pegou; e, se o PC caiu, a que ele pegou (em `pego`) há pouco e não respondeu
const espera = (p, pc, pego, agora) => conversa(p) && (p.estado === 'novo' || (pc === 'caiu' && p.estado === 'recebido' && agora - pego < RECENTE));

// io (index.js): marca(robo, onde) · ouve(robo, onde, serve, prazo) → true: a marca ficou assim a tempo · usado(mes) · chama(robo, agora) → false: já foi chamada · liga(robo) ·
// solta(robo, agora) · esperam(robo, pc) → quantos · avisa(robo, pc, texto) → quantos souberam

async function atende(io, p, agora) {
  const robo = p && p.para;
  if (!ROBOS.includes(robo) || !(conversa(p) || p.acao === 'relatorio')) return { faz: 'nada' };
  return oPc(await io.marca(robo, 'pc')) === 'presente' ? { faz: 'pc', robo } : liga(io, robo, agora);
}

async function caiu(io, robo, antes, depois, agora) {
  if (!ROBOS.includes(robo) || oPc(antes) === 'caiu' || oPc(depois) !== 'caiu') return { faz: 'nada' };
  if (await io.ouve(robo, 'pc', (m) => oPc(m) !== 'caiu', PISCA)) return { faz: 'pc', robo };
  return (await io.esperam(robo, 'caiu')) ? liga(io, robo, agora + PISCA) : { faz: 'nada' };
}

async function liga(io, robo, agora) {
  if (viva(await io.marca(robo, 'nuvem'), agora)) return { faz: 'ja', robo };
  if ((+(await io.usado(mes(agora))) || 0) + CUSTO > COTA.limite) return { faz: 'cota', robo, souberam: await avisa(io, robo, 'o que a nuvem dá de graça por mês acabou') };
  if (!(await io.chama(robo, agora))) return { faz: 'ja', robo };
  let porque = 'não disse que chegou';
  try {
    await io.liga(robo);
    if (await io.ouve(robo, 'nuvem', (m) => viva(m, Date.now()), CHEGA)) return { faz: 'liga', robo };
  } catch (e) { porque = String((e && e.message) || e).slice(0, 200); } finally { await io.solta(robo, agora); }
  return { faz: 'nao-veio', robo, porque, souberam: await avisa(io, robo, 'a máquina da nuvem não ligou; mande de novo daqui a pouco') };
}

// QUEM ESPERA FICA SABENDO, em palavras que entram no balão depois de "não respondeu: ". O PC voltou? é dele
async function avisa(io, robo, oQue) {
  const pc = oPc(await io.marca(robo, 'pc'));
  return pc === 'presente' ? 0 : io.avisa(robo, pc, (pc === 'fora' ? 'o PC está fora da conversa' : 'o PC está desligado') + ', e ' + oQue);
}

module.exports = { COTA, CUSTO, VIVA, CHEGA, VALE, PISCA, RECENTE, mes, oPc, viva, conversa, espera, atende, caiu };
