// AS LINHAS DO CIRCUITO ÚNICO (quadro.py): recebe as caixas já no lugar e as ligações, e devolve o caminho de cada linha, em ângulo reto, sem passar por
// dentro de caixa nenhuma e sem uma linha em cima da outra (libavoid, o roteador de diagramas). Uso: LIBAVOID=<pasta do libavoid-js> node rotas.mjs < dados > caminhos
import { pathToFileURL } from 'url';
const { AvoidLib } = await import(pathToFileURL((process.env.LIBAVOID || '/tmp/rotas/node_modules/libavoid-js') + '/dist/index-node.mjs'));
let t = ''; for await (const p of process.stdin) t += p;
const { caixas, ligacoes } = JSON.parse(t);
await AvoidLib.load(); const A = AvoidLib.getInstance(), P = A.RoutingParameter, O = A.RoutingOption, D = A.ConnDirFlag;
const r = new A.Router(A.RouterFlag.OrthogonalRouting);
r.setRoutingParameter(P.shapeBufferDistance, 16); r.setRoutingParameter(P.idealNudgingDistance, 12); r.setRoutingParameter(P.segmentPenalty, 60);
r.setRoutingParameter(P.crossingPenalty, 30); r.setRoutingParameter(P.fixedSharedPathPenalty, 200); r.setRoutingParameter(P.reverseDirectionPenalty, 80);
for (const o of ['nudgeOrthogonalSegmentsConnectedToShapes', 'nudgeOrthogonalTouchingColinearSegments', 'performUnifyingNudgingPreprocessingStep', 'nudgeSharedPathsWithCommonEndPoint', 'penaliseOrthogonalSharedPathsAtConnEnds']) if (O[o] !== undefined) r.setRoutingOption(O[o], true);
const S = {};
for (const c of caixas) {
  const s = S[c.id] = r.addShape({ x: c.x, y: c.y, width: c.w, height: c.h }), lados = c.lados || 'NSLO';
  const poe = (x, y, d) => s.addPin({ classId: 1, x, y, directions: d });
  const divide = (n) => Array.from({ length: n }, (_, i) => (i + 1) / (n + 1));
  if (c.losango) {   // uma decisão liga pelas quatro pontas (cortadas, para caber mais de uma linha em cada uma)
    for (const d of [-20, 0, 20]) { s.addPin({ classId: 1, x: .5 + d / c.w, y: 0, directions: D.ConnDirUp }); s.addPin({ classId: 1, x: .5 + d / c.w, y: 1, directions: D.ConnDirDown }); }
    for (const d of [-11, 0, 11]) { s.addPin({ classId: 1, x: 0, y: .5 + d / c.h, directions: D.ConnDirLeft }); s.addPin({ classId: 1, x: 1, y: .5 + d / c.h, directions: D.ConnDirRight }); }
    continue;
  }
  const nx = Math.max(3, Math.floor(c.w / 24) - 1), ny = Math.max(2, Math.floor(c.h / 18) - 1);
  if (lados.includes('N')) divide(nx).forEach(f => poe(f, 0, D.ConnDirUp));
  if (lados.includes('S')) divide(nx).forEach(f => poe(f, 1, D.ConnDirDown));
  if (lados.includes('O')) divide(ny).forEach(f => poe(0, f, D.ConnDirLeft));
  if (lados.includes('L')) divide(ny).forEach(f => poe(1, f, D.ConnDirRight));
}
const C = ligacoes.map(l => r.addConnector({ shape: S[l.de], pin: 1 }, { shape: S[l.para], pin: 1 }));
r.processTransaction();
process.stdout.write(JSON.stringify(C.map(c => c.displayRoute().map(p => [Math.round(p.x * 10) / 10, Math.round(p.y * 10) / 10]))));
r.delete();
