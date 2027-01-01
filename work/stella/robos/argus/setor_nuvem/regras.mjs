// ARGUS · setor NUVEM · as REGRAS do banco no emulador do Firebase (o Firestore de verdade, só que vazio e local).
// Para cada coleção do retrato da nuvem (retrato_nuvem.json) e cada pessoa — sem login, cliente, outra cliente, dono, robôs e sessões da Stella, dono falso
// (uid certo e e-mail errado; e-mail certo e uid errado) — tenta ler um, listar, criar, mudar e apagar, e confere com o retrato.
// Fecha por padrão: qualquer erro do emulador ou resposta inesperada é FALHA, nunca "ok".
// Também prova a si mesmo: cópias do firestore.rules com um estrago de propósito têm de dar falha.
// Uso (dentro de "firebase emulators:exec --only firestore"):  node regras.mjs <firestore.rules> <saida.json>
import fs from 'node:fs';
import { initializeTestEnvironment, assertSucceeds, assertFails } from '@firebase/rules-unit-testing';
import { doc, getDoc, getDocs, collection, setDoc, updateDoc, deleteDoc, addDoc, query, where, serverTimestamp, Timestamp } from 'firebase/firestore';

const [, , ARQ_REGRAS, SAIDA] = process.argv;
const RETRATO = JSON.parse(fs.readFileSync(new URL('./retrato_nuvem.json', import.meta.url)));
const DONO = RETRATO.dono;
const CLI = 'argusCliente1', OUTRA = 'argusCliente2';
const PESSOAS = {
  'sem login': null,
  'cliente': { uid: CLI, email: 'cliente@exemplo.com' },
  'outra cliente': { uid: OUTRA, email: 'outra@exemplo.com' },
  'dono': { uid: DONO.uid, email: DONO.email },
  'dono falso (e-mail errado)': { uid: DONO.uid, email: 'golpe@exemplo.com' },
  'dono falso (uid errado)': { uid: 'argusGolpe', email: DONO.email },
  // Central da STELLA (03/12): os crachás dos robôs e o passe das sessões (nenhum deles é o dono: só leem/escrevem o que é deles)
  'robô argus no PC': { uid: 'robo-argus-pc', claims: { robo: 'argus', onde: 'pc', ate: Date.now() + 6 * 3600e3 } },
  'robô semp na nuvem': { uid: 'robo-semp-nuvem', claims: { robo: 'semp', onde: 'nuvem', ate: Date.now() + 6 * 3600e3 } },
  'robô com crachá vencido': { uid: 'robo-titan-pc', claims: { robo: 'titan', onde: 'pc', ate: Date.now() - 60e3 } },
  'robô inventado': { uid: 'robo-x-pc', claims: { robo: 'intruso', onde: 'pc', ate: Date.now() + 6 * 3600e3 } },
  'sessão (passe de 1 h)': { uid: 'sessao-1', claims: { sessao: true, ate: Date.now() + 3600e3 } },
  'sessão vencida': { uid: 'sessao-2', claims: { sessao: true, ate: Date.now() - 60e3 } },
};
// um documento do cérebro da Stella: {robo, linhas (uma linha JSON por linha)}
const cer = (robo) => ({ robo, linhas: '{"robo":"' + robo + '","texto":"Tela 2 px fora não é urgente."}' });
const ctx = (env, p) => (p ? env.authenticatedContext(p.uid, p.claims || { email: p.email, email_verified: true }).firestore() : env.unauthenticatedContext().firestore());
const ACOES = ['get', 'list', 'create', 'update', 'delete'];

// quem o retrato deixa: 'todos' | 'dono' | 'dona_do_doc' (o documento testado da cliente tem o nome = uid dela)
const ROBOS = ['semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus'];   // os robôs da Stella (robos() nas regras)
function pode(regra, acao, pessoa, idDoc) {
  if (regra === 'fechada') return false;
  const q = regra[acao] || [];
  if (q.includes('todos')) return true;
  if (!pessoa) return false;
  if (q.includes('dono') && pessoa.uid === DONO.uid && pessoa.email === DONO.email) return true;
  if (q.includes('dona_do_doc') && pessoa.uid === idDoc) return true;
  if (q.includes('cracha') && pessoa.claims && ROBOS.includes(pessoa.claims.robo) && pessoa.claims.ate > Date.now()) return true;
  return false;
}
function tenta(db, col, id, acao) {
  const r = doc(db, col, id);
  if (acao === 'get') return getDoc(r);
  if (acao === 'list') return getDocs(collection(db, col));
  if (acao === 'create') return setDoc(doc(db, col, id + 'novo'), { argus: 1 });
  if (acao === 'update') return updateDoc(r, { argus: 2 });
  return deleteDoc(r);
}

