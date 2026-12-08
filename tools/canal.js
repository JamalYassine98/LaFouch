// CANAL DE TESTE (28/11, work/ideias/COMO-FAZER-CANAL-DE-TESTE.md, opção A do dono): publicar = sempre primeiro no teste;
// o oficial só recebe, com o PUBLICAR do dono, o MESMO pacote (mesma soma) que passou no "LaFouch Teste". Nada é reconstruído.
//   node tools/canal.js teste          → faz o www-<v>.zip, guarda na release "app-zips" e monta o site só com o /teste/ novo
//   node tools/canal.js promover <v>   → o oficial passa a ser o pacote <v> que já está no teste (confere a soma) e monta o site
// O GitHub Pages troca o site INTEIRO a cada publicação; por isso os pacotes ficam guardados na release (imutáveis por versão)
// e o site é montado sempre do mesmo jeito, aqui (um lugar só):
//   raiz   = o pacote oficial aberto + www-<o>.zip + version.json oficial (zip + soma)   [antes da 1ª promoção: o www, sem zip/soma]
//   /loja/ = a loja do repositório (o site da loja segue com o atualizador próprio dela, como antes)
//   /teste/ = www-<t>.zip + version.json do teste (zip + soma)
// Guarda: no PC, a pasta ~/LaFouch-pacotes (LF_GUARDA troca); no robô do GitHub, a release "app-zips" (gh).
// FIREBASE HOSTING (08/12, docs/PLANO-HOSPEDAGEM-20-11.md): cada canal tem o SEU endereço (o mesmo de src/nucleo/canal.js, lido de lá)
//   node tools/canal.js hosting <oficial|teste> <pasta>  → completa a pasta que o tools/hosting-montar.py monta (o www/ + o APK):
//   www-<v>.zip guardado + version.json (zip + soma no endereço do canal); no teste também sessoes.json e os esboços da mesa.
// O GitHub Pages (montaSite) sai depois que os dois aparelhos pegarem a versão com o endereço novo.
const fs = require('fs'), path = require('path'), os = require('os'), { execFileSync } = require('child_process');
const { zipa, soma } = require('./pacote');
const RAIZ = path.join(__dirname, '..');
const WWW = process.env.LF_WWW || path.join(RAIZ, 'www');
const SITE = process.env.LF_SITE || path.join(RAIZ, '_site');
const OF = 'https://jamalyassine98.github.io/LaFouch/', TE = OF + 'teste/'; // GitHub Pages (a última vez)
// o endereço do Hosting de cada canal: um lugar só, src/nucleo/canal.js (o app e a montagem nunca divergem)
const HOSTING = (() => {
  const t = fs.readFileSync(path.join(RAIZ, 'src', 'nucleo', 'canal.js'), 'utf8'), h = {};
  for (const m of t.matchAll(/nome: '(oficial|teste)', atualiza: '(https:\/\/[a-z0-9-]+\.web\.app\/)'/g)) h[m[1]] = m[2];
  if (!h.oficial || !h.teste) throw new Error('não achei os endereços do Hosting em src/nucleo/canal.js');
  return h;
})();
const REL = 'app-zips';
const TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'lf-canal-'));

