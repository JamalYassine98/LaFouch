// Central da STELLA (aprovada pelo dono 02/12/2026 12:49) — o que a nuvem sabe da central, num lugar só.
// Desenho: work/nuvem/ESBOCO-STELLA-CENTRAL-02-12.md. Fatia 1 (03/12): a tabela de quem é quem e das ações.
// As REGRAS do banco (firestore.rules, bloco "CENTRAL DA STELLA") repetem estas listas; o teste-stella.js confere que são iguais,
// para nunca existir uma ação que a nuvem conhece e as regras não (ou o contrário).

const { Falha } = require('./falha');

// os 6 robôs da colmeia S.T.E.L.L.A
const ROBOS = ['semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus'];
// quem só responde ao dono, e só no PC: a nuvem não atende a conversa com eles (a mesma lista de work/stella/casa.py)
const SO_DO_DONO = ['elia'];
// onde o robô rodou: no PC do dono (o "potenciador", dono 03/12) ou na nuvem
const ONDES = ['pc', 'nuvem'];
// tudo o que se pode pedir a um robô (lista fechada: ação fora daqui é recusada)
const ACOES = ['conversar', 'lembrar', 'marcar_visto', 'conferir', 'android', 'pausar', 'retomar', 'conferir_vozes', 'saude',
  'preco', 'cupom', 'publicar', 'dinheiro', 'apagar', 'voz_gera', 'voz_ensina', 'sala_entra', 'religar', 'conversa', 'controle'];
// as que MEXEM NA LOJA: só com a digital do dono (aprovado 02/12 12:16)
const MEXE = ['preco', 'cupom', 'publicar', 'dinheiro', 'apagar'];
// prazos de apagar (TTL do Firestore no campo "expira")
const PRAZO_DIAS = { stellaEntrada: 90, stellaAvisos: 90, stellaEstudos: 30 };
// o crachá (fatia seguinte, porta stellaPasse) vale no máximo isto; depois a regra recusa sozinha, mesmo com o login renovado
const CRACHA_HORAS = 12;
const DIGITAL_MIN = 5;

// QUEM CHAMA O DONO SEM ELE TER FALADO (aprovado 25/12/2026 04:22: a Stella pede no chat, e o celular avisa): a entrada (stellaEntrada) cujo ASSUNTO é o
// NOME de quem fala — um dos robôs, ou a Stella, que mora na máquina do Argus (é o crachá dele que entrega) — é uma fala para o dono: vira aviso no
// celular (index.js: avisarChamada) e entra no chat do app (chat-unico.js: chatEntrada) → { titulo, corpo }; as outras entradas não avisam (null)
const VOZES = ROBOS.concat(['stella']);
const chamada = (f) => (f && VOZES.includes(f.assunto) && f.texto ? { titulo: f.assunto[0].toUpperCase() + f.assunto.slice(1), corpo: String(f.texto), pediu: f.pediu === true ? f.assunto : '' } : null);

