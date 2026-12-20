# ESBOÇO — a resposta da cabeça chega inteira · as falas seguidas não se atropelam (CLAUDINHO 20/12/2026)
**Estado (20/12 noite):** o dono aprovou A ("aprovado") e B ("concordo": juntar depois da leitura) · A e B FEITAS no código (só compiladas e chamadas com valores inventados — A: `resumos`; B: `vigia.atende` com as quatro situações; a parte da ponte, `junta`/`trocada`, só compilada) · falta o PC receber e o teste juntos no app · a linha nova na TELA: PARTE C APROVADA ("aprovado", com os 5 linhas e o Enter como proposto) e FEITA como v758 no ramo app/atualiza-ao-vivo (só montada: `node build.js --check`; falta o PC enviar, o Teste e o celular do dono).

O dono, na mesa do Teste (v757), 20/12 18:44–19:07: "as frases não estão perfeitas, o problema talvez está no fio da conversa" ·
"é sempre o mesmo padrão" · (esboço do corte?) "sim, mas também repare uma coisa, às VEZES é como se a Stella e o Argus se atropelam
para responder, não tenho certeza".

Nada foi mexido. Tudo abaixo foi LIDO: o registro do PC (central/ponte.log), os cadernos (central/memoria/stella.jsonl e argus.jsonl) e o código.

## PARTE A — a lista some (a resposta da cabeça é cortada na primeira linha)

**O que aconteceu (os cadernos do PC):** toda resposta que veio da cabeça hoje foi guardada com UMA linha só.
- 18:46 Stella — escreveu as matérias numa frase corrida → chegou inteira (401 letras, com as notas).
- 18:57 Stella — "…Precisam de reforço, da mais fraca para a mais forte:" → parou nos dois-pontos.
- 19:03 Stella — "…são sete aulas:" → parou nos dois-pontos.
- 19:02 Argus — uma frase só → inteira.

**A causa (um lugar só):** `central/trabalho.py`, `resumos()`. Ela tira a resposta de cada pedido da linha "PEDIDO <id>: …" e pega só até o
fim DESSA linha. A instrução dada à cabeça também diz "UMA linha por pedido" (`trabalho.instrucao`) — mas uma lista, naturalmente, vem uma
embaixo da outra, e tudo o que vem depois da primeira linha é jogado fora.

**O jeito natural (regra 12):** a resposta de um pedido vai da linha "PEDIDO <id>:" dele ATÉ a linha "PEDIDO" seguinte (ou o fim do que a
cabeça escreveu). É a mesma função, corrigida — não uma função nova ao lado.
- `resumos()`: a resposta passa a ser o bloco inteiro do pedido. O que já vem depois continua igual: `vigia.para_o_dono` já lê o bloco com
  várias linhas (tira o "— TÉCNICO: …"), os limites de tamanho (1.500 letras da Stella · 560 de um olho · 2.000 da nuvem) não mudam.
- `trabalho.instrucao`: sai o "UMA linha por pedido"; fica "a resposta do pedido começa na linha PEDIDO <id>: e pode ter várias linhas
  (uma lista vai uma embaixo da outra)". Sai o que substitui (12d).
- A trava (12e): uma prova no Argus com uma resposta inventada de três linhas + dois pedidos na mesma saída — cada pedido recebe a sua
  inteira e nenhuma engole a do outro.

**O que NÃO sei (para vermos juntos):** se o balão do app mostra a quebra de linha ou junta tudo numa linha corrida. Se juntar, a lista
chega inteira mas sem as linhas — isso é TELA e fica para outro esboço, com foto; esta parte é só por dentro (regra 6b).

## PARTE B — a Stella e o Argus se atropelam (as falas seguidas juntam quem não deviam)

**O que aconteceu (o registro do PC), duas vezes:**
1. 18:58:51 o dono fala do ícone (para o Argus). 18:59:21, com o Argus ainda pensando, o dono escreve "Stella, sua frase saiu cortado de
   novo". O PC JUNTOU as duas numa fala só e quem respondeu foi o ARGUS ("Acho, senhor. Envie o ícone…") — duas vezes (18:59:40 e 19:00:06).
   A Stella nunca recebeu a fala que era dela.
