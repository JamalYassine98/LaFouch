  // ===== CANAL (28/11, work/ideias/COMO-FAZER-CANAL-DE-TESTE.md · opção A aprovada pelo dono 19:24) =====
  // O app oficial e o "LaFouch Teste" rodam o MESMO pacote (o oficial recebe byte a byte o que foi testado). Quem diz "sou o teste"
  // é a CASCA instalada, não o pacote: o APK de teste abre o app no endereço interno https://lafouch-teste (capacitor.config do
  // build-apk.yml, variante teste); o oficial, em https://localhost. Sem espera e sem rede: o canal já vale no primeiro instante.
  // ÚNICO lugar que sabe "se é teste": daqui saem o endereço da atualização ao vivo (e, nas próximas fatias, a nuvem e a marca).
  var APP_CANAL = location.hostname === 'lafouch-teste' ? 'teste' : 'oficial';
  //   atualiza = o endereço do canal no Firebase Hosting (08/12, docs/PLANO-HOSPEDAGEM-20-11.md): dele vêm a atualização ao vivo
  //   (version.json + www-<v>.zip), o APK (apk/ultimo.json + o arquivo), a loja, as sessões e os esboços — UM endereço por canal, só aqui
  //   (o tools/canal.js lê este mesmo endereço para montar o Hosting) · apk = o começo do nome do APK do canal (LaFouch-<n>.apk / LaFouch-Teste-<n>.apk)
  //   marca = a faixa fina "TESTE · vNNN" no topo, só no app de teste (para nunca confundir os dois apps)
  //   nuvem = o projeto do Firebase (o teste nunca fala com a loja real) · sincroniza = sincronizar sempre (a nuvem de teste não tem
  //   dado de cliente) · diagnostico = para onde o GRAVADOR DE BORDO (src/nucleo/relatorio.js) manda o erro grave: a nuvem de TESTE nos
  //   dois canais (dono 06/12 00:20 — o oficial também; nunca a nuvem da loja)
  //   aoVivo = o teste ao vivo com o Claude (src/nucleo/teste-ao-vivo.js, Fila 123), só no teste
  // A nuvem de teste também vale quando o endereço tem #projteste (lido uma vez na abertura): é o que os testes da sincronização
  // (tests/sync-*.py) usam no navegador — sem trocar o canal da atualização nem a faixa.
  var NUVEM_LOJA = { p: 'lafouch-2f6bd', k: 'AIzaSyAW-54tS1A_VL2EC9OJWFsw1EtboptpEvc' };
  var NUVEM_TESTE = { p: 'lafouch-teste', k: 'AIzaSyDifvgzljzelUrabP903Z0F1m9m6snC_kU' };
  var CANAL_NUVEM_TESTE = APP_CANAL === 'teste' || /projteste/.test(location.hash);
  var CANAL = APP_CANAL === 'teste'
    ? { nome: 'teste', atualiza: 'https://lafouch-teste.web.app/', apk: 'LaFouch-Teste-', marca: true, aoVivo: true }
    : { nome: 'oficial', atualiza: 'https://lafouch-2f6bd.web.app/', apk: 'LaFouch-', marca: false, aoVivo: false };
  CANAL.nuvem = CANAL_NUVEM_TESTE ? NUVEM_TESTE : NUVEM_LOJA;
  CANAL.nuvem.balde = CANAL.nuvem.p + '.firebasestorage.app'; // o Storage do projeto que o canal escolheu (Sala do Argus e foto do Teste ao vivo)
  CANAL.diagnostico = { p: NUVEM_TESTE.p, k: NUVEM_TESTE.k, canal: CANAL.nome };   // e como o pacote diz de qual app veio
  CANAL.sincroniza = CANAL_NUVEM_TESTE;
  // O CÔMODO (Fila 144, a reunião nova; src/nucleo/comodos.js): o mesmo app aberto ESCONDIDO dentro do app do dono, um por sessão da
  // mesa (?comodo=SESSÃO, só quando quem o abriu é o app do dono). Único lugar que sabe "sou um cômodo": com a faixa do canal (v676, a
  // réplica igual à tela do dono, 09/12 18:35 — o texto dela é o da casa: teste-ao-vivo.js, tvFaixa), sem mesa, sem
  // conversa e sem nuvem; lê a casa (os mesmos dados, a mesma tela) e nunca guarda nem sincroniza (salvarAgora/saveSoon, syncCiclo).
  CANAL.comodo = (function () { try { var m = /[?&]comodo=([A-Z]+[1-8]?)/.exec(location.search); return m && window.parent !== window && window.parent.__lfComodos ? m[1] : ''; } catch (e) { return ''; } })();
  if (CANAL.comodo) CANAL.aoVivo = false;
  // A GAVETA DO APARELHO É DO DONO (21/12 22:40: o corpo do Argus tocou no "Modo cliente" do cômodo dele, o ajuste ficou no localStorage —
  // que é um só para os dois — e o app do dono abriu no modo loja): o cômodo LÊ os ajustes do aparelho, mas o que ele liga, desliga ou apaga
  // fica só com ele, na memória, e some com ele. Um lugar só, antes de o resto do app rodar: vale para todo ajuste, os de hoje e os novos.
  // (os DADOS da loja não passam por aqui: vão à casa pela ordem — src/nucleo/comodos.js, cmdOrdem)
  if (CANAL.comodo) (function () {
    var meu = {}, P = Storage.prototype, le = P.getItem, poe = P.setItem, tira = P.removeItem, limpa = P.clear, tudo = false, daCasa = function (s) { try { return s === window.localStorage; } catch (e) { return false; } };
    P.getItem = function (k) { k = String(k); return !daCasa(this) ? le.call(this, k) : k in meu ? meu[k] : tudo ? null : le.call(this, k); };
    P.setItem = function (k, v) { if (daCasa(this)) meu[String(k)] = String(v); else poe.call(this, k, v); };
    P.removeItem = function (k) { if (daCasa(this)) meu[String(k)] = null; else tira.call(this, k); };
    P.clear = function () { if (daCasa(this)) { meu = {}; tudo = true; } else limpa.call(this); };
  })();
  if (CANAL.marca) {
    var canalFaixa = function () {
      if (document.getElementById('canalFaixa')) return;
      var f = document.createElement('div');
      f.id = 'canalFaixa';
      f.setAttribute('aria-hidden', 'true');
      f.textContent = 'TESTE · v' + APP_BUILD;
      document.body.appendChild(f);
    };
    // o núcleo roda antes do resto do app (o número da versão ainda não existe): a faixa entra quando a página termina de carregar
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', canalFaixa); else setTimeout(canalFaixa, 0);
  }