// A HORA QUE O DONO ESCOLHEU ("Me chamar para a aula", da Elia — aprovado 25/12/2026): stellaHora/<robô> = { hora: '07:00' ('' = não chamar), feita: quando ele fez a
// última aula, textos: [o que ela diz, um por dia] }, escrito pelo app. Fica marcado UM aviso, o próximo (index.js: horaMarca → horaChama): nada olha de tempo em tempo
const relogio = (t, fuso) => { const p = Object.fromEntries(new Intl.DateTimeFormat('en-CA', { timeZone: fuso, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(t).map((x) => [x.type, x.value]));
  return { dia: p.year + '-' + p.month + '-' + p.day, hora: p.hour + ':' + p.minute }; };   // o instante → o dia e a hora no relógio da parede de lá
const instante = (dia, hora, fuso) => { const t = Date.parse(dia + 'T' + hora + ':00Z'), r = relogio(t, fuso); return 2 * t - Date.parse(r.dia + 'T' + r.hora + ':00Z'); };   // e o contrário
const jaFez = (h, agora, fuso) => !!Date.parse(h.feita || '') && relogio(Date.parse(h.feita), fuso).dia === relogio(agora, fuso).dia;
function proximaHora(h, agora, fuso) {   // → { em: o instante, id: '2026-12-26-0700' }, ou null (não chamar). A hora de hoje já passou, ou a aula de hoje já foi feita: amanhã
  if (!h || !/^([01]\d|2[0-3]):[0-5]\d$/.test(h.hora || '')) return null;
  const hoje = relogio(agora, fuso).dia; let dia = hoje;
  if (instante(hoje, h.hora, fuso) <= agora || jaFez(h, agora, fuso)) dia = new Date(Date.parse(hoje) + 864e5).toISOString().slice(0, 10);
  return { em: instante(dia, h.hora, fuso), id: dia + '-' + h.hora.replace(':', '') };
}
function naHora(h, agora, fuso) {   // chegou a hora → { id, texto }, ou null: a aula de hoje já foi feita
  const T = (h.textos || []).filter(Boolean), dia = relogio(agora, fuso).dia;
  return !T.length || jaFez(h, agora, fuso) ? null : { id: dia + '-' + h.hora.replace(':', ''), texto: String(T[Math.floor(Date.parse(dia) / 864e5) % T.length]).slice(0, 500) };
}

const pedeDigital = (acao) => MEXE.includes(acao);
const uidRobo = (robo, onde) => 'robo-' + robo + '-' + onde; // um login por robô em cada máquina

// ---------- Porta stellaPasse (fatia 2 da nuvem, 03/12): o crachá de cada robô, sem chave guardada (regra 22) ----------
// Quem pede prova quem é com um token de IDENTIDADE do Google, de uma conta de serviço SEM chave, feito para ESTA porta (audience):
//   PC:    gcloud auth print-identity-token --impersonate-service-account=stella-pc@<projeto>.iam.gserviceaccount.com --audiences=<URL> --include-email
//          (sem --include-email o token não leva o e-mail e a porta recusa — achado da sessão do PC, 03/12)
//   nuvem: o token da própria conta de serviço do trabalho do Argus (stella-nuvem@…; na casa: a conta stella-casa)
// As contas moram no projeto da porta OU na CASA DA STELLA (08/12): a casa é dela, e o crachá dela vale nas portas do teste também.
// A conta diz a MÁQUINA (onde); o robô é o que o plantão pedir, da lista dos 6 (o PC é o "potenciador" de todos, dono 03/12).
const { CASA } = require('./ambiente');
// o OLHO NA NUVEM (olho-nuvem@ da casa: o robô do GitHub, só o main e só ele, pela ponte do cofre) é o Argus na nuvem — "um Argus só"
// (dono 12/12): ele lê a presença do PC com o crachá de nuvem e decide POR MOTIVO (o PC ligado faz; desligado, ele faz), não por relógio
const CONTAS = { 'stella-pc': 'pc', 'stella-nuvem': 'nuvem', 'stella-casa': 'nuvem', 'olho-nuvem': 'nuvem' };
function ondeDaConta(email, projeto) {
  const m = /^([a-z0-9-]+)@([a-z0-9-]+)\.iam\.gserviceaccount\.com$/.exec(String(email || ''));
  if (!m || (m[2] !== projeto && m[2] !== CASA)) return '';
  return CONTAS[m[1]] || '';
}
// io.verifica(token) → o conteúdo conferido do token do Google (assinatura, emissor, prazo e audience = esta porta) ou erro
// io.criaToken(uid, claims) → o token do Firebase do crachá
async function passe(io, b, projeto, agora) {
  const robo = String((b && b.robo) || '');
  if (!ROBOS.includes(robo)) throw new Falha('robo');
  const tok = String((b && b.token) || '');
  if (!tok || tok.length > 4096) throw new Falha('token', 401);
  let p;
  try { p = await io.verifica(tok); } catch (e) { throw new Falha('token', 401); }
  if (!p || p.email_verified !== true) throw new Falha('token', 401);
  const onde = ondeDaConta(p.email, projeto);
  if (!onde) throw new Falha('sem-permissao', 403);
  const ate = agora + CRACHA_HORAS * 3600e3;
  return { ok: true, token: await io.criaToken(uidRobo(robo, onde), { robo, onde, ate }), robo, onde, ate };
}

module.exports = { ROBOS, SO_DO_DONO, VOZES, chamada, proximaHora, naHora, ONDES, ACOES, MEXE, PRAZO_DIAS, CRACHA_HORAS, DIGITAL_MIN, pedeDigital, uidRobo, CONTAS, ondeDaConta, passe };
