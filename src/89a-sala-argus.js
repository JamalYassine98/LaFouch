  // A SALA DO ARGUS no celular (dono 03/12 14:17, esboço work/esbocos/salas-celular/esboco_sala_argus_final.png; fundamento
  // da casa 03/12 14:12): na Stella o dono VÊ o robô trabalhando — o trabalho é a cena. Uma tela de celular, sem rolar: o nome e os
  // números da rodada, a fila dos trabalhos dele, ele ao vivo, a parede de olhos em carrossel (a tela da vez no meio; amarelo =
  // atenção), o selo por cima do quadro no fim e, ao pé da cena, Pendências ⌄ | Mesa de trabalho › numa faixa azulada.
  // Tocar num olho = a CÂMERA AMPLIADA daquele olho (lugar ›, "‹ Sala do Argus"). PARTE 1: o desenho com dados de verdade — a rodada
  // ao vivo (S.argusRodada) chega da nuvem na parte 2; até lá a sala diz que não há conferência agora, sem nada inventado.
  // A conversa com ele é a parte 3 (quando a S.T.E.L.L.A virar IA). Sem "escuro" nem "1×": o app é só escuro e só letra 1× (dono 14:35).
  // o trabalho que está rodando vai na linha dos números (dono 03/12 17:48: saíram os botões 'Conferir o app · Conferir o site · Caminho
  // app → site' — o pedido de rodada vai pela caixa de mensagens)
  var SA_QUE = { app: 'Conferindo o app', site: 'Conferindo o site', cam: 'Caminho app → site' };
  function saSelo(r) { return !!(r && r.selo && (typeof r.selo === 'object' ? r.selo.dado : r.selo)); }   // o selo vem como { dado, … } (dono 03/12 17:48: 'Selo dado' falso)
  // CADA OLHO É UMA CÂMERA (aprovado 08/12, work/esbocos/reuniao-unica): na conferência a câmera n é o olho n (o navegador do PC); fora
  // dela, o olho trabalha no CÔMODO dele, dentro deste app. O CARTÃO do olho é UM desenho só, o mesmo tamanho nos 5 estados, nesta ordem:
  // NA MESA (o CÔMODO dele ao vivo, com o ponteiro, e a fala; tocar = a visita) · CHAMADO (chamando… + Chamar ›) · NO PC (o que ele faz
  // lá, sem mexer no app) · CONFERINDO (a tela que a câmera confere; amarelo = aviso; tocar = a câmera ampliada) · LIVRE. O mesmo cartão
  // no aro do escritório e na mesa da sala de reunião da Stella (uma grade só).
  // OS OLHOS NÃO TÊM NOME NEM OFÍCIO (dono 28/12 23:22–23:32: tirar os nomes de todos e dar a flexibilidade de até oito): são oito, iguais,
  // e o que se vê em qualquer um — na câmera e ao lado do ponteiro — é "Argus". O de dentro (o 1º) só diz qual câmera é qual: é o mesmo
  // das regras da nuvem e da casa da Stella (casa.OLHOS_TODOS), na mesma ordem.
  var SA_NOMES = [1, 2, 3, 4, 5, 6, 7, 8].map(function (n) { return ['OLHO' + n, 'Argus']; });
  // A LISTA DOS OLHOS EXISTE UMA VEZ NO APP (16/12): as cadeiras da Reunião e quem pode mandar ordens à tela nascem DAQUI (saDaMesa)
  function saDaMesa() { return SA_NOMES.map(function (x) { return x[0]; }); }
  var SA_OLHOS = SA_NOMES.length;
  function saRodada() { return S.argusRodada || null; }   // { que, feitas, total, toques, avisos, seg, olhos: [{ n, tela, estado }], selo }
  function saOlho(n) {
    var r = saRodada(), o = r && r.olhos ? r.olhos.filter(function (x) { return x.n === n; })[0] : null;
    return o || { n: n, tela: '', estado: 'livre' };
  }
  function saNomeOlho(n) { return SA_NOMES[n - 1][1]; }
  function saN(id) { for (var i = 0; i < SA_NOMES.length; i++) if (SA_NOMES[i][0] === id) return i + 1; return 0; }
  // o estado do olho (um lugar só): id = a sessão (ou ARGUS, a cadeira fixa da mesa, que só tem "na mesa")
  function olhoEstado(id) {
    var n = saN(id), p = typeof reuNaMesa === 'function' && reuTeste() ? reuNaMesa().filter(function (x) { return x.id === id; })[0] : null;
    // a tela do cômodo dele (a reunião nova). Um OLHO só é "na mesa" enquanto tem o cômodo (28/12): ele entra na sala no 1º gesto e o
    // cômodo fecha quando o trabalho acaba (a ordem fecha) — o nome dele fica na lista da sala, mas sem cômodo ele não está trabalhando aqui
    if (p && !p.vem && (!n || CMD.por[id])) return { e: 'mesa', p: p, diz: p.tela ? 'em ' + p.tela : 'na mesa' };
    if (p && p.vem) return { e: 'chamado', p: p, diz: 'chamando' };   // chamado e ainda não veio (o olho que está na sala sem cômodo segue adiante: no PC, conferindo ou livre)
    var ob = cmdObraP(id), pc = (S.olhosPC || {})[id];
    if (ob) return { e: 'pc', obra: ob.obra, diz: olhoObraDiz(ob.obra), curto: ob.obra.estado === 'construindo' ? ob.obra.passo + ' de ' + ob.obra.de : 'testando' };   // a obra: a tela se construindo (comodos.js)
    if (pc && pc.faz) return { e: 'pc', diz: 'no PC', faz: pc.faz };
    var o = n ? saOlho(n) : null;
    if (o && o.tela && saVideo(n)) return { e: 'conf', o: o, diz: o.tela, at: o.estado === 'at' || o.estado === 'al' };
    return { e: 'livre', diz: 'livre' };
  }
  function olhoNome(id) { var n = saN(id); return n ? saNomeOlho(n) : id === 'ARGUS' ? 'Argus' : id === 'CLAUDINHO' ? 'Claudinho' : id; }   // as duas cadeiras que não são olho: o Argus e a sessão do Claude
  // o que a obra diz (um lugar só: a câmera, a visita): "construindo Ajustes · passo 2 de 5" → "testando"
  function olhoObraDiz(o) { return o.estado === 'construindo' ? 'construindo ' + o.nome + ' · passo ' + o.passo + ' de ' + o.de : 'testando'; }
  // a linha do andamento da obra (o passo de verdade), no pé da câmera e da visita
  function olhoObraLinha(o) { return '<span class="obLinha" aria-hidden="true"><i style="transform:scaleX(' + (o.estado === 'construindo' ? (o.passo / o.de).toFixed(3) : 1) + ')"></i></span>'; }
  function olhoCartao(id, cls) {
    var c = olhoEstado(id), n = saN(id), nome = olhoNome(id), k = 'saMon olho-' + c.e + (c.obra ? ' obra' : '') + (cls ? ' ' + cls : '') + (c.at ? ' at' : '');
    var curto = c.e === 'livre' || / fila\b/.test(' ' + (cls || '')), dz = curto ? c.curto || '' : c.diz;
    // a etiqueta: para o Argus e o Claudinho, o ponto do estado e o nome. A câmera de um OLHO é só a câmera (dono 29/12 00:41 e 00:49: sem o
    // nome e sem o ponto — o estado de cada um já está nas oito bolinhas embaixo da fila): leva só o que ele faz, quando há o que dizer
    var et = n ? (dz ? '<span class="saEt">' + esc(dz) + '</span>' : '') : '<span class="saEt"><i></i>' + esc(nome + (dz ? ' · ' + dz : '')) + '</span>';
    if (c.obra) return '<button type="button" class="' + k + '" data-act="reuCam" data-id="' + id + '" aria-label="Entrar na obra de ' + esc(nome) + ': ' + esc(c.diz) + '"><span class="saTela"><span class="cmdVaga" data-cmd="' + id + '"></span></span>' + olhoObraLinha(c.obra) + et + '</button>';
    if (c.e === 'chamado') return '<div class="' + k + '" aria-label="' + esc(nome) + ' foi chamado"><span class="saTela"><span class="saLivre">' + ICO_OLHO + '<small>chamando…</small></span>' +
      '<button type="button" class="mini reuChama" data-act="reuChama" data-id="' + id + '">Chamar ›</button></span>' + et + '</div>';
    var tela = c.e === 'mesa' ? '<span class="cmdVaga" data-cmd="' + id + '"></span>' + (REU.fala && REU.fala[id] ? '<span class="reuBal">' + esc(String(REU.fala[id]).replace(/```/g, '')) + '</span>' : '')
      : c.e === 'pc' ? (n && saVideo(n) || '<span class="saLivre">' + ICO_OLHO + '<small>' + esc(c.faz) + '</small></span>')   // no PC, sem mexer no app: a frase do que ele faz (a conferência é o vídeo do PC). Mexendo no app, o estado é "mesa": o cômodo DELE (28/12 — de 21 a 28/12 a câmera mostrava o cômodo do Argus, que não era o trabalho dele)
      : n && saVideo(n) || '<span class="saLivre">' + ICO_OLHO + '</span>';   // só a tela VIVA (o vídeo de verdade); sem ela, livre — a foto guardada da conferência saiu da câmera (dono 16/12 07:55)
    var act = c.e === 'mesa' ? 'data-act="reuCam" data-id="' + id + '" aria-label="Entrar no cômodo de ' + esc(nome) + '"'
      : c.e === 'pc' && !(n && saVideo(n)) ? 'data-act="olhoPC" aria-label="' + esc(nome) + ' no PC: ver na conversa"'
      : n ? 'data-act="saOlho" data-id="' + n + '" aria-label="Ampliar o olho ' + esc(nome) + '"' : 'disabled aria-label="' + esc(nome) + '"';
    return '<button type="button" class="' + k + '" ' + act + '><span class="saTela">' + tela + '</span>' + et + '</button>';
  }
  var ICO_OLHO = '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
  // O CARTÃO QUE SE ADAPTA (o dono 08/12 à tarde; work/esbocos/reuniao-unica/ESBOCO.md "A CONVERSA DE 08/12"): o MESMO cartão do Argus
  // nos dois momentos — nada some, só troca o que é mais importante agora. PARADO (nenhum olho trabalhando): o rosto inteiro dentro do
  // quadro, sem círculo, no MESMO azul-noite da tela (o vídeo já nasce nesse fundo: nenhum retângulo de outra cor). TRABALHANDO: o rosto
  // vai para o canto (abaixo do "‹ Stella", nunca por cima) e as câmeras ocupam o lugar — deslizar para o lado (a 4ª aparece cortada),
  // as que trabalham primeiro, 8 bolinhas com a cor do estado. O AVISO não ganha linha na tela: a câmera fica amarela (tocar = a tela
  // do problema, com a zona e o balão) e ele entra em Pendências como "novo". Pendências é o pé do cartão.
  var SA_ORDEM = { mesa: 0, conf: 1, pc: 2, chamado: 3, livre: 4 };   // quem trabalha vem primeiro
  function saTrabalhando() { return SA_NOMES.filter(function (x) { return olhoEstado(x[0]).e !== 'livre'; }).length; }
  function saLinha(r, roda, nt) {
    if (r && (roda || saSelo(r))) return '<b>' + r.feitas + '</b>/' + r.total + ' telas';
    if (nt) return '<b>' + nt + '</b> ' + (nt === 1 ? 'olho trabalhando' : 'olhos trabalhando');
    var sem = saSemRodada(); return sem === 'nenhuma conferência agora' ? SA_OLHOS + ' olhos livres' : esc(sem);
  }
  // a pílula do estado, ao lado do nome (discreta, na linha dele): o mesmo lugar nos dois momentos
  function saEstado(r, roda, nt) { return r && saSelo(r) ? ['ok', 'Selo dado'] : roda ? ['', 'Conferindo'] : nt ? ['', 'Trabalhando'] : ['', 'Em repouso']; }
  // OS VÍDEOS VOLTAM A ANDAR (dono 12/12 22:16: "a foto dele tá estática sem animação no rosto"): ao ir para o segundo plano o celular
  // pausa todo vídeo e o autoplay não volta sozinho — na volta, um lugar só retoma os vídeos de laço que estão na tela (o rosto do Argus).
  document.addEventListener('visibilitychange', function () {
    if (document.hidden) return;
    Array.prototype.forEach.call(document.querySelectorAll('video[autoplay][loop]'), function (v) { if (v.paused && v.isConnected) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } });
  });
  // AS CENAS DO ROSTO NO ESCRITÓRIO (mapa das cenas do Argus, aprovado 02/12 17:28; o aro aprovado da corrente, work/esbocos/argus-aro-3d):
  // em repouso = calmo · rodada = conferindo (o aro gira) · escreve = Ouvindo → atenção até a resposta (o Virando está REPROVADO — a
  // sombra fica bugada — e só faria sentido na mesa, olhando para o centro: dono 12/12 23:11)
  // · responde = Falando · não conseguiu = Preocupado. As de laço tocam até mudar o estado; as outras tocam uma vez e passam à seguinte.
  var SA_LACO = { calmo: 1, conferindo: 1, atencao: 1 };
  function salaCena(lista) { S.saCena = lista[0] || ''; S.saCenaFila = lista.slice(1); if (S.view === 'argus') renderSalaArgus(); }
  function renderSalaArgus() {
    var el = $('v-argus');
    if (!el || S.view !== 'argus') return;
    var r = saRodada(), pend = itensMesa().argus, roda = r && !saSelo(r) && r.feitas < r.total, nt = saTrabalhando(), novos = r && r.aviso ? 1 : 0;
    var esb = typeof reuEsbocos === 'function' ? reuEsbocos().length : 0;   // os esboços para aprovar também são pendências (12/12 19:55)
    // O RETRATO FICA E AS CÂMERAS SE ABREM EMBAIXO (dono 12/12 22:56: "e se ele abre a tela embaixo em vez de diminuir o retrato? …
    // BEM tecnológico… ele abrindo as câmeras, uma coisa bem futurista"): o Argus nunca encolhe; quando os olhos trabalham, uma PROJEÇÃO
    // nasce do pé do retrato — a linha de luz desce, abre o painel e cada câmera acende como uma tela de holograma, uma depois da outra.
    // (Substitui o rosto no canto e o toque que trocava rosto × retrato, de 12/12 21:20.)
    var livre = !nt && !roda, abre = !livre && S.saProj !== true; S.saProj = !livre;
    var tot = pend.length + novos + esb;
    var ck = S.saCena || (roda ? 'conferindo' : 'calmo'), laco = SA_LACO[ck];
    var est = saEstado(r, roda, nt), rosto = '<video class="saRostoV" data-k="' + ck + '" muted playsinline autoplay preload="auto" poster="img/stella/vida/sala-poster.jpg"' + (laco ? ' loop' : '') + ' src="' + VI('sala', ck) + '"></video>';   // o poster = o quadro neutro em que toda cena começa (dono 13/12 00:55: "o play cinza" do Android enquanto o vídeo novo não toca)
    var cab = '<div class="saCab2"><div class="saTit"><div class="saNome"><h1>Argus</h1><span class="saEst' + (est[0] ? ' ' + est[0] : '') + '">' + est[1] + '</span></div><p class="saNums">' + saLinha(r, roda, nt) + '</p></div></div>';
    var meio = '<div class="saQuadro">' + rosto + '</div>' + (livre ? '' : '<div class="saProj' + (abre && !REDUCED ? ' abre' : '') + '"><i class="saFeixe" aria-hidden="true"></i>' +
      (roda ? '<div class="saBar"><i style="width:' + Math.round(100 * r.feitas / Math.max(1, r.total)) + '%"></i></div>' : '') +
      '<div class="saFila">' + SA_NOMES.map(function (x) { return x[0]; }).sort(function (a, b) { return SA_ORDEM[olhoEstado(a).e] - SA_ORDEM[olhoEstado(b).e]; })
        .map(function (id, i) { return olhoCartao(id, 'fila').replace('class="saMon', 'style="--i:' + i + '" class="saMon'); }).join('') + '</div>' +
      '<div class="saPts">' + SA_NOMES.map(function (x) { var c = olhoEstado(x[0]); return '<i class="' + c.e + (c.at ? ' at' : '') + '"></i>'; }).join('') + '</div></div>');
    var pe = '<button type="button" class="saPend" data-act="view" data-id="argpend"><span>Pendências' + (tot ? ' · ' + tot : '') +
      '<small>' + (tot ? [novos ? '<b>' + novos + ' novo</b>' : '', esb ? esb + (esb === 1 ? ' esboço' : ' esboços') : '', pend.length ? pend.length + (pend.length === 1 ? ' coisa' : ' coisas') : ''].filter(Boolean).join(' · ') : 'nada agora') + '</small></span><i aria-hidden="true">›</i></button>';
    var h = '<section class="saB' + (livre ? ' parado' : '') + '">' + cab + meio + pe + '</section>';
    // O CARTÃO VIVO (dono 12/12 20:25: "a foto do Argus fica bugando" e "se eu arrastar as câmeras, ficam puxando pro início"): o cartão
    // era refeito inteiro a cada volta — o vídeo do rosto nascia de novo (o Android mostra o ▶ antes de tocar) e a fila voltava ao começo.
    // Igual = nada muda; diferente = troca, mas o rosto que já toca e o ponto da fila onde o dono deixou passam para o cartão novo.
    if (el._h === h && el.firstChild) return;
    var v = el.querySelector('.saRostoV'), x = (el.querySelector('.saFila') || {}).scrollLeft || 0;
    el.innerHTML = h; el._h = h; saVsLiga(el);
    var nv = el.querySelector('.saRostoV'); if (v && nv && v.dataset.k === nv.dataset.k) nv.replaceWith(v); else v = null;   // a mesma cena segue tocando; cena nova = vídeo novo
    if (nv && !SA_LACO[nv.dataset.k]) nv.onended = function () { S.saCena = (S.saCenaFila || []).shift() || ''; if (S.view === 'argus') renderSalaArgus(); };
    var f = el.querySelector('.saFila'); if (f && x) f.scrollLeft = x;
  }
  // PENDÊNCIAS (lugar ›, "‹ Argus"; dono 08/12: "a aba de pendências ter tela própria"): o que falta com o Argus. Os AVISOS entram
  // sozinhos como NOVOS (nenhuma linha de aviso no escritório) e não se perdem: tocar = as fotos do aviso, agora × aprovado. Sem o "+":
  // a pendência nasce falando com o Argus. (Iniciar o laboratório / Aplicar no oficial = a parte seguinte, o esboço dela.)
  function renderArgPend() {
    var el = $('v-argpend');
    if (!el || S.view !== 'argpend') return;
    var r = saRodada(), av = r && r.aviso, pend = itensMesa().argus, esb = typeof reuEsbocos === 'function' ? reuEsbocos() : [];
    var h = '<div class="top"><div><h1>Pendências</h1><p class="saNums">o que falta com o Argus · ' + (esb.length ? 'esboços para aprovar e avisos' : 'fale com ele para mostrar um problema') + '</p></div></div>';
    if (av) h += '<section class="nvLista"><div class="saGr">Novos · 1</div><button type="button" class="nvL ntL" data-act="saFotos" data-id="0"><span class="nvIc"><i class="ntPt" style="background:var(--warn)"></i></span>' +
      '<span class="nvTx"><b>' + esc(av.texto || '') + '</b><small>' + esc(saNomeOlho(av.olho || 1)) + ' achou · agora × aprovado</small></span><i aria-hidden="true">›</i></button></section>';
    if (esb.length) h += '<section class="nvLista"><div class="saGr">Esboços para aprovar · ' + esb.length + '</div>' + esb.map(reuEsbocoLinha).join('') + '</section>';
    if (pend.length) h += '<section class="nvLista">' + (av || esb.length ? '<div class="saGr">Para o senhor · ' + pend.length + '</div>' : '') + pend.map(linhaAv).join('') + '</section>';
    if (!av && !pend.length && !esb.length) h += lfVazioHtml(ICO_OLHO.replace(/<svg[^>]*>|<\/svg>/g, ''), 'Nada pendente', 'O que o Argus achar entra aqui sozinho; para mostrar um problema, fale com ele.');
    el.innerHTML = h;
  }
  // a câmera ampliada: o MESMO olho, com a lista real do que ele conferiu e do que falta (parte 2 traz a tela ao vivo e os avisos)
  function renderArgCam() {
    var el = $('v-argcam');
    if (!el || S.view !== 'argcam') return;
    var o = saOlho(S.saVez || 1), r = saRodada(), feitos = (o.feitos || []), fila = (o.fila || []);
    var c = olhoEstado(SA_NOMES[o.n - 1][0]);   // o mesmo estado do cartão (um lugar só): conferindo = com a tela viva; no PC = o que faz lá
    var h = '<div class="top saCab"><div><h1>' + saNomeOlho(o.n) + '</h1></div><span class="saNums">' + (c.e === 'conf' ? (c.at ? 'parado' : 'conferindo') + ' · <b>' + esc(o.tela) + '</b>' : c.e === 'pc' ? esc(c.faz || c.diz) : 'livre') + '</span></div>' +
      '<div class="saCam' + (c.at ? ' at' : '') + '"><span class="saTela">' + (saVideo(o.n) || '<span class="saLivre">' + ICO_OLHO + '<small>nenhuma tela agora</small></span>') + '</span></div>';
    var av = r && r.aviso && r.aviso.olho === o.n ? r.aviso : null;
    if (av) h += '<section class="saAv"><small>' + esc(saNomeOlho(o.n)) + ' achou</small><p>' + esc(av.texto || '') + '</p></section>';
    if (av) {} else if (feitos.length || fila.length) {
      h += '<section class="saLst">' + feitos.map(function (f) { return '<div class="' + (f.res === 'falha' ? 'mau' : 'ok') + '"><span>' + esc(f.tela) + '</span><span>' + (f.res === 'falha' ? 'aviso' : 'conferida ✓') + '</span></div>'; }).join('') +
        (c.e === 'conf' ? '<div class="ag"><span>' + esc(o.tela) + '</span><span>conferindo</span></div>' : '') +
        fila.map(function (t) { return '<div><span>' + esc(t) + '</span><span>na fila</span></div>'; }).join('') + '</section>';
    } else h += '<div class="note n-ok">' + (r ? 'nada para este olho nesta rodada' : saSemRodada()) + '</div>';
    if (el._h === h && el.firstChild) return;   // igual = nada muda (o vídeo que já toca não nasce de novo — o mesmo do cartão vivo)
    el.innerHTML = h; el._h = h; saVsLiga(el);
  }
  // FOTOS DO AVISO (lugar ›, "‹ Olho N"): Uma de cada vez (desliza) | Comparar arrastando (a linha mostra agora × aprovado)
  function renderArgFotos() {
    var el = $('v-argfotos');
    if (!el || S.view !== 'argfotos') return;
    var r = saRodada(), av = r && r.aviso, k = S.saFt === 'cmp' ? 'cmp' : 'um', i = S.saFi ? 1 : 0;
    if (!av) { el.innerHTML = '<div class="top"><div><h1>Fotos do aviso</h1></div></div><div class="note n-ok">o aviso já foi resolvido</div>'; return; }
    // a zona no lugar exato DE CADA FOTO (dono 15/12 01:34: a caixa fora do lugar — uma zona só, medida no retrato, desenhada na de agora):
    // o PC manda a da foto de agora (zona) e a do retrato (zona_aprovado); cada foto leva a dela
    var A = saUrl(av.fotos.agora), B = saUrl(av.fotos.aprovado), zz = function (q) { return q ? '<span class="saZona" style="top:' + q.t + '%;height:' + q.h + '%;left:' + q.l + '%;right:' + q.r + '%"></span>' : ''; }, z = zz(av.zona), zb = zz(av.zona_aprovado);
    var h = '<div class="top"><div><h1>Fotos do aviso</h1></div></div><div class="ctLados" role="tablist">' + [['um', 'Uma de cada vez'], ['cmp', 'Comparar arrastando']].map(function (x) {
      return '<button type="button" class="seg' + (k === x[0] ? ' on' : '') + '" role="tab" aria-selected="' + (k === x[0]) + '" data-act="saFt" data-id="' + x[0] + '">' + x[1] + '</button>'; }).join('') + '</div>';
    if (k === 'um') h += '<div class="saVf" data-act="saFi" data-id="' + (1 - i) + '"><span class="saIn"><img alt="" src="' + (i ? B : A) + '">' + (i ? zb : z) + '</span><span class="saEt2' + (i ? ' ok' : '') + '">' + (i ? 'Aprovado' : 'Agora') + '</span></div>' +
      '<div class="saPts"><i class="' + (i ? '' : 'on') + '"></i><i class="' + (i ? 'on' : '') + '"></i></div>';
    else h += '<div class="saVf saCmp" style="--x:' + (S.saFx || 60) + '%"><span class="saIn"><img alt="" src="' + A + '">' + z + '<span class="saCima"><img alt="" src="' + B + '">' + zb + '</span></span><span class="saDv"><b>‹ ›</b></span><span class="saEt2">Agora | Aprovado</span></div>';
    el.innerHTML = h;
    var c = el.querySelector('.saCmp');
    if (c) c.onpointerdown = function (e) {   // arrastar a linha: à esquerda a foto de agora, à direita o retrato aprovado
      var move = function (ev) { var b = c.getBoundingClientRect(); S.saFx = Math.max(0, Math.min(100, Math.round(100 * (ev.clientX - b.left) / b.width))); c.style.setProperty('--x', S.saFx + '%'); };
      c.setPointerCapture(e.pointerId); move(e); c.onpointermove = move; c.onpointerup = function () { c.onpointermove = null; };
    };
  }
