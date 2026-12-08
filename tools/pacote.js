// Pacote da atualização ao vivo (26/11, work/esboco/atualiza/COMO-FAZER-ATUALIZA-AO-VIVO.md).
// Um lugar só para FAZER o pacote: a pasta www inteira vira um zip (index.html na raiz) e sai a soma sha256.
// Quem publica é o tools/canal.js (canal de teste, 28/11): o mesmo pacote vai primeiro para /teste/ e, com o PUBLICAR do dono,
// para o oficial — byte a byte o mesmo arquivo.
// Uso:  node tools/pacote.js <destino.zip>   (www = LF_WWW ou ./www)
// O zip é feito aqui mesmo, em Node (08/12: sem depender do programa "zip", que o PC do dono não tem): arquivos em ordem,
// data fixa — a mesma pasta dá sempre o MESMO pacote (mesma soma), em qualquer máquina.
const fs = require('fs'), path = require('path'), crypto = require('crypto'), zlib = require('zlib');

function soma(f) { return crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex'); }
const CRC = (() => { const t = new Int32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c; } return t; })();
function crc32(b) { let c = -1; for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 255] ^ (c >>> 8); return (c ^ -1) >>> 0; }
function lista(raiz, sub = '') {
  return fs.readdirSync(path.join(raiz, sub), { withFileTypes: true }).sort((x, y) => (x.name < y.name ? -1 : x.name > y.name ? 1 : 0))
    .flatMap(e => { const r = sub ? sub + '/' + e.name : e.name; return e.isDirectory() ? lista(raiz, r) : e.isFile() && !/^www-\d+\.zip$/.test(r) ? [r] : []; });
}
function zipa(www, destino) {
  const v = JSON.parse(fs.readFileSync(path.join(www, 'version.json'), 'utf8'));
  if (v.zip || v.soma) throw new Error('o version.json do www não pode ter zip/soma (o pacote não contém a própria soma)');
  const DATA = 0x0021, HORA = 0; // 01/01/1980 00:00 — data fixa
  const partes = [], centro = []; let pos = 0;
  for (const nome of lista(www)) {
    const dado = fs.readFileSync(path.join(www, nome)), apertado = zlib.deflateRawSync(dado, { level: 9 }), n = Buffer.from(nome, 'utf8');
    const usa = apertado.length < dado.length, corpo = usa ? apertado : dado, crc = crc32(dado);
    const h = Buffer.alloc(30); h.writeUInt32LE(0x04034b50, 0); h.writeUInt16LE(20, 4); h.writeUInt16LE(0x0800, 6); h.writeUInt16LE(usa ? 8 : 0, 8);
    h.writeUInt16LE(HORA, 10); h.writeUInt16LE(DATA, 12); h.writeUInt32LE(crc, 14); h.writeUInt32LE(corpo.length, 18); h.writeUInt32LE(dado.length, 22); h.writeUInt16LE(n.length, 26);
    const c = Buffer.alloc(46); c.writeUInt32LE(0x02014b50, 0); c.writeUInt16LE(20, 4); c.writeUInt16LE(20, 6); c.writeUInt16LE(0x0800, 8); c.writeUInt16LE(usa ? 8 : 0, 10);
    c.writeUInt16LE(HORA, 12); c.writeUInt16LE(DATA, 14); c.writeUInt32LE(crc, 16); c.writeUInt32LE(corpo.length, 20); c.writeUInt32LE(dado.length, 24); c.writeUInt16LE(n.length, 28); c.writeUInt32LE(pos, 42);
    partes.push(h, n, corpo); centro.push(c, n); pos += 30 + n.length + corpo.length;
  }
  const tc = centro.reduce((s, b) => s + b.length, 0), fim = Buffer.alloc(22);
  fim.writeUInt32LE(0x06054b50, 0); fim.writeUInt16LE(centro.length / 2, 8); fim.writeUInt16LE(centro.length / 2, 10); fim.writeUInt32LE(tc, 12); fim.writeUInt32LE(pos, 16);
  fs.mkdirSync(path.dirname(path.resolve(destino)), { recursive: true });
  fs.writeFileSync(destino, Buffer.concat([...partes, ...centro, fim]));
  return { v: +v.v, soma: soma(destino), tam: fs.statSync(destino).size, meta: v };
}

if (require.main === module) {
  const www = process.env.LF_WWW || path.join(__dirname, '..', 'www');
  const r = zipa(www, process.argv[2] || 'www.zip');
  console.log('pacote v' + r.v + ' · ' + (r.tam / 1048576).toFixed(1) + ' MB · sha256 ' + r.soma);
}
module.exports = { zipa, soma };
