// Pacote da atualização ao vivo (26/11, work/esboco/atualiza/COMO-FAZER-ATUALIZA-AO-VIVO.md).
// Um lugar só para FAZER o pacote: a pasta www inteira vira um zip (index.html na raiz) e sai a soma sha256.
// Quem publica é o tools/canal.js (canal de teste, 28/11): o mesmo pacote vai primeiro para /teste/ e, com o PUBLICAR do dono,
// para o oficial — byte a byte o mesmo arquivo.
// Uso:  node tools/pacote.js <destino.zip>   (www = LF_WWW ou ./www)
const fs = require('fs'), path = require('path'), crypto = require('crypto'), { execFileSync } = require('child_process');

function soma(f) { return crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex'); }
function zipa(www, destino) {
  const v = JSON.parse(fs.readFileSync(path.join(www, 'version.json'), 'utf8'));
  if (v.zip || v.soma) throw new Error('o version.json do www não pode ter zip/soma (o pacote não contém a própria soma)');
  fs.rmSync(destino, { force: true });
  execFileSync('zip', ['-r', '-X', '-q', path.resolve(destino), '.', '-x', 'www-*.zip'], { cwd: www });
  return { v: +v.v, soma: soma(destino), tam: fs.statSync(destino).size, meta: v };
}

if (require.main === module) {
  const www = process.env.LF_WWW || path.join(__dirname, '..', 'www');
  const r = zipa(www, process.argv[2] || 'www.zip');
  console.log('pacote v' + r.v + ' · ' + (r.tam / 1048576).toFixed(1) + ' MB · sha256 ' + r.soma);
}
module.exports = { zipa, soma };
