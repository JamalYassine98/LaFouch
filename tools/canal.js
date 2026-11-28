// CANAL DE TESTE (28/11, work/ideias/COMO-FAZER-CANAL-DE-TESTE.md, opção A do dono): publicar = sempre primeiro no teste;
// o oficial só recebe, com o PUBLICAR do dono, o MESMO pacote (mesma soma) que passou no "LaFouch Teste". Nada é reconstruído.
//   node tools/canal.js teste          → faz o www-<v>.zip, guarda na release "app-zips" e monta o site só com o /teste/ novo
//   node tools/canal.js promover <v>   → o oficial passa a ser o pacote <v> que já está no teste (confere a soma) e monta o site
// O GitHub Pages troca o site INTEIRO a cada publicação; por isso os pacotes ficam guardados na release (imutáveis por versão)
// e o site é montado sempre do mesmo jeito, aqui (um lugar só):
//   raiz   = o pacote oficial aberto + www-<o>.zip + version.json oficial (zip + soma)   [antes da 1ª promoção: o www, sem zip/soma]
//   /loja/ = a loja do repositório (o site da loja segue com o atualizador próprio dela, como antes)
//   /teste/ = www-<t>.zip + version.json do teste (zip + soma)
// Guarda: release "app-zips" do GitHub (gh); para o Argus, LF_GUARDA=<pasta> faz o mesmo numa pasta local.
const fs = require('fs'), path = require('path'), os = require('os'), { execFileSync } = require('child_process');
const { zipa, soma } = require('./pacote');
const RAIZ = path.join(__dirname, '..');
const WWW = process.env.LF_WWW || path.join(RAIZ, 'www');
const SITE = process.env.LF_SITE || path.join(RAIZ, '_site');
const OF = 'https://jamalyassine98.github.io/LaFouch/', TE = OF + 'teste/';
const REL = 'app-zips';
const TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'lf-canal-'));

// --- a guarda dos pacotes (release do GitHub ou pasta local) ---
const LOCAL = process.env.LF_GUARDA;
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
    else { console.error('uso: node tools/canal.js teste | promover <versão>'); process.exitCode = 2; }
  } catch (e) { console.error('PAROU: ' + e.message); process.exitCode = 1; } finally { fs.rmSync(TMP, { recursive: true, force: true }); }
}
module.exports = { montaSite, teste, promover };
