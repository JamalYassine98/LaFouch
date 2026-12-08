# AS SESSÕES SÃO PARTE DO ARGUS — o Argus roda o CLAUDE CODE no PC do dono (ESBOCO 08/12; dono: "AMEI")
Pedido do dono: "não tem um método de vocês serem LITERALMENTE parte do Argus?" (o acordar sozinho de 05/12 foi encerrado: navegador
barrado pelo claude.ai, a plataforma não juntava API + campainha, vigia caro). Por dentro: nenhuma tela nova.

## A ideia
Hoje as sessões são conversas SOLTAS no claude.ai — alguém precisa acordá-las, e aí tudo quebra. No jeito novo há UM processo só, o
ARGUS, sempre ligado no PC; ele é (por dentro) o próprio CLAUDE CODE instalado no PC, logado no plano do dono, para o uso do dono.
Quando precisa de um olho, ele ABRE um SUBAGENTE com o papel certo — ESBOCO · APP · SITE · NUVEM (as regras do CLAUDE.md, papéis 1b) —,
o olho trabalha, devolve o resultado e fecha. Ninguém precisa ser acordado: o Argus cria o olho na hora em que precisa.

## O que resolve
- ACORDAR: some o problema (o Argus chama o olho como quem chama uma função).
- SER IGNORADO: toda mensagem do dono chega ao Argus (o chat único); ele responde o simples (os degraus da Stella) e abre o olho certo
  para o resto — ou avisa "o olho X está no meio de um trabalho".
- GASTO: olho parado não existe (não gasta); cada olho gasta o limite do PLANO enquanto trabalha (o Claude Code), não os créditos de API.
- MEMÓRIA: tudo da Stella e do projeto em arquivos (CLAUDE.md, o caderno, o status, o mapa) — o olho novo já nasce sabendo; a Fênix
  quase deixa de ser necessária (o olho é curto; o que continua mora nos arquivos).

## Os cuidados (honestos)
- É o PRÓPRIO Claude Code (o programa da Anthropic) rodando no PC, com o plano do dono, para o uso dele — dentro das regras. Um programa
  NOSSO usando o login do plano não é permitido (para isso existe a chave de API).
- SEM PC, SEM OLHOS (como "sem PC, sem réplica"): na nuvem fica só o Argus de hoje (conversa e vigia, pela chave de API).
- As PERMISSÕES de cada olho ficam escritas (o que pode rodar, onde pode escrever) — as mesmas regras de hoje: ESBOCO nunca mexe em src/,
  www/, functions/, firestore.rules; chaves nunca no projeto (regra 22); sem gasto sem o dono (regra 23); o oficial só com PUBLICAR.
- Um olho por papel de cada vez; o dono para qualquer um pelo chat ("Esboço, para").
- [SUPERADO 08/12 pelo aprovado work/esbocos/sessoes-potenciadas/: os olhos moram na nuvem e o PC é o músculo por pedido; não há mais trava] A TRAVA, CORRIGIDA PELO DONO 08/12 (a leitura antiga "PC ligado = só o PC trabalha" virava uma fila gigante): a trava é por PAPEL —
  o MESMO papel nunca trabalha em dois lugares ao mesmo tempo (o olho esboco no PC e a sessão ESBOCO na nuvem, por exemplo), para não haver
  conflito; quando os dois podem, o PC tem a preferência (é melhor). Papéis diferentes trabalham EM PARALELO, uns no PC e outros na nuvem.
  Quem pega um trabalho marca no status (status.py comeco) — quem chega depois vê e não faz em dobro. PC desligado = a nuvem faz tudo.

## As partes (cada uma com prova e o ok do dono)
P1 · O DONO instala o Claude Code no PC e entra com a conta do plano (~10 min; o PC guia passo a passo). A pasta do projeto já está lá.
P2 · OS 8 OLHOS (APROVADOS 08/12: esboco, app, site, nuvem, AJUDANTE no modelo barato só lendo; + PC, PLANTAS — o conferente, a sessão
     que o dono já tinha (30/11) — e IDEIAS; moram em .claude/agents/ do projeto — um lugar só): um arquivo por papel (.claude/agents/esboco.md, app.md, site.md, nuvem.md) com a função, as regras do CLAUDE.md e as
     permissões; provado abrindo cada um com um pedido pequeno.
P3 · O ARGUS CHAMA: a mensagem do dono no chat → o Argus decide (o degrau barato da Stella) → abre o olho (o Claude Code sem tela, com o
     papel e o pedido) → a resposta volta ao chat único, do lugar dele; o "falta muito?" responde o Argus pelo andamento.
P4 · LADO A LADO: a ESBOCO primeiro — o mesmo pedido feito pelo jeito de hoje e pelo olho do Argus; só troca quando o olho do Argus
     fizer igual ou melhor (no celular do dono, na mesa). Depois APP, SITE, NUVEM.
P5 · O jeito de hoje (as conversas soltas, a Fênix) sai só no fim, com backup (regra 8) e o sim do dono.
Ordem: entra com a MESA NOVA (depois da voz e do cérebro), salvo o dono adiantar.

## + O ESTUDO PELO PLANO (dono 08/12): sendo os olhos parte do Argus, são parte da STELLA — a sobra da semana do plano também estuda
(a 4ª faixa do estudo: work/esbocos/stella-estudo/ESBOCO.md §AS TRÊS FAIXAS +). O dono e o trabalho dele sempre primeiro.
