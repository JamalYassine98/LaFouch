// A ESCUTA AO VIVO DO PC (B2, aprovada pelo dono 05/12 23:54): o PC diz "estou aqui" no canal ao vivo do lafouch-teste, e deixa com o servidor o "ao desconectar": caiu a luz, a
// internet ou o plantão, o servidor o marca ausente NA HORA (functions: stellaCaiu). E ouve, sem perguntar nada de tempo em tempo, tudo o que é motivo para ele acordar
// (dono 15/12 18:08 e 21/12 18:59: "Precisa ser por lógica"). Nem o REST nem o Python têm o "ao desconectar": por isso este Node pequeno, que a ponte liga e alimenta.
//   node presenca.mjs <pasta node_modules> [robô=argus] [onde=pc]
// ENTRA, uma linha JSON por vez: {"token": "<o crachá do stellaPasse>"} (a ponte manda outro a cada renovação) · {"fora": true|false} = o dono tirou o PC da conversa: só a marca muda, e ele
//   continua a ouvir · {"sala": "<código>"} = a sala do corpo do Argus. A entrada fechou (a ponte morreu) = termina, e o servidor marca.
// SAI, uma linha JSON por vez, só quando muda: {"presente"} ligado à nuvem, e marcado · {"ouvindo", "pedidos": n} os que ninguém pegou · {"main"} a hora do último envio · {"mapa": n} as
//   novidades de quem andou pelo app do Teste · {"erros": n} os que o app mandou · {"respostas"} {"ordens"} {"sala_fim"} a sala do corpo · {"erro"}
import { createRequire } from 'node:module';
import readline from 'node:readline';

const [MODS, ROBO = 'argus', ONDE = 'pc'] = process.argv.slice(2);
const req = createRequire(String(MODS || '.').replace(/\/?$/, '/') + 'presenca.cjs');   // o SDK mora no node_modules da nuvem do Argus
const { initializeApp } = req('firebase/app');
const { getAuth, signInWithCustomToken, connectAuthEmulator } = req('firebase/auth');
const { getDatabase, ref, set, onDisconnect, onValue, serverTimestamp, connectDatabaseEmulator, goOffline } = req('firebase/database');
const { getFirestore, collection, query, where, onSnapshot, doc, connectFirestoreEmulator } = req('firebase/firestore');

const diz = (o) => process.stdout.write(JSON.stringify(o) + '\n');
const app = initializeApp({
  apiKey: 'AIzaSyDifvgzljzelUrabP903Z0F1m9m6snC_kU',   // a chave PÚBLICA de web do projeto de teste (a mesma do app e da ponte)
  authDomain: 'lafouch-teste.firebaseapp.com', projectId: 'lafouch-teste',
  databaseURL: 'https://lafouch-teste-default-rtdb.firebaseio.com',
});
const auth = getAuth(app), db = getDatabase(app), fs = getFirestore(app);
if (process.env.FIREBASE_AUTH_EMULATOR_HOST) connectAuthEmulator(auth, 'http://' + process.env.FIREBASE_AUTH_EMULATOR_HOST, { disableWarnings: true });
if (process.env.FIRESTORE_EMULATOR_HOST) { const [h, p] = process.env.FIRESTORE_EMULATOR_HOST.split(':'); connectFirestoreEmulator(fs, h, Number(p)); }
if (process.env.FIREBASE_DATABASE_EMULATOR_HOST) { const [h, p] = process.env.FIREBASE_DATABASE_EMULATOR_HOST.split(':'); connectDatabaseEmulator(db, h, Number(p)); }

// A MARCA: sempre que há login E ligação — a cada volta da internet o "ao desconectar" do servidor já disparou, e precisa ser deixado de novo. FORA da conversa por ordem do dono, ele está
// vivo: a marca diz a hora em que foi visto, e é isso que o distingue do PC que caiu (functions/stellamesa.js: oPc; central/nuvem/conversa_na_nuvem.o_pc)
const meu = ref(db, `presenca/${ROBO}/${ONDE}`), hora = serverTimestamp();
let logado = false, conectado = false, fora = false, dito = null, vez = 0;
const presente = (sim) => { if (dito !== sim) diz({ presente: sim }); dito = sim; };
async function marca() {
  if (!logado || !conectado) return;
  try {
    await onDisconnect(meu).set({ on: false, desde: hora });
    await set(meu, fora ? { on: false, desde: hora, visto: hora } : { on: true, desde: hora });
    vez = 0; presente(true);
  } catch (e) { dito = null; diz({ erro: 'marcar: ' + e.message }); setTimeout(marca, Math.min(300e3, 5e3 * 2 ** vez++)); }   // sem a marca a nuvem atenderia no lugar dele: tenta de novo, cada vez mais longe
}
onValue(ref(db, '.info/connected'), (s) => { conectado = s.val() === true; if (conectado) marca(); else presente(false); });

