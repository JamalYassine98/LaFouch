// Prova (28/11/2026, Fase 3): as regras do projeto de TESTE são as MESMAS da loja + só as áreas do teste (relatórios; 03/12: Argus ao vivo e a SALA do teste ao vivo).
// Falha se alguém editar firestore.teste.rules / storage.teste.rules à mão ou mudar o firestore.rules sem remontar.
'use strict';
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const RAIZ = path.join(__dirname, '..');
let falhas = 0; const ok = (c, t) => { console.log((c ? '  ok  ' : ' FALHA ') + t); if (!c) falhas++; };
let saiu = '';
try { saiu = execFileSync('python3', [path.join(RAIZ, 'tools/regras-teste.py'), '--conferir'], { encoding: 'utf8' }); } catch (e) { saiu = String(e.stdout || '') + String(e.stderr || ''); }
ok(/iguais às reais \+ relatórios \+ Argus ao vivo \+ salas \+ mesa/.test(saiu), 'regras do teste = firestore.rules da loja (dono do teste) + só relatórios, Argus ao vivo e salas (remontar: python3 tools/regras-teste.py)');
const real = fs.readFileSync(path.join(RAIZ, 'firestore.rules'), 'utf8'), teste = fs.readFileSync(path.join(RAIZ, 'firestore.teste.rules'), 'utf8');
ok(!/relatorios/.test(real) && !/stellaArgus/.test(real) && !/salas/.test(real) && !/equipe\(\)/.test(real) && !/stellaCotas/.test(real), 'as áreas do teste (relatórios, Argus ao vivo, salas, o crachá da mesa e o livro das cotas) NUNCA entram nas regras da loja real');
ok(!/jJzNDoMHtuRNOAF1GhJfNYDMlE63/.test(teste) && /uvYpqxPJZjTsSE9SACouW0nZH4d2/.test(teste), 'o teste só conhece o dono do projeto de teste');
const bloco = teste.slice(teste.indexOf('match /relatorios/'));
const relB = bloco.slice(0, bloco.indexOf('\n    }'));
ok(/allow create:/.test(relB) && !/allow (read|delete|write)/.test(relB) && (relB.match(/allow update/g) || []).length === 1
  && (relB.match(/allow get, list/g) || []).length === 1 && /allow get, list: if cracha\(\) && request\.auth\.token\.robo == 'argus';/.test(relB)
  && /affectedKeys\(\)\.hasOnly\(\['vezes'\]\)/.test(relB) && /vezes == resource\.data\.get\('vezes', 1\) \+ 1/.test(relB) && /_\[0-9\]\+_\(1\?\[0-9\]\)\$/.test(relB),
  'relatórios: criar e somar as vezes (+1, só no que o mesmo aparelho criou); só o crachá do Argus lê (para os casos); o celular nunca lê, muda outra coisa ou apaga');