// --- a guarda dos pacotes (08/12): no PC do dono, a pasta ~/LaFouch-pacotes (fora do projeto, como ~/LaFouch-apks; LF_GUARDA
// troca a pasta); só no robô do GitHub (GITHUB_ACTIONS, a última publicação pelo Pages) a release "app-zips" ---
const LOCAL = process.env.LF_GUARDA || (process.env.GITHUB_ACTIONS ? '' : path.join(os.homedir(), 'LaFouch-pacotes'));
const gh = (...a) => execFileSync('gh', a, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
let nomes = null;
const G = {
  lista() {
    if (nomes) return nomes;
    if (LOCAL) { fs.mkdirSync(LOCAL, { recursive: true }); return (nomes = fs.readdirSync(LOCAL)); }
    try { gh('release', 'view', REL); } catch (e) { gh('release', 'create', REL, '--title', 'Pacotes do app (atualização ao vivo)', '--notes', 'Gerado pelo tools/canal.js. Não apagar: o oficial e a volta atrás usam estes arquivos.'); }
    return (nomes = gh('release', 'view', REL, '--json', 'assets', '--jq', '.assets[].name').split('\n').filter(Boolean));
  },
  tem(n) { return G.lista().includes(n); },
  baixa(n) { const d = path.join(TMP, n); if (LOCAL) fs.copyFileSync(path.join(LOCAL, n), d); else gh('release', 'download', REL, '-p', n, '-O', d, '--clobber'); return d; },
  sobe(arq, n) { // o nome do arquivo na release = o nome do arquivo enviado
    if (LOCAL) fs.copyFileSync(arq, path.join(LOCAL, n));
    else { const d = path.join(TMP, 'sobe', n); fs.mkdirSync(path.dirname(d), { recursive: true }); fs.copyFileSync(arq, d); gh('release', 'upload', REL, d, '--clobber'); }
    if (!G.lista().includes(n)) nomes.push(n);
  },
  json(n) { return G.tem(n) ? JSON.parse(fs.readFileSync(G.baixa(n), 'utf8')) : null; },
  grava(n, o) { const f = path.join(TMP, 'j-' + n); fs.writeFileSync(f, JSON.stringify(o)); G.sobe(f, n); },
};

function copia(de, para) { fs.cpSync(de, para, { recursive: true }); }
function vjson(meta, base, n, s) { return JSON.stringify(Object.assign({}, meta, { zip: base + 'www-' + n + '.zip', soma: s })) + '\n'; }

function montaSite() {
  fs.rmSync(SITE, { recursive: true, force: true });
  fs.mkdirSync(SITE, { recursive: true });
  const o = G.json('oficial.json'), t = G.json('teste.json');
  if (o) {
    const z = G.baixa('www-' + o.v + '.zip');
    if (soma(z) !== o.soma) throw new Error('o pacote oficial ' + o.v + ' não bate com a soma guardada');
    execFileSync('unzip', ['-q', '-o', z, '-d', SITE]);
    fs.copyFileSync(z, path.join(SITE, 'www-' + o.v + '.zip'));
    fs.writeFileSync(path.join(SITE, 'version.json'), vjson(o.meta, OF, o.v, o.soma));
  } else {
    copia(WWW, SITE); // antes da 1ª promoção: o oficial fica como sempre foi, sem pacote (não troca sozinho)
    for (const f of fs.readdirSync(SITE)) if (/^www-\d+\.zip$/.test(f)) fs.rmSync(path.join(SITE, f));
  }
  if (fs.existsSync(path.join(WWW, 'loja'))) { fs.rmSync(path.join(SITE, 'loja'), { recursive: true, force: true }); copia(path.join(WWW, 'loja'), path.join(SITE, 'loja')); }
  if (t) {
    fs.mkdirSync(path.join(SITE, 'teste'), { recursive: true });
    fs.copyFileSync(G.baixa('www-' + t.v + '.zip'), path.join(SITE, 'teste', 'www-' + t.v + '.zip'));
    fs.writeFileSync(path.join(SITE, 'teste', 'version.json'), vjson(t.meta, TE, t.v, t.soma));
  }
  return { oficial: o ? o.v : 0, teste: t ? t.v : 0 };
}

// o que o Hosting de UM canal serve além do www/ e do APK: o pacote guardado do canal + version.json no endereço dele
function hosting(canal, pasta) {
  const base = HOSTING[canal];
  if (!base || !pasta || !fs.existsSync(path.join(pasta, 'version.json'))) throw new Error('uso: hosting <oficial|teste> <pasta montada pelo hosting-montar.py>');
  for (const f of fs.readdirSync(pasta)) if (/^www-\d+\.zip$/.test(f)) fs.rmSync(path.join(pasta, f));
  const reg = G.json(canal === 'teste' ? 'teste.json' : 'oficial.json');
  if (!reg) { console.log('hosting ' + canal + ': sem pacote guardado (o www como sempre, sem zip/soma)'); return 0; }
  const local = JSON.parse(fs.readFileSync(path.join(pasta, 'version.json'), 'utf8'));
  if (+local.v !== +reg.v) throw new Error('o www/ é a v' + local.v + ' e o pacote guardado do ' + canal + ' é a v' + reg.v + ' (publique o canal primeiro)');
  const z = G.baixa('www-' + reg.v + '.zip');
  if (soma(z) !== reg.soma) throw new Error('o pacote ' + reg.v + ' guardado não bate com a soma');
  fs.copyFileSync(z, path.join(pasta, 'www-' + reg.v + '.zip'));
  fs.writeFileSync(path.join(pasta, 'version.json'), vjson(reg.meta, base, reg.v, reg.soma));
  if (canal === 'teste') {
    const ses = path.join(RAIZ, 'docs', 'status', 'sessoes.json');
    if (fs.existsSync(ses)) fs.copyFileSync(ses, path.join(pasta, 'sessoes.json'));
    execFileSync(process.env.LF_PY || 'python3', [path.join(RAIZ, 'tools', 'esbocos_mesa.py'), '--raiz', RAIZ, '--lista', path.join(RAIZ, 'work', 'esbocos', 'mesa-lista.json'),
      '--saida', path.join(pasta, 'esbocos'), '--base-url', base + 'esbocos/'], { stdio: 'inherit' });
  }
  console.log('hosting ' + canal + ': v' + reg.v + ' · ' + base + 'www-' + reg.v + '.zip');
  return reg.v;
}

function teste() {
  const z = path.join(TMP, 'novo.zip'), p = zipa(WWW, z), nome = 'www-' + p.v + '.zip';
  const ja = G.json('teste-' + p.v + '.json');
  if (ja && ja.soma !== p.soma) console.warn('AVISO: a versão ' + p.v + ' já foi publicada com outro conteúdo; o pacote dela não muda (suba o número da versão para publicar de novo).');
  if (!ja) {
    G.sobe(z, nome);
    const reg = { v: p.v, soma: p.soma, meta: p.meta, quando: new Date().toISOString() };
    G.grava('teste-' + p.v + '.json', reg);
    G.grava('teste.json', reg);
  }
  const r = montaSite();
  console.log('teste: v' + r.teste + ' · oficial: ' + (r.oficial ? 'v' + r.oficial : 'ainda sem promoção'));
}

function promover(n) {
  n = +n;
  const reg = G.json('teste-' + n + '.json');
  if (!n || !reg) throw new Error('a versão ' + n + ' não passou pelo canal de teste (não existe teste-' + n + '.json)');
  const z = G.baixa('www-' + n + '.zip');
  if (soma(z) !== reg.soma) throw new Error('o pacote ' + n + ' guardado não bate com a soma do teste');
  G.grava('oficial.json', Object.assign({}, reg, { promovido: new Date().toISOString() }));
  const r = montaSite();
  console.log('oficial: v' + r.oficial + ' (mesma soma do teste: ' + reg.soma + ')');
}

if (require.main === module) {
  const [cmd, arg] = process.argv.slice(2);
  try {
    if (cmd === 'teste') teste();
    else if (cmd === 'promover') promover(arg);
    else if (cmd === 'site') console.log(JSON.stringify(montaSite()));
    else if (cmd === 'hosting') hosting(arg, process.argv[4]);
    else { console.error('uso: node tools/canal.js teste | promover <versão> | hosting <oficial|teste> <pasta>'); process.exitCode = 2; }
  } catch (e) { console.error('PAROU: ' + e.message); process.exitCode = 1; } finally { fs.rmSync(TMP, { recursive: true, force: true }); }
}
module.exports = { montaSite, teste, promover, hosting, HOSTING };
