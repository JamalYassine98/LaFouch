# ESBOÇO — o balão "pensando…" é de quem pensa (CLAUDINHO 21/12/2026)
**Estado (21/12 01:05):** APROVADO pelo dono 21/12 00:56 ("aprovado") · APP: v761 no Teste (ramo do laboratório, 28056fcaf — a mudança deste esboço, sem tirar nem pôr) · NUVEM de teste: a regra aceita o campo `quem` (firestore.rules → firestore.teste.rules) · PC: `ponte_stella._conversa.junta` escreve `quem` quando a leitura diz outro que não o `com` (o app já mostra o `com`: sem escrita a mais na fala comum) — só compilado + a prova do plantão igual a antes (2 falhas antigas em 159) · FALTA: o teste no celular do dono, na mesa.

O dono, 21/12 00:40–00:49: "o balão pensando só mostra o último que respondeu, não com quem está trabalhando de verdade, e só mostra o robô
correto na hora que vai responder" · "o robô JÁ SABE quem está sendo falado, mas o balão de pensamento não acompanha corretamente, ALÉM
DISSO, ele fica criando um balão de pensamento PARA CADA conversa que eu faço, o problema está na lógica do BALÃO" · "esboço".

**Ajustes do dono depois do 1º teste (21/12 01:09–01:12, "sim"):** (1) falou com a Stella e o Argus juntos e viu um balão só ("Cadê os balões?") →
`quem` leva TODOS os que a leitura disse que vão responder (o primeiro na frente, com vírgula) e o mesmo pedido fica no balão de cada um — app
v762 · `ponte_stella.junta(q, tambem)` · a regra aceita até 60 letras · tela `telas/6-falou-com-os-dois.jpg`. Quem entra por vontade própria
continua sem balão (só se decide depois da resposta do primeiro). (2) "é muito estranho ver a Stella trabalhando e ela coloca: o Argus lê o
pedido" → `trabalho.passo` diz o nome de quem é o pedido, uma vez só (as duas linhas tinham "o Argus" fixo).

