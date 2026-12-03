// ARGUS · setor NUVEM · as ÁREAS SÓ DO TESTE no emulador (03/12/2026): o Argus AO VIVO da Sala (stellaArgus, Firestore + fotos
// no Storage) — só o crachá do Argus escreve, só o dono do TESTE lê. Roda sobre o firestore.teste.rules e o storage.teste.rules
// GERADOS por tools/regras-teste.py. Fecha por padrão: erro do emulador ou resposta inesperada = FALHA.
// Uso (dentro de "firebase emulators:exec --only firestore,storage"):
//   node teste_vivo.mjs <firestore.teste.rules> <storage.teste.rules> <saida.json>
import fs from 'node:fs';
import { initializeTestEnvironment, assertSucceeds, assertFails } from '@firebase/rules-unit-testing';
import { doc, getDoc, setDoc, deleteDoc, serverTimestamp } from 'firebase/firestore';
import { ref, uploadBytes, getBytes, deleteObject } from 'firebase/storage';

const [, , ARQ_FS, ARQ_ST, SAIDA] = process.argv;
const RETRATO = JSON.parse(fs.readFileSync(new URL('./retrato_nuvem.json', import.meta.url)));
const UID_TESTE = 'uvYpqxPJZjTsSE9SACouW0nZH4d2'; // o dono do projeto lafouch-teste (tools/regras-teste.py)
const FUT = Date.now() + 6 * 3600e3;
const P = {
  'sem login': null,
  'dono do teste': { uid: UID_TESTE, email: RETRATO.dono.email },
  'cliente': { uid: 'argusCliente1', email: 'cliente@exemplo.com' },
  'argus no PC': { uid: 'robo-argus-pc', claims: { robo: 'argus', onde: 'pc', ate: FUT } },
  'argus na nuvem': { uid: 'robo-argus-nuvem', claims: { robo: 'argus', onde: 'nuvem', ate: FUT } },
  'argus vencido': { uid: 'robo-argus-pc', claims: { robo: 'argus', onde: 'pc', ate: Date.now() - 60e3 } },
  'semp no PC': { uid: 'robo-semp-pc', claims: { robo: 'semp', onde: 'pc', ate: FUT } },
};
const env = await initializeTestEnvironment({
  projectId: 'demo-argus-teste',
  firestore: { rules: fs.readFileSync(ARQ_FS, 'utf8'), host: '127.0.0.1', port: 8080 },
  storage: { rules: fs.readFileSync(ARQ_ST, 'utf8'), host: '127.0.0.1', port: 9199 },
});
const ctx = (p) => (p ? env.authenticatedContext(p.uid, p.claims || { email: p.email, email_verified: true }) : env.unauthenticatedContext());
const olho = (n) => ({ n, tela: 'Início', estado: 'conf', feitos: [{ tela: 'Caixa', res: 'ok' }], fila: ['Pedidos'] });
const rod = (o) => Object.assign({ que: 'app', rodada: 'r-20261203-1450', feitas: 12, total: 80, toques: 40, avisos: 1, seg: 95,
  olhos: [olho(1), olho(2)], aviso: { olho: 2, tela: 'Caixa', texto: 'Botão Salvar 2 px fora do eixo.', fotos: { agora: 'stellaArgus/app/2-agora.jpg', aprovado: 'stellaArgus/app/2-aprovado.jpg' }, zona: { t: 10, h: 40, l: 0, r: 100 } },
  selo: null, quando: serverTimestamp(), onde: 'pc' }, o);
const jpg = (kb) => new Uint8Array(kb * 1024);
const semFs = (id, dados) => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaArgus', id), dados));
const semSt = (cam) => env.withSecurityRulesDisabled((c) => uploadBytes(ref(c.storage(), cam), jpg(5), { contentType: 'image/jpeg' }));