async function confere(regrasTexto, nome) {
  const env = await initializeTestEnvironment({ projectId: 'demo-argus-' + nome.replace(/[^a-z0-9]/gi, '').toLowerCase().slice(0, 20), firestore: { rules: regrasTexto } });
  const R = [];
  try {
    for (const [col, regra] of Object.entries(RETRATO.colecoes)) {
      // a cliente testa no documento dela (clientes/<uid>); as outras coleções num documento qualquer (posto de novo antes de cada tentativa)
      const id = col === 'clientes' ? CLI : 'argusDoc';
      for (const [quem, p] of Object.entries(PESSOAS)) {
        for (const acao of ACOES) {
          if (acao === 'create' && col === 'clientes') continue;   // criar = o próprio documento: conferido abaixo
          await env.withSecurityRulesDisabled(async (c) => { await setDoc(doc(c.firestore(), col, id), { argus: 0 }); });
          const db = ctx(env, p);
          const deve = pode(regra, acao, p, id);
          try { await (deve ? assertSucceeds : assertFails)(tenta(db, col, id, acao)); R.push([col, quem, acao, deve, true, '']); }
          catch (e) { R.push([col, quem, acao, deve, false, String(e && e.message || e).slice(0, 160)]); }
        }
      }
    }
    // a cliente cria o PRÓPRIO cadastro (até 30 campos); nunca o de outra; nunca com 31 campos
    const campos = (n) => Object.fromEntries(Array.from({ length: n }, (_, i) => ['c' + i, i]));
    const extra = [
      ['clientes', 'cliente', 'cria o próprio cadastro (30 campos)', true, (db) => setDoc(doc(db, 'clientes', CLI), campos(30))],
      ['clientes', 'cliente', 'cria o próprio cadastro com 31 campos', false, (db) => setDoc(doc(db, 'clientes', CLI), campos(31))],
      ['clientes', 'cliente', 'cria o cadastro de outra cliente', false, (db) => setDoc(doc(db, 'clientes', OUTRA), campos(3))],
      ['clientes', 'cliente', 'lista todas as clientes', false, (db) => getDocs(collection(db, 'clientes'))],
    ];
    for (const [col, quem, o_que, deve, f] of extra) {
      await env.clearFirestore();
      const p = PESSOAS[quem], db = ctx(env, p);
      try { await (deve ? assertSucceeds : assertFails)(f(db)); R.push([col, quem, o_que, deve, true, '']); }
      catch (e) { R.push([col, quem, o_que, deve, false, String(e && e.message || e).slice(0, 160)]); }
    }
    // ---------- Central da STELLA (03/12): os casos no formato certo, com os crachás ----------
    const dias = (n) => Timestamp.fromMillis(Date.now() + n * 86400e3);
    const ent = (o) => Object.assign({ robo: 'argus', tipo: 'atencao', assunto: 'conferencia:app:inicio', texto: 'A tela Início mudou 2 px.', quando: serverTimestamp(), de_onde: 'pc', expira: dias(90) }, o);
    const ped = (o) => Object.assign({ para: 'argus', de: 'dono', acao: 'conferir', ordem: 'Confira o Início.', quando: serverTimestamp(), estado: 'novo' }, o);
    const maq = (o) => Object.assign({ vivo: serverTimestamp(), por: 'argus', fazendo: { robo: 'semp', o_que: 'estudando as vozes', desde: Timestamp.now() }, pausado: false, saude: { disco_c_livre_gb: 40 } }, o);
    const OLHOS = JSON.parse(fs.readFileSync(new URL('../../../../../functions/nomes.json', import.meta.url))).olhos;   // a lista da casa da Stella (gerada: tools/regras-teste.py)
    const obra = (o) => Object.assign({ faz: 'implementando', tela: 'ajustes', nome: 'Ajustes', passo: 2, de: 5, estado: 'construindo' }, o);
    const est = (o) => Object.assign({ robo: 'argus', o_que: 'conferência do app', onde: 'pc', estado: 'pronto', resumo: 'tudo igual ao retrato', comeco: Timestamp.fromMillis(Date.now() - 60e3), fim: serverTimestamp(), expira: dias(30) }, o);
    const semente = (col, id, dados) => env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), col, id), dados));
    const ST = [
      // entrada
      ['stellaEntrada', 'robô argus no PC', 'entrega com o próprio nome', true, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent())],
      ['stellaEntrada', 'robô argus no PC', 'entrega com o nome de OUTRO robô', false, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ robo: 'titan' }))],
      ['stellaEntrada', 'robô argus no PC', 'diz que rodou na nuvem estando no PC', false, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ de_onde: 'nuvem' }))],
      ['stellaEntrada', 'robô com crachá vencido', 'entrega com crachá vencido', false, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ robo: 'titan' }))],
      ['stellaEntrada', 'robô inventado', 'robô que não é da colmeia entrega', false, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ robo: 'intruso' }))],
      ['stellaEntrada', 'dono', 'o app (login do dono) entrega pelo Titan', true, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ robo: 'titan', de_onde: 'app' }))],
      ['stellaEntrada', 'dono', 'o app diz que veio do PC', false, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ robo: 'titan', de_onde: 'pc' }))],
      ['stellaEntrada', 'cliente', 'cliente entrega aviso', false, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ de_onde: 'app' }))],
      ['stellaEntrada', 'robô argus no PC', 'texto com mais de 500 letras', false, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ texto: 'x'.repeat(501) }))],
      ['stellaEntrada', 'robô argus no PC', 'tipo inventado', false, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ tipo: 'gritando' }))],
      ['stellaEntrada', 'robô argus no PC', 'apaga em 10 anos (prazo fora)', false, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ expira: dias(3650) }))],
      ['stellaEntrada', 'robô argus no PC', 'campo a mais', false, null, (db) => addDoc(collection(db, 'stellaEntrada'), ent({ cliente: 'Ana' }))],
      ['stellaEntrada', 'robô argus no PC', 'lê a entrada', false, ['stellaEntrada', 'e1', { robo: 'argus' }], (db) => getDoc(doc(db, 'stellaEntrada', 'e1'))],
      ['stellaEntrada', 'robô argus no PC', 'muda a própria entrega', false, ['stellaEntrada', 'e1', { robo: 'argus', texto: 'a' }], (db) => updateDoc(doc(db, 'stellaEntrada', 'e1'), { texto: 'b' })],
      ['stellaEntrada', 'dono', 'o dono apaga uma entrega', false, ['stellaEntrada', 'e1', { robo: 'argus' }], (db) => deleteDoc(doc(db, 'stellaEntrada', 'e1'))],
      // pedidos
      ['stellaPedidos', 'dono', 'o dono pede uma conferência', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped())],
      ['stellaPedidos', 'dono', 'o dono pede mudar preço SEM digital', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'titan', acao: 'preco' }))],
      ['stellaPedidos', 'dono', 'o dono pede mudar preço com digital válida', true, ['stellaDigital', 'dg1', { ate: dias(0.003), pacote: 'p1' }], (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'titan', acao: 'preco', digital: 'dg1', pacote: 'p1' }))],
      ['stellaPedidos', 'dono', 'o dono pede mudar preço com digital vencida', false, ['stellaDigital', 'dg2', { ate: Timestamp.fromMillis(Date.now() - 60e3) }], (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'titan', acao: 'preco', digital: 'dg2' }))],
      ['stellaPedidos', 'dono', 'ação inventada', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ acao: 'formatar_tudo' }))],
      ['stellaPedidos', 'sessão (passe de 1 h)', 'sessão pede uma conferência', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ de: 'sessao' }))],
      ['stellaPedidos', 'sessão (passe de 1 h)', 'sessão pede publicar (mexe na loja)', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ de: 'sessao', acao: 'publicar' }))],
      ['stellaPedidos', 'sessão (passe de 1 h)', 'sessão finge ser o dono', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ de: 'dono' }))],
      ['stellaPedidos', 'sessão vencida', 'sessão com passe vencido pede', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ de: 'sessao' }))],
      ['stellaPedidos', 'robô argus no PC', 'robô dá ordem a outro robô', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'titan', de: 'dono' }))],
      // VOZES (ferramenta da Stella, aprovada 04/12 00:24): voz_gera {robo, frase} · voz_ensina {estudo, fala, palavras[], motivo}
      ['stellaPedidos', 'dono', 'o dono pede gerar a voz do Semp', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ acao: 'voz_gera', ordem: 'Gerar a voz do Semp.', dados: { robo: 'semp', frase: 'Bom dia, posso ajudar?' } }))],
      ['stellaPedidos', 'dono', 'voz_gera sem os dados', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ acao: 'voz_gera' }))],
      ['stellaPedidos', 'dono', 'voz_gera para um robô que não existe', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ acao: 'voz_gera', dados: { robo: 'hal', frase: 'Oi' } }))],
      ['stellaPedidos', 'dono', 'voz_gera com frase de mais de 300 letras', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ acao: 'voz_gera', dados: { robo: 'semp', frase: 'x'.repeat(301) } }))],
      ['stellaPedidos', 'dono', 'voz_gera com campo a mais nos dados', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ acao: 'voz_gera', dados: { robo: 'semp', frase: 'Oi', chave: 'x' } }))],
      ['stellaPedidos', 'dono', 'o dono ensina a voz (robótica)', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ acao: 'voz_ensina', ordem: 'Ensinar a voz.', dados: { estudo: 'e123', fala: 'robotica', palavras: ['ajudar'], motivo: 'O r saiu duro.' } }))],
      ['stellaPedidos', 'dono', 'voz_ensina com fala inventada', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ acao: 'voz_ensina', dados: { estudo: 'e123', fala: 'otima', palavras: [], motivo: '' } }))],
      ['stellaPedidos', 'dono', 'voz_ensina com mais de 20 palavras', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ acao: 'voz_ensina', dados: { estudo: 'e123', fala: 'boa', palavras: Array.from({ length: 21 }, (_, i) => 'p' + i), motivo: '' } }))],
      ['stellaPedidos', 'dono', 'conferência com dados (só as vozes levam dados)', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ dados: { robo: 'semp', frase: 'Oi' } }))],
      ['stellaPedidos', 'sessão (passe de 1 h)', 'sessão pede gerar uma voz', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ de: 'sessao', acao: 'voz_gera', dados: { robo: 'argus', frase: 'Teste.' } }))],
      // STELLA PASSO 3 (05/12): sala_entra {codigo 6 números, vence} só para o Argus; religar sem dados; nenhum mexe na loja
      ['stellaPedidos', 'dono', 'o dono manda o Argus entrar na sala', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', ordem: 'Entrar no laboratório.', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3) } }))],
      ['stellaPedidos', 'dono', 'sala_entra com código de 5 números', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '39861', vence: Timestamp.fromMillis(Date.now() + 3600e3) } }))],
      ['stellaPedidos', 'dono', 'sala_entra com letras no código', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '39861a', vence: Timestamp.fromMillis(Date.now() + 3600e3) } }))],
      ['stellaPedidos', 'dono', 'sala_entra com o código como número', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: 398614, vence: Timestamp.fromMillis(Date.now() + 3600e3) } }))],
      ['stellaPedidos', 'dono', 'sala_entra com campo a mais', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3), sessao: 'OLHO2' } }))],
      ['stellaPedidos', 'dono', 'sala_entra sem a hora em que vence', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614' } }))],
      ['stellaPedidos', 'dono', 'sala_entra com vence em texto', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: '13:00' } }))],
      ['stellaPedidos', 'dono', 'sala_entra para o Semp (o molde da Stella: qualquer robô)', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'semp', acao: 'sala_entra', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3) } }))],
      ['stellaPedidos', 'dono', 'sala_entra para um robô que não existe', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'hal', acao: 'sala_entra', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3) } }))],
      ['stellaPedidos', 'dono', 'sala_entra chamando o Semp e a Elia (Mesa)', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3), chama: ['SEMP', 'ELIA', 'OLHO2'] } }))],
      ['stellaPedidos', 'cliente', 'cliente manda o Argus entrar na sala', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3) } }))],
      ['stellaPedidos', 'robô argus no PC', 'o próprio Argus cria o pedido de entrar', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3) } }))],
      ['stellaPedidos', 'dono', 'sala_entra chamando sessões (Mesa)', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3), chama: ['OLHO1', 'OLHO2'] } }))],
      ['stellaPedidos', 'dono', 'sala_entra chamando quem não é sessão', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3), chama: ['OLHO1', 'CHATGPT'] } }))],
      ['stellaPedidos', 'dono', 'sala_entra chamando mais de 8', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3), chama: ['OLHO1', 'OLHO2', 'OLHO4', 'OLHO3', 'OLHO5', 'OLHO7', 'OLHO6', 'ARGUS', 'OLHO2'] } }))],
      ['stellaPedidos', 'dono', 'sala_entra com chama em texto', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'sala_entra', dados: { codigo: '398614', vence: Timestamp.fromMillis(Date.now() + 3600e3), chama: 'OLHO1' } }))],
      // CONVERSA com o Argus sem código (dono 05/12 15:41)
      ['stellaPedidos', 'dono', 'o dono conversa com o Argus na Mesa', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'conversa', ordem: 'Conversa.', dados: { texto: 'Como está o laboratório?', lugar: 'mesa' } }))],
      ['stellaPedidos', 'dono', 'o dono conversa com o Argus na Sala', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'conversa', dados: { texto: 'Oi', lugar: 'sala' } }))],
      ['stellaPedidos', 'dono', 'conversa vazia', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'conversa', dados: { texto: '', lugar: 'mesa' } }))],
      ['stellaPedidos', 'dono', 'conversa de mais de 500 letras', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'conversa', dados: { texto: 'x'.repeat(501), lugar: 'mesa' } }))],
      ['stellaPedidos', 'dono', 'conversa num lugar que não existe', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'conversa', dados: { texto: 'Oi', lugar: 'loja' } }))],
      ['stellaPedidos', 'dono', 'conversa com o fuso do celular (12/12)', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'conversa', dados: { texto: 'Oi', lugar: 'mesa', fuso: 'America/Asuncion' } }))],
      ['stellaPedidos', 'dono', 'conversa com um fuso que não é fuso', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'conversa', dados: { texto: 'Oi', lugar: 'mesa', fuso: 'x; apaga tudo' } }))],
      ['stellaPedidos', 'dono', 'conversa com campo a mais', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'conversa', dados: { texto: 'Oi', lugar: 'mesa', voz: true } }))],
      ['stellaPedidos', 'dono', 'conversa com outro robô (só o Argus por enquanto)', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'semp', acao: 'conversa', dados: { texto: 'Oi', lugar: 'mesa' } }))],
      ['stellaPedidos', 'cliente', 'cliente conversa com o Argus', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'conversa', dados: { texto: 'Oi', lugar: 'mesa' } }))],
      ['stellaPedidos', 'sessão (passe de 1 h)', 'a sessão com passe conversa com o Argus', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ de: 'sessao', para: 'argus', acao: 'conversa', dados: { texto: 'Oi', lugar: 'sala' } }))],
      ['stellaPedidos', 'dono', 'o dono pede religar o PC', true, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'religar', ordem: 'Religar.' }))],
      ['stellaPedidos', 'dono', 'religar com dados (não leva dados)', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'religar', dados: { codigo: '398614' } }))],
      ['stellaPedidos', 'cliente', 'cliente pede religar', false, null, (db) => addDoc(collection(db, 'stellaPedidos'), ped({ para: 'argus', acao: 'religar' }))],
      ['stellaPedidos', 'robô argus no PC', 'o robô lê o pedido para ele', true, ['stellaPedidos', 'p1', ped({ quando: Timestamp.now() })], (db) => getDoc(doc(db, 'stellaPedidos', 'p1'))],
      ['stellaPedidos', 'robô semp na nuvem', 'outro robô lê o pedido do argus', false, ['stellaPedidos', 'p1', ped({ quando: Timestamp.now() })], (db) => getDoc(doc(db, 'stellaPedidos', 'p1'))],
      ['stellaPedidos', 'robô argus no PC', 'o robô lista só os pedidos dele', true, ['stellaPedidos', 'p1', ped({ quando: Timestamp.now() })], (db) => getDocs(query(collection(db, 'stellaPedidos'), where('para', '==', 'argus')))],
      ['stellaPedidos', 'robô argus no PC', 'o robô lista todos os pedidos', false, ['stellaPedidos', 'p1', ped({ quando: Timestamp.now() })], (db) => getDocs(collection(db, 'stellaPedidos'))],
      ['stellaPedidos', 'robô argus no PC', 'o robô responde "feito"', true, ['stellaPedidos', 'p1', ped({ quando: Timestamp.now() })], (db) => updateDoc(doc(db, 'stellaPedidos', 'p1'), { estado: 'feito', resposta: 'Conferido.', respondido: serverTimestamp() })],
      ['stellaPedidos', 'robô argus no PC', 'o robô muda a ordem', false, ['stellaPedidos', 'p1', ped({ quando: Timestamp.now() })], (db) => updateDoc(doc(db, 'stellaPedidos', 'p1'), { ordem: 'Apague tudo.', estado: 'feito', respondido: serverTimestamp() })],
      ['stellaPedidos', 'robô argus no PC', 'o robô volta "feito" para "novo"', false, ['stellaPedidos', 'p1', ped({ quando: Timestamp.now(), estado: 'feito' })], (db) => updateDoc(doc(db, 'stellaPedidos', 'p1'), { estado: 'novo', respondido: serverTimestamp() })],
      ['stellaPedidos', 'dono', 'o dono cancela um pedido novo', true, ['stellaPedidos', 'p1', ped({ quando: Timestamp.now() })], (db) => updateDoc(doc(db, 'stellaPedidos', 'p1'), { estado: 'cancelado' })],
      ['stellaPedidos', 'dono', 'o dono apaga um pedido', false, ['stellaPedidos', 'p1', ped({ quando: Timestamp.now() })], (db) => deleteDoc(doc(db, 'stellaPedidos', 'p1'))],
      // avisos, aprendizado e digital
      ['stellaAvisos', 'robô argus no PC', 'robô escreve um aviso direto', false, null, (db) => setDoc(doc(db, 'stellaAvisos', 'a1'), { texto: 'oi' })],
      // O CÉREBRO DA STELLA (dono 07/12 04:47): um só para os seis robôs — stellaAprendizado/{casos|licoes} e stellaMemoria/<robô>
      ['stellaAprendizado', 'robô argus no PC', 'o Argus guarda as lições da Stella', true, null, (db) => setDoc(doc(db, 'stellaAprendizado', 'licoes'), cer('argus'))],
      ['stellaAprendizado', 'robô semp na nuvem', 'o Semp na nuvem lê o que o Argus gravou (um cérebro só)', true, ['stellaAprendizado', 'casos', cer('argus')], (db) => getDoc(doc(db, 'stellaAprendizado', 'casos'))],
      ['stellaAprendizado', 'robô semp na nuvem', 'o Semp grava os casos por cima do Argus', true, ['stellaAprendizado', 'casos', cer('argus')], (db) => setDoc(doc(db, 'stellaAprendizado', 'casos'), cer('semp'))],
      ['stellaAprendizado', 'robô argus no PC', 'TRAVA: grava assinando como outro robô', false, null, (db) => setDoc(doc(db, 'stellaAprendizado', 'licoes'), cer('titan'))],
      ['stellaAprendizado', 'robô argus no PC', 'TRAVA: documento inventado', false, null, (db) => setDoc(doc(db, 'stellaAprendizado', 'senhas'), cer('argus'))],
      ['stellaAprendizado', 'robô argus no PC', 'TRAVA: campo a mais', false, null, (db) => setDoc(doc(db, 'stellaAprendizado', 'licoes'), Object.assign(cer('argus'), { dono: true }))],
      ['stellaAprendizado', 'robô argus no PC', 'TRAVA: mais de 900 mil letras', false, null, (db) => setDoc(doc(db, 'stellaAprendizado', 'licoes'), { robo: 'argus', linhas: 'x'.repeat(900001) })],
      ['stellaAprendizado', 'robô argus no PC', 'TRAVA: o robô apaga o cérebro', false, ['stellaAprendizado', 'casos', cer('argus')], (db) => deleteDoc(doc(db, 'stellaAprendizado', 'casos'))],
      ['stellaAprendizado', 'robô com crachá vencido', 'TRAVA: crachá vencido lê o cérebro', false, ['stellaAprendizado', 'casos', cer('argus')], (db) => getDoc(doc(db, 'stellaAprendizado', 'casos'))],
      ['stellaAprendizado', 'robô inventado', 'TRAVA: robô inventado grava', false, null, (db) => setDoc(doc(db, 'stellaAprendizado', 'licoes'), cer('intruso'))],
      ['stellaAprendizado', 'cliente', 'TRAVA: cliente lê o cérebro', false, ['stellaAprendizado', 'casos', cer('argus')], (db) => getDoc(doc(db, 'stellaAprendizado', 'casos'))],
      ['stellaAprendizado', 'sessão (passe de 1 h)', 'TRAVA: sessão grava o cérebro', false, null, (db) => setDoc(doc(db, 'stellaAprendizado', 'licoes'), cer('argus'))],
      ['stellaAprendizado', 'dono', 'o dono lê o cérebro', true, ['stellaAprendizado', 'casos', cer('argus')], (db) => getDoc(doc(db, 'stellaAprendizado', 'casos'))],
      ['stellaAprendizado', 'dono', 'o dono apaga', true, ['stellaAprendizado', 'casos', cer('argus')], (db) => deleteDoc(doc(db, 'stellaAprendizado', 'casos'))],
      ['stellaMemoria', 'robô argus no PC', 'o Argus guarda a própria memória', true, null, (db) => setDoc(doc(db, 'stellaMemoria', 'argus'), cer('argus'))],
      ['stellaMemoria', 'robô semp na nuvem', 'o Semp lê a memória do Argus (a colmeia lembra junto)', true, ['stellaMemoria', 'argus', cer('argus')], (db) => getDoc(doc(db, 'stellaMemoria', 'argus'))],
      ['stellaAprendizado', 'robô argus no PC', 'a fila do estudo (08/12)', true, null, (db) => setDoc(doc(db, 'stellaAprendizado', 'estudo'), cer('argus'))],
      ['stellaMemoria', 'robô argus no PC', 'as atas da reunião (07/12)', true, null, (db) => setDoc(doc(db, 'stellaMemoria', 'atas'), cer('argus'))],
      ['stellaMemoria', 'robô semp na nuvem', 'o Semp lê as atas', true, ['stellaMemoria', 'atas', cer('argus')], (db) => getDoc(doc(db, 'stellaMemoria', 'atas'))],
      ['stellaMemoria', 'robô argus no PC', 'TRAVA: memória de robô inventado', false, null, (db) => setDoc(doc(db, 'stellaMemoria', 'intruso'), cer('argus'))],
      ['stellaMemoria', 'cliente', 'TRAVA: cliente lê a memória', false, ['stellaMemoria', 'argus', cer('argus')], (db) => getDoc(doc(db, 'stellaMemoria', 'argus'))],
      ['stellaMemoria', 'robô argus no PC', 'TRAVA: o robô apaga a memória', false, ['stellaMemoria', 'argus', cer('argus')], (db) => deleteDoc(doc(db, 'stellaMemoria', 'argus'))],
      ['stellaMemoria', 'dono', 'o dono apaga a memória', true, ['stellaMemoria', 'argus', cer('argus')], (db) => deleteDoc(doc(db, 'stellaMemoria', 'argus'))],
      ['stellaDigital', 'dono', 'o dono grava a digital pelo aparelho', false, null, (db) => setDoc(doc(db, 'stellaDigital', 'dg9'), { ate: dias(1) })],
      // máquinas e estudos (fatia 2)
      ['stellaMaquinas', 'robô argus no PC', 'o PC escreve o sinal de vida do PC', true, null, (db) => setDoc(doc(db, 'stellaMaquinas', 'pc'), maq())],
      ['stellaMaquinas', 'robô argus no PC', 'o PC escreve como se fosse a nuvem', false, null, (db) => setDoc(doc(db, 'stellaMaquinas', 'nuvem'), maq())],
      ['stellaMaquinas', 'robô argus no PC', 'assina com o nome de outro robô', false, null, (db) => setDoc(doc(db, 'stellaMaquinas', 'pc'), maq({ por: 'titan' }))],
      ['stellaMaquinas', 'robô argus no PC', 'campo a mais', false, null, (db) => setDoc(doc(db, 'stellaMaquinas', 'pc'), maq({ registro: 'linha por linha' }))],
      ['stellaMaquinas', 'robô semp na nuvem', 'a nuvem escreve o sinal de vida dela', true, null, (db) => setDoc(doc(db, 'stellaMaquinas', 'nuvem'), maq({ por: 'semp' }))],
      ['stellaMaquinas', 'dono', 'o dono escreve a máquina', false, null, (db) => setDoc(doc(db, 'stellaMaquinas', 'pc'), maq())],
      // olhos (Fila 145): o andamento de cada olho–PC
      ['stellaMaquinas', 'robô argus no PC', 'o PC conta a obra de um olho', true, null, (db) => setDoc(doc(db, 'stellaMaquinas', 'pc'), maq({ olhos: { OLHO2: obra() } }))],
      ['stellaMaquinas', 'robô argus no PC', 'os 8 olhos cheios de uma vez', true, null, (db) => setDoc(doc(db, 'stellaMaquinas', 'pc'), maq({ olhos: Object.fromEntries(OLHOS.map((s) => [s, obra({ tela: 'a'.repeat(20), nome: 'n'.repeat(40), faz: 'f'.repeat(80), passo: 99, de: 99 })])) }))],
      ['stellaMaquinas', 'robô argus no PC', 'olho só com o que faz', true, null, (db) => setDoc(doc(db, 'stellaMaquinas', 'pc'), maq({ olhos: { OLHO4: { faz: 'regras do teste' } } }))],
      ['stellaMaquinas', 'dono', 'o dono lê o andamento', true, ['stellaMaquinas', 'pc', { olhos: { OLHO2: { faz: 'x' } } }], (db) => getDoc(doc(db, 'stellaMaquinas', 'pc'))],
      ['stellaMaquinas', 'cliente', 'TRAVA: cliente lê o andamento', false, ['stellaMaquinas', 'pc', { olhos: { OLHO2: { faz: 'x' } } }], (db) => getDoc(doc(db, 'stellaMaquinas', 'pc'))],
      ...[
        ['sessão inventada', { HACKER: obra() }], ['olhos que não é mapa', 'OLHO2'], ['olho que não é mapa', { OLHO2: 'x' }],
        ['campo a mais no olho', { OLHO2: obra({ registro: 'x' }) }], ['tela com espaço', { OLHO2: obra({ tela: 'Ajustes ›' }) }],
        ['tela com 21 letras', { OLHO2: obra({ tela: 'a'.repeat(21) }) }], ['nome com 41 letras', { OLHO2: obra({ nome: 'n'.repeat(41) }) }],
        ['faz com 81 letras', { OLHO2: obra({ faz: 'f'.repeat(81) }) }], ['passo 100', { OLHO2: obra({ passo: 100 }) }],
        ['passo negativo', { OLHO2: obra({ passo: -1 }) }], ['de quebrado', { OLHO2: obra({ de: 2.5 }) }],
        ['estado inventado', { OLHO2: obra({ estado: 'voando' }) }], ['os dois números como texto', { OLHO2: obra({ passo: '2', de: '5' }) }], ['quebra de linha no nome', { OLHO2: obra({ nome: String.fromCharCode(97, 10, 98) }) }], ['o último olho errado', { OLHO8: obra({ passo: '2' }) }],
      ].map(([n, olhos]) => ['stellaMaquinas', 'robô argus no PC', 'TRAVA: ' + n, false, null, (db) => setDoc(doc(db, 'stellaMaquinas', 'pc'), maq({ olhos }))]),
      ['stellaEstudos', 'robô argus no PC', 'o argus do PC entrega o estudo dele', true, null, (db) => addDoc(collection(db, 'stellaEstudos'), est())],
      ['stellaEstudos', 'robô argus no PC', 'entrega o estudo como se fosse o semp', false, null, (db) => addDoc(collection(db, 'stellaEstudos'), est({ robo: 'semp' }))],
      ['stellaEstudos', 'robô argus no PC', 'diz que estudou na nuvem', false, null, (db) => addDoc(collection(db, 'stellaEstudos'), est({ onde: 'nuvem' }))],
      ['stellaEstudos', 'robô argus no PC', 'guarda por 1 ano (prazo fora)', false, null, (db) => addDoc(collection(db, 'stellaEstudos'), est({ expira: dias(365) }))],
      ['stellaEstudos', 'robô argus no PC', 'muda um estudo pronto', false, ['stellaEstudos', 's1', { robo: 'argus' }], (db) => updateDoc(doc(db, 'stellaEstudos', 's1'), { resumo: 'outro' })],
      ['stellaEstudos', 'robô argus no PC', 'lê os estudos', false, ['stellaEstudos', 's1', { robo: 'argus' }], (db) => getDoc(doc(db, 'stellaEstudos', 's1'))],
    ];
    for (const [col, quem, o_que, deve, sem, f] of ST) {
      await env.clearFirestore();
      if (sem) await semente(...sem);
      const db = ctx(env, PESSOAS[quem]);
      try { await (deve ? assertSucceeds : assertFails)(f(db)); R.push([col, quem, o_que, deve, true, '']); }
      catch (e) { R.push([col, quem, o_que, deve, false, String(e && e.message || e).slice(0, 160)]); }
    }
  } finally { await env.cleanup(); }
  return R;
}

