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

## Andamento (15/12)
- **APROVADO 15:21** ("Aprovado pode implemetar") → v724 no ramo app/atualiza-ao-vivo. **Provado no celular do dono** (foto dele 15:35: os botões "Chamar … à minha tela"; "aparece normal").
- **v725 (por dentro)**: as ordens cumpridas fazem parte da mesa guardada — ao reiniciar (a atualização) o app refazia todas as ordens da sala. **Provado no celular** (foto 15:50: "TESTE · v725 · TRAÇO NA SUA TELA", ordens respondidas depois do reinício).
- **A sala sem a hora parada** (dono 15:17): main 430fb6df3 — functions/sala.js DURA = 30 dias (só a esquecida), regras DIAS_PARADA, testes da nuvem ok. Regras do teste pedidas ao PC; **as funções do teste esperam o dono** (publicar-nuvem · functions · teste · main — o PC não tem essa permissão).
- **Dono 15:51 (mesa):** "Traços, te dou autorização para apertar o botão de atualização" · "Vou dirigir agora e ficarei 2 horas indisponível".

## A ronda viva em segundo plano — o que o estudo achou (falta esboço e o sim do dono)
- A ronda é `setInterval(tvRonda, 2000)` na página (teste-ao-vivo.js `tvAnda`): com o app fora da frente ou a tela apagada o Android pausa a página e o relógio para. Nenhuma linha do app fecha a mesa.
- A parte Android (android-extra/) já tem UM serviço em primeiro plano, o `LfTelaServico` (a gravação da tela, ordem `olhar`), mas nada que mantenha a página acordada.
- Para a mesa seguir com o app em segundo plano é preciso mexer no Android: um serviço "mesa aberta" (aviso fixo no celular enquanto o teste está ligado, que some com "Parar o teste") e a página sem pausar enquanto ele vive. Isso é **APK novo** (o dono instala) — não vai pela atualização ao vivo.

## Falta
1. O dono rodar a publicação das funções do teste.  2. A chave do Claudinho (gerar chave nova + a impressão em functions/mesa.js + o Cofre) — pedir o sim dele em palavras.  3. O esboço do serviço Android acima.  4. A trava de perigo nas ordens da tela do dono (um lugar só: motor/js/base.js).