2. 19:01:27 "Você não entendeu, eu solicitei as matérias…" (para a Stella). 19:01:33 "Pode sim, eu te dei as ferramentas" (para o Argus).
   Juntadas de novo: a Stella respondeu (19:01:53), a resposta dela foi tirada do celular (o balão some: a outra fala "levou" a dela) e o
   ARGUS respondeu à reclamação das matérias ("Entendi, senhor. Volto ao ponto onde o senhor estava"). A resposta da Stella que o dono não
   viu ficou no caderno dela — e o fio da conversa passou a levar uma fala que nunca apareceu.

**A causa (um lugar só):** `central/ponte_stella.py`, `conversa()`. "As mensagens seguidas" (aprovado 14/12: chegou outra enquanto a
anterior pensa = juntam e pensa uma vez só) guardam a conversa aberta por (robô, lugar). Mas todo pedido chega "para argus" — quem é o
dono da fala vai escrito à parte (`dados.com`, a parte 1 da conversa de mesa). Então, para a junção, a fala da Stella e a do Argus são
"do mesmo robô" e viram uma só. A regra é de 14/12, de quando só o Argus conversava; a mesa de 20/12 não chegou a ela.

**CORREÇÃO (20/12 noite, antes de implementar):** eu tinha escrito "guardar a conversa aberta por (para quem é a fala, lugar) — o
para quem que o app já manda (`dados.com`)". ERRADO: `dados.com` é QUEM ESTAVA FALANDO na tela, não para quem a frase é (app:
`chatPede(…, com)`; PC: o comentário de `_conversa` — "para quem a frase é, quem diz é o Intelecto, na leitura de sempre"). Na hora em que
a segunda fala chega, ninguém sabe ainda para quem ela é: só a leitura do Intelecto (3–4 s) o diz, e a junção acontece ANTES dela.

**B ESTUDADA (20/12 noite, a pedido do dono: "sim") — o que li por dentro:** `ponte_stella.conversa` e `_conversa` inteiras ·
`vigia.atende` inteira · `aprende.pela_mesa` · o começo de `maior.entende`/`monta` · quem usa `_ABERTAS` e `_junta` (só a ponte: a junção,
o "escrevendo" que para, e a resposta `{"junto": …}` que tira o balão). NÃO li: `vigia.tambem`/`com_vontade` por dentro, o lado da NUVEM
(o corpo que atende com o PC desligado) e o app (`r.junto`) além da linha que tira o balão.

**O caminho de uma fala hoje:** chega o pedido → `conversa()` JUNTA na hora com a que ainda pensa (a chave é o robô do pedido, sempre
"argus") → `_conversa()` → `vigia.atende()` → só aqui `aprende.pela_mesa` LÊ a frase e diz quem responde (a quem o dono fala · o dono do
assunto · quem estava falando). A junção está um passo ANTES de quem sabe para quem é.

**Três coisas erradas na fala que é trocada por outra (vistas no registro de 18:59 e 19:01):**
1. junta com a fala de outra pessoa (o atropelo);
2. ela só para de ESCREVER — continua pensando até o fim e gasta o motor (18:59:40: o Haiku respondeu a uma fala já trocada);
3. a resposta dela, que o dono nunca vê, é guardada no caderno e no caso — o fio e o veredito seguinte passam a contar com ela.

**O jeito natural — a junção DEPOIS da leitura, no mesmo lugar em que se sabe quem responde:**
- `ponte_stella.conversa()` deixa de juntar na chegada. Ela só mantém a lista das conversas abertas, agora com QUEM RESPONDE cada uma
  (escrito quando a leitura dela diz) — `_ABERTAS` continua sendo o único lugar que sabe o que está aberto.
- `vigia.atende()`, logo depois de `pela_mesa` dizer quem responde (`q`), pergunta a quem a chamou: "há uma fala de `q` ainda pensando,
  neste lugar?" (um parâmetro a mais do `atende`, como já são `tela` e `pensa`: a mesa da Reunião não o passa e nada muda nela).
  · NÃO há → segue sozinha. A fala para a Stella e a fala para o Argus andam lado a lado; ninguém é interrompido.
  · HÁ → as duas viram uma (os textos juntos, na ordem), a antiga é marcada como trocada e esta lê de novo, uma vez, o texto junto —
    a regra de 14/12, igual, só para a MESMA pessoa.
