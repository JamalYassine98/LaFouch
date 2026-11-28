  // ===== CANAL (28/11, work/ideias/COMO-FAZER-CANAL-DE-TESTE.md · opção A aprovada pelo dono 19:24) =====
  // O app oficial e o "LaFouch Teste" rodam o MESMO pacote (o oficial recebe byte a byte o que foi testado). Quem diz "sou o teste"
  // é a CASCA instalada, não o pacote: o APK de teste abre o app no endereço interno https://lafouch-teste (capacitor.config do
  // build-apk.yml, variante teste); o oficial, em https://localhost. Sem espera e sem rede: o canal já vale no primeiro instante.
  // ÚNICO lugar que sabe "se é teste": daqui saem o endereço da atualização ao vivo (e, nas próximas fatias, a nuvem e a marca).
  var APP_CANAL = location.hostname === 'lafouch-teste' ? 'teste' : 'oficial';
  var CANAL = APP_CANAL === 'teste'
    ? { nome: 'teste', atualiza: 'https://jamalyassine98.github.io/LaFouch/teste/' }
    : { nome: 'oficial', atualiza: 'https://jamalyassine98.github.io/LaFouch/' };
