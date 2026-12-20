# ESBOÇO — a conversa de mesa: quem responde (dono 20/12) — aprovado em partes; parte 1 em curso
O dono: "às vezes tô falando com a Stella e o Argus responde, precisamos elaborar bem, pq quando os 6 robôs estiverem prontos [é] para justamente
ter uma conversa organizada" · "já existe o sistema de conversa, só temos que melhorar como eles recebem" · "esse ler tudo também é complicado" ·
"imagina uma reunião de mesa, ou uma conversa de whatsapp em grupo" · "Exato, isso vai reduzir MASSIVAMENTE o custo".

## A ideia (a mesa)
Todos estão na sala e a conversa é UMA. A frase é ouvida UMA vez (o Intelecto, que já lê toda frase). Quem responde sai, nesta ordem, de:
**o nome → a fala arrastada → o assunto (a ficha que bateu diz de quem é) → quem estava falando.** Quem não é chamado fica calado e não gasta.
O que não é de ninguém, a Stella pega (ela conduz a mesa). "Todos, …" = um de cada vez, cada um vendo o que o anterior disse.
O custo não cresce com a mesa: uma leitura por frase, com 2 ou com 7.

## O que o código tem hoje (estudado 20/12)
- **O app decide para quem é** (`chatPara`, src/nucleo/chat-unico.js): os nomes no começo, vários nomes, a fala arrastada (`cit`) e "sem nome: quem
  estava falando" — mas esta última só conhece os robôs da mesa (`CHAT_ROBOS`): a Stella cai no Argus. E o app NÃO conta ao PC: todo pedido vai
  "para argus".
- **O PC decide de novo, pelo texto** (`trabalho.com_a_stella`: o nome dela abre a frase). A mesma decisão em dois lugares — e os dois esquecem a Stella.
- **O caderno é um por robô** (`memoria/conversa.py`: `<caixa>/memoria/<robô>.jsonl`; cada linha já diz `robo`, `de`, `em`, `texto`). O fio
  (`bibliotecaria.fio(robo)`: 4 falas, 10 min) lê só o caderno daquele robô: o Argus não vê o que a Stella acabou de dizer.
- **Toda ficha tem dono** (`oficio`: argus · stella · semp · … · todos). A bibliotecária traz só as do robô que responde + as de todos
  (`bibliotecaria.py`: o filtro por `oficio`); chamada com "todos", ela não filtra.
- Só o Argus e a Stella conversam hoje (a regra da nuvem, o app e `ponte_stella._conversa`).

## As partes (uma de cada vez, cada uma testada com o dono)
**1 — Para quem é: decidido UMA vez e DITO ao PC.** O app decide (a regra dele, agora com a Stella no "quem estava falando") e o pedido leva
escrito para quem é; o PC obedece. Sai a decisão repetida do PC pelo texto (`com_a_stella`: apagada — só a conversa do chat a usava).
Mexe: app (`chatPara`, `chatPede`), a regra da nuvem de teste (o campo novo no pedido de conversa), `ponte_stella._conversa`. Conserta já o defeito da foto.
**2 — O fio é da CONVERSA, com os nomes.** `bibliotecaria.fio` passa a ler as últimas falas da conversa (os cadernos juntos pela hora — nada
muda de lugar, nada é copiado), cada uma com quem disse: "o dono: … | a Stella: … | o Argus: …". O mesmo tamanho de hoje (4 falas, 10 min).
A aula do fio (situacao/03, montar-frase/04) ganha a linha "quem disse o quê". Mexe: `bibliotecaria.fio`, `maior.a_conversa`, as 2 aulas.
**3 — O assunto diz quem responde.** Sem nome e sem fala arrastada: o Intelecto lê a frase UMA vez com as fichas de quem está na mesa; a ficha que
bate diz o dono. É de todos (ou de quem estava falando) → responde quem estava falando. É de outro → responde o dono do assunto (o balão é dele).
Nenhuma bate → a Stella. Mexe: `aprende.pronta`/`vigia.atende` (quem responde sai da ficha), o app (o balão troca de dono quando a resposta chega).
**4 — "Todos, …".** Um de cada vez, na ordem da mesa (S.T.E.L.L.A), cada um com o fio que já inclui o que o anterior disse.
**5 — Os outros robôs entram na conversa** (Semp, Titan, Elia, Lulinet, Laulinet): quando cada um nascer — a regra já estará pronta para eles.

