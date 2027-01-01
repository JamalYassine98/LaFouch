// ARGUS · setor NUVEM · a CASA DA STELLA (lafouch-stella, 08/12) no emulador: o firestore.stella.rules GERADO por tools/regras-teste.py.
// O cérebro (lições, memória), o livro das cotas com a REGRA A (o Argus do PC anota o plano lido na página) e o pedido de mudança na
// loja (stellaMudancas: só cria, ninguém muda nem apaga). Na casa o dono ainda não tem login (passo 5): ele mexe pelo console.
// Uso (dentro de "firebase emulators:exec --only firestore"):  node casa_vivo.mjs <firestore.stella.rules> <saida.json>
import fs from 'node:fs';
import { initializeTestEnvironment, assertSucceeds, assertFails } from '@firebase/rules-unit-testing';
import { doc, getDoc, setDoc, updateDoc, deleteDoc, serverTimestamp, Timestamp } from 'firebase/firestore';

const [, , ARQ, SAIDA] = process.argv;
const FUT = Date.now() + 6 * 3600e3;
const P = {
  'sem login': null,
  'argus no PC': { uid: 'robo-argus-pc', claims: { robo: 'argus', onde: 'pc', ate: FUT } },
  'argus na nuvem': { uid: 'robo-argus-nuvem', claims: { robo: 'argus', onde: 'nuvem', ate: FUT } },
  'semp no PC': { uid: 'robo-semp-pc', claims: { robo: 'semp', onde: 'pc', ate: FUT } },
  'argus vencido': { uid: 'robo-argus-pc', claims: { robo: 'argus', onde: 'pc', ate: Date.now() - 60e3 } },
  'alguém com login': { uid: 'qualquer', email: 'qualquer@exemplo.com' },
};
const PAG = (o) => Object.assign({ plano: 'max', dia: 12, teto_reserva: 10, fonte: 'pagina', lido_em: Timestamp.fromMillis(Date.now() - 60e3) }, o || {});
const MUD = (o) => Object.assign({ caminho: 'produtos/OC123', muda: { preco: 250000 }, antes: { preco: 290000 }, por: 'argus', porque: 'o preço do esboço', criado: serverTimestamp() }, o || {});
const cer = (robo) => ({ robo, linhas: '{"a":1}' });
const C = (c, d) => (x) => setDoc(doc(x.firestore(), c, d.id || 'x'), d.v);
const casos = [
  // o cérebro
  ['argus no PC', 'grava as lições', true, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', 'licoes'), cer('argus'))],
  ['argus na nuvem', 'grava a memória', true, null, (c) => setDoc(doc(c.firestore(), 'stellaMemoria', 'argus'), cer('argus'))],
  ['argus no PC', 'TRAVA: grava em nome de outro robô', false, null, (c) => setDoc(doc(c.firestore(), 'stellaMemoria', 'argus'), cer('semp'))],
  ['sem login', 'TRAVA: lê o cérebro', false, null, (c) => getDoc(doc(c.firestore(), 'stellaMemoria', 'argus'))],
  ['alguém com login', 'TRAVA: lê o cérebro', false, null, (c) => getDoc(doc(c.firestore(), 'stellaMemoria', 'argus'))],
  // o placar da prova, o roteador e a saúde dos degraus (08/12): o crachá grava e lê; login comum e sem login não; nome fora da lista não
  ...['placar', 'saude', 'assuntos', 'mapa'].flatMap((d) => [   // + as fichas dos assuntos (10/12) e o mapa vivo (14/12; o 'roteador' saiu: virou o placar)
    ['argus no PC', 'grava ' + d, true, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', d), cer('argus'))],
    ['argus na nuvem', 'lê ' + d, true, (e) => e.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaAprendizado', d), cer('argus'))), (c) => getDoc(doc(c.firestore(), 'stellaAprendizado', d))],
    ['alguém com login', 'TRAVA: login comum grava ' + d, false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', d), cer('argus'))],
    ['alguém com login', 'TRAVA: login comum lê ' + d, false, null, (c) => getDoc(doc(c.firestore(), 'stellaAprendizado', d))],
    ['sem login', 'TRAVA: sem login grava ' + d, false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', d), cer('argus'))],
    ['argus no PC', 'TRAVA: ' + d + ' em nome de outro robô', false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', d), cer('semp'))],
    ['argus no PC', 'TRAVA: ' + d + ' com campo a mais', false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', d), Object.assign(cer('argus'), { x: 1 }))],
  ]),
  ['argus no PC', 'TRAVA: documento do cérebro fora da lista (exercicios)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', 'exercicios'), cer('argus'))],
  ['argus no PC', 'TRAVA: o caderno roteador saiu (virou o placar, 13/12)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', 'roteador'), cer('argus'))],
  // o caderno em páginas (10/12): <caderno>-pN vale como o caderno; fora disso, trava
  ['argus no PC', 'grava a página 2 das lições', true, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', 'licoes-p2'), cer('argus'))],
  ['argus na nuvem', 'grava a página 12 da memória', true, null, (c) => setDoc(doc(c.firestore(), 'stellaMemoria', 'argus-p12'), cer('argus'))],
  ['argus no PC', 'grava a página 3 das atas', true, null, (c) => setDoc(doc(c.firestore(), 'stellaMemoria', 'atas-p3'), cer('argus'))],
  ['argus na nuvem', 'lê uma página que ainda não existe', true, null, (c) => getDoc(doc(c.firestore(), 'stellaAprendizado', 'casos-p2'))],
  ['argus no PC', 'TRAVA: página de caderno fora da lista (exercicios-p2)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', 'exercicios-p2'), cer('argus'))],
  ['argus no PC', 'TRAVA: página sem número (licoes-px)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', 'licoes-px'), cer('argus'))],
  ['argus no PC', 'TRAVA: página zero (licoes-p0)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', 'licoes-p0'), cer('argus'))],
  ['argus no PC', 'TRAVA: página em nome de outro robô', false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', 'licoes-p2'), cer('semp'))],
  ['alguém com login', 'TRAVA: login comum grava uma página', false, null, (c) => setDoc(doc(c.firestore(), 'stellaMemoria', 'argus-p2'), cer('argus'))],
  ['argus vencido', 'TRAVA: crachá vencido grava', false, null, (c) => setDoc(doc(c.firestore(), 'stellaAprendizado', 'casos'), cer('argus'))],
  ['argus no PC', 'TRAVA: apaga o cérebro', false, null, (c) => deleteDoc(doc(c.firestore(), 'stellaMemoria', 'argus'))],
  // o livro das cotas e a REGRA A
  ['argus no PC', 'o livro soma', true, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { groq: 1 })],
  ['argus no PC', 'REGRA A: anota o plano lido na página', true, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG())],
  ['argus no PC', 'TRAVA A: sem fonte (o formato do dono)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'max', dia: 12, teto_reserva: 10 })],
  ['argus no PC', 'TRAVA A: campo a mais', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG({ cartao: 'x' }))],
  ['argus no PC', 'TRAVA A: fonte diferente', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG({ fonte: 'mao' }))],
  ['argus no PC', 'TRAVA A: outra página', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'estado'), PAG())],
  ['argus na nuvem', 'TRAVA A: outro crachá (a nuvem)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG())],
  ['semp no PC', 'TRAVA A: outro crachá (outro robô)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG())],
  ['alguém com login', 'TRAVA A: login comum', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG())],
  // o pedido de mudança na loja (a porta do oficial)
  ['argus no PC', 'pede uma mudança na loja (só a mudança e como desfazer)', true, null, (c) => setDoc(doc(c.firestore(), 'stellaMudancas', 'm1'), MUD())],
  ['argus na nuvem', 'lê o pedido', true, (e) => e.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaMudancas', 'm1'), MUD({ criado: Timestamp.now() }))), (c) => getDoc(doc(c.firestore(), 'stellaMudancas', 'm1'))],
  ['argus no PC', 'TRAVA: muda o pedido depois de criado', false, (e) => e.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaMudancas', 'm1'), MUD({ criado: Timestamp.now() }))), (c) => updateDoc(doc(c.firestore(), 'stellaMudancas', 'm1'), { muda: { preco: 1 } })],
  ['argus no PC', 'TRAVA: apaga o pedido', false, (e) => e.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaMudancas', 'm1'), MUD({ criado: Timestamp.now() }))), (c) => deleteDoc(doc(c.firestore(), 'stellaMudancas', 'm1'))],
  ['argus no PC', 'TRAVA: coleção fora da lista (clientes)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaMudancas', 'm2'), MUD({ caminho: 'clientes/c1' }))],
  ['argus no PC', 'TRAVA: muda e antes com campos diferentes', false, null, (c) => setDoc(doc(c.firestore(), 'stellaMudancas', 'm3'), MUD({ antes: { nome: 'x' } }))],
  ['argus no PC', 'TRAVA: sem o como desfazer', false, null, (c) => { const d = MUD(); delete d.antes; return setDoc(doc(c.firestore(), 'stellaMudancas', 'm4'), d); }],
  ['argus no PC', 'TRAVA: em nome de outro robô', false, null, (c) => setDoc(doc(c.firestore(), 'stellaMudancas', 'm5'), MUD({ por: 'semp' }))],
  ['alguém com login', 'TRAVA: login comum pede mudança', false, null, (c) => setDoc(doc(c.firestore(), 'stellaMudancas', 'm6'), MUD())],
  // o resto da casa fica fechado
  ['argus no PC', 'TRAVA: coleção que não existe na casa', false, null, (c) => setDoc(doc(c.firestore(), 'produtos', 'OC123'), { preco: 1 })],
  ['argus no PC', 'TRAVA: as pendências não moram na casa (ainda)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'x'), { robo: 'argus', titulo: 't', grave: false, em: serverTimestamp() })],
];

const env = await initializeTestEnvironment({ projectId: 'demo-casa-stella', firestore: { rules: fs.readFileSync(ARQ, 'utf8') } });
const R = [];   // o molde de todas as provas daqui (seguranca.py: PROVAS)
for (const [quem, nome, espera, prep, faz] of casos) {
  await env.clearFirestore();
  if (prep) await prep(env);
  const u = P[quem], c = u ? env.authenticatedContext(u.uid, Object.assign({ email: u.email }, u.claims || {})) : env.unauthenticatedContext();
  try { await (espera ? assertSucceeds : assertFails)(faz(c)); R.push(['casa', quem, nome, espera, true, '']); } catch (e) { R.push(['casa', quem, nome, espera, false, String(e.message || e).slice(0, 160)]); }
}
await env.cleanup();
const ruins = R.filter((r) => !r[4]);
ruins.forEach((r) => console.log('FALHA  ' + r[1] + ' · ' + r[2] + ' (' + r[5] + ')'));
console.log('casa da Stella (regras): ' + (R.length - ruins.length) + '/' + R.length + ' como esperado');
fs.writeFileSync(SAIDA, JSON.stringify({ casos: R }, null, 1));
process.exit(ruins.length ? 1 : 0);
