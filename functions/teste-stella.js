// Teste da central da STELLA (fatia 1): a tabela do functions/stella.js é a MESMA das regras do banco (firestore.rules).
// As regras em si (quem lê e quem escreve) são provadas no emulador pelo Argus (work/stella/robos/argus/setor_nuvem/regras.mjs).
const fs = require('fs');
const path = require('path');
const S = require('./stella');

let ok = 0, falhas = 0;
const t = (nome, cond) => { if (cond) ok++; else { falhas++; console.log('FALHOU: ' + nome); } };

const regras = fs.readFileSync(path.join(__dirname, '..', 'firestore.rules'), 'utf8');
// a lista de uma function das regras: function nome() { return [ ... ]; }
function lista(nome) {
  const m = new RegExp('function ' + nome + '\\(\\)\\s*\\{\\s*return\\s*\\[([^\\]]*)\\]').exec(regras);
  if (!m) return null;
  return [...m[1].matchAll(/'([^']+)'/g)].map((x) => x[1]);
}
const igual = (a, b) => Array.isArray(a) && a.length === b.length && a.every((x, i) => x === b[i]);

t('regras: robos() = Stella.ROBOS', igual(lista('robos'), S.ROBOS));
t('regras: acoes() = Stella.ACOES', igual(lista('acoes'), S.ACOES));
t('regras: mexe() = Stella.MEXE', igual(lista('mexe'), S.MEXE));
t('toda ação que mexe está na lista de ações', S.MEXE.every((a) => S.ACOES.includes(a)));
t('conversar e ver nunca pedem a digital', !S.pedeDigital('conversar') && !S.pedeDigital('conferir') && !S.pedeDigital('saude'));
t('preço, cupom, publicar, dinheiro e apagar pedem a digital', ['preco', 'cupom', 'publicar', 'dinheiro', 'apagar'].every(S.pedeDigital));
t('as máquinas das regras = Stella.ONDES', /request\.auth\.token\.onde in \['pc', 'nuvem'\]/.test(regras) && igual(S.ONDES, ['pc', 'nuvem']));
t('prazos: entrada 90 dias e estudos 30 dias nas regras', /match \/stellaEntrada\/\{d\}[\s\S]*?expiraEm\(90\)/.test(regras) && /match \/stellaEstudos\/\{d\}[\s\S]*?expiraEm\(30\)/.test(regras)
  && S.PRAZO_DIAS.stellaEntrada === 90 && S.PRAZO_DIAS.stellaEstudos === 30);
t('quem chama o dono: só a entrada com o nome de quem fala no assunto avisa', S.chamada({ assunto: 'stella', texto: 'Senhor, posso pedir uma coisa?' }).titulo === 'Stella' && S.chamada({ assunto: 'argus', texto: 'x' }).titulo === 'Argus'
  && !S.chamada({ assunto: 'conferencia:app:inicio', texto: 'x' }) && !S.chamada({ assunto: 'stella', texto: '' }) && !S.chamada(undefined));