## O que o dono decidiu (20/12)
a) O assunto é de OUTRO → ele **responde direto** ("A) responde direto").
b) Sem nome, sem fala arrastada, sem assunto de alguém e ninguém falando hoje → **a Stella** pega ("Pode ser a Stella").
c) A ordem do "Todos": **a da mesa, S.T.E.L.L.A** ("sim").
d) **A VONTADE** ("pense como se eles tivessem vontade de responder, imagina eu chego no trabalho e dou bom dia, geralmente responde quem
   quer" · "Excelente, continue"): na conversa (cumprimento, comentário, brincadeira) responde quem TEM VONTADE — ela sai do que já existe: o jeito
   de cada um (a ficha de personalidade), o que ele está fazendo (quem trabalha fica quieto), se o assunto é dele, se acabou de falar (dá a vez).
   Dois limites: vontade é para CONVERSA (pedido de trabalho é do dono do assunto) e quem responde por vontade usa SÓ a memória (nunca sobe à
   cabeça). Chamou pelo nome → só esse. Entra com a parte 3.
e) "respeitando sempre a regra de não criar ideia repetida, funções duplicadas, ou código morto, apenas melhorar o que já existe".

## Não conferido
Nada foi rodado: é leitura do código. A regra da nuvem para o campo novo e o tamanho do fio com 7 na mesa só se veem ao fazer.

## Parte 1 — FEITA em 20/12 (só compilado e construído; o dono testa)
- **Nuvem (teste):** o pedido de conversa aceita `dados.com` (argus|stella) — `firestore.rules`, publicado no teste.
- **App v753:** `CHAT_VOZES` + `chatDe` (um lugar só diz de quem é uma fala: o nome, a fala arrastada e "quem estava falando" — os três esqueciam a
  Stella); "quem estava falando" = a conversa de HOJE (`cvDia`), inclusive quem ainda pensa; ninguém = a Stella; `chatPede(…, com)` manda o campo.
- **PC:** `ponte_stella._conversa` obedece `dados.com`; `trabalho.com_a_stella` APAGADA. (O app antigo, sem o campo, fala com o Argus.)
- **Fica para depois (a mesma repetição, nas SESSÕES):** "APP, …" ainda é decidido no app (`chatPara`) e de novo no PC pelo texto (`trabalho.chamadas`).

## Parte 2 — FEITA em 20/12 (só compilado + a função chamada com cadernos inventados; o dono testa)
- `bibliotecaria.fio(robo)`: as últimas 4 falas DA CONVERSA (os cadernos de quem já conversou, lidos juntos pela hora), cada uma com quem disse:
  'cliente' (o dono) · 'robô' (quem vai responder) · o NOME de outro ('Stella', 'Argus'). Nada mudou de lugar. Com cadernos inventados, a Stella
  recebe a fala do Argus como "Argus: …" e o Argus a dela como "Stella: …".
- As duas aulas do fio (situacao/03 e montar-frase/05) ganharam a explicação da linha com NOME, com o porquê. Voltar: o ramo
  `backup-2026-12-20-antes-conversa-de-mesa-parte-1`.
- O fio que sobe à cabeça leva os nomes ("o dono: … | a Stella… | você: …").
- A resposta da CABEÇA passa a ficar no caderno de QUEM respondeu (`_pendente(fala=…)` → `fecha_pendentes`): antes só a da Stella ficava; a do
  Argus pela cabeça ficava vazia e o fio não a via.
- Não rodado no PC: se o Intelecto lê bem a linha com nome, só a conversa de verdade diz.

## Parte 3 — o COMO (esboço; esperando o dono) — estudado em 20/12
**O que a memória tem hoje (lido no PC):** 9.283 fichas — 5.996 "de todos" (cumprimento, dia a dia, sentimento, datas…), 617 do Argus, 753 do Semp,
712 do Titan, 626 da Lulinet, 578 da Laulinet, 1 da Stella. Nenhuma situação existe em dois donos: ou é de UM robô (o assunto é dele), ou é de
TODOS (qualquer um responde, cada um no seu jeito — o Intelecto monta a fala com a ficha de personalidade de quem fala).
Isso já desenha a regra sozinho: **ficha de um robô = o assunto diz quem responde · ficha de todos = responde quem estava falando, ou quem tem vontade.**

### 3a — o assunto diz quem responde (uma leitura só)
- **O app diz se CHAMOU:** o pedido leva, além de `com`, se foi pelo nome ou pela fala arrastada (`chamou`). Chamou → só esse responde, como hoje.
- **Não chamou (sem nome):** a mesa do Intelecto recebe as fichas de QUEM ESTÁ NA MESA (hoje: o Argus e a Stella) + as de todos — hoje recebe só as
  de um. Ele lê UMA vez. A ficha lida é de outro da mesa → responde o DONO DO ASSUNTO, direto; é de todos ou de quem estava falando → quem estava falando.
