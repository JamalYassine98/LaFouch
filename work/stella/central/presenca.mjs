// PRESENÇA AO VIVO (B2, aprovada pelo dono 05/12 23:54; estrutura da NUVEM, ramo nuvem/b2): o PC diz "estou aqui" no Realtime Database
// do lafouch-teste e deixa com o servidor o "ao desconectar" — caiu a luz, a internet ou o plantão, o servidor marca on:false NA HORA
// (o REST e o firebase-admin do Python não têm onDisconnect; por isso este Node pequeno, que a ponte do PC liga e alimenta).
//   node presenca.mjs <pasta node_modules> [robô=argus] [onde=pc]
// Entra por stdin, uma linha JSON por vez: {"token": "<custom token do stellaPasse>"} (o crachá; a ponte manda um novo a cada renovação)
// ou {"sai": true} (marca on:false e termina). Sai por stdout, uma linha JSON por vez: {"presente": true|false} · {"nuvem": true|false}
// (o mesmo robô trabalhando na nuvem — a troca da mesa, B8) · {"erro": "..."}. stdin fechado (a ponte morreu) = termina; o servidor marca.
import { createRequire } from 'node:module';
import readline from 'node:readline';

const [MODS, ROBO = 'argus', ONDE = 'pc'] = process.argv.slice(2);
const req = createRequire(String(MODS || '.').replace(/\/?$/, '/') + 'presenca.cjs');   // o SDK mora no node_modules da nuvem do Argus
const { initializeApp } = req('firebase/app');
const { getAuth, signInWithCustomToken, connectAuthEmulator } = req('firebase/auth');
const { getDatabase, ref, set, onDisconnect, onValue, serverTimestamp, connectDatabaseEmulator, goOffline } = req('firebase/database');

const diz = (o) => process.stdout.write(JSON.stringify(o) + '\n');
const app = initializeApp({
  apiKey: 'AIzaSyDifvgzljzelUrabP903Z0F1m9m6snC_kU',   // a chave PÚBLICA de web do projeto de teste (a mesma do app e da ponte)
  authDomain: 'lafouch-teste.firebaseapp.com', projectId: 'lafouch-teste',
  databaseURL: process.env.ARGUS_RTDB || 'https://lafouch-teste-default-rtdb.firebaseio.com',
});
const auth = getAuth(app), db = getDatabase(app);
if (process.env.FIREBASE_AUTH_EMULATOR_HOST) connectAuthEmulator(auth, 'http://' + process.env.FIREBASE_AUTH_EMULATOR_HOST, { disableWarnings: true });
if (process.env.FIREBASE_DATABASE_EMULATOR_HOST) { const [h, p] = process.env.FIREBASE_DATABASE_EMULATOR_HOST.split(':'); connectDatabaseEmulator(db, h, Number(p)); }

const meu = ref(db, `presenca/${ROBO}/${ONDE}`);
let logado = false, conectado = false, olhando = false, ultimo = null;

// marca "estou aqui" sempre que há login E conexão: a cada volta da internet o "ao desconectar" do servidor já disparou e precisa ser
// deixado de novo (o padrão do Realtime Database: .info/connected)
async function marca() {
  if (!logado || !conectado) return;
  try {
    await onDisconnect(meu).set({ on: false, desde: serverTimestamp() });
    await set(meu, { on: true, desde: serverTimestamp() });
    if (ultimo !== true) diz({ presente: true }); ultimo = true;
    if (!olhando && ONDE === 'pc') {   // o PC olha o mesmo robô na nuvem: a mesa passa ao PC quando a nuvem sair (B8)
      olhando = true;
      onValue(ref(db, `presenca/${ROBO}/nuvem`), (s) => diz({ nuvem: !!(s.val() && s.val().on === true) }), (e) => { olhando = false; diz({ erro: 'nuvem: ' + e.message }); });
    }
  } catch (e) { ultimo = null; diz({ erro: 'marcar: ' + e.message }); setTimeout(marca, 60e3); }   // banco ainda não publicado / regra: tenta de novo em 1 min
}
onValue(ref(db, '.info/connected'), (s) => { conectado = s.val() === true; if (conectado) marca(); else if (ultimo !== false) { ultimo = false; diz({ presente: false }); } });

async function entra(token) {
  try { await signInWithCustomToken(auth, token); logado = true; await marca(); }
  catch (e) { diz({ erro: 'crachá: ' + e.message }); }
}
async function sai() {
  try { if (logado) await set(meu, { on: false, desde: serverTimestamp() }); } catch (e) { diz({ erro: 'sair: ' + e.message }); }
  diz({ presente: false }); goOffline(db); process.exit(0);
}

const linhas = readline.createInterface({ input: process.stdin });
linhas.on('line', (l) => {
  let o; try { o = JSON.parse(l); } catch { return diz({ erro: 'linha que não é JSON' }); }
  if (o.sai) return sai();
  if (o.token) entra(o.token);
});
linhas.on('close', () => { goOffline(db); process.exit(0); });   // a ponte morreu: sem tchau — o servidor marca on:false ao ver a conexão cair