// estragos de propósito numa cópia das regras: cada um TEM de ser visto (senão o conferidor está cego)
const ESTRAGOS = [
  ['cupons abertos para todos', (t) => t.replace(/match \/databases\/\{database\}\/documents \{/, (m) => m + '\n    match /cupons/{d} { allow read: if true; }')],
  ['dono() sem conferir o e-mail', (t) => t.replace(/\n\s*&& request\.auth\.token\.email == '[^']+'/, '')],
  ['cliente lê o cadastro de qualquer uma', (t) => t.replace(/allow get: if \(request\.auth != null && request\.auth\.uid == uid\) \|\| dono\(\);/, 'allow get: if request.auth != null;')],
  ['site cria pedido direto no banco', (t) => t.replace(/match \/pedidos\/\{d\} \{/, (m) => m + '\n      allow create: if true;')],
  // Central da STELLA (03/12): cada trava da central tem o seu estrago
  ['Stella: robô entrega com o nome de outro', (t) => t.replace('(cracha() && request.resource.data.robo == request.auth.token.robo && request.resource.data.de_onde == request.auth.token.onde)', '(cracha() && request.resource.data.de_onde == request.auth.token.onde)')],
  ['Stella: pedido que mexe na loja sem a digital', (t) => t.replace('(!(request.resource.data.acao in mexe()) || digitalOk(request.resource.data.digital))', 'true')],
  ['Stella: crachá vencido ainda vale', (t) => t.replace("function vale(t) { return 'ate' in t && t.ate is int && t.ate > request.time.toMillis(); }", "function vale(t) { return true; }")],
  ['Stella: o PC escreve a máquina da nuvem', (t) => t.replace('allow create, update: if cracha() && request.auth.token.onde == onde', 'allow create, update: if cracha()')],
  ['Stella: o andamento dos olhos sem conferência', (t) => t.replace("(!('olhos' in request.resource.data) || olhosOk(request.resource.data.olhos))", 'true')],
  // 30/11 (destaque 26a): o destaque das avaliações só muda pela nuvem (porta avaliacao, só o dono) — nenhum aparelho grava em avaliacoes/
  ['avaliações abertas para quem tem login (destaque mudado fora da nuvem)', (t) => t.replace(/match \/databases\/\{database\}\/documents \{/, (m) => m + '\n    match /avaliacoes/{d} { allow update: if request.auth != null; }')],
];

const regras = fs.readFileSync(ARQ_REGRAS, 'utf8');
const out = { casos: await confere(regras, 'hoje'), estragos: [] };   // o molde de todas as provas daqui (seguranca.py: PROVAS)
for (const [nome, f] of ESTRAGOS) {
  const t = f(regras);
  if (t === regras) { out.estragos.push([nome, false, 'o estrago não coube nas regras de hoje (o texto mudou): refazer o estrago']); continue; }
  const r = await confere(t, nome);
  const vistos = r.filter((x) => !x[4]);
  out.estragos.push([nome, vistos.length > 0, vistos.length + ' resultado(s) fora do retrato' + (vistos[0] ? ' · ex.: ' + vistos[0].slice(0, 3).join(' · ') : '')]);
}
fs.writeFileSync(SAIDA, JSON.stringify(out, null, 1));
const falhas = out.casos.filter((x) => !x[4]);
for (const x of falhas) console.log('FALHA  ' + x[0] + ' · ' + x[1] + ' · ' + x[2] + ' · o retrato diz ' + (x[3] ? 'PODE' : 'NÃO PODE') + (x[5] ? ' · ' + x[5] : ''));
for (const [n, v, d] of out.estragos) console.log((v ? 'ok     ' : 'FALHA  ') + 'estrago visto: ' + n + ' · ' + d);
console.log('regras: ' + (out.casos.length - falhas.length) + '/' + out.casos.length + ' iguais ao retrato · estragos vistos: ' + out.estragos.filter((x) => x[1]).length + '/' + out.estragos.length);
process.exit(falhas.length || out.estragos.some((x) => !x[1]) ? 1 : 0);