const st = fs.readFileSync(path.join(RAIZ, 'storage.teste.rules'), 'utf8');
const stRel = st.slice(st.indexOf('match /relatorios/'), st.indexOf('match /salas/'));
ok(/allow create:/.test(stRel) && !/allow (read|get|list|update|delete|write)/.test(stRel) && /400 \* 1024/.test(stRel) && /image\/jpeg/.test(stRel), 'foto do relatório: só criar, até 400 KB, só JPEG');
const stArg = st.slice(st.indexOf('match /stellaArgus/'));
const stSala = st.slice(st.indexOf('match /salas/'), st.indexOf('match /stellaArgus/'));
ok((stSala.match(/allow /g) || []).length === 3 && /allow create:/.test(stSala) && /allow read:/.test(stSala) && /allow update: if \(arq == 'dono-tela\.jpg' \|\| arq == 'dono-video\.mp4'\)/.test(stSala) && /8 \* 1024 \* 1024/.test(stSala) && /video\/mp4/.test(stSala) && /sign_in_provider == 'anonymous'/.test(stSala)
  && /firestore\.get\(/.test(stSala) && /token\.get\('sala', ''\) == c/.test(stSala) && /400 \* 1024/.test(stSala) && /image\/jpeg/.test(stSala), 'fotos da sala: só o aparelho dono da sala grava (até 400 KB, JPEG; por cima, só a TELA dele — o quadro dono-tela.jpg e os 20 s dono-video.mp4 até 8 MB, 14/12), só a sessão da marca lê; ninguém apaga nem lista outra sala');
ok(/allow read: if request\.auth != null && request\.auth\.uid == 'uvYpqxPJZjTsSE9SACouW0nZH4d2';/.test(stArg) && /token\.get\('robo', ''\) == 'argus'/.test(stArg)
  && /token\.get\('ate', 0\) > request\.time\.toMillis\(\)/.test(stArg) && /400 \* 1024/.test(stArg) && /image\/jpeg/.test(stArg)
  && (st.match(/allow (read|write|create|update|delete)/g) || []).length === 12, 'fotos do Argus ao vivo: só o crachá do Argus grava (até 400 KB, JPEG), só o dono do teste lê; nada mais aberto (relatório 1 + sala 3 + Argus 2 + vozes 3 + fotos do chat 3 — a entrega da conversa entrou em 20/12; a câmera da Reunião saiu em 14/12)');
const stFt = st.slice(st.indexOf('match /stellaFotos/'));
ok(st.indexOf('match /stellaFotos/') > 0 && (stFt.slice(0, stFt.indexOf('\n    }')).match(/allow /g) || []).length === 3 && /allow create: if request\.auth != null && request\.auth\.uid == 'uvYpqxPJZjTsSE9SACouW0nZH4d2'/.test(stFt)
  && /\^conv\[0-9\]\{10,24\}\[\.\]jpg\$/.test(stFt) && /1600 \* 1024/.test(stFt) && /image\/jpeg/.test(stFt) && /token\.get\('robo', ''\) == 'argus'/.test(stFt) && !/allow (write|update|delete)/.test(stFt.slice(0, stFt.indexOf('\n    }'))),
  'a foto do chat (13/12): só o dono do teste sobe (conv<n>.jpg, até 1,6 MB, JPEG); leem o dono e o crachá do Argus; ninguém troca nem apaga');
ok(/allow create: if request\.auth != null && request\.auth\.token\.get\('robo', ''\) == 'argus' && request\.auth\.token\.get\('onde', ''\) in \['pc', 'nuvem'\]/.test(stFt) && /\^r-\[a-z0-9\]\[a-z0-9-\]\{3,60\}\[\.\]\(jpg\|mp4\|pdf\|docx\|xlsx\|csv\|pptx\|txt\|md\|html\|zip\)\$/.test(stFt)
  && /25 \* 1024 \* 1024/.test(stFt) && /video\/mp4/.test(stFt) && /20 \* 1024 \* 1024/.test(stFt) && !/exe|apk|bat/.test(stFt),
  'a entrega única na conversa (20/12): só o crachá do Argus (PC ou nuvem), ainda válido, CRIA r-<pedido>.<ext> — a imagem (JPEG até 1,6 MB), o vídeo (MP4 até 25 MB) ou um documento da lista (até 20 MB), nunca um programa; o dono lê; ninguém troca nem apaga');
ok(/\^dono-\[0-9\]\{10,16\}\[\.\]jpg\$/.test(stSala) && /1600 \* 1024/.test(stSala), 'a foto do chat na sala (13/12): o aparelho dono da sala sobe dono-<hora>.jpg (até 1,6 MB); as sessões da sala leem');
const stVoz = st.slice(st.indexOf('match /stellaVozes/'));
ok(/allow read: if request\.auth != null && request\.auth\.uid == 'uvYpqxPJZjTsSE9SACouW0nZH4d2';/.test(stVoz) && /token\.get\('robo', ''\) == robo/.test(stVoz)
  && /token\.get\('onde', ''\) == 'pc'/.test(stVoz) && /2 \* 1024 \* 1024/.test(stVoz) && /audio\/mpeg/.test(stVoz), 'áudio das vozes: só o crachá daquele robô no PC grava (até 2 MB, MP3), só o dono do teste ouve');
const stDel = stVoz.slice(stVoz.indexOf('allow delete:'));
ok(stVoz.indexOf('allow delete:') > 0 && /token\.get\('robo', ''\) == robo/.test(stDel) && /token\.get\('onde', ''\) == 'pc'/.test(stDel) && /token\.get\('ate', 0\) > request\.time\.toMillis\(\)/.test(stDel) && /\[\.\]mp3\$/.test(stDel),
  'tirar uma fala do banco (11/12): só o crachá daquele robô no PC, ainda válido, apaga — e só um .mp3 da pasta dele');
const viv = teste.slice(teste.indexOf('match /stellaArgus/'));
ok(/allow read: if dono\(\);/.test(viv) && /cracha\(\) && request\.auth\.token\.robo == 'argus'/.test(viv) && !/allow delete/.test(viv.slice(0, viv.indexOf('\n    }'))), 'Argus ao vivo: só o crachá do Argus escreve, só o dono lê, ninguém apaga');
const sal = teste.slice(teste.indexOf('match /salas/'), teste.indexOf('// TESTE (05/12/2026): MESA'));
ok(!/allow list/.test(sal.slice(0, sal.indexOf('match /ordens/'))) && new RegExp("allow create: if n\\.matches\\('\\^\\(" + require('./nomes.json').sala.join('\\|') + "\\)-\\[0-9\\]\\{4\\}\\$'\\) && daSala\\(c\\) && daSessao\\(n\\)").test(sal) && /sala\(c\)\.estado == 'ligada'/.test(sal)
  && /duration\.value\(1, 'h'\)/.test(sal) && (sal.slice(sal.indexOf('match /ordens/')).match(/allow (write|update|delete)/g) || []).length === 1
  && /allow update: if m == request\.auth\.token\.get\('sessao', ''\) \+ '-chegando' && m\.matches\('\^\(SEMP\|TITAN\|ELIA\|LULINET\|LAULINET\|ARGUS\)-chegando\$'\)/.test(sal), 'salas: ninguém lista salas; ordem só a sessão da marca (sala ligada); resposta só o aparelho; vale 1 h; ordem, resposta e mensagem ninguém muda nem apaga — só o Argus troca o próprio "pensando…" (B8)');
const mesa = teste.slice(teste.indexOf('// TESTE (05/12/2026): MESA'));
ok(/match \/mov\/\{d\} \{\s*allow read, create: if equipe\(\);\s*\}/.test(mesa) && !/allow (delete|write)/.test(mesa) && !/zbase/.test(mesa)
  && /zapDe\(d\) && request\.resource\.data\.st == 'pend'/.test(mesa) && !/st == 'ok'/.test(mesa), 'mesa: a equipe lê e cria movimentos, lê as cópias e só pede/cancela/diz "estou aqui" no zap-<aparelho>; nunca apaga, nunca aprova');
// B2 · presença ao vivo (Realtime Database do teste): os robôs e os lugares são os da Stella; só o crachá daquele robô naquele lugar escreve
const rtdb = JSON.parse(fs.readFileSync(path.join(RAIZ, 'database.teste.rules.json'), 'utf8')).rules;
const Stella = require('./stella');
const pres = rtdb.presenca.$robo.$onde;
ok(rtdb['.read'] === false && rtdb['.write'] === false && pres['.validate'].includes('/^(' + Stella.ROBOS.join('|') + ')$/') && pres['.validate'].includes('/^(' + Stella.ONDES.join('|') + ')$/')
  && pres['.write'] === 'auth != null && auth.token.robo === $robo && auth.token.onde === $onde && auth.token.ate > now' && pres.$outro['.validate'] === false,
  'presença ao vivo: só presenca/<robô>/<onde> {on, desde}, escrita só pelo crachá daquele robô naquele lugar; robôs e lugares = os da Stella; o resto fechado');
const cot = teste.slice(teste.indexOf('// TESTE (06/12/2026): o LIVRO DAS COTAS'));
const cotB = cot.slice(0, cot.indexOf('// TESTE (06/12/2026): as PENDÊNCIAS'));
const pend = cot.slice(cot.indexOf('match /stellaPendencias/'));
const tabela = (() => { try { return [...fs.readFileSync(path.join(RAIZ, 'work/stella/cerebro/cotas.py'), 'utf8').matchAll(/^    '([a-z_]+)':\s+\{'nome'/gm)].map((m) => m[1]); } catch (e) { return null; } })();
ok(/allow read: if dono\(\) \|\| cracha\(\);/.test(cotB) && /allow create: if cracha\(\)/.test(cotB) && /allow update: if cracha\(\) && p != 'plano' && cotaOk\(p, request\.resource\.data, resource\.data\)/.test(cotB)
  && /allow create, update: if p == 'plano' && \(\(dono\(\) && \(planoDono\(request\.resource\.data\) \|\| planoPagina\(request\.resource\.data\)\)\)\s*\|\| \(argusPc\(\) && planoPagina\(request\.resource\.data\)\)\)/.test(cotB)
  && /function argusPc\(\) \{ return cracha\(\) && request\.auth\.token\.robo == 'argus' && request\.auth\.token\.onde == 'pc'; \}/.test(cotB)
  && /d\.fonte == 'pagina' && d\.lido_em is timestamp && d\.lido_em <= request\.time/.test(cotB)
  && !/allow (delete|write)/.test(cotB) && cotB.includes("'" + require('./stellamesa').COTA.campo + "'")
  && (!tabela || tabela.every((c) => cotB.includes("'" + c + "'") && cotB.includes("'" + c + "_fechado'"))),
  'livro das cotas: só os crachás da Stella escrevem (cada cota só cresce, menos o estado), o plano do mês: o dono e o Argus do PC só com fonte pagina + lido_em (regra A), o dono e os robôs leem, ninguém apaga; os nomes = a TABELA do cotas.py; o campo da B8 é um deles');
ok(/allow read, delete: if dono\(\);/.test(pend) && /allow create, update: if cracha\(\)/.test(pend) && /resource\.data\.robo == request\.auth\.token\.robo/.test(pend)
  && /request\.resource\.data\.em == request\.time/.test(pend), 'pendências: o robô do crachá cria e substitui as suas (em = hora do servidor); o dono lê e apaga');
ok(/allow get, list: if cracha\(\) && resource\.data\.robo == request\.auth\.token\.robo;/.test(pend) && ['caminho', 'porque', 'aparelhos'].every((k) => pend.includes("'" + k + "'")),
  'pendências (o gravador de bordo, 12/12): o robô lê só as SUAS; o caso leva caminho, porque e aparelhos (o que o app mostra na tela do caso)');
const cfg = JSON.parse(fs.readFileSync(path.join(RAIZ, 'firebase.teste.json'), 'utf8')), cfgReal = JSON.parse(fs.readFileSync(path.join(RAIZ, 'firebase.json'), 'utf8'));
ok(cfg.firestore.rules === 'firestore.teste.rules' && cfg.storage.rules === 'storage.teste.rules' && cfg.database.rules === 'database.teste.rules.json' && !cfg.hosting && cfgReal.firestore.rules === 'firestore.rules' && !cfgReal.storage && !cfgReal.database, 'publicar no teste usa firebase.teste.json (com a presença); a loja real continua com firebase.json, sem Realtime Database');
console.log(falhas ? falhas + ' FALHA(S)' : 'regras-teste: tudo ok');
process.exit(falhas ? 1 : 0);
