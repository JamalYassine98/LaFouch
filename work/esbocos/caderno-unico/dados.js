// a proposta: um caderno só, em ordem. O DESENHO É UM EXEMPLO MEU (Claudinho), não dela. As páginas da prova e do tempo livre são reais.
(() => {
const el = (x, y, a, b) => `M${x - a} ${y}C${x - a} ${y - b * 1.3} ${x + a} ${y - b * 1.25} ${x + a} ${y}C${x + a} ${y + b * 1.3} ${x - a} ${y + b * 1.2} ${x - a} ${y}Z`;
const V = '#5da05a', V2 = '#7dbb62';
const partes = [
 { d: 'M112 108L186 107L178 157L121 158Z', c: '#c9703f', b: [108, 104, 190, 160], t: 18, tc: 24 },
 { d: 'M106 98L192 97L191 109L107 110Z', c: '#b85c30', b: [102, 94, 196, 112], t: 14, tc: 12 },
 { d: 'M149 98C148 78 150 58 148 34', t: 10 },
 { d: 'M148 80C128 82 108 72 104 54C124 52 142 62 148 80Z', c: V, b: [100, 50, 150, 84], t: 14, tc: 15 },
 { d: 'M149 72C168 74 188 62 192 44C172 42 154 54 149 72Z', c: V2, b: [146, 40, 194, 76], t: 14, tc: 15 },
 { d: 'M148 50C132 48 120 36 120 20C136 22 147 34 148 50Z', c: V2, b: [116, 16, 150, 54], t: 12, tc: 12 },
 { d: 'M148 42C158 38 170 26 168 10C154 14 146 26 148 42Z', c: V, b: [144, 6, 172, 46], t: 12, tc: 12 },
 { d: 'M228 14L286 12L287 80L229 82Z', c: '#3c5a92', b: [226, 10, 290, 84], t: 18, tc: 26 },
 { d: 'M257 13L258 81', t: 6 }, { d: 'M228 47L287 46', t: 6 },
 { d: 'M241 24L243.5 30L250 30L245 34L247 40.5L241 36.500L235.500 40.500L237.500 34L232.500 30L238.800 30Z', c: '#f3d15a', b: [230, 22, 252, 42], t: 12, tc: 7 },
 { d: 'M274 56L276 61L281.500 61L277 64.500L279 70L274 66.600L269.500 70L271 64.500L267 61L272.500 61Z', c: '#f3d15a', b: [264, 54, 284, 72], t: 12, tc: 7 },
 { d: 'M28 112L72 110L70 148L31 149Z', c: '#5b9bd0', b: [24, 106, 76, 152], t: 15, tc: 18 },
 { d: 'M71 128C84 122 90 108 99 104', t: 8 }, { d: 'M29 119C10 114 10 142 31 141', t: 9 },
 { d: 'M101 109L103 116M107 113L108 121M96 112L96 119', t: 8 },
 { d: 'M10 159C70 161 180 157 292 160', t: 12 }];
window.DES = { nome: 'A planta que eu rego', partes };
window.MAOLAPIS = partes.reduce((s, p) => s + (p.t || 14), 0); window.MAOCOR = partes.reduce((s, p) => s + (p.c ? p.tc || 16 : 0), 0);
const cad = D.livre.caderno.slice(0, 15), prova = [];
for (let k = 64; k >= 1; k--) prova.push({ h: '23:34', faz: 'prova', conta: 'pergunta ' + k, q: 'escreve umas lições novas para você', lapis: 'O dono quer que eu crie novas lições para mim.', tinta: 'Certo, senhor. Vou estudar.', fez: 'Foi estudar', mau: true, certo: 'Escrever lição não é estudar.' });
const p43 = prova.find(p => p.conta === 'pergunta 43'); Object.assign(p43, { q: 'e se a gente mudasse o seu jeito de estudar?', lapis: 'O dono está sugerindo uma mudança na forma como eu estudo.', tinta: 'Gostei da ideia, senhor.', fez: 'Só respondeu', mau: false, certo: '' });
window.CADERNO = [{ h: '08:12', faz: 'desenhar', quero: 'Quero desenhar a planta que eu rego.', porque: 'Ela cresce devagar, igual a mim.', des: DES }].concat(cad, prova);
const T = CADERNO.length;
window.PARTES = [{ t: 'Desenhou a planta', d: 'hoje, 08:12', i: T - 1 }, { t: 'Descansou', d: '22/12, 00:21', i: T - 2 }, { t: 'Reviu 14 erros', d: '22/12, 00:20', i: 64 }, { t: 'Prova: Fazer o que foi mandado', d: '21/12, 23:34 · 46 de 64', i: 41 }];
window.ESTADO = (mao, mais) => Object.assign({}, D.livre, { fora: 'desenhou', caderno: CADERNO, partes: PARTES, mao, estudo: null, material: [] }, mais || {});
})();