- A fala trocada PARA de verdade: no próximo passo do circuito dela (antes de subir à escada/à cabeça) ela vê que foi trocada e sai —
  sem gastar motor, sem caso e sem caderno (o texto dela já vai dentro da fala que a levou; a resposta dela ninguém viu).
- Sai o que isto substitui: a junção na chegada (a chave por robô). Como ficou: `_ABERTAS` é a lista das abertas; `atende` ganhou `junta` e
  `trocada` (quem os dá é `_conversa`); a marca da conversa continua indo com o pedido (`_junta`), agora sempre presente.
- O limite real do "para de verdade": a fala trocada ANTES de pensar não gasta motor; a trocada ENQUANTO pensa termina o pensamento que já
  começou (não há como cortá-lo no meio), mas a resposta não sai nem fica no caderno.
- Sem leitura (o dono arrastou uma fala; coisa que só a escada do Argus tem): quem responde já é conhecido na chegada (`comeca`) — o
  mesmo caminho, sem esperar.

**O custo:** nenhum para a fala que não junta. Para a que junta, UMA leitura a mais (3–4 s) — só quando o dono manda duas seguidas à
mesma pessoa. Ganha-se o motor que a fala trocada deixa de gastar.

**A corrida (dito com franqueza):** se a segunda fala chegar tão perto da primeira que a leitura da primeira ainda não disse quem
responde, as duas seguem separadas (cada uma com a sua resposta). É o lado seguro: duas respostas, nunca uma resposta de quem não devia.

**A alternativa mais simples (a decidir pelo dono):** na mesa, NÃO juntar nunca — cada fala tem a sua resposta, na ordem. Tira código em
vez de mudar de lugar, mas desfaz o que o dono aprovou em 14/12 ("ele pega todas de uma vez e responde elas?"): duas falas seguidas à
mesma pessoa teriam duas respostas, a primeira sem saber da segunda. Recomendo a primeira (juntar depois da leitura).

**A trava (12e):** duas falas seguidas para robôs diferentes (não juntam, as duas respondem) · duas para o mesmo (juntam, uma resposta) ·
a trocada não deixa caso nem caderno.

**O que NÃO sei:** se há um terceiro jeito de atropelo — a VONTADE (quem quer responder entra junto, decisão d da conversa de mesa). No
registro de hoje ela não apareceu nenhuma vez; os dois casos vistos são da junção acima. "Às vezes" pode ser só isto — vemos no teste.

## PARTE C — a linha nova na conversa (TELA: aprovada pelo dono em 20/12; v758)
O dono 20/12: "tem um detalhe EXTREMAMENTE importante… a linha sai inteira em vez de poder cortar: / como por exemplo / desta forma /
e eu não consigo fazer isso, no app".

**Montável** (`telas/`: `base.txt` = o app v757 · `mudanca.patch` · `fotos.py`), fotografado na cópia do app de verdade, no aparelho do dono,
só escuro, letra 1×. Um arquivo por tela, Hoje × Proposta lado a lado:
- `telas/1-a-lista-no-balao.jpg` — a mesma resposta da Stella: hoje tudo corrido ("são estas: - Montar frase 01: 68,8 - Língua real…");
  na proposta, cada item na sua linha.
