# A mesa sem limites — o dono chama o Claudinho pela janela Mesa (dono 15/12 15:08–15:18)

**As palavras do dono:** "temos duas enormes limitações - esse sistema de chamar você e depois eu tenho que chamar de novo aqui, além disso você não consegue entrar e sair livremente, e se o app estiver em segundo plano, a mesa fecha" · "Tirar todas as limitações assim você pode testar de forma ilimitada" · "eu te chamo ali mesmo, você renomeia como Claudinho, e eu te chamo ali, tudo é teste, então você tira a limitação de que se o app fica em segundo plano você continua na mesa, se eu quiser parar o teste tudo que eu preciso fazer é apertar o botão parar teste" · "Tira o limite de 1 hora" · "Te dou autorização como esboço e nuvem e app".

**Hoje (lido no código, app v723 — ramo app/atualiza-ao-vivo, commit em base.txt):**
- o pedido da tela só nasce quando a SESSÃO manda `puxa`; o dono não tem botão; o sim "vale para UMA vez" (tvVezPassa apaga).
- a faixa escreve o código da sessão (`TV_VEZ.de`), não o nome: "ESBOCO NA SUA TELA".
- o ponteiro nasce no meio, pisca 0,24 s e parado fica a 50% (dono 04/12).
- nenhuma linha fecha a mesa em segundo plano: a ronda é um relógio da tela (setInterval 2 s) que o Android congela; a sala na nuvem fecha depois de 1 h parada (functions/sala.js DURA; a mesma conta nas regras).

**Proposta (montável: mudanca.patch, só src/nucleo/teste-ao-vivo.js; foto: hoje-x-proposta.png):**
1. A janela Mesa lista quem está na mesa, cada um com "Chamar <nome> à minha tela". O toque É o sim: a sessão entra na hora, a janela sai da frente, o olho nasce no meio aceso 2 s e a faixa diz o nome.
2. O sim vale o teste inteiro: só o dono o tira ("Tirar da minha tela" ou "Parar o teste").
3. A faixa diz o nome que se vê (Claudinho, Traço…), não o código.

**Conferido no simulador (filtro, não é a prova):** os botões aparecem, chamar põe o Claudinho na tela e fecha a janela, tirar devolve o botão de chamar, nenhum erro da página. A prova é no celular do dono.

**Falta neste pacote (ainda em estudo):** a sala sem a hora parada (nuvem: função + regras) · a chave do Claudinho · a ronda viva em segundo plano (parte Android) · a trava de perigo nas ordens da tela do dono (um lugar só: motor/js/base.js).