t('um login por robô em cada máquina', S.uidRobo('semp', 'pc') === 'robo-semp-pc' && S.uidRobo('argus', 'nuvem') === 'robo-argus-nuvem');
t('stellaDigital e stellaAvisos: nenhum aparelho grava', !/match \/stellaDigital\//.test(regras) && /match \/stellaAvisos\/\{d\} \{\s*allow read: if dono\(\);\s*\}/.test(regras));

// ---------- porta stellaPasse (fatia 2) ----------
(async () => {
  const PROJ = 'lafouch-teste', AGORA = 1_800_000_000_000;
  const feitos = [];
  const io = (payload) => ({
    verifica: async (tok) => { if (tok === 'falso') throw new Error('assinatura'); return payload; },
    criaToken: async (uid, claims) => { feitos.push([uid, claims]); return 'tk-' + uid; },
  });
  const pc = { email: 'stella-pc@' + PROJ + '.iam.gserviceaccount.com', email_verified: true };
  const erro = async (p, b, proj) => { try { await S.passe(io(p), b, proj || PROJ, AGORA); return null; } catch (e) { return e.motivo || String(e); } };
  const r = await S.passe(io(pc), { robo: 'semp', token: 'tok' }, PROJ, AGORA);
  t('PC pede o crachá do Semp → robo semp, onde pc, 12 h', r.ok && r.robo === 'semp' && r.onde === 'pc' && r.ate === AGORA + 12 * 3600e3 && r.token === 'tk-robo-semp-pc');
  t('o crachá leva só robo, onde e ate', JSON.stringify(feitos[0]) === JSON.stringify(['robo-semp-pc', { robo: 'semp', onde: 'pc', ate: AGORA + 12 * 3600e3 }]));
  const nv = await S.passe(io({ email: 'stella-nuvem@' + PROJ + '.iam.gserviceaccount.com', email_verified: true }), { robo: 'argus', token: 'x' }, PROJ, AGORA);
  t('a conta da nuvem → onde nuvem', nv.onde === 'nuvem' && nv.token === 'tk-robo-argus-nuvem');
  // a CASA DA STELLA (08/12): as contas dela valem na porta do teste e na da própria casa; o corpo da nuvem de lá é a stella-casa
  const CASA = require('./ambiente').CASA;
  const cp = await S.passe(io({ email: 'stella-pc@' + CASA + '.iam.gserviceaccount.com', email_verified: true }), { robo: 'argus', token: 'x' }, PROJ, AGORA);
  const cn = await S.passe(io({ email: 'stella-casa@' + CASA + '.iam.gserviceaccount.com', email_verified: true }), { robo: 'argus', token: 'x' }, CASA, AGORA);
  t('a conta do PC da casa vale no teste → onde pc; a stella-casa → onde nuvem', CASA === 'lafouch-stella' && cp.onde === 'pc' && cn.onde === 'nuvem');
  const on = await S.passe(io({ email: 'olho-nuvem@' + CASA + '.iam.gserviceaccount.com', email_verified: true }), { robo: 'argus', token: 'x' }, PROJ, AGORA);
  t('o olho na nuvem (olho-nuvem da casa) → onde nuvem (12/12: ele lê a presença do PC)', on.onde === 'nuvem');
  t('outra conta de serviço da casa → recusada', (await erro({ email: 'github-le@' + CASA + '.iam.gserviceaccount.com', email_verified: true }, { robo: 'semp', token: 'x' })) === 'sem-permissao');
  t('robô inventado → recusado', (await erro(pc, { robo: 'intruso', token: 'x' })) === 'robo');
  t('sem token → recusado', (await erro(pc, { robo: 'semp' })) === 'token');
  t('token falso (assinatura) → recusado', (await erro(pc, { robo: 'semp', token: 'falso' })) === 'token');
  t('e-mail não conferido → recusado', (await erro({ email: pc.email, email_verified: false }, { robo: 'semp', token: 'x' })) === 'token');
  t('a conta do PC de OUTRO projeto → recusada', (await erro({ email: 'stella-pc@outro-proj.iam.gserviceaccount.com', email_verified: true }, { robo: 'semp', token: 'x' })) === 'sem-permissao');
  t('o login pessoal do dono não vira robô (só a conta de serviço)', (await erro({ email: 'qualquer@gmail.com', email_verified: true }, { robo: 'semp', token: 'x' })) === 'sem-permissao');
  t('outra conta de serviço do projeto → recusada', (await erro({ email: 'github-publica@' + PROJ + '.iam.gserviceaccount.com', email_verified: true }, { robo: 'semp', token: 'x' })) === 'sem-permissao');
  t('o prazo do crachá na regra é 12 h', S.CRACHA_HORAS === 12);
  fim();
})();
function fim() {
console.log('stella: ' + ok + ' testes ok' + (falhas ? ', ' + falhas + ' FALHARAM' : ''));
process.exit(falhas ? 1 : 0);
}
