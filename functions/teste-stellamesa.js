// Prova da máquina da nuvem: a regra (stellamesa.js) com uma nuvem de mentira, e as listas e os números que têm de ser iguais aos do PC.
'use strict';
const fs = require('fs'), path = require('path');
const M = require('./stellamesa'), S = require('./stella');
let falhas = 0, n = 0; const ok = (c, t) => { n++; console.log((c ? '  ok  ' : ' FALHA ') + t); if (!c) falhas++; };
const T = Date.UTC(2026, 11, 6, 3, 0, 0), PC = { on: true }, FORA = { on: false, visto: T }, CAIU = { on: false };
const conv = (o, d) => ({ para: 'argus', acao: 'conversa', estado: 'novo', dados: { texto: 'Oi', lugar: 'sala', ...d }, ...o });
function nuvem(o = {}) {
  const N = { pc: CAIU, maquina: null, usado: 0, espera: 1, vem: true, ligou: [], avisos: [], chamou: null, ...o };
  N.io = {
    marca: async (r, onde) => (onde === 'pc' ? N.pc : N.maquina), usado: async (m) => { N.mes = m; return N.usado; },
    ouve: async (r, onde) => { if (N.noMeio) N.noMeio(N); return onde === 'pc' ? !!N.volta : N.vem; },
    chama: async (r, a) => { if (N.chamou && a - N.chamou < M.VALE * 1e3) return false; N.chamou = a; return true; }, solta: async (r, a) => { if (N.chamou === a) N.chamou = null; },
    liga: async (r) => { if (N.recusa) throw new Error('403'); N.ligou.push(r); }, esperam: async () => N.espera, avisa: async (r, pc, t) => { N.avisos.push(t); return N.espera; },
  };
  return N;
}
(async () => {
  const faz = async (N, p, t = T) => (await M.atende(N.io, p, t)).faz, cai = async (N, a = PC, d = CAIU) => (await M.caiu(N.io, 'argus', a, d, T)).faz;
  let N = nuvem();
  for (const [p, o] of [[conv({ acao: 'sala_entra' }), 'a sala do corpo'], [conv({ para: 'hal' }), 'robô desconhecido'], [conv({}, { lugar: 'cozinha' }), 'lugar inventado'], [conv({}, { com: 'elia' }), 'a fala para a Elia espera o PC'], [null, 'pedido vazio']])
    ok(await faz(N, p) === 'nada' && !N.ligou.length, 'não liga: ' + o);
  ok(await faz(N, conv()) === 'liga' && N.ligou[0] === 'argus' && N.mes === '2026-12' && N.chamou === null, 'PC desligado: liga uma, ela chega, e a chamada sai');
  N = nuvem({ pc: PC }); ok(await faz(N, conv()) === 'pc' && !N.ligou.length, 'PC presente: é dele');
  N = nuvem({ pc: FORA }); ok(await faz(N, conv()) === 'liga', 'PC fora da conversa: a nuvem atende');
  N = nuvem({ maquina: { on: true, visto: T - 30e3 } }); ok(await faz(N, conv()) === 'ja' && !N.ligou.length, 'há uma de pé: é dela');
  N = nuvem({ maquina: { on: true, visto: T - M.VIVA - 1 } }); ok(await faz(N, conv()) === 'liga', 'a marca velha é de uma que caiu: liga outra');
  N = nuvem({ chamou: T - 5e3 }); ok(await faz(N, conv()) === 'ja', 'uma a caminho: não chama duas');
  N = nuvem({ recusa: true }); ok(await faz(N, conv()) === 'nao-veio' && /desligado.*não ligou/.test(N.avisos[0]) && !N.chamou, 'o Google recusou: quem espera fica sabendo');
  N.recusa = false; ok(await faz(N, conv(), T + 1e3) === 'liga', 'e a fala seguinte, um segundo depois, liga outra');
  N = nuvem({ vem: false }); ok(await faz(N, conv()) === 'nao-veio' && N.avisos.length === 1, 'ligou e não chegou: quem espera fica sabendo');
  N = nuvem({ vem: false, noMeio: (x) => { x.pc = PC; } }); ok(await faz(N, conv()) === 'nao-veio' && !N.avisos.length, 'o PC voltou enquanto isso: é dele, ninguém é avisado à toa');
  N = nuvem({ usado: M.COTA.limite - 10 }); ok(await faz(N, conv()) === 'cota' && !N.ligou.length && /de graça/.test(N.avisos[0]), 'cota cheia: não liga, e diz');
  N = nuvem({ usado: M.COTA.limite - M.CUSTO }); ok(await faz(N, conv()) === 'liga', 'cabe exatamente: liga');
  N = nuvem({ usado: Infinity, maquina: { on: true, visto: T } }); ok(await faz(N, conv()) === 'ja' && !N.avisos.length, 'cota cheia com uma de pé: ela atende');
  N = nuvem(); ok(await faz(N, { para: 'argus', acao: 'relatorio' }) === 'liga', 'um erro do app liga');
  N = nuvem(); ok(await cai(N) === 'liga', 'o PC caiu com alguém à espera: liga');
  N = nuvem({ espera: 0 }); ok(await cai(N) === 'nada' && !N.ligou.length, 'caiu e ninguém espera: nada');
  N = nuvem({ volta: true }); ok(await cai(N) === 'pc' && !N.ligou.length, 'a internet dele só piscou: nada');
  N = nuvem(); ok(await cai(N, CAIU, PC) === 'nada' && await cai(N, PC, FORA) === 'nada' && await cai(N, null, CAIU) === 'nada', 'ligou, ou saiu da conversa: não é queda');
  const e = (p, pc, ha) => M.espera(p, pc, T - ha, T), rec = conv({ estado: 'recebido' });
  ok(e(rec, 'caiu', 60e3) && !e(rec, 'fora', 60e3) && !e(rec, 'caiu', M.RECENTE + 1) && !e(conv({ estado: 'feito' }), 'caiu', 0), 'a que o PC pegou e largou espera só se ele caiu, e só a de agora há pouco');
  const le = (f) => fs.readFileSync(path.join(__dirname, '../work/stella', f), 'utf8'), casa = le('casa.py'), lista = (q) => (new RegExp('^' + q + ' = \\(([^)]*)\\)', 'm').exec(casa)[1].match(/'(\w+)'/g) || []).map((x) => x.slice(1, -1)).sort().join();
  ok(lista('ROBOS') === [...S.ROBOS].sort().join() && lista('SO_DO_DONO') === [...S.SO_DO_DONO].sort().join(), 'as listas dos robôs são as da casa (casa.py)');
  ok(M.VIVA === 3e3 * +/^MARCA = (\d+)/m.exec(le('central/nuvem/conversa_na_nuvem.py'))[1] && M.RECENTE === 1e3 * eval(/^RECENTE = ([\d* ]+)/m.exec(le('central/nuvem/conversa_na_nuvem.py'))[1]), 'os prazos são os da máquina');
  console.log(falhas ? falhas + ' FALHA(S)' : 'stellamesa: ' + n + ' testes ok'); process.exit(falhas ? 1 : 0);
})();