**ESBOÇO PRONTO — esperando o dono (21/12 02:00): o balão de quem entra na conversa POR VONTADE** (dono 01:54: "Foi elaborado a vontade dos
robôs, tecnicamente eles conseguem decidir quem vai responder, não dá para fazer isso com o balão?" · 01:56: "Quero esboço do 1 primeiro").
Tela `telas/7-quem-entra-por-vontade.jpg` (Hoje = o app v762 com o PC de hoje × Proposta; `python3 fotos.py <saida> vontade`; a faixa da foto diz
v760 porque a cópia é a base + a mudança, sem subir o número). Hoje: o PC decide quem mais entra (`vigia.com_vontade`, pela ficha de
personalidade de cada um) logo depois de achar a resposta do primeiro, mas só conta o nome junto com a fala dele — o balão de quem entrou nunca
aparece pensando. Proposta: nesse mesmo ponto a ponte chama o `conta([quem respondeu] + os que entram)` que já existe — o balão dele aparece
enquanto a fala é montada. O APP NÃO MUDA (a v762 já abre um balão por nome do `quem`); muda UMA linha da ponte (`_conversa`, depois de
`outros = …`). O que NÃO muda: a fala de quem respondeu primeiro continua chegando junto com as dos outros (a resposta vai inteira, de uma vez) —
por isso o balão dele segue "pensando…" até todos ficarem prontos; e a vontade só se decide depois da leitura (depende da ficha lida).

## O que o código faz hoje (lido por inteiro: src/nucleo/chat-unico.js e conversa.js, v760; work/stella/central/ponte_stella.py; a regra da nuvem)
1. **Um balão por fala.** `chatRobo` cria um balão "pensando…" a cada Enviar, sem olhar se já há um. O PC junta as falas seguidas, mas o balão
   da antiga só sai quando o pedido DELA fecha com `{junto}`.
2. **O dono do balão é chutado pelo app** (`chatPara` → quem falou por último) e só troca quando a resposta chega (`r.de`, no fim). O PC sabe
   quem responde logo depois da leitura (`_conversa.junta(q)`), mas guarda só para si: no pedido ele só escreve `andamento` e `escrevendo`.
3. O título ("… está pensando…") e o cartão seguem o último balão pensando — erram junto com ele.

## A proposta (uma regra, um lugar)
**O balão é de quem pensa: um por pessoa.** Ele guarda os pedidos que espera; a fala seguinte para quem já pensa entra no mesmo balão.
**De quem ele é, quem diz é o PC**, assim que a leitura decide — pelo mesmo canal do passo. Até a leitura terminar (3–4 s), é de quem estava
falando, como hoje.

## As telas (Hoje × Proposta — as falas foram ENVIADAS de verdade pela caixa nas duas cópias; só a nuvem é de mentira)
- `telas/1-tres-falas-seguidas.jpg` — antes de a leitura terminar: 3 balões × 1.
- `telas/2-a-leitura-disse-quem-responde.jpg` — a leitura disse "Argus": hoje 3 balões da Stella × 1 balão do Argus (o título também).
- `telas/3-as-falas-foram-juntadas.jpg` — o PC juntou: hoje 1 balão, ainda da Stella × o do Argus.
- `telas/4-o-cartao-fechado.jpg` — a janela fechada: o cartão diz Stella × Argus.
- `telas/5-fala-para-outro-enquanto-um-pensa.jpg` — o Argus trabalha e o dono fala com a Stella: hoje 2 balões da Stella × um do Argus e um da Stella.
A resposta final é igual nas duas (conferido na mesma rodada: o balão vira a fala de quem respondeu).

## Como fazer (o jeito natural — regra 12)
**App (`telas/mudanca.patch`, só `src/nucleo/chat-unico.js`; `conversa.js` não muda):**
- `chatBalao(L, quem)` — o balão pensando de alguém (acha ou cria): o ÚNICO lugar que cria balão.
- `chatRobo` — a fala entra no balão de quem pensa (`b.pedidos`); sai o balão novo por fala.
- `chatOuveRobo(ele, eu, id)` — `passa(q)`: o pedido vai ao balão de quem o PC disse (`quem` enquanto pensa, `de` na resposta) — um lugar só,
  no lugar do trecho que só trocava no fim; `sai()`: o pedido deixa o balão (respondeu, juntado, passou); `fim` devolve a fala da resposta
  (se o balão ainda pensa outra fala, a resposta é uma fala própria e ele continua).
- `chatPasso` — o passo do balão = o do pedido mais antigo dele que tem um (cada pedido guarda o seu: dois pedidos não brigam pelo texto).
- Sai: o trecho do `{junto}` que apagava o balão da fala juntada; `ele.pedido` (vira `b.pedidos`). O balão guardado no formato de antes passa
  ao novo uma vez, ao abrir o app.
**PC (`work/stella/central/ponte_stella.py`, `_conversa.junta(q)`):** onde a leitura já diz quem responde, escrever no pedido
`andamento(doc, q, tok, 'quem')` — a função que já existe, com mais um campo.
**Nuvem (a regra do stellaPedidos, enquanto "recebido"):** aceitar também o campo `quem` (um dos sete nomes da mesa), ao lado de `andamento` e
`escrevendo`. Publicada só no Teste.

## O que foi e o que não foi conferido
- Conferido: a mudança compila e entra na base v760; as 5 telas, olhadas uma a uma, nas duas cópias; nenhum erro de página.
- NÃO conferido: no celular do dono (regra 18b: só na mesa); a parte do PC e a regra da nuvem (não escritas — só descritas acima); o app
  reaberto no meio de um pedido; a foto no chat; a cena dos robôs na Mesa da Stella.

## Achados à parte (não entram neste esboço)
- Com DUAS pessoas pensando (tela 5), o título e o cartão mostram só a última. Fica como hoje.
- A marca "· enviando" da última fala só sai no próximo redesenho da tela (já é assim hoje; aparece na tela 1 das duas cópias).
- O microfone só envia a frase que começa com um nome e a caixa diz "Chame pelo nome…": comando por palavra (dono 20/12: "PÉSSIMOS").