- `telas/2-a-minha-fala-com-linhas.jpg` — a fala do dono com 4 linhas: hoje vira uma linha corrida; na proposta fica como ele escreveu.
- `telas/3-escrevendo-3-linhas.jpg` — o dono digita 3 linhas com o Enter. HOJE o Enter ENVIA: saíram duas falas soltas ("Quero três
  coisas:" e "1 as matérias fracas") e só a 3ª ficou na caixa. PROPOSTA: a caixa cresce e mostra as 3 linhas; nada é enviado.
- `telas/4-escrevendo-7-linhas.jpg` — 7 linhas: HOJE seis falas enviadas uma a uma; PROPOSTA: a caixa para de crescer em 5 linhas e rola dentro.

**O que muda (4 coisas, todas no que já existe):**
1. O BALÃO respeita a linha nova — uma propriedade na regra do balão (`.cvz .tvB`: `white-space:pre-wrap`), a mesma para a fala do dono e
   a de quem responde. O cartão fechado e a citação continuam numa linha (já cortam com "…").
2. A CAIXA DE ESCREVER passa de campo de uma linha (`<input>`) a campo de várias (`<textarea>`), a MESMA caixa: cresce sozinha com o texto
   (pelo estilo, `field-sizing`), de 1 a 5 linhas; depois rola dentro. Os dois ícones (as conversas, a foto) e o botão redondo ficam
   embaixo, na linha de quem escreve. O limite continua 500 letras (a regra da nuvem não muda).
3. O ENTER: no celular, o Enter do teclado é LINHA NOVA e quem envia é o botão redondo (como no WhatsApp). No teclado de mesa (o app do
   Windows), Enter envia como hoje e Shift+Enter é linha nova.
4. A LISTA SOBE com a caixa: a altura da caixa é medida num lugar só (`--cvCampo`) e o espaço reservado embaixo da lista a lê (hoje é o
   número fixo 76 px em 4 regras: sai o número, entra a medida).
E a caixa de várias linhas entra na mesma regra do contorno de foco dos botões e campos (uma linha no topo do estilo: hoje ela só diz
`button` e `input`).

**Diferenças Hoje × Proposta que NÃO são do pedido:** não achei nenhuma nas 4 fotos (olhadas uma a uma por mim; o contorno do foco saiu
diferente na 1ª montagem e foi consertado na regra dele). O esboço NÃO passou pelo comparador Hoje × Proposta do Argus (regra 11) nem
pela conferência das telas (1b): ficam para a implementação.

**Não conferido / a ver juntos no celular:**
- `field-sizing` (a caixa crescer só pelo estilo) depende do navegador de dentro do app: no navegador das fotos funciona; no celular do
  dono e no app do Windows eu NÃO vi. Se o dele não souber, a caixa fica com uma linha e rola (não quebra nada) — aí o crescer teria de
  ser medido pelo programa.
- Com mais de 5 linhas, o texto que rola encosta na borda de cima da caixa (foto 4) — detalhe de acabamento a decidir.
- A conversa FECHADA (a faixa da caixa no pé da tela) também cresce; não fotografei esse estado, nem com a citação e a foto juntas.
- O microfone (o ditado escreve no campo) e o PC lendo a fala com linhas (hoje as mensagens seguidas já chegam com linha nova).

**A decidir pelo dono:** (a) 5 linhas de limite está bom? · (b) no celular o Enter é linha nova e só o botão envia — certo?

## O que este esboço NÃO conserta (visto na mesma conversa, fica anotado)
- A ficha errada: "me diga as suas matérias da escola" caiu três vezes em `robo-aprende` (com certeza 0,53 numa delas; o limite da
  dúvida é 0,50) e "você repete o mesmo padrão… percebeu?" caiu em `robo-se-perde-na-conversa`. É da leitura do Intelecto / da memória.
- "Stella? Sua frase saiu cortado" foi lida como se a fala DO DONO tivesse chegado cortada (`mensagem-cortada`).
- O fio leva 4 falas da mesa inteira: com a Stella e o Argus conversando ao mesmo tempo, o Argus perdeu "o ícone é o da Stella" (dito
  duas falas dele antes) e perguntou "de qual ícone o senhor fala?".
- Nenhuma ferramenta da conversa lê o boletim da escola: a memória não tem de onde tirar as matérias; só a cabeça as trouxe.

## Como se faz e como se testa
Duas mudanças por dentro, nenhuma tela: `trabalho.resumos` + `_falas` + a instrução (A — feita: a resposta é o bloco do pedido dentro da FALA em que a cabeça o escreveu, para o que ela diz depois, em outra fala, não entrar na resposta) e a junção depois da leitura + o caderno (B — a estudar).
Sem teste simulado (dono 20/12): compilar e chamar as duas funções com valores inventados; depois, juntos, na mesa — pedir uma lista à
Stella (as matérias) e escrever para a Stella e logo em seguida para o Argus.