- **Sem leitura repetida:** a leitura da mesa fica guardada para aquela frase; quem responde usa a mesma (`aprende._do_intelecto`), não lê de novo.
- **A regra "de quem é" continua num lugar só** (`aprende._de_quem` e o filtro da bibliotecária, `bibliotecaria.notas`): passam a aceitar a mesa
  (vários) onde hoje aceitam um.
- **O app:** o balão "pensando…" nasce com quem estava falando; quando a resposta chega dizendo quem respondeu (`de`), o balão passa a ser dele.
- **Quem está na mesa**, um lugar só no PC (`casa`): quem conversa hoje. A regra da nuvem e o app têm a lista deles (outra língua), apontando para ela.
Mexe: `casa.py`, `memoria/aprende.py`, `memoria/bibliotecaria.py`, `central/vigia.py`, `central/ponte_stella.py`, a regra de teste, o app.

### 3b — a vontade (depois da 3a)
- **Quando vale:** a ficha lida é de TODOS e (1) ninguém estava falando (a 1ª fala do dia: "bom dia"), ou (2) é conversa (cumprimento, comentário,
  brincadeira — as categorias da memória dizem) e outro da mesa quer entrar. Nunca em pedido de trabalho.
- **De onde sai a vontade de cada um (nada de sorteio puro):** o JEITO (uma linha nova na ficha de personalidade de cada um: "Vontade de
  conversar: alta | média | baixa" — o dono escreve) · OCUPADO (está com um trabalho ou um estudo rodando = quieto) · ACABOU DE FALAR (dá a vez) ·
  e a variação que a memória já usa ("nunca a mesma da última vez" → aqui: nunca os mesmos de ontem).
- **Como o voluntário fala:** só pela memória — o Intelecto monta a fala dele com as respostas da ficha (na placa do PC, sem gasto), um de cada
  vez, cada um vendo no fio o que o anterior disse (não repete). Nunca sobe à cabeça.
- **O preço, dito antes:** cada um que responde é uma montagem (4–10 s na placa). "Bom dia" com 3 respondendo = 3 balões chegando em sequência.
- **Ninguém com vontade:** a Stella responde (ela conduz).
- **O dono decide:** o valor da vontade de cada um · quantos no máximo entram por fala.

### O que NÃO muda
Chamou pelo nome → só ele. O que a memória não sabe → sobe à cabeça de quem responde. As fichas ficam onde estão.

## Partes 3 e 4 — FEITAS em 20/12 (dono: "pode continuar até terminar as etapas… faça todas as partes" · "na etapa 2 existe literalmente a personalidade de cada robô")
Só compilado, construído e as regras puras chamadas com valores inventados. NADA rodou no PC nem no celular: o dono testa.
**3a — o assunto diz quem responde**
- `casa.mesa()` (quem conversa: hoje o Argus e a Stella, na ordem S.T.E.L.L.A, a Stella por último) e `casa.donos()` (de quem vale o saber: um, ou a mesa).
- A regra "de quem é" continua num lugar só e passou a aceitar a mesa: `aprende._de_quem` e `bibliotecaria.notas`.
- `aprende.pela_mesa`: UMA leitura com as fichas da mesa → quem responde; a leitura fica guardada para a frase (`_do_intelecto` a reusa).
- `vigia.atende(…, mesa=)`: quem responde pode trocar; `rp['quem']`; `vigia.cabeca` (a sessão da cabeça de quem responde, um lugar só).
- App v754: `chamou` (o nome, a fala arrastada) e `com`; o balão "pensando…" passa a quem respondeu (`de`).
**3b — a vontade** (lida na ficha de personalidade que já existe; nenhuma linha nova nela)
- A aula `escola/intelecto/base/vontade/01-a-vontade-de-conversar.json` (escrita pela TRACO, com os porquês) e `intelecto.vontade(ficha)` →
  alta · media · baixa; lida uma vez por ficha (relida se a ficha mudar ou o PC religar).
- `vigia.com_vontade`: só quando a ficha lida é de TODOS e a categoria é de conversa (`DE_MESA`: cumprimento · dia a dia · datas): alta entra;
  média, uma sim e uma não; baixa não; quem está com um trabalho rodando fica quieto. Até `MAIS` = 2 além de quem respondeu.
- `vigia.tambem`: quem entra responde SÓ pela memória (a mesma leitura, a fala montada com a ficha dele), um de cada vez; o fio já traz o que o
  anterior disse (a aula de montar ganhou: "se outro já respondeu à mesma fala, diga a sua, sem repetir").
- A resposta leva `mais` (cada fala com o dono dela e a voz dele, se tem); `banco_fala` grava a voz de cada um.
**4 — "Todos, …"** (com a vírgula): o primeiro da mesa responde pelo circuito inteiro; os outros, pela memória (`vigia.tambem`), na ordem da mesa.
**Escolhas minhas que o dono pode mudar (ditas a ele):** no máximo 3 balões por fala (`MAIS = 2`); as categorias de conversa (`DE_MESA`); a Stella
fala por último; no "Todos", só o primeiro sobe à cabeça (os outros só falam se a memória tiver as palavras); a voz que toca sozinha é só a do primeiro.
**Não mexido (anotado):** `aprende.casos()` sem nome ainda lê só os robôs com corpo (o Estuda não vê os casos da Stella); para as SESSÕES
("APP, …") o PC ainda decide de novo pelo texto.
**Parte 5:** nada a fazer agora — quando um robô ganhar corpo (`casa.CORPOS`), entra na mesa sozinho; faltará só a lista do app e da regra da nuvem.

## A CORREÇÃO DO DONO (20/12, depois do 1º teste da v754) — o Intelecto diz PARA QUEM é a fala; saem os comandos por palavra
O teste: "Bom dia Stella" → respondeu o Argus (o app só via o nome no COMEÇO da frase); a Stella não entrou. O registro do PC mostrou que o
Intelecto tinha entendido: "o cliente está cumprimentando a Stella". Propus "o nome no fim também chama, menos com 'da' antes" e "uma linha no
registro": **"Reprovado, são emendos."**
O dono: "esses 'comandos' no estilo 'hey siri' ou 'ok google' são PÉSSIMOS, o intelecto é mais que suficiente para entender com quem eu estou
falando" · "não passam de lixo… funções repetidas, e duplicadas… já que o intelecto vai fazer, não precisa de uma função dizendo a mesma coisa" ·
"prossiga, e de novo, sem fazer funções duplicadas ou ideias repetidas".
**A causa (a raiz):** quem decidia "com quem ele fala" era o app, contando palavras; quem ENTENDE a frase é o Intelecto.
**O jeito natural — feito:**
- **Na MESMA leitura** o Intelecto diz a quem o dono fala: a mesa dele ganha "NA MESA: Argus, Stella" e o formulário, o campo `para` (os nomes da
  mesa; [] = ninguém em especial) — `maior._entende/gaveta(mesa=…)`, `maior.para_quem()`. A aula da situação (03) ensina, com o porquê: chamar
  (o nome em qualquer lugar) × só citar ("o que você acha da Stella?") × todos ("bom dia a todos", "pessoal") × ninguém.
- **Quem responde** (`aprende.pela_mesa`): 1 a quem ele FALA (um, vários, todos — na ordem da mesa) · 2 o dono do ASSUNTO · 3 quem estava falando.
  Falou com alguém → só ele(s); a vontade só entra quando ele não falou com ninguém em especial.
- **SAIU (no mesmo passo):** do app, o nome do robô/da Stella no começo da frase, o "Todos," e o campo `chamou`; do PC, o `com = todos`, o
  `chamou` e a ordem do "Todos"; da regra da nuvem, `chamou` e `todos`. O app só entrega a frase, quem estava falando na tela (`com`: é dele o
  "pensando…") e, se o dono ARRASTOU uma fala, a citação (o gesto: só o dono dela responde).
- **O registro** de toda fala diz "a fala é para: …" (o relato da própria leitura) e, na conversa de mesa, a vontade lida de cada um e quem
  entrou ou ficou calado — como já dizia "quem respondeu".
**Fica (dito ao dono):** as SESSÕES ("APP, …") continuam chamadas pelo nome no app e no PC — é a regra da Mesa das sessões (CLAUDE.md 1d);
os textos da tela "Chame pelo nome…" (texto de tela: espera o dono).
**Não achado:** por que a Stella não entrou por vontade no 1º teste — o registro novo dirá na próxima fala.
**Não rodado:** só compilado; o formulário e a mesa do Intelecto conferidos com uma resposta inventada no lugar do modelo. O formulário da
leitura mudou (um campo a mais): a prova de Situação deve ser refeita ("Stella, refaz a prova de situação").

## VISTO NO CELULAR DO DONO (20/12 18:17, app v756)
"Bom dia Stella" (o nome no fim, sem vírgula) → o registro do PC: "a fala é para: Stella" · quem respondeu: STELLA ("Bom dia, senhor. Estou
aqui, como sempre.") · o balão nasceu "Argus pensando…" e TROCOU para a Stella quando a resposta chegou (o dono: "Sim apareceu").
Propus o balão de espera sem dono (enquanto ninguém sabe quem responde); o dono: "Não precisa" — fica como está.
Ainda não visto no celular: "bom dia a todos", a vontade, o assunto de outro, o pedido a um olho sem o nome no começo.
