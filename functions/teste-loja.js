// node functions/teste-loja.js
const L = require('./loja');
let ok = 0, falhou = 0;
function t(nome, cond) { if (cond) ok++; else { falhou++; console.log('FALHOU:', nome); } }
function mkDb() {
  const av = {}, ins = {};
  return {
    av, ins,
    pedidosDoEmail: async (e) => e === 'ana@x.com' ? [{ id: 'P1', itens: [{ ref: 'SL2210' }], ent: 'delivery' }, { id: 'P2', itens: [{ ref: 'GR3340' }] }] : [],
    reservaPaga: async (id) => id === 'P1',
    getAval: async (id) => av[id] || null,
    setAval: async (id, o) => { av[id] = o; },
    listaAval: async (ref) => Object.values(av).filter((a) => a.ref === ref),
    setInscricao: async (id, o) => { ins[id] = o; },
  };
}
(async () => {
  const db = mkDb();
  const ana = { uid: 'u1', email: 'ana@x.com', nome: 'ana paula souza', verificado: true };
  t('nome curto', L.nomeCurto('ana paula souza') === 'Ana S.' && L.nomeCurto('') === 'Cliente');
  t('posso: comprou e pagou', (await L.posso(db, ana, 'SL2210')).pode === true);
  t('posso: comprou mas não pagou', (await L.posso(db, ana, 'GR3340')).pode === false);
  t('posso: sem e-mail confirmado', (await L.posso(db, Object.assign({}, ana, { verificado: false }), 'SL2210')).pode === false);
  let e = null; try { await L.avaliar(db, ana, { ref: 'GR3340', nota: 5 }, 1); } catch (x) { e = x; }
  t('avaliar sem compra paga falha', e && e.motivo === 'sem-compra');
  e = null; try { await L.avaliar(db, ana, { ref: 'SL2210', nota: 9 }, 1); } catch (x) { e = x; }
  t('nota inválida', e && e.motivo === 'nota');
  await L.avaliar(db, ana, { ref: 'SL2210', nota: 5, txt: 'Muito lindo <b>igual</b> à foto', cidade: 'CDE' }, 1000);
  const a = db.av['SL2210__u1'];
  t('gravou com nome curto, via e sem html', a && a.nome === 'Ana S.' && a.via === 'delivery' && a.txt.indexOf('<') < 0);
  await L.avaliar(db, ana, { ref: 'SL2210', nota: 4, txt: 'editado' }, 2000);
  t('editar mantém data e uma por pessoa', db.av['SL2210__u1'].ts === 1000 && db.av['SL2210__u1'].nota === 4 && Object.keys(db.av).length === 1);
  db.av['SL2210__u2'] = { ref: 'SL2210', nome: 'Lu F.', nota: 2, txt: 'x', ts: 3000, ok: false };
  const l = await L.lista(db, 'SL2210');
  t('lista só visíveis, com média', l.n === 1 && l.media === 4 && l.itens[0].nome === 'Ana S.' && !('uid' in l.itens[0]));
  db.av['SL2210__u1'].ok = false;
  await L.avaliar(db, ana, { ref: 'SL2210', nota: 5 }, 4000);
  t('oculta pelo dono continua oculta ao editar', db.av['SL2210__u1'].ok === false);
  // a inscrição nas novidades saiu daqui: inscricao.js (S5, teste-inscricao.js)
  e = null; try { await L.lista(db, '../x'); } catch (x) { e = x; }
  t('ref inválida', e && e.motivo === 'ref');

  // ---------- destaque no Início (26a/26c, 30/11) ----------
  {
    const FR = 'Ficou perfeito no rosto, leve e muito bonito, igual à foto do site.'; // 67 letras
    const av = {}, prods = { A1: { n: 1 }, A2: { n: 1 }, ESG: { aviso: 'Esgotado' }, OC: { oculto: true } };
    let fila = Promise.resolve(); // a transação do Firestore é serial: uma por vez, tudo ou nada
    const dd = {
      destaqueT: (fn) => { const r = fila.then(async () => {
        const muda = [];
        const out = await fn({ aval: async (id) => (av[id] ? Object.assign({}, av[id]) : null), peca: async (r) => prods[r] || null,
          destacadas: async () => Object.keys(av).filter((k) => av[k].destaque).map((k) => Object.assign({ id: k }, av[k])), muda: (id, c) => muda.push([id, c]) });
        for (const [id, c] of muda) Object.assign(av[id], c);
        return out;
      }); fila = r.catch(() => {}); return r; },
      destacadas: async () => Object.keys(av).filter((k) => av[k].destaque).map((k) => Object.assign({ id: k }, av[k])),
      peca: async (r) => prods[r] || null,
    };
    const mk = (id, o) => { av[id] = Object.assign({ ref: 'A1', nome: 'Ana S.', cidade: 'CDE', nota: 5, txt: FR, ts: 1, ok: true }, o); };
    const erro = async (b) => { try { await L.destacar(dd, b, 10); return null; } catch (x) { return x; } };
    for (let i = 1; i <= 7; i++) mk('d' + i, {});
    mk('n3', { nota: 3 }); mk('curta', { txt: 'Lindo!' }); mk('longa', { txt: 'x'.repeat(161) }); mk('esg', { ref: 'ESG' }); mk('oc', { ref: 'OC' });
    mk('oculta', { ok: false }); mk('rev', { rev: true }); mk('c40', { txt: 'ã'.repeat(40) }); mk('c160', { txt: 'é'.repeat(160) });
    t('destaque: nota 3 recusa (porque nota)', (await erro({ id: 'n3', liga: true })).extra.porque === 'nota');
    t('destaque: frase curta recusa', (await erro({ id: 'curta', liga: true })).extra.porque === 'frase');
    t('destaque: frase de 161 letras recusa', (await erro({ id: 'longa', liga: true })).extra.porque === 'frase');
    t('destaque: 40 e 160 letras (com acento) passam', L.naoDestaca(av.c40, prods.A1) === '' && L.naoDestaca(av.c160, prods.A1) === '');
    t('destaque: peça esgotada recusa', (await erro({ id: 'esg', liga: true })).extra.porque === 'peca');
    t('destaque: peça oculta recusa', (await erro({ id: 'oc', liga: true })).extra.porque === 'peca');
    t('destaque: avaliação oculta ou em revisão recusa', (await erro({ id: 'oculta', liga: true })).extra.porque === 'oculta' && (await erro({ id: 'rev', liga: true })).extra.porque === 'oculta');
    t('destaque: id que não existe', (await erro({ id: 'nada', liga: true })).motivo === 'nao');
    t('destaque: id inválido', (await erro({ id: '../x', liga: true })).motivo === 'id');
    // TRAVA: no máximo 5, mesmo com 7 pedidos AO MESMO TEMPO
    await Promise.all(['d1', 'd2', 'd3', 'd4', 'd5', 'd6', 'd7'].map((id) => L.destacar(dd, { id, liga: true }, 10).catch(() => null)));
    const nD = () => Object.keys(av).filter((k) => av[k].destaque).length;
    t('TRAVA destaque: 7 ao mesmo tempo → só 5 no Início', nD() === 5);
    const fora = ['d1', 'd2', 'd3', 'd4', 'd5', 'd6', 'd7'].find((k) => !av[k].destaque);
    const cheio = await erro({ id: fora, liga: true });
    t('destaque: a 6ª sem "sai" → cheio, com a lista para o app perguntar', cheio && cheio.motivo === 'cheio' && cheio.extra.destacadas.length === 5);
    const sai = cheio.extra.destacadas[0];
    const tr = await L.destacar(dd, { id: fora, liga: true, sai }, 20);
    t('destaque: a 6ª com "sai" troca na mesma transação', tr.saiu === sai && av[fora].destaque && !av[sai].destaque && nD() === 5);
    t('destaque: "sai" que não está destacado não abre vaga', (await erro({ id: sai, liga: true, sai: 'n3' })).motivo === 'cheio');
    t('destaque: ligar de novo não muda nada', (await L.destacar(dd, { id: fora, liga: true }, 30)).destaque === true && nD() === 5);
    await L.destacar(dd, { id: fora, liga: false }, 40);
    t('destaque: desligar tira do Início', !av[fora].destaque && nD() === 4);
    // o Início lê só as que ainda passam: peça esgotou depois → some sozinha; nunca mostra uid nem e-mail
    const um = Object.keys(av).find((k) => av[k].destaque);
    prods.A2 = { aviso: 'Esgotado' }; av[um].ref = 'A2';
    const pub = await L.destaques(dd);
    t('destaques: peça que esgotou some do Início', pub.itens.length === 3 && !pub.itens.some((x) => x.ref === 'A2'));
    t('destaques: só campos públicos', pub.itens.every((x) => Object.keys(x).sort().join() === 'cidade,nome,nota,ref,ts,txt'));
    t('ocultar tira do Início; mostrar não destaca sozinho', L.visivel(false).destaque === false && L.visivel(false).ok === false && !('destaque' in L.visivel(true)));
  }
  // a cliente reescreve a avaliação destacada → sai do Início (a frase escolhida pelo dono mudou)
  db.av['SL2210__u1'] = Object.assign(db.av['SL2210__u1'], { ok: true, destaque: true, destTs: 5 });
  await L.avaliar(db, ana, { ref: 'SL2210', nota: 5, txt: 'Reescrevi a minha opinião sobre a peça, continua linda.' }, 6000);
  t('destaque: a cliente reescreve → sai do Início', !db.av['SL2210__u1'].destaque);
  console.log('loja: ' + ok + ' testes ok' + (falhou ? ', ' + falhou + ' falharam' : ''));
  process.exit(falhou ? 1 : 0);
})();

// 13/11: opiniões suspeitas não publicam sozinhas
{
  const L = require('./loja');
  const ok = (c, m) => { if (!c) { console.error('FALHOU', m); process.exit(1); } console.log('  ok ', m); };
  ok(L.suspeita('Muy lindos, me encantaron') === '', 'opinião normal publica');
  ok(L.suspeita('compren en www.otra.com') === 'link', 'link vai para revisão');
  ok(L.suspeita('llamame 0983 123 456') === 'telefone', 'telefone vai para revisão');
  ok(L.suspeita('son una estafa') === 'palavrao', 'ofensa vai para revisão');
  ok(L.suspeita('mejor en otra tienda') === 'outra-loja', 'outra loja vai para revisão');
  ok(L.suspeita('me queda perfecto, +2.00') === '', 'grau não conta como telefone');
}
