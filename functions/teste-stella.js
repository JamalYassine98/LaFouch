// Teste da central da STELLA (fatia 1): a tabela do functions/stella.js é a MESMA das regras do banco (firestore.rules).
// As regras em si (quem lê e quem escreve) são provadas no emulador pelo Argus (work/argus/setor_nuvem/regras.mjs).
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
t('um login por robô em cada máquina', S.uidRobo('semp', 'pc') === 'robo-semp-pc' && S.uidRobo('argus', 'nuvem') === 'robo-argus-nuvem');
t('stellaDigital e stellaAvisos: nenhum aparelho grava', !/match \/stellaDigital\//.test(regras) && /match \/stellaAvisos\/\{d\} \{\s*allow read: if dono\(\);\s*\}/.test(regras));

console.log('stella: ' + ok + ' testes ok' + (falhas ? ', ' + falhas + ' FALHARAM' : ''));
process.exit(falhas ? 1 : 0);
