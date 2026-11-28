  // ===== CANAL (28/11, work/ideias/COMO-FAZER-CANAL-DE-TESTE.md): o app oficial e o "LaFouch Teste" são o MESMO código. =====
  // O canal vem do BUILD, nunca de uma escolha dentro do app: `node build.js` = oficial; `LF_CANAL=teste node build.js` = teste.
  // ÚNICO lugar que sabe "se é teste": daqui saem o endereço da atualização ao vivo (e, nas próximas fatias, a nuvem e a marca).
  var APP_CANAL = '__APP_CANAL__';
  var CANAL = APP_CANAL === 'teste'
    ? { nome: 'teste', atualiza: 'https://jamalyassine98.github.io/LaFouch/teste/' }
    : { nome: 'oficial', atualiza: 'https://jamalyassine98.github.io/LaFouch/' };
