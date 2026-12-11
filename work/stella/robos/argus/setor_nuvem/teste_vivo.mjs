// ARGUS · setor NUVEM · as ÁREAS SÓ DO TESTE no emulador (03/12/2026): o Argus AO VIVO da Sala (stellaArgus, Firestore + fotos
// no Storage) — só o crachá do Argus escreve, só o dono do TESTE lê — e a SALA do teste ao vivo (salas/, Fila 123): o aparelho só a
// dele, a sessão só a da marca, ninguém lista, nada depois de 1 h. Roda sobre o firestore.teste.rules e o storage.teste.rules
// GERADOS por tools/regras-teste.py. Fecha por padrão: erro do emulador ou resposta inesperada = FALHA.
// Uso (dentro de "firebase emulators:exec --only firestore,storage"):
//   node teste_vivo.mjs <firestore.teste.rules> <storage.teste.rules> <saida.json>
import fs from 'node:fs';
import path from 'node:path';
import { initializeTestEnvironment, assertSucceeds, assertFails } from '@firebase/rules-unit-testing';
import { doc, getDoc, getDocs, collection, setDoc, updateDoc, deleteDoc, serverTimestamp, Timestamp, increment } from 'firebase/firestore';
import { ref, uploadBytes, getBytes, deleteObject } from 'firebase/storage';
import { ref as dbRef, set as dbSet, get as dbGet, onDisconnect, serverTimestamp as dbAgora } from 'firebase/database';

const [, , ARQ_FS, ARQ_ST, SAIDA] = process.argv;
const ARQ_DB = path.join(path.dirname(ARQ_FS), 'database.teste.rules.json'); // ao lado das regras de teste (a raiz do projeto) // B2: a presença ao vivo (Realtime Database do teste)
const RETRATO = JSON.parse(fs.readFileSync(new URL('./retrato_nuvem.json', import.meta.url)));
const UID_TESTE = 'uvYpqxPJZjTsSE9SACouW0nZH4d2'; // o dono do projeto lafouch-teste (tools/regras-teste.py)
const FUT = Date.now() + 6 * 3600e3;
// REGRA A: o plano no formato da página (o Argus do PC leu): {plano, dia, teto_reserva, fonte, lido_em}
const PAG = (o) => Object.assign({ plano: 'max', dia: 12, teto_reserva: 10, fonte: 'pagina', lido_em: Timestamp.fromMillis(Date.now() - 60e3) }, o || {});
const P = {
  'sem login': null,
  'dono do teste': { uid: UID_TESTE, email: RETRATO.dono.email },
  'cliente': { uid: 'argusCliente1', email: 'cliente@exemplo.com' },
  'argus no PC': { uid: 'robo-argus-pc', claims: { robo: 'argus', onde: 'pc', ate: FUT } },
  'argus na nuvem': { uid: 'robo-argus-nuvem', claims: { robo: 'argus', onde: 'nuvem', ate: FUT } },
  'argus vencido': { uid: 'robo-argus-pc', claims: { robo: 'argus', onde: 'pc', ate: Date.now() - 60e3 } },
  'semp no PC': { uid: 'robo-semp-pc', claims: { robo: 'semp', onde: 'pc', ate: FUT } },
  // sala: o aparelho entra anônimo (o mesmo login do relatório); a sessão, com o login da porta salaEntra (marca sala + sessao + ger; sem hora: vale enquanto a sala viver)
  'aparelho': { uid: 'aparelho1', claims: { firebase: { sign_in_provider: 'anonymous' } } },
  'outro aparelho': { uid: 'aparelho2', claims: { firebase: { sign_in_provider: 'anonymous' } } },
  'sessão da sala': { uid: 'sala-123456-APP', claims: { sala: '123456', sessao: 'APP', ger: 1 } },
  'argus na sala': { uid: 'sala-123456-ARGUS', claims: { sala: '123456', sessao: 'ARGUS', ger: 1 } },
  'semp na sala': { uid: 'sala-123456-SEMP', claims: { sala: '123456', sessao: 'SEMP', ger: 1 } },
  'login velho da sessão': { uid: 'sala-123456-APP', claims: { sala: '123456', sessao: 'APP', ger: 0 } },
  'sessão de outra sala': { uid: 'sala-654321-APP', claims: { sala: '654321', sessao: 'APP', ger: 1 } },
  'robô inventado': { uid: 'robo-hal-pc', claims: { robo: 'hal', onde: 'pc', ate: FUT } },
};
const env = await initializeTestEnvironment({
  projectId: 'demo-argus-teste',
  firestore: { rules: fs.readFileSync(ARQ_FS, 'utf8'), host: '127.0.0.1', port: 8080 },
  storage: { rules: fs.readFileSync(ARQ_ST, 'utf8'), host: '127.0.0.1', port: 9199 },
  database: { rules: fs.readFileSync(ARQ_DB, 'utf8'), host: '127.0.0.1', port: 9000 },
});
const ctx = (p) => (p ? env.authenticatedContext(p.uid, p.claims || { email: p.email, email_verified: true }) : env.unauthenticatedContext());
const olho = (n) => ({ n, tela: 'Início', estado: 'conf', feitos: [{ tela: 'Caixa', res: 'ok' }], fila: ['Pedidos'] });
const rod = (o) => Object.assign({ que: 'app', rodada: 'r-20261203-1450', feitas: 12, total: 80, toques: 40, avisos: 1, seg: 95,
  olhos: [olho(1), olho(2)], aviso: { olho: 2, tela: 'Caixa', texto: 'Botão Salvar 2 px fora do eixo.', fotos: { agora: 'stellaArgus/app/2-agora.jpg', aprovado: 'stellaArgus/app/2-aprovado.jpg' }, zona: { t: 10, h: 40, l: 0, r: 100 } },
  selo: null, quando: serverTimestamp(), onde: 'pc' }, o);