// O QUE ELE OUVE: cada escuta diz uma linha quando algo muda, e a ponte acorda (ponte_stella._ouve). A que a nuvem recusou (o crachá venceu) abre de novo no próximo crachá. Do main, do mapa
// e dos erros quem cuida é o Argus. Dos erros, só os da última hora em diante: os de antes o plantão lê ao nascer
const soma = (s, quantos) => s.docs.reduce((n, d) => n + quantos(d), 0), abertas = {};
const recusou = (nome, mais) => (e) => { delete abertas[nome]; diz({ ...mais, erro: nome + ': ' + e.message }); };
const ESCUTAS = {
  pedidos: () => onSnapshot(query(collection(fs, 'stellaPedidos'), where('para', '==', ROBO), where('estado', '==', 'novo')), (s) => diz({ ouvindo: true, pedidos: s.size }), recusou('pedidos', { ouvindo: false })),
  ...(ROBO === 'argus' && {
    main: () => onValue(ref(db, 'avisos/main'), (s) => diz({ main: Number(s.val()) || 0 }), recusou('o aviso do main')),      // (o GitHub o marca a cada envio: .github/workflows/aviso-main.yml)
    mapa: () => onSnapshot(collection(fs, 'mapaVivo'), (s) => diz({ mapa: soma(s, (d) => (d.get('novas') || []).length) }), recusou('mapa')),
    erros: () => onSnapshot(query(collection(fs, 'relatorios'), where('ts', '>', new Date(Date.now() - 3600e3))), (s) => diz({ erros: soma(s, (d) => d.get('vezes') || 1) }), recusou('erros')),
  }),
};
function ouve() { if (logado && ONDE === 'pc') for (const nome in ESCUTAS) abertas[nome] = abertas[nome] || ESCUTAS[nome](); }

// A SALA DO CORPO (dono 21/12 18:08: "as ordens disparadas POR LÓGICA, não por TEMPO"): a cada resposta nova do celular, a ordem do corpo acorda (maos/no_celular); a cada ordem nova de quem
// está nela, a ponte marca o sinal, e o app do dono a lê; e, quando ela para, termina ou some, o corpo sai
let sala = '', daSala = [];
function ouveSala() {
  daSala.forEach((f) => f()); daSala = [];
  if (!sala || !logado) return;
  const fim = (e) => diz({ sala_fim: e, sala }), recusada = (e) => fim('recusada: ' + e.message);
  daSala = [
    onSnapshot(collection(fs, 'salas', sala, 'respostas'), (s) => diz({ respostas: s.size, sala }), recusada),
    onSnapshot(collection(fs, 'salas', sala, 'ordens'), (s) => diz({ ordens: s.size, sala }), recusada),
    onSnapshot(doc(fs, 'salas', sala), (s) => { const d = s.data(); if (!d) fim('sumiu'); else if (!['esperando', 'ligada'].includes(d.estado)) fim(d.estado); }, recusada),
  ];
}

async function entra(token) {
  try { await signInWithCustomToken(auth, token); logado = true; ouve(); ouveSala(); await marca(); }
  catch (e) { diz({ erro: 'crachá: ' + e.message }); }
}

const linhas = readline.createInterface({ input: process.stdin });
linhas.on('line', (l) => {
  let o; try { o = JSON.parse(l); } catch { return diz({ erro: 'linha que não é JSON' }); }
  if ('fora' in o && o.fora !== fora) { fora = o.fora; marca(); }
  if (o.token) entra(o.token);
  if ('sala' in o && o.sala !== sala) { sala = String(o.sala || ''); ouveSala(); }
});
linhas.on('close', () => { goOffline(db); process.exit(0); });   // a ponte morreu: sem tchau, que o servidor o marca ao ver a ligação cair
