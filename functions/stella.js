// Central da STELLA (aprovada pelo dono 02/12/2026 12:49) — o que a nuvem sabe da central, num lugar só.
// Desenho: work/nuvem/ESBOCO-STELLA-CENTRAL-02-12.md. Fatia 1 (03/12): a tabela de quem é quem e das ações.
// As REGRAS do banco (firestore.rules, bloco "CENTRAL DA STELLA") repetem estas listas; o teste-stella.js confere que são iguais,
// para nunca existir uma ação que a nuvem conhece e as regras não (ou o contrário).

// os 6 robôs da colmeia S.T.E.L.L.A
const ROBOS = ['semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus'];
// onde o robô rodou: no PC do dono (o "potenciador", dono 03/12) ou na nuvem
const ONDES = ['pc', 'nuvem'];
// tudo o que se pode pedir a um robô (lista fechada: ação fora daqui é recusada)
const ACOES = ['conversar', 'lembrar', 'marcar_visto', 'conferir', 'android', 'pausar', 'retomar', 'conferir_vozes', 'saude',
  'preco', 'cupom', 'publicar', 'dinheiro', 'apagar'];
// as que MEXEM NA LOJA: só com a digital do dono (aprovado 02/12 12:16)
const MEXE = ['preco', 'cupom', 'publicar', 'dinheiro', 'apagar'];
// prazos de apagar (TTL do Firestore no campo "expira")
const PRAZO_DIAS = { stellaEntrada: 90, stellaAvisos: 90, stellaEstudos: 30 };
// o crachá (fatia seguinte, porta stellaPasse) vale no máximo isto; depois a regra recusa sozinha, mesmo com o login renovado
const CRACHA_HORAS = 12;
const DIGITAL_MIN = 5;

const pedeDigital = (acao) => MEXE.includes(acao);
const uidRobo = (robo, onde) => 'robo-' + robo + '-' + onde; // um login por robô em cada máquina

module.exports = { ROBOS, ONDES, ACOES, MEXE, PRAZO_DIAS, CRACHA_HORAS, DIGITAL_MIN, pedeDigital, uidRobo };