const jpg = (kb) => new Uint8Array(kb * 1024);
const semFs = (id, dados) => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaArgus', id), dados));
const semSt = (cam) => env.withSecurityRulesDisabled((c) => uploadBytes(ref(c.storage(), cam), jpg(5), { contentType: 'image/jpeg' }));
// sala pronta (sem regras), no formato do CONTRATO DA SALA (ESBOCO 03/12 17:43): estado e há quanto tempo foi criada; + ordem/resposta/foto
const MIN = 60e3, AGORA = Date.now(), VENCE = (ha) => Timestamp.fromMillis(AGORA - ha + 60 * MIN);
const FOTO = 'salas/123456/fotos/APP-0001.jpg';
const salaPronta = (estado, ha = 5 * MIN, mais = {}) => () => env.withSecurityRulesDisabled(async (c) => {
  const f = c.firestore();
  await setDoc(doc(f, 'salas', '123456'), { uid: 'aparelho1', criada: Timestamp.fromMillis(AGORA - ha), vence: VENCE(ha), estado, ...(mais.ativa != null ? { ativa: Timestamp.fromMillis(AGORA - mais.ativa) } : {}), versao: 'v643', passo: 0, total: 80, agora: 'Início', difs: 0, sessoes: { APP: 1, ARGUS: 1, SEMP: 1 } });
  if (mais.ordem) await setDoc(doc(f, 'salas', '123456', 'ordens', 'APP-0001'), { n: 1, faz: 'toca', nome: 'Caixa', criada: Timestamp.now() });
  if (mais.resposta) await setDoc(doc(f, 'salas', '123456', 'respostas', 'APP-0001'), { n: 1, ok: true, tela: 'caixa', ms: 120 });
  if (mais.foto) await uploadBytes(ref(c.storage(), FOTO), jpg(5), { contentType: 'image/jpeg' });
});
const novaSala = (o) => Object.assign({ uid: 'aparelho1', criada: serverTimestamp(), vence: Timestamp.fromMillis(Date.now() + 55 * MIN), estado: 'esperando', versao: 'v643', passo: 0, total: 80, agora: 'Início', difs: 0 }, o);
const ordem = (o) => Object.assign({ n: 1, faz: 'toca', nome: 'Caixa', k: 0, criada: serverTimestamp() }, o);
const resposta = (o) => Object.assign({ n: 1, ok: true, tela: 'caixa', coleta: { telas: 1 }, foto: FOTO, ms: 120 }, o);
const comMsg = async () => { await salaPronta('ligada')(); await env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Oi', em: 'x' })); };
// MESA (05/12): a sala ligada + a base, uma cópia do dia, um movimento e (se pedir) o pedido de entrada de um aparelho
const mesaPronta = (zap, ha, mais) => async () => { await salaPronta('ligada', ha, mais)(); await env.withSecurityRulesDisabled(async (c) => { const f = c.firestore();
  await setDoc(doc(f, 'backups', 'zbase-sync'), { ts: 1, d: 'base' }); await setDoc(doc(f, 'backups', '2099-01-01'), { d: 'copia' });
  await setDoc(doc(f, 'mov', 'm0'), { a: 'cliente', ts: 1 }); if (zap) await setDoc(doc(f, 'backups', 'zap-APAB12'), Object.assign({ nome: 'Celular B', ts: 1, ap: 'APAB12', st: 'pend' }, zap)); }); };
const zap = (o) => Object.assign({ nome: 'Celular B', ts: 2, ap: 'APAB12', st: 'pend' }, o);
// MESA parte 3: a câmera (CAMERA.md)
const CAM = 'salas/123456/aqui/ARGUS.jpg';
const AQUI = (o) => Object.assign({ sessao: 'ARGUS', tela: 'Caixa', faz: 'toca no Cobrar', x: 50, y: 72.5, foto: CAM, em: Date.now() }, o);
const aquiPronto = async () => { await salaPronta('ligada')(); await env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI())); };
const camPronta = async () => { await salaPronta('ligada')(); await env.withSecurityRulesDisabled((c) => uploadBytes(ref(c.storage(), CAM), jpg(50), { contentType: 'image/jpeg' })); };
const CHEG = (f) => doc(f, 'salas', '123456', 'mensagens', 'ARGUS-chegando');
const chegandoDe = (R) => async () => { await salaPronta('ligada')(); await env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', R + '-chegando'), { de: 'claude', sessao: R, texto: '', pensando: true, em: new Date().toISOString() })); };
const chegando = async () => { await salaPronta('ligada')(); await env.withSecurityRulesDisabled((c) => setDoc(CHEG(c.firestore()), { de: 'claude', sessao: 'ARGUS', texto: '', pensando: true, em: new Date().toISOString() })); };
const livro = () => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { cloudrun_vcpu_s: 3600, claude_mes_usd: 1 }));
// GRAVADOR: relatório (nome <uid>_<hora>_<n>) e caso do Argus
const REL = (n) => 'aparelho1_' + Math.floor(Date.now() / 3600000) + '_' + n;
const rel = (o) => Object.assign({ canal: 'teste', v: 'v655', tela: 'Vendas', acao: 'Salvar', erro: 'TypeError: x', ts: serverTimestamp() }, o);
const pend = (o) => Object.assign({ robo: 'argus', titulo: 'Venda não salvou', sub: '14 vezes desde 09:10', grave: true, em: serverTimestamp(), vezes: '14', desde: '09:10', ultimo: '09:42', onde: 'Vendas › Salvar', causa: 'A sincronização recusou o movimento.', quem: 'APP' }, o);
const pendPronta = () => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'caso-venda'), Object.assign(pend(), { em: Timestamp.now() })));
const relPronto = () => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'relatorios', REL(0)), Object.assign(rel(), { ts: Timestamp.now(), vezes: 1 })));
const VP = (f, q) => doc(f, 'salas', '123456', 'videoPede', q), VR = (f, q) => doc(f, 'salas', '123456', 'videoResp', q);
const pede = (o) => Object.assign({ id: 'o1', oferta: 'v=0 sdp de mentira', em: Date.now() }, o);
const resp = (o) => Object.assign({ id: 'o1', resposta: 'v=0 sdp de mentira', em: Date.now() }, o);
const ofertaPronta = async () => { await salaPronta('ligada')(); await env.withSecurityRulesDisabled((c) => setDoc(VP(c.firestore(), 'ARGUS'), pede())); };
const respPronta = async () => { await ofertaPronta(); await env.withSecurityRulesDisabled((c) => setDoc(VR(c.firestore(), 'ARGUS'), resp())); };
const S = (f) => doc(f, 'salas', '123456'), O = (f, n = 'APP-0001') => doc(f, 'salas', '123456', 'ordens', n), RS = (f, n = 'APP-0001') => doc(f, 'salas', '123456', 'respostas', n);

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
  // VOZES (Fila 124): o áudio do voz_gera — só o crachá daquele robô no PC grava; só o dono ouve
  ['st', 'semp no PC', 'o Semp do PC tira uma fala dele do banco (11/12)', true, 'stellaVozes/semp/p123.mp3', (c) => deleteObject(ref(c.storage(), 'stellaVozes/semp/p123.mp3'))],
  ['st', 'semp no PC', 'o Semp apaga uma fala do Argus', false, 'stellaVozes/argus/p123.mp3', (c) => deleteObject(ref(c.storage(), 'stellaVozes/argus/p123.mp3'))],
  ['st', 'argus na nuvem', 'o Argus da nuvem apaga uma fala (só o PC)', false, 'stellaVozes/argus/p123.mp3', (c) => deleteObject(ref(c.storage(), 'stellaVozes/argus/p123.mp3'))],
  ['st', 'argus vencido', 'crachá vencido apaga uma fala', false, 'stellaVozes/argus/p123.mp3', (c) => deleteObject(ref(c.storage(), 'stellaVozes/argus/p123.mp3'))],
  ['st', 'cliente', 'cliente apaga uma fala', false, 'stellaVozes/argus/p123.mp3', (c) => deleteObject(ref(c.storage(), 'stellaVozes/argus/p123.mp3'))],
  ['st', 'dono do teste', 'o dono apaga uma fala pelo app (quem tira é o PC)', false, 'stellaVozes/argus/p123.mp3', (c) => deleteObject(ref(c.storage(), 'stellaVozes/argus/p123.mp3'))],
  ['st', 'semp no PC', 'o Semp do PC grava a voz dele', true, null, (c) => uploadBytes(ref(c.storage(), 'stellaVozes/semp/p123.mp3'), jpg(300), { contentType: 'audio/mpeg' })],
  ['st', 'semp no PC', 'o Semp grava na pasta do Argus', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaVozes/argus/p123.mp3'), jpg(300), { contentType: 'audio/mpeg' })],
  ['st', 'argus na nuvem', 'o Argus da nuvem grava voz (só o PC)', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaVozes/argus/p123.mp3'), jpg(300), { contentType: 'audio/mpeg' })],
  ['st', 'argus vencido', 'crachá vencido grava voz', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaVozes/argus/p123.mp3'), jpg(300), { contentType: 'audio/mpeg' })],
  ['st', 'argus no PC', 'voz de 3 MB', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaVozes/argus/p123.mp3'), jpg(3072), { contentType: 'audio/mpeg' })],
  ['st', 'argus no PC', 'voz que não é MP3', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaVozes/argus/p123.mp3'), jpg(300), { contentType: 'audio/wav' })],
  ['st', 'argus no PC', 'nome fora do padrão', false, null, (c) => uploadBytes(ref(c.storage(), 'stellaVozes/argus/../x.mp3'), jpg(300), { contentType: 'audio/mpeg' })],
  ['st', 'dono do teste', 'o dono ouve a voz', true, 'stellaVozes/semp/p123.mp3', (c) => getBytes(ref(c.storage(), 'stellaVozes/semp/p123.mp3'))],
  ['st', 'cliente', 'cliente ouve a voz', false, 'stellaVozes/semp/p123.mp3', (c) => getBytes(ref(c.storage(), 'stellaVozes/semp/p123.mp3'))],
  ['st', 'semp no PC', 'o robô lê a voz', false, 'stellaVozes/semp/p123.mp3', (c) => getBytes(ref(c.storage(), 'stellaVozes/semp/p123.mp3'))],
  // MESA (aprovada 05/12 17:26 e 18:48): o crachá da equipe (login da sala) na sincronização — o fluxo
  ['fs', 'sessão da sala', 'a equipe lê a base', true, mesaPronta(), (c) => getDoc(doc(c.firestore(), 'backups', 'zbase-sync'))],
  ['fs', 'sessão da sala', 'a equipe lê as cópias', true, mesaPronta(), (c) => getDocs(collection(c.firestore(), 'backups'))],
  ['fs', 'sessão da sala', 'a equipe cria um movimento', true, mesaPronta(), (c) => setDoc(doc(c.firestore(), 'mov', 'm1'), { a: 'cliente', ts: 2 })],
  ['fs', 'sessão da sala', 'a equipe lê os movimentos', true, mesaPronta(), (c) => getDocs(collection(c.firestore(), 'mov'))],
  ['fs', 'sessão da sala', 'a equipe pede para entrar (zap pend)', true, mesaPronta(), (c) => setDoc(doc(c.firestore(), 'backups', 'zap-APAB12'), zap())],
  ['fs', 'sessão da sala', 'a equipe diz "estou aqui"', true, mesaPronta({}), (c) => updateDoc(doc(c.firestore(), 'backups', 'zap-APAB12'), { ts: 3 })],
  ['fs', 'sessão da sala', 'a equipe cancela o próprio pedido', true, mesaPronta({}), (c) => updateDoc(doc(c.firestore(), 'backups', 'zap-APAB12'), { st: 'no', rev: true })],
  ['fs', 'sessão da sala', 'a equipe pede de novo depois de recusada', true, mesaPronta({ st: 'no', rev: true }), (c) => setDoc(doc(c.firestore(), 'backups', 'zap-APAB12'), zap({ rev: false }))],
  // MESA: as travas (403)
  ['fs', 'sessão da sala', 'TRAVA: a equipe se aprova sozinha', false, mesaPronta({}), (c) => updateDoc(doc(c.firestore(), 'backups', 'zap-APAB12'), { st: 'ok' })],
  ['fs', 'sessão da sala', 'TRAVA: a equipe troca a base', false, mesaPronta(), (c) => setDoc(doc(c.firestore(), 'backups', 'zbase-sync'), { ts: 9 })],
  ['fs', 'sessão da sala', 'TRAVA: a equipe escreve a cópia do dia', false, mesaPronta(), (c) => setDoc(doc(c.firestore(), 'backups', '2099-01-01'), { d: 'x' })],
  ['fs', 'sessão da sala', 'TRAVA: mesa parada há 61 min — o crachá não lê mais a base', false, mesaPronta(undefined, 3 * 60 * MIN, { ativa: 61 * MIN }), (c) => getDoc(doc(c.firestore(), 'backups', 'zbase-sync'))],
  ['fs', 'login velho da sessão', 'TRAVA: crachá de geração velha lê a base', false, mesaPronta(), (c) => getDoc(doc(c.firestore(), 'backups', 'zbase-sync'))],
  ['fs', 'sessão de outra sala', 'TRAVA: crachá de outra sala lê a base', false, mesaPronta(), (c) => getDoc(doc(c.firestore(), 'backups', 'zbase-sync'))],
  ['fs', 'sessão da sala', 'TRAVA: a equipe lê o que não é da mesa (atacadoContas)', false, mesaPronta(), (c) => getDoc(doc(c.firestore(), 'atacadoContas', 'x'))],
  ['fs', 'sessão da sala', 'a equipe apaga um movimento', false, mesaPronta(), (c) => deleteDoc(doc(c.firestore(), 'mov', 'm0'))],
  ['fs', 'sessão da sala', 'a equipe muda um movimento', false, mesaPronta(), (c) => setDoc(doc(c.firestore(), 'mov', 'm0'), { a: 'outro' })],
  ['fs', 'sessão da sala', 'a equipe apaga a cópia', false, mesaPronta(), (c) => deleteDoc(doc(c.firestore(), 'backups', '2099-01-01'))],
  ['fs', 'sessão da sala', 'pedido de entrada no nome de outro aparelho', false, mesaPronta(), (c) => setDoc(doc(c.firestore(), 'backups', 'zap-APAB12'), zap({ ap: 'APZZ99' }))],
  ['fs', 'sessão da sala', 'pedido de entrada já aprovado', false, mesaPronta(), (c) => setDoc(doc(c.firestore(), 'backups', 'zap-APAB12'), zap({ st: 'ok' }))],
  ['fs', 'sessão da sala', 'pedido de entrada com campo a mais', false, mesaPronta(), (c) => setDoc(doc(c.firestore(), 'backups', 'zap-APAB12'), zap({ base: 'x' }))],
  ['fs', 'sessão da sala', 'a equipe desfaz a revogação dizendo "estou aqui"', false, mesaPronta({ st: 'no', rev: true }), (c) => updateDoc(doc(c.firestore(), 'backups', 'zap-APAB12'), { rev: false, ts: 3 })],
  ['fs', 'aparelho', 'o celular anônimo da sala lê as cópias', false, mesaPronta(), (c) => getDoc(doc(c.firestore(), 'backups', 'zbase-sync'))],
  ['fs', 'sessão da sala', 'sala de 61 min atrás: a equipe não lê mais', false, async () => { await mesaPronta()(); await salaPronta('ligada', 61 * MIN)(); }, (c) => getDoc(doc(c.firestore(), 'backups', 'zbase-sync'))],
  // MESA parte 3 (CAMERA.md): a câmera de cada um na Reunião — salas/<c>/aqui/<SESSÃO> + a foto
  ['fs', 'argus na sala', 'o Argus grava o que vê (aqui/ARGUS)', true, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI())],
  ['fs', 'argus na sala', 'o Argus regrava (sobrescreve)', true, salaPronta('ligada'), async (c) => { await setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI()); await setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI({ x: 10.5, em: Date.now() + 1 })); }],
  ['fs', 'argus na sala', 'sem foto (foto vazia)', true, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI({ foto: '' }))],
  ['fs', 'argus na sala', 'o Argus grava no lugar da APP', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'APP'), AQUI({ sessao: 'APP', foto: '' }))],
  ['fs', 'argus na sala', 'o Argus diz que é a APP no campo', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI({ sessao: 'APP' }))],
  ['fs', 'sessão de outra sala', 'outra sala grava a câmera', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'APP'), AQUI({ sessao: 'APP', foto: '' }))],
  ['fs', 'login velho da sessão', 'login velho grava a câmera', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'APP'), AQUI({ sessao: 'APP', foto: '' }))],
  ['fs', 'argus na sala', 'sala de 61 min atrás: não grava', false, salaPronta('ligada', 61 * MIN), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI())],
  ['fs', 'argus na sala', 'campo a mais', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI({ voz: 'x' }))],
  ['fs', 'argus na sala', 'faltando um campo', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), { sessao: 'ARGUS', tela: 'x', faz: 'y', x: 1, y: 1, foto: '' })],
  ['fs', 'argus na sala', 'ponteiro fora da tela (x 101)', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI({ x: 101 }))],
  ['fs', 'argus na sala', 'ponteiro em texto', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI({ y: '50' }))],
  ['fs', 'argus na sala', 'tela com mais de 80 letras', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI({ tela: 'x'.repeat(81) }))],
  ['fs', 'argus na sala', 'foto apontando para outro lugar', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI({ foto: 'salas/123456/aqui/APP.jpg' }))],
  ['fs', 'aparelho', 'o celular anônimo (dono da sala) grava a câmera', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'), AQUI())],
  ['fs', 'argus na sala', 'o Argus apaga a câmera', false, aquiPronto, (c) => deleteDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'))],
  ['fs', 'aparelho', 'o dono da sala vê as câmeras', true, aquiPronto, (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'aqui'))],
  ['fs', 'sessão da sala', 'a equipe vê as câmeras', true, aquiPronto, (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'aqui'))],
  ['fs', 'outro aparelho', 'outro celular vê as câmeras', false, aquiPronto, (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'aqui'))],
  ['fs', 'sessão de outra sala', 'outra sala vê as câmeras', false, aquiPronto, (c) => getDoc(doc(c.firestore(), 'salas', '123456', 'aqui', 'ARGUS'))],
  ['st', 'argus na sala', 'o Argus sobe a foto da câmera', true, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), CAM), jpg(150), { contentType: 'image/jpeg' })],
  ['st', 'argus na sala', 'foto da câmera de 250 KB', false, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), CAM), jpg(250), { contentType: 'image/jpeg' })],
  ['st', 'argus na sala', 'foto da câmera em PNG', false, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), CAM), jpg(50), { contentType: 'image/png' })],
  ['st', 'argus na sala', 'o Argus sobe a foto no lugar da APP', false, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), 'salas/123456/aqui/APP.jpg'), jpg(50), { contentType: 'image/jpeg' })],
  ['st', 'sessão de outra sala', 'outra sala sobe a foto da câmera', false, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), 'salas/123456/aqui/APP.jpg'), jpg(50), { contentType: 'image/jpeg' })],
  ['st', 'argus na sala', 'foto da câmera em sala de 61 min atrás', false, salaPronta('ligada', 61 * MIN), (c) => uploadBytes(ref(c.storage(), CAM), jpg(50), { contentType: 'image/jpeg' })],
  ['st', 'aparelho', 'o celular anônimo sobe foto de câmera', false, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), CAM), jpg(50), { contentType: 'image/jpeg' })],
  ['st', 'aparelho', 'o dono da sala vê a foto da câmera', true, camPronta, (c) => getBytes(ref(c.storage(), CAM))],
  ['st', 'sessão da sala', 'a equipe vê a foto da câmera', true, camPronta, (c) => getBytes(ref(c.storage(), CAM))],
  ['st', 'outro aparelho', 'outro celular vê a foto da câmera', false, camPronta, (c) => getBytes(ref(c.storage(), CAM))],
  ['st', 'sessão de outra sala', 'outra sala vê a foto da câmera', false, camPronta, (c) => getBytes(ref(c.storage(), CAM))],
  // B2 · PRESENÇA AO VIVO (Realtime Database): presenca/<robô>/<onde> {on, desde}; o "ao desconectar" marca on:false na hora
  ['db', 'argus no PC', 'o Argus do PC marca que está presente', true, null, (c) => dbSet(dbRef(c.database(), 'presenca/argus/pc'), { on: true, desde: dbAgora() })],
  ['db', 'argus no PC', 'o Argus do PC deixa o "ao desconectar" (on:false)', true, null, (c) => onDisconnect(dbRef(c.database(), 'presenca/argus/pc')).set({ on: false, desde: dbAgora() })],
  ['db', 'argus na nuvem', 'o Argus da nuvem marca a presença dele', true, null, (c) => dbSet(dbRef(c.database(), 'presenca/argus/nuvem'), { on: true, desde: dbAgora() })],
  ['db', 'semp no PC', 'o Semp marca a dele (vale para todos os robôs)', true, null, (c) => dbSet(dbRef(c.database(), 'presenca/semp/pc'), { on: true, desde: dbAgora() })],
  ['db', 'argus no PC', 'o Argus marca no lugar do Semp', false, null, (c) => dbSet(dbRef(c.database(), 'presenca/semp/pc'), { on: true, desde: dbAgora() })],
  ['db', 'argus no PC', 'o Argus do PC marca como nuvem', false, null, (c) => dbSet(dbRef(c.database(), 'presenca/argus/nuvem'), { on: true, desde: dbAgora() })],
  ['db', 'argus vencido', 'crachá vencido marca presença', false, null, (c) => dbSet(dbRef(c.database(), 'presenca/argus/pc'), { on: true, desde: dbAgora() })],
  ['db', 'robô inventado', 'robô que não é da Stella marca presença', false, null, (c) => dbSet(dbRef(c.database(), 'presenca/hal/pc'), { on: true, desde: dbAgora() })],
  ['db', 'argus no PC', 'presença com campo a mais', false, null, (c) => dbSet(dbRef(c.database(), 'presenca/argus/pc'), { on: true, desde: dbAgora(), ip: 'x' })],
  ['db', 'argus no PC', 'presença com hora no futuro', false, null, (c) => dbSet(dbRef(c.database(), 'presenca/argus/pc'), { on: true, desde: Date.now() + 3600e3 })],
  ['db', 'argus no PC', 'presença com on em texto', false, null, (c) => dbSet(dbRef(c.database(), 'presenca/argus/pc'), { on: 'sim', desde: dbAgora() })],
  ['db', 'cliente', 'cliente marca presença', false, null, (c) => dbSet(dbRef(c.database(), 'presenca/argus/pc'), { on: true, desde: dbAgora() })],
  ['db', 'dono do teste', 'escrever fora da presença', false, null, (c) => dbSet(dbRef(c.database(), 'outra/coisa'), { a: 1 })],
  ['db', 'dono do teste', 'o dono vê quem está presente', true, null, (c) => dbGet(dbRef(c.database(), 'presenca'))],
  ['db', 'semp no PC', 'um robô vê quem está presente', true, null, (c) => dbGet(dbRef(c.database(), 'presenca'))],
  ['db', 'argus vencido', 'crachá vencido vê a presença', false, null, (c) => dbGet(dbRef(c.database(), 'presenca'))],
  ['db', 'cliente', 'cliente vê a presença', false, null, (c) => dbGet(dbRef(c.database(), 'presenca'))],
  ['db', 'aparelho', 'o celular anônimo vê a presença', false, null, (c) => dbGet(dbRef(c.database(), 'presenca'))],
  ['db', 'sem login', 'sem login vê a presença', false, null, (c) => dbGet(dbRef(c.database(), 'presenca'))],
  // B8: o "pensando…" do Argus da nuvem (a função escreve; só o Argus, pela sala, troca pela 1ª fala)
  ['fs', 'argus na sala', 'o Argus troca o "pensando…" pela 1ª fala', true, chegando, (c) => updateDoc(CHEG(c.firestore()), { texto: 'Senhor, o PC está desligado. Sigo assim, um pouco mais lento.', pensando: false, em: new Date().toISOString() })],
  ['fs', 'sessão da sala', 'a APP troca o "pensando…" do Argus', false, chegando, (c) => updateDoc(CHEG(c.firestore()), { texto: 'Oi', pensando: false, em: 'x' })],
  ['fs', 'argus na sala', 'o Argus muda quem falou', false, chegando, (c) => updateDoc(CHEG(c.firestore()), { de: 'dono', texto: 'Oi', pensando: false, em: 'x' })],
  ['fs', 'argus na sala', 'o Argus volta a "pensando"', false, chegando, (c) => updateDoc(CHEG(c.firestore()), { texto: 'Oi', pensando: true, em: 'x' })],
  ['fs', 'semp na sala', 'o Semp troca o "pensando…" dele (SEMP-chegando)', true, chegandoDe('SEMP'), (c) => updateDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'SEMP-chegando'), { texto: 'Cheguei pela nuvem.', pensando: false, em: new Date().toISOString() })],
  ['fs', 'semp na sala', 'o Semp troca o "pensando…" do Argus', false, chegando, (c) => updateDoc(CHEG(c.firestore()), { texto: 'Oi', pensando: false, em: 'x' })],
  ['fs', 'argus na sala', 'o Argus troca o "pensando…" do Semp', false, chegandoDe('SEMP'), (c) => updateDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'SEMP-chegando'), { texto: 'Oi', pensando: false, em: 'x' })],
  ['fs', 'sessão da sala', 'a APP cria um APP-chegando e troca (não é robô)', false, chegandoDe('APP'), (c) => updateDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'APP-chegando'), { texto: 'Oi', pensando: false, em: 'x' })],
  ['fs', 'argus no PC', 'o Argus (crachá) lê os relatórios do gravador', true, relPronto, (c) => getDocs(collection(c.firestore(), 'relatorios'))],
  ['fs', 'semp no PC', 'outro robô lê os relatórios', false, relPronto, (c) => getDocs(collection(c.firestore(), 'relatorios'))],
  ['fs', 'argus vencido', 'crachá vencido lê os relatórios', false, relPronto, (c) => getDocs(collection(c.firestore(), 'relatorios'))],
  ['fs', 'argus na sala', 'o Argus muda outra mensagem', false, comMsg, (c) => updateDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { texto: 'Mudei' })],
  ['fs', 'aparelho', 'o celular cria o "pensando…" do Argus', false, salaPronta('ligada'), (c) => setDoc(CHEG(c.firestore()), { de: 'claude', sessao: 'ARGUS', texto: '', pensando: true, em: 'x' })],
  // TRAVA DAS COTAS: o livro único stellaCotas/<AAAA-MM> — os crachás somam (só cresce), o dono lê
  ['fs', 'argus na nuvem', 'o Argus da nuvem soma no livro do mês', true, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { cloudrun_vcpu_s: increment(3600), cloudrun_gib_s: increment(7200), cloudrun_vcpu_s_fechado: false }, { merge: true })],
  ['fs', 'argus no PC', 'o Argus do PC soma no mesmo livro', true, livro, (c) => updateDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { claude_mes_usd: increment(0.12) })],
  ['fs', 'semp no PC', 'outro robô soma no livro do dia', true, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', '2026-12-06'), { cloudbuild_min: increment(1.5) }, { merge: true })],
  ['fs', 'argus no PC', 'fechar o degrau (<cota>_fechado)', true, livro, (c) => updateDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { cloudrun_vcpu_s_fechado: true })],
  ['fs', 'argus no PC', 'a página estado guarda o tamanho de agora (pode baixar)', true, () => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaCotas', 'estado'), { imagens_gb: 0.4 })), (c) => updateDoc(doc(c.firestore(), 'stellaCotas', 'estado'), { imagens_gb: 0.2 })],
  ['fs', 'argus no PC', 'o ciclo do plano soma os créditos do mês (08/12)', true, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'ciclo-2026-11-12'), { claude_mes_usd: increment(0.05) }, { merge: true })],
  ['fs', 'argus no PC', 'a reserva e o estudo somam no livro (08/12)', true, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', '2026-12-08'), { claude_reserva_usd: increment(0.5), estudo_claude_usd: increment(0.2), claude_reserva_usd_fechado: false }, { merge: true })],
  ['fs', 'argus no PC', 'TRAVA: a página velha do crédito (saiu em 08/12)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'credito'), { claude_mes_usd: increment(0.05) }, { merge: true })],
  ['fs', 'argus no PC', 'TRAVA: o campo velho claude_usd (saiu em 08/12)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', '2026-12-08'), { claude_usd: increment(0.05) }, { merge: true })],
  // o PLANO DO MÊS (08/12): só o dono escreve; os robôs leem
  ['fs', 'dono do teste', 'o dono anota o plano (Max, renova dia 12, reserva US$ 20)', true, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'max', dia: 12, teto_reserva: 20 })],
  ['fs', 'dono do teste', 'o dono troca para Ultra', true, () => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'max', dia: 12, teto_reserva: 20 })), (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'ultra', dia: 12, teto_reserva: 20 })],
  ['fs', 'argus no PC', 'o robô lê o plano', true, () => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'max', dia: 12, teto_reserva: 20 })), (c) => getDoc(doc(c.firestore(), 'stellaCotas', 'plano'))],
  // REGRA A (dono 08/12): o Argus do PC anota o que LEU nas páginas — só {plano, dia, teto_reserva, fonte:'pagina', lido_em}
  ['fs', 'argus no PC', 'REGRA A: o Argus do PC anota o plano lido na página', true, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG())],
  ['fs', 'argus no PC', 'REGRA A: troca o que leu (Ultra, novo saldo)', true, () => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'max', dia: 12, teto_reserva: 10 })), (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG({ plano: 'ultra', teto_reserva: 37.5 }))],
  ['fs', 'argus no PC', 'TRAVA A: campo a mais', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG({ cartao: 'x' }))],
  ['fs', 'argus no PC', 'TRAVA A: fonte que não é a página', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG({ fonte: 'chute' }))],
  ['fs', 'argus no PC', 'TRAVA A: sem a hora da leitura', false, null, (c) => { const d = PAG(); delete d.lido_em; return setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), d); }],
  ['fs', 'argus no PC', 'TRAVA A: hora da leitura no futuro', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG({ lido_em: Timestamp.fromMillis(Date.now() + 3600e3) }))],
  ['fs', 'argus no PC', 'TRAVA A: hora da leitura em texto', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG({ lido_em: '08/12' }))],
  ['fs', 'argus no PC', 'TRAVA A: teto negativo', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG({ teto_reserva: -1 }))],
  ['fs', 'argus no PC', 'TRAVA A: outra página com o formato do plano', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), PAG())],
  ['fs', 'argus na nuvem', 'TRAVA A: o Argus da NUVEM não anota o plano', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG())],
  ['fs', 'semp no PC', 'TRAVA A: outro robô no PC não anota o plano', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG())],
  ['fs', 'argus vencido', 'TRAVA A: crachá vencido', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG())],
  ['fs', 'cliente', 'TRAVA A: cliente com o formato da página', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG())],
  ['fs', 'dono do teste', 'REGRA A: o dono também pode gravar no formato da página', true, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), PAG())],
  ['fs', 'argus no PC', 'TRAVA: o robô escreve o plano (o dinheiro é do dono)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'ultra', dia: 12, teto_reserva: 999 })],
  ['fs', 'argus no PC', 'TRAVA: o robô aumenta o teto da reserva', false, () => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'max', dia: 12, teto_reserva: 20 })), (c) => updateDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { teto_reserva: 999 })],
  ['fs', 'dono do teste', 'TRAVA: plano inventado', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'gold', dia: 12, teto_reserva: 20 })],
  ['fs', 'dono do teste', 'TRAVA: dia 32', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'max', dia: 32, teto_reserva: 20 })],
  ['fs', 'dono do teste', 'TRAVA: teto negativo', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'max', dia: 12, teto_reserva: -1 })],
  ['fs', 'dono do teste', 'TRAVA: campo a mais no plano', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'max', dia: 12, teto_reserva: 20, cartao: 'x' })],
  ['fs', 'cliente', 'TRAVA: cliente escreve o plano', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'plano'), { plano: 'ultra', dia: 12, teto_reserva: 20 })],
  ['fs', 'argus no PC', 'fechado em texto', false, livro, (c) => updateDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { cloudrun_vcpu_s_fechado: 'sim' })],
  ['fs', 'argus no PC', 'diminuir o que já foi gasto', false, livro, (c) => updateDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { cloudrun_vcpu_s: 10 })],
  ['fs', 'argus no PC', 'campo que não é da tabela', false, livro, (c) => updateDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { gpu_s: increment(1) })],
  ['fs', 'argus no PC', 'valor em texto', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { claude_mes_usd: '0,12' })],
  ['fs', 'argus no PC', 'período fora do formato', false, null, (c) => setDoc(doc(c.firestore(), 'stellaCotas', 'dezembro'), { claude_mes_usd: 1 })],
  ['fs', 'argus vencido', 'crachá vencido soma', false, livro, (c) => updateDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { claude_mes_usd: increment(1) })],
  ['fs', 'cliente', 'cliente soma no livro', false, livro, (c) => updateDoc(doc(c.firestore(), 'stellaCotas', '2026-12'), { claude_mes_usd: increment(1) })],
  ['fs', 'argus no PC', 'apagar o livro', false, livro, (c) => deleteDoc(doc(c.firestore(), 'stellaCotas', '2026-12'))],
  ['fs', 'cliente', 'cliente lê o livro', false, livro, (c) => getDoc(doc(c.firestore(), 'stellaCotas', '2026-12'))],
  ['fs', 'dono do teste', 'o dono lê o livro', true, livro, (c) => getDoc(doc(c.firestore(), 'stellaCotas', '2026-12'))],
  ['fs', 'argus no PC', 'o robô lê o livro (para perguntar se cabe)', true, livro, (c) => getDoc(doc(c.firestore(), 'stellaCotas', '2026-12'))],
  // GRAVADOR DE BORDO (dono 06/12 00:32): relatórios do app de teste E do oficial (anônimo técnico, 20/h) + os casos do Argus
  ['fs', 'aparelho', 'o app oficial entrega uma travada com o registro', true, null, (c) => setDoc(doc(c.firestore(), 'relatorios', REL(0)), rel({ canal: 'oficial', tipo: 'travada', registro: JSON.stringify({ aparelho: { v: 'v655' }, anel: [{ t: 1, e: 'quadro longo 2300 ms' }] }), vezes: 1 }))],
  ['fs', 'aparelho', 'o app de teste entrega como sempre', true, null, (c) => setDoc(doc(c.firestore(), 'relatorios', REL(1)), rel())],
  ['fs', 'aparelho', 'canal inventado', false, null, (c) => setDoc(doc(c.firestore(), 'relatorios', REL(2)), rel({ canal: 'site' }))],
  ['fs', 'aparelho', 'tipo inventado', false, null, (c) => setDoc(doc(c.firestore(), 'relatorios', REL(3)), rel({ tipo: 'bug' }))],
  ['fs', 'aparelho', 'criar já com vezes 5', false, null, (c) => setDoc(doc(c.firestore(), 'relatorios', REL(5)), rel({ vezes: 5 }))],
  ['fs', 'aparelho', 'o mesmo caso na hora: soma +1', true, relPronto, (c) => updateDoc(doc(c.firestore(), 'relatorios', REL(0)), { vezes: increment(1) })],
  ['fs', 'aparelho', 'somar +5 de uma vez', false, relPronto, (c) => updateDoc(doc(c.firestore(), 'relatorios', REL(0)), { vezes: increment(5) })],
  ['fs', 'aparelho', 'somar e mudar o erro junto', false, relPronto, (c) => updateDoc(doc(c.firestore(), 'relatorios', REL(0)), { vezes: increment(1), erro: 'outro' })],
  ['fs', 'outro aparelho', 'outro aparelho soma no relatório dele', false, relPronto, (c) => updateDoc(doc(c.firestore(), 'relatorios', REL(0)), { vezes: increment(1) })],
  ['fs', 'aparelho', 'apagar o relatório', false, relPronto, (c) => deleteDoc(doc(c.firestore(), 'relatorios', REL(0)))],
  ['fs', 'aparelho', 'registro de mais de 30000 letras', false, null, (c) => setDoc(doc(c.firestore(), 'relatorios', REL(4)), rel({ registro: 'x'.repeat(30001) }))],
  ['fs', 'aparelho', 'o 21º relatório da hora', false, null, (c) => setDoc(doc(c.firestore(), 'relatorios', REL(20)), rel())],
  ['fs', 'aparelho', 'relatório no nome de outro aparelho', false, null, (c) => setDoc(doc(c.firestore(), 'relatorios', 'aparelho2_' + Math.floor(Date.now() / 3600000) + '_0'), rel())],
  ['fs', 'aparelho', 'o celular lê os relatórios', false, null, (c) => getDocs(collection(c.firestore(), 'relatorios'))],
  ['fs', 'argus no PC', 'o Argus põe um caso nas pendências', true, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'caso-venda'), pend())],
  ['fs', 'argus no PC', 'o Argus substitui o caso (as vezes sobem)', true, pendPronta, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'caso-venda'), pend({ vezes: '15' }))],
  ['fs', 'argus no PC', 'aviso de cota (só robo, titulo, sub, grave, em)', true, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'cota-cloudrun-2026-12-80'), { robo: 'argus', titulo: 'Cota do Argus na nuvem em 80% do mês', sub: '192 mil de 240 mil. Renova dia 1.', grave: false, em: serverTimestamp() })],
  // as pendências do CÉREBRO (08/12): 'cota-*' e as do Titan são escritas por qualquer crachá, com o robô da TABELA
  ['fs', 'argus no PC', 'o cérebro (crachá do Argus) avisa no nome do Titan (cota do Claude)', true, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'cota-claude_mes_usd-ciclo-2026-11-12-80'), { robo: 'titan', titulo: 'Créditos do mês do Claude em 80%', sub: 'Renova dia 12.', grave: false, em: serverTimestamp() })],
  ['fs', 'argus na nuvem', 'o cérebro na nuvem: titan-confere', true, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'titan-confere-2026-50'), { robo: 'titan', titulo: 'Conferir o gasto do Claude', grave: false, em: serverTimestamp() })],
  ['fs', 'argus no PC', 'TRAVA: aviso do cérebro com robô inventado', false, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'titan-sobra-2026-12'), { robo: 'hal', titulo: 'x', grave: false, em: serverTimestamp() })],
  ['fs', 'argus no PC', 'TRAVA: troca o dono de um aviso do Titan', false, () => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'titan-sobra-2026-12'), { robo: 'titan', titulo: 'x', grave: false, em: Timestamp.now() })), (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'titan-sobra-2026-12'), { robo: 'argus', titulo: 'x', grave: false, em: serverTimestamp() })],
  ['fs', 'argus no PC', 'TRAVA: pendência comum no nome do Titan (só as do cérebro)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'caso-titan'), pend({ robo: 'titan' }))],
  ['fs', 'argus vencido', 'TRAVA: crachá vencido avisa como Titan', false, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'cota-x-80'), { robo: 'titan', titulo: 'x', grave: false, em: serverTimestamp() })],
  ['fs', 'semp no PC', 'outro robô substitui a pendência do Argus', false, pendPronta, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'caso-venda'), pend({ robo: 'semp' }))],
  ['fs', 'argus no PC', 'pendência no nome de outro robô', false, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'x'), pend({ robo: 'semp' }))],
  ['fs', 'argus no PC', 'pendência com a hora dele (não a do servidor)', false, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'x'), pend({ em: Timestamp.fromMillis(Date.now() - 60e3) }))],
  ['fs', 'argus vencido', 'crachá vencido põe pendência', false, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'x'), pend())],
  ['fs', 'argus no PC', 'pendência com campo a mais', false, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'x'), pend({ cliente: 'Maria' }))],
  ['fs', 'argus no PC', 'pendência chamando quem não é sessão', false, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'x'), pend({ quem: 'CHATGPT' }))],
  ['fs', 'argus no PC', 'pendência com título de mais de 80 letras', false, null, (c) => setDoc(doc(c.firestore(), 'stellaPendencias', 'x'), pend({ titulo: 'x'.repeat(81) }))],
  ['fs', 'argus no PC', 'o robô apaga a pendência', false, pendPronta, (c) => deleteDoc(doc(c.firestore(), 'stellaPendencias', 'caso-venda'))],
  ['fs', 'argus no PC', 'o robô lê as pendências', false, pendPronta, (c) => getDocs(collection(c.firestore(), 'stellaPendencias'))],
  ['fs', 'dono do teste', 'o dono lê as pendências', true, pendPronta, (c) => getDocs(collection(c.firestore(), 'stellaPendencias'))],
  ['fs', 'dono do teste', 'o dono apaga uma pendência', true, pendPronta, (c) => deleteDoc(doc(c.firestore(), 'stellaPendencias', 'caso-venda'))],
  ['fs', 'cliente', 'cliente lê as pendências', false, pendPronta, (c) => getDocs(collection(c.firestore(), 'stellaPendencias'))],
  // MESA EM VÍDEO V1 (dono 06/12 21:13): videoPede/<QUEM> (o celular dono da sala oferece) · videoResp/<QUEM> (o crachá de QUEM responde)
  ['fs', 'aparelho', 'o celular pede o vídeo do Argus (oferta)', true, salaPronta('ligada'), (c) => setDoc(VP(c.firestore(), 'ARGUS'), pede())],
  ['fs', 'aparelho', 'o celular troca a oferta (renegociar)', true, async () => { await salaPronta('ligada')(); await env.withSecurityRulesDisabled((c) => setDoc(VP(c.firestore(), 'ARGUS'), pede())); }, (c) => setDoc(VP(c.firestore(), 'ARGUS'), pede({ id: 'o2' }))],
  ['fs', 'aparelho', 'oferta para quem não é sessão', false, salaPronta('ligada'), (c) => setDoc(VP(c.firestore(), 'HAL'), pede())],
  ['fs', 'aparelho', 'oferta de mais de 20000 letras', false, salaPronta('ligada'), (c) => setDoc(VP(c.firestore(), 'ARGUS'), pede({ oferta: 'x'.repeat(20001) }))],
  ['fs', 'aparelho', 'oferta com campo a mais', false, salaPronta('ligada'), (c) => setDoc(VP(c.firestore(), 'ARGUS'), pede({ ip: '1.2.3.4' }))],
  ['fs', 'outro aparelho', 'outro celular pede o vídeo', false, salaPronta('ligada'), (c) => setDoc(VP(c.firestore(), 'ARGUS'), pede())],
  ['fs', 'argus na sala', 'o Argus escreve a oferta (só o celular)', false, salaPronta('ligada'), (c) => setDoc(VP(c.firestore(), 'ARGUS'), pede())],
  ['fs', 'aparelho', 'oferta em sala de 61 min atrás', false, salaPronta('ligada', 61 * MIN), (c) => setDoc(VP(c.firestore(), 'ARGUS'), pede())],
  ['fs', 'argus na sala', 'o Argus lê a oferta para ele', true, ofertaPronta, (c) => getDoc(VP(c.firestore(), 'ARGUS'))],
  ['fs', 'semp na sala', 'o Semp lê a oferta do Argus', false, ofertaPronta, (c) => getDoc(VP(c.firestore(), 'ARGUS'))],
  ['fs', 'argus na sala', 'o Argus responde (resposta)', true, ofertaPronta, (c) => setDoc(VR(c.firestore(), 'ARGUS'), resp())],
  ['fs', 'argus na sala', 'o Argus responde no lugar do Semp', false, ofertaPronta, (c) => setDoc(VR(c.firestore(), 'SEMP'), resp())],
  ['fs', 'login velho da sessão', 'login velho responde', false, ofertaPronta, (c) => setDoc(VR(c.firestore(), 'APP'), resp())],
  ['fs', 'aparelho', 'o celular escreve a resposta (só o crachá)', false, ofertaPronta, (c) => setDoc(VR(c.firestore(), 'ARGUS'), resp())],
  ['fs', 'argus na sala', 'resposta de mais de 20000 letras', false, ofertaPronta, (c) => setDoc(VR(c.firestore(), 'ARGUS'), resp({ resposta: 'x'.repeat(20001) }))],
  ['fs', 'aparelho', 'o celular lê a resposta', true, respPronta, (c) => getDoc(VR(c.firestore(), 'ARGUS'))],
  ['fs', 'semp na sala', 'o Semp lê a resposta do Argus', false, respPronta, (c) => getDoc(VR(c.firestore(), 'ARGUS'))],
  ['fs', 'aparelho', 'listar as ofertas (ninguém lista)', false, ofertaPronta, (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'videoPede'))],
  ['fs', 'aparelho', 'apagar a oferta', false, ofertaPronta, (c) => deleteDoc(VP(c.firestore(), 'ARGUS'))],
  // SALA (Fila 123): criar
  ['fs', 'aparelho', 'o aparelho cria a sala dele (1 h)', true, null, (c) => setDoc(S(c.firestore()), novaSala())],
  ['fs', 'aparelho', 'cria só com os campos obrigatórios', true, null, (c) => setDoc(S(c.firestore()), { uid: 'aparelho1', criada: serverTimestamp(), vence: Timestamp.fromMillis(Date.now() + 55 * MIN), estado: 'esperando' })],
  ['fs', 'aparelho', 'cria a sala no nome de outro aparelho', false, null, (c) => setDoc(S(c.firestore()), novaSala({ uid: 'aparelho2' }))],
  ['fs', 'aparelho', 'cria a sala valendo 2 h', false, null, (c) => setDoc(S(c.firestore()), novaSala({ vence: Timestamp.fromMillis(Date.now() + 120 * MIN) }))],
  ['fs', 'aparelho', 'cria a sala já ligada', false, null, (c) => setDoc(S(c.firestore()), novaSala({ estado: 'ligada' }))],
  ['fs', 'aparelho', 'cria a sala com a hora dele (não a do servidor)', false, null, (c) => setDoc(S(c.firestore()), novaSala({ criada: Timestamp.fromMillis(Date.now() - 50 * MIN) }))],
  ['fs', 'aparelho', 'cria a sala com campo a mais', false, null, (c) => setDoc(S(c.firestore()), novaSala({ senha: 'x' }))],
  ['fs', 'aparelho', 'código fora do padrão (6 números)', false, null, (c) => setDoc(doc(c.firestore(), 'salas', '12ab'), novaSala())],
  ['fs', 'cliente', 'cliente com conta cria sala', false, null, (c) => setDoc(S(c.firestore()), novaSala({ uid: 'argusCliente1' }))],
  ['fs', 'sessão da sala', 'a sessão cria a sala', false, null, (c) => setDoc(S(c.firestore()), novaSala({ uid: 'sala-123456' }))],
  // SALA: ler (ninguém lista; nada depois de 1 h)
  ['fs', 'aparelho', 'o aparelho lê a sala dele', true, salaPronta('ligada'), (c) => getDoc(S(c.firestore()))],
  ['fs', 'outro aparelho', 'outro aparelho lê a sala', false, salaPronta('ligada'), (c) => getDoc(S(c.firestore()))],
  ['fs', 'sessão da sala', 'a sessão lê a sala da marca (vê se parou)', true, salaPronta('parada'), (c) => getDoc(S(c.firestore()))],
  ['fs', 'sessão de outra sala', 'uma sala lê a outra', false, salaPronta('ligada'), (c) => getDoc(S(c.firestore()))],
  // MESA SEM PRAZO (dono 06/12 23:40): conta a última atividade ('ativa'), não a hora em que nasceu; o crachá não tem hora própria
  ['fs', 'sessão da sala', 'mesa aberta há 3 h, mexida há 5 min: a sessão lê a sala', true, salaPronta('ligada', 3 * 60 * MIN, { ativa: 5 * MIN }), (c) => getDoc(S(c.firestore()))],
  ['fs', 'sessão da sala', 'mesa parada há 61 min: fechou para a sessão', false, salaPronta('ligada', 3 * 60 * MIN, { ativa: 61 * MIN }), (c) => getDoc(S(c.firestore()))],
  ['fs', 'aparelho', 'TRAVA: o aparelho marca a atividade sozinho (só a nuvem marca)', false, salaPronta('ligada'), (c) => updateDoc(S(c.firestore()), { ativa: Timestamp.now() })],
  ['fs', 'aparelho', 'TRAVA: o aparelho empurra o vence', false, salaPronta('ligada'), (c) => updateDoc(S(c.firestore()), { vence: Timestamp.fromMillis(Date.now() + 50 * MIN) })],
  ['fs', 'aparelho', 'sala de 61 min atrás não abre nem para o aparelho', false, salaPronta('ligada', 61 * MIN), (c) => getDoc(S(c.firestore()))],
  ['fs', 'sessão da sala', 'sala de 61 min atrás não abre para a sessão', false, salaPronta('ligada', 61 * MIN), (c) => getDoc(S(c.firestore()))],
  ['fs', 'aparelho', 'o aparelho lista as salas', false, salaPronta('ligada'), (c) => getDocs(collection(c.firestore(), 'salas'))],
  ['fs', 'dono do teste', 'o dono lista as salas', false, salaPronta('ligada'), (c) => getDocs(collection(c.firestore(), 'salas'))],
  ['fs', 'sessão da sala', 'a sessão lê o bloqueio de códigos', false, null, (c) => getDoc(doc(c.firestore(), 'salaBloqueio', 'geral'))],
  // SALA: mudar (o app atualiza a faixa; parar/terminar; ligar é só da porta)
  ['fs', 'aparelho', 'o aparelho atualiza passo/agora/difs', true, salaPronta('ligada'), (c) => updateDoc(S(c.firestore()), { passo: 12, agora: 'Caixa', difs: 1 })],
  ['fs', 'aparelho', 'o aparelho para a sala', true, salaPronta('ligada'), (c) => updateDoc(S(c.firestore()), { estado: 'parada' })],
  ['fs', 'aparelho', 'o aparelho termina a sala', true, salaPronta('ligada'), (c) => updateDoc(S(c.firestore()), { estado: 'terminada', passo: 80, difs: 2 })],
  ['fs', 'aparelho', 'o aparelho liga a sala sozinho (sem a porta)', false, salaPronta('esperando'), (c) => updateDoc(S(c.firestore()), { estado: 'ligada' })],
  ['fs', 'aparelho', 'o aparelho religa uma sala parada', false, salaPronta('parada'), (c) => updateDoc(S(c.firestore()), { estado: 'ligada' })],
  ['fs', 'sessão da sala', 'a sessão muda a sala', false, salaPronta('esperando'), (c) => updateDoc(S(c.firestore()), { estado: 'ligada' })],
  ['fs', 'aparelho', 'o aparelho estica a sala', false, salaPronta('ligada'), (c) => updateDoc(S(c.firestore()), { vence: Timestamp.fromMillis(Date.now() + 300 * MIN) })],
  ['fs', 'aparelho', 'o aparelho troca o dono da sala', false, salaPronta('ligada'), (c) => updateDoc(S(c.firestore()), { uid: 'aparelho2' })],
  ['fs', 'aparelho', 'o aparelho apaga a sala dele', true, salaPronta('ligada'), (c) => deleteDoc(S(c.firestore()))],
  ['fs', 'outro aparelho', 'outro aparelho apaga a sala', false, salaPronta('ligada'), (c) => deleteDoc(S(c.firestore()))],
  // SALA para todas as sessões (Fila 125) e o ARGUS (Stella passo 3)
  ['fs', 'argus na sala', 'o Argus manda a ordem ARGUS-0001', true, salaPronta('ligada'), (c) => setDoc(O(c.firestore(), 'ARGUS-0001'), ordem())],
  ['fs', 'argus na sala', 'o Argus fala no chat como ARGUS', true, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'a1'), { de: 'claude', texto: 'Entrei.', em: 'x', sessao: 'ARGUS' })],
  ['fs', 'argus na sala', 'o Argus fala com o nome da APP', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'a1'), { de: 'claude', texto: 'Oi', em: 'x', sessao: 'APP' })],
  ['fs', 'argus na sala', 'o Argus escreve a ordem da APP', false, salaPronta('ligada'), (c) => setDoc(O(c.firestore(), 'APP-0009'), ordem({ n: 9 }))],
  ['fs', 'argus na sala', 'o Argus lê a resposta da APP', false, salaPronta('ligada', 5 * MIN, { resposta: 1 }), (c) => getDoc(RS(c.firestore()))],
  ['fs', 'login velho da sessão', 'o login velho (entrou de novo) não vale mais', false, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), ordem())],
  ['fs', 'sessão da sala', 'ordem sem a hora do servidor', false, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), ordem({ criada: Timestamp.fromMillis(Date.now() - 60e3) }))],
  // SALA: ordens/0001… (a sessão escreve, o aparelho lê)
  ['fs', 'sessão da sala', 'a sessão manda a ordem 0001', true, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), ordem())],
  ['fs', 'sessão da sala', 'ordem digita com texto', true, salaPronta('ligada'), (c) => setDoc(O(c.firestore(), 'APP-0002'), { n: 2, faz: 'digita', campo: 'busca', texto: 'aro preto', criada: serverTimestamp() })],
  ['fs', 'sessão da sala', 'ordem com número que não bate com o nome (0001 × n 2)', false, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), ordem({ n: 2 }))],
  ['fs', 'sessão da sala', 'ordem com nome fora do padrão (1 em vez de 0001)', false, salaPronta('ligada'), (c) => setDoc(O(c.firestore(), '1'), ordem())],
  ['fs', 'sessão da sala', 'ordem antes de a sala ligar', false, salaPronta('esperando'), (c) => setDoc(O(c.firestore()), ordem())],
  ['fs', 'sessão da sala', 'ordem em sala parada', false, salaPronta('parada'), (c) => setDoc(O(c.firestore()), ordem())],
  ['fs', 'sessão da sala', 'ordem em sala de 61 min atrás', false, salaPronta('ligada', 61 * MIN), (c) => setDoc(O(c.firestore()), ordem())],
  ['fs', 'sessão de outra sala', 'ordem numa sala que não é a da marca', false, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), ordem())],
  ['fs', 'sessão da sala', 'mesa aberta há 3 h, mexida há 5 min: a sessão manda ordem', true, salaPronta('ligada', 3 * 60 * MIN, { ativa: 5 * MIN }), (c) => setDoc(O(c.firestore()), ordem())],
  ['fs', 'sessão da sala', 'ordem em mesa parada há 61 min', false, salaPronta('ligada', 3 * 60 * MIN, { ativa: 61 * MIN }), (c) => setDoc(O(c.firestore()), ordem())],
  ['fs', 'aparelho', 'o aparelho escreve uma ordem', false, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), ordem())],
  ['fs', 'sessão da sala', 'ordem com texto de mais de 500 letras', false, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), { n: 1, faz: 'digita', campo: 'x', texto: 'x'.repeat(501), criada: serverTimestamp() })],
  ['fs', 'sessão da sala', 'ordem com campos demais', false, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), ordem({ a: 1, b: 2, c: 3, d: 4 }))],
  ['fs', 'sessão da sala', 'a sessão muda uma ordem já mandada', false, salaPronta('ligada', 5 * MIN, { ordem: 1 }), (c) => setDoc(O(c.firestore()), ordem({ nome: 'Outro' }))],
  ['fs', 'aparelho', 'o aparelho lê as ordens', true, salaPronta('ligada', 5 * MIN, { ordem: 1 }), (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'ordens'))],
  ['fs', 'sessão da sala', 'a sessão lista as ordens da sala (numerar depois da faxina)', true, salaPronta('ligada', 5 * MIN, { ordem: 1 }), (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'ordens'))],
  ['fs', 'argus na sala', 'o Argus lista as ordens com a sala ainda esperando', true, salaPronta('esperando', 5 * MIN, { ordem: 1 }), (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'ordens'))],
  ['fs', 'sessão de outra sala', 'outra sala lista as ordens', false, salaPronta('ligada', 5 * MIN, { ordem: 1 }), (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'ordens'))],
  ['fs', 'login velho da sessão', 'login velho lista as ordens', false, salaPronta('ligada', 5 * MIN, { ordem: 1 }), (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'ordens'))],
  ['fs', 'sessão da sala', 'sala de 61 min atrás: não lista', false, salaPronta('ligada', 61 * MIN, { ordem: 1 }), (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'ordens'))],
  ['fs', 'outro aparelho', 'outro aparelho lê as ordens', false, salaPronta('ligada', 5 * MIN, { ordem: 1 }), (c) => getDoc(O(c.firestore()))],
  ['fs', 'aparelho', 'o aparelho apaga a ordem', false, salaPronta('ligada', 5 * MIN, { ordem: 1 }), (c) => deleteDoc(O(c.firestore()))],
  // SALA: respostas/0001… (o aparelho escreve, a sessão lê)
  ['fs', 'aparelho', 'o aparelho responde (com coleta e foto)', true, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), resposta())],
  ['fs', 'aparelho', 'o aparelho responde um erro', true, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), { n: 1, ok: false, erro: 'fora do vocabulário', tela: 'inicio', ms: 3 })],
  ['fs', 'outro aparelho', 'outro aparelho responde', false, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), resposta())],
  ['fs', 'sessão da sala', 'a sessão escreve uma resposta', false, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), resposta())],
  ['fs', 'aparelho', 'resposta em sala de 61 min atrás', false, salaPronta('ligada', 61 * MIN), (c) => setDoc(RS(c.firestore()), resposta())],
  ['fs', 'aparelho', 'resposta apontando a foto de outra sala', false, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), resposta({ foto: 'salas/654321/fotos/APP-0001.jpg' }))],
  ['fs', 'aparelho', 'resposta com campo a mais', false, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), resposta({ senha: 'x' }))],
  ['fs', 'sessão da sala', 'a sessão lê a resposta', true, salaPronta('ligada', 5 * MIN, { resposta: 1 }), (c) => getDoc(RS(c.firestore()))],
  ['fs', 'sessão de outra sala', 'outra sala lê a resposta', false, salaPronta('ligada', 5 * MIN, { resposta: 1 }), (c) => getDoc(RS(c.firestore()))],
  ['fs', 'aparelho', 'o aparelho apaga a resposta', false, salaPronta('ligada', 5 * MIN, { resposta: 1 }), (c) => deleteDoc(RS(c.firestore()))],
  // Fila 144 (a Reunião nova, 08/12): o campo 'diagnostico' da resposta e as ordens novas (chama, ponto, desfaz, refaz, foto do aparelho)
  ['fs', 'aparelho', 'o aparelho responde com o diagnóstico', true, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), { n: 1, ok: true, tela: 'caixa', ms: 12, diagnostico: '{"anel":[]}' })],
  ['fs', 'aparelho', 'diagnóstico com 30.000 letras (o teto)', true, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), resposta({ diagnostico: 'x'.repeat(30000) }))],
  ['fs', 'aparelho', 'TRAVA: diagnóstico com 30.001 letras', false, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), resposta({ diagnostico: 'x'.repeat(30001) }))],
  ['fs', 'aparelho', 'TRAVA: diagnóstico que não é texto', false, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), resposta({ diagnostico: { anel: [] } }))],
  ['fs', 'sessão da sala', 'TRAVA: a sessão escreve o diagnóstico', false, salaPronta('ligada'), (c) => setDoc(RS(c.firestore()), resposta({ diagnostico: 'x' }))],
  ['fs', 'sessão da sala', 'a ordem diagnostico', true, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), { n: 1, faz: 'diagnostico', criada: serverTimestamp() })],
  ['fs', 'sessão da sala', 'a ordem chama (tela e nome)', true, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), { n: 1, faz: 'chama', tela: 'Ajustes', nome: 'Salvar', criada: serverTimestamp() })],
  ...['ponto', 'desfaz', 'refaz'].map((faz) => ['fs', 'sessão da sala', 'a ordem ' + faz, true, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), { n: 1, faz, criada: serverTimestamp() })]),
  ['fs', 'sessão da sala', 'a ordem foto do aparelho', true, salaPronta('ligada'), (c) => setDoc(O(c.firestore()), { n: 1, faz: 'foto', aparelho: true, criada: serverTimestamp() })],
  // SALA: mensagens (Fale com o Claude, Fila 124)
  ['fs', 'aparelho', 'o dono fala do aparelho', true, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Toca no Caixa.', em: new Date().toISOString() })],
  ['fs', 'sessão da sala', 'o Claude responde pela sessão', true, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm2'), { de: 'claude', texto: 'Tocando.', em: new Date().toISOString(), sessao: 'APP' })],
  ['fs', 'aparelho', 'o aparelho finge ser o Claude', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'claude', texto: 'Oi', em: 'x' })],
  ['fs', 'sessão da sala', 'a sessão finge ser o dono', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Oi', em: 'x' })],
  ['fs', 'outro aparelho', 'outro aparelho fala na sala', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Oi', em: 'x' })],
  ['fs', 'sessão de outra sala', 'outra sala fala nesta', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'claude', texto: 'Oi', em: 'x' })],
  ['fs', 'aparelho', 'mensagem com mais de 500 letras', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'x'.repeat(501), em: 'x' })],
  // conversa de grupo (aprovada 07/12 04:16): a fala do dono responde a uma sessão — responde:{sessao, em}
  ['fs', 'aparelho', 'o dono responde à ESBOCO', true, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Sim.', em: 'x', responde: { sessao: 'ESBOCO', em: '2026-12-07T05:09:30.000Z' } })],
  ['fs', 'aparelho', 'TRAVA: responde a uma sessão inventada', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Sim.', em: 'x', responde: { sessao: 'HACKER', em: 'x' } })],
  ['fs', 'aparelho', 'TRAVA: responde com campo a mais', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Sim.', em: 'x', responde: { sessao: 'APP', em: 'x', texto: 'y' } })],
  ['fs', 'aparelho', 'TRAVA: responde com em comprido', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Sim.', em: 'x', responde: { sessao: 'APP', em: 'x'.repeat(41) } })],
  ['fs', 'sessão da sala', 'TRAVA: a sessão finge responder (só o dono responde)', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'claude', sessao: 'APP', texto: 'Oi', em: 'x', responde: { sessao: 'ESBOCO', em: 'x' } })],
  ['fs', 'aparelho', 'mensagem com campo a mais', false, salaPronta('ligada'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Oi', em: 'x', foto: 'y' })],
  ['fs', 'aparelho', 'mensagem antes de a sala ligar', false, salaPronta('esperando'), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Oi', em: 'x' })],
  ['fs', 'aparelho', 'mensagem em sala de 61 min atrás', false, salaPronta('ligada', 61 * MIN), (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Oi', em: 'x' })],
  ['fs', 'aparelho', 'o aparelho lê a conversa', true, salaPronta('ligada'), (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'mensagens'))],
  ['fs', 'sessão da sala', 'a sessão lê a conversa', true, salaPronta('ligada'), (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'mensagens'))],
  ['fs', 'sessão de outra sala', 'outra sala lê a conversa', false, salaPronta('ligada'), (c) => getDocs(collection(c.firestore(), 'salas', '123456', 'mensagens'))],
  ['fs', 'aparelho', 'o aparelho muda uma mensagem', false, comMsg, (c) => setDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'), { de: 'dono', texto: 'Mudei', em: 'x' })],
  ['fs', 'sessão da sala', 'a sessão apaga uma mensagem', false, comMsg, (c) => deleteDoc(doc(c.firestore(), 'salas', '123456', 'mensagens', 'm1'))],
  // SALA: fotos no Storage (salas/<c>/fotos/0001.jpg)
  ['st', 'aparelho', 'o aparelho grava a foto da resposta', true, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), FOTO), jpg(30), { contentType: 'image/jpeg' })],
  ['st', 'outro aparelho', 'outro aparelho grava foto na sala', false, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), FOTO), jpg(30), { contentType: 'image/jpeg' })],
  ['st', 'aparelho', 'foto com nome fora do padrão', false, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), 'salas/123456/fotos/qualquer.jpg'), jpg(30), { contentType: 'image/jpeg' })],
  ['st', 'aparelho', 'foto PNG na sala', false, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), FOTO), jpg(30), { contentType: 'image/png' })],
  ['st', 'aparelho', 'foto de 500 KB na sala', false, salaPronta('ligada'), (c) => uploadBytes(ref(c.storage(), FOTO), jpg(500), { contentType: 'image/jpeg' })],
  ['st', 'aparelho', 'foto em sala de 61 min atrás', false, salaPronta('ligada', 61 * MIN), (c) => uploadBytes(ref(c.storage(), FOTO), jpg(30), { contentType: 'image/jpeg' })],
  ['st', 'sessão da sala', 'a sessão vê a foto', true, salaPronta('ligada', 5 * MIN, { foto: 1 }), (c) => getBytes(ref(c.storage(), FOTO))],
  ['st', 'sessão de outra sala', 'outra sala vê a foto', false, salaPronta('ligada', 5 * MIN, { foto: 1 }), (c) => getBytes(ref(c.storage(), FOTO))],
  ['st', 'sessão da sala', 'mesa aberta há 3 h, mexida há 5 min: a sessão vê a foto', true, salaPronta('ligada', 3 * 60 * MIN, { foto: 1, ativa: 5 * MIN }), (c) => getBytes(ref(c.storage(), FOTO))],
  ['st', 'sessão da sala', 'mesa parada há 61 min: a foto fecha', false, salaPronta('ligada', 3 * 60 * MIN, { foto: 1, ativa: 61 * MIN }), (c) => getBytes(ref(c.storage(), FOTO))],
  ['st', 'login velho da sessão', 'geração velha vê a foto', false, salaPronta('ligada', 5 * MIN, { foto: 1 }), (c) => getBytes(ref(c.storage(), FOTO))],
  ['st', 'aparelho', 'o aparelho apaga a foto', false, salaPronta('ligada', 5 * MIN, { foto: 1 }), (c) => deleteObject(ref(c.storage(), FOTO))],
];
const R = [];
for (const [onde, quem, o_que, deve, sem, f] of CASOS) {
  await env.clearFirestore(); await env.clearStorage(); await env.clearDatabase();
  if (typeof sem === 'function') await sem(); else if (sem) { if (onde === 'fs') await semFs(...sem); else await semSt(sem); }
  try { await (deve ? assertSucceeds : assertFails)(f(ctx(P[quem]))); R.push([onde, quem, o_que, deve, true, '']); }
  catch (e) { R.push([onde, quem, o_que, deve, false, String(e && e.message || e).slice(0, 160)]); }
}
await env.cleanup();
const ruins = R.filter((r) => !r[4]);
for (const r of ruins) console.log('FALHA  ' + r[0] + ' · ' + r[1] + ' · ' + r[2] + (r[5] ? ' · ' + r[5] : ''));
console.log('teste (Argus ao vivo + salas + presença): ' + (R.length - ruins.length) + '/' + R.length + ' como esperado');
fs.writeFileSync(SAIDA, JSON.stringify({ casos: R }, null, 1));
process.exit(ruins.length ? 1 : 0);