const CASOS = [
  // Firestore: o estado da rodada
  ['fs', 'argus no PC', 'o Argus do PC escreve a rodada do app', true, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'app'), rod())],
  ['fs', 'argus na nuvem', 'o Argus da nuvem escreve a rodada do site', true, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'site'), rod({ que: 'site', onde: 'nuvem' }))],
  ['fs', 'argus no PC', 'diz que rodou na nuvem estando no PC', false, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'app'), rod({ onde: 'nuvem' }))],
  ['fs', 'argus vencido', 'crachá vencido', false, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'app'), rod())],
  ['fs', 'semp no PC', 'outro robô escreve no lugar do Argus', false, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'app'), rod())],
  ['fs', 'dono do teste', 'o dono escreve a rodada', false, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'app'), rod())],
  ['fs', 'argus no PC', 'frente inventada', false, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'outra'), rod({ que: 'outra' }))],
  ['fs', 'argus no PC', 'documento de uma frente com o nome de outra', false, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'app'), rod({ que: 'site' }))],
  ['fs', 'argus no PC', 'mais de 30 olhos', false, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'app'), rod({ olhos: Array.from({ length: 31 }, (_, i) => olho(i)) }))],
  ['fs', 'argus no PC', 'aviso com mais de 500 letras', false, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'app'), rod({ aviso: { olho: 1, tela: 'x', texto: 'x'.repeat(501) } }))],
  ['fs', 'argus no PC', 'campo a mais', false, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'app'), rod({ cliente: 'Ana' }))],
  ['fs', 'argus no PC', 'selo e aviso vazios no fim', true, null, (c) => setDoc(doc(c.firestore(), 'stellaArgus', 'app'), rod({ aviso: null, selo: { dado: true, commit: 'abc' } }))],
  ['fs', 'dono do teste', 'o dono lê a rodada', true, ['app', rod({ quando: new Date() })], (c) => getDoc(doc(c.firestore(), 'stellaArgus', 'app'))],
  ['fs', 'argus no PC', 'o Argus lê a rodada', false, ['app', rod({ quando: new Date() })], (c) => getDoc(doc(c.firestore(), 'stellaArgus', 'app'))],
  ['fs', 'cliente', 'cliente lê a rodada', false, ['app', rod({ quando: new Date() })], (c) => getDoc(doc(c.firestore(), 'stellaArgus', 'app'))],
  ['fs', 'sem login', 'sem login lê a rodada', false, ['app', rod({ quando: new Date() })], (c) => getDoc(doc(c.firestore(), 'stellaArgus', 'app'))],
  ['fs', 'argus no PC', 'o Argus apaga a rodada', false, ['app', rod({ quando: new Date() })], (c) => deleteDoc(doc(c.firestore(), 'stellaArgus', 'app'))],
  // Storage: as fotos do aviso (sempre o mesmo nome por olho: não acumulam)
  ['st', 'argus no PC', 'o Argus grava a foto de agora', true, null, (c) => uploadBytes(ref(c.storage(), 'stellaArgus/app/2-agora.jpg'), jpg(30), { contentType: 'image/jpeg' })],
  ['st', 'argus na nuvem', 'o Argus grava a foto aprovada', true, null, (c) => uploadBytes(ref(c.storage(), 'stellaArgus/site/12-aprovado.jpg'), jpg(30), { contentType: 'image/jpeg' })],
  ['st', 'argus no PC', 'foto PNG', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaArgus/app/2-agora.jpg'), jpg(30), { contentType: 'image/png' })],
  ['st', 'argus no PC', 'foto de 500 KB', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaArgus/app/2-agora.jpg'), jpg(500), { contentType: 'image/jpeg' })],
  ['st', 'argus no PC', 'nome fora do padrão', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaArgus/app/qualquer.jpg'), jpg(30), { contentType: 'image/jpeg' })],
  ['st', 'argus no PC', 'pasta de frente inventada', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaArgus/outra/2-agora.jpg'), jpg(30), { contentType: 'image/jpeg' })],
  ['st', 'semp no PC', 'outro robô grava foto', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaArgus/app/2-agora.jpg'), jpg(30), { contentType: 'image/jpeg' })],
  ['st', 'argus vencido', 'crachá vencido grava foto', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaArgus/app/2-agora.jpg'), jpg(30), { contentType: 'image/jpeg' })],
  ['st', 'dono do teste', 'o dono vê a foto', true, 'stellaArgus/app/2-agora.jpg', (c) => getBytes(ref(c.storage(), 'stellaArgus/app/2-agora.jpg'))],
  ['st', 'argus no PC', 'o Argus lê a foto', false, 'stellaArgus/app/2-agora.jpg', (c) => getBytes(ref(c.storage(), 'stellaArgus/app/2-agora.jpg'))],
  ['st', 'cliente', 'cliente vê a foto', false, 'stellaArgus/app/2-agora.jpg', (c) => getBytes(ref(c.storage(), 'stellaArgus/app/2-agora.jpg'))],
  ['st', 'argus no PC', 'o Argus apaga a foto', false, 'stellaArgus/app/2-agora.jpg', (c) => deleteObject(ref(c.storage(), 'stellaArgus/app/2-agora.jpg'))],
  ['st', 'sem login', 'sem login grava foto no relatório de outro', false, null, (c) => uploadBytes(ref(c.storage(), 'relatorios/x/x_123456_1.jpg'), jpg(5), { contentType: 'image/jpeg' })],
];
const R = [];
for (const [onde, quem, o_que, deve, sem, f] of CASOS) {
  await env.clearFirestore(); await env.clearStorage();
  if (sem) { if (onde === 'fs') await semFs(...sem); else await semSt(sem); }
  try { await (deve ? assertSucceeds : assertFails)(f(ctx(P[quem]))); R.push([onde, quem, o_que, deve, true, '']); }
  catch (e) { R.push([onde, quem, o_que, deve, false, String(e && e.message || e).slice(0, 160)]); }
}
await env.cleanup();
const ruins = R.filter((r) => !r[4]);
for (const r of ruins) console.log('FALHA  ' + r[0] + ' · ' + r[1] + ' · ' + r[2] + (r[5] ? ' · ' + r[5] : ''));
console.log('teste (Argus ao vivo): ' + (R.length - ruins.length) + '/' + R.length + ' como esperado');
fs.writeFileSync(SAIDA, JSON.stringify({ casos: R }, null, 1));
process.exit(ruins.length ? 1 : 0);
