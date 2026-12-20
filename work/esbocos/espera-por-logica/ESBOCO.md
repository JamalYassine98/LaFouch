# ESBOÇO — a espera do pedido ao PC: por LÓGICA, uma função só (dono 20/12)
O dono: "todas as 3 têm um defeito grave" · "é por tempo e não por lógica". Estado: **esboço pronto — esperando o dono**. Nada foi mexido.
É conserto por dentro (nenhuma tela muda de desenho; só QUANDO cada aviso aparece).

## O que o código tem hoje (estudado em 20/12, app v751 e main 5c6be3656)
| Espera (src/nucleo/chat-unico.js) | Como sabe que mudou | Como desiste | "PC desligado" |
|---|---|---|---|
| 1. conversa com robô (`chatOuveRobo`) | **pelo sinal** ao vivo (`chatVivo`: escuta `conversas`) — feito em 15/12, a pedido do dono ("Pq cada tanto tempo e não somente quando recebe a mensagem?") | teto de 75 min (`CHAT_PC_PRAZO`) | adivinha pelo teto |
| 2. sessão chamada pelo nome (`chatAcompanha`) | **relógio**: a cada 3 s, depois a cada 20 s | 75 min | adivinha: 2 min sem andamento |
| 3. "Aprovar aula" (20/12, v750) | **relógio**: a cada 3 s | 60 s | não diz |

Peças que JÁ EXISTEM e as esperas não usam:
- **o sinal** (`ponte_stella.sinal`): o PC marca `conversas/<robô>` quando o pedido muda — mas só para `acao == 'conversa'` (a ordem "controle" do Aprovar aula não avisa);
- **a escuta única do app** (`vivoAbre`, src/89-notificacoes.js) — a conversa abre a dela à parte (`chatVivo`): duas maneiras de abrir o mesmo canal;
- **a presença ao vivo** (`presenca/<robô>/{pc, nuvem}`): o app já sabe, na hora, se o PC está de pé — as esperas não perguntam a ela;
- **o PC pega o que ficou** (`novos`): ao voltar, busca os pedidos em estado `novo`, sem limite de idade.

O que se PERDE hoje: o pedido que o PC já tinha pego (`recebido`) quando religou no meio (ele religa a cada atualização) — ninguém o pega de novo
(a busca é só por `novo`); o balão fica "pensando…". Só as conversas que viraram trabalho de sessão sobrevivem (a caixa `conversas-pc.json`).

## A proposta (o jeito natural: um lugar só)
**No app — uma função, `pedidoEspera(id, aoMudar)`:** escuta o sinal (pela `vivoAbre`), lê o pedido UMA vez a cada sinal e entrega o estado
(novo · recebido + o passo · feito · falhou). As três esperas passam a usá-la; cada uma só diz o que FAZ com o estado.
- Saem no mesmo passo: os relógios da 2 e da 3, o canal próprio `chatVivo` e o teto `CHAT_PC_PRAZO`.
- **O fim é pelo estado**: `feito` ou `falhou`. Trabalho longo que está andando não é cortado.
- **"PC desligado" é a presença quem diz**, na hora: "O PC está desligado, senhor: fica guardado e ele responde quando ligar" — e a espera continua
  (o sinal chega quando ele voltar). A conversa com robô, que a nuvem atende sem o PC, segue como é.
**No PC:**
- `sinal` avisa para TODO pedido (sai a linha que só deixa a conversa);
- ao ligar, RETOMA o que estava `recebido` por ele e não terminou (além do `novo`): responde de novo, ou marca `falhou` com o motivo — nunca mudo.
**Na nuvem:** conferir se a regra do canal ao vivo aceita o sinal dos pedidos que não são conversa (não conferido ainda).

## O que NÃO foi conferido
- se a presença cai na hora quando o PC religa (30–60 s) — se cair, o aviso diria "desligado" por meio minuto a cada atualização (o texto então seria "religando");
- a regra do canal ao vivo para o sinal dos outros pedidos;
- nada foi rodado: é leitura do código.

## Como testar (com o dono, no celular)
1. "APP, …" com o PC ligado: o passo aparece na hora em que muda, sem atraso. 2. Aprovar aula: confirma na hora. 3. PC desligado: o aviso sai já;
ligar o PC: a resposta chega sozinha. 4. Mandar uma fala e atualizar o PC no meio: a resposta chega depois de ele religar.
