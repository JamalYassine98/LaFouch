# O juiz POR DENTRO do Intelecto (o "B") na conversa — esboço da TRACO, 18/12 (nada implementado)

## O pedido do dono (as palavras dele)
"o juiz substitui o lora, esse 'juiz' é parte do intelecto" · "eu sinto que o B é melhor" · "vamos testar o B antes" ·
18/12 à tarde: "Eu TE PEDI no começo para ligar o juiz no intelecto por dentro, você inclusive FEZ TESTES" · "o maior também deveria aprender
graças ao novo modelo que instalamos nele, o juiz (MAS devemos ver se funciona ainda)".
**O que a TRACO fez e não fez:** fez os testes do B na ESCOLA e parou ali; NÃO ligou na conversa e não avisou com clareza. Conferido em 18/12:
nenhuma linha de cerebro/, central/ ou memoria/ chama o juiz ou o topo; no PC o Intelecto da conversa está "puro, sem LoRA", só com a DÚVIDA.

## O que o teste do B mediu (escola/mede_dentro.py; registro b-topo-1218.log no PC)
- O "topo" = UMA camada pequena (linear) em cima do pensamento de dentro dela, lido DEPOIS da resposta dela: "essa resposta está certa?".
- Prova das 1.000: ela pura 860 → **com o topo conferindo 896** (fala nova: 578 → 598; derrubou 22, consertou 42).
- A camada: 35, 41 e 42 dão praticamente o mesmo (1.821 · 1.822 · 1.821 de 2.000 nas lições). **A 42 é a ÚLTIMA camada.**
- O topo SOZINHO, antes de ela escrever: 768 (pior que ela). O que vale é o topo CONFERINDO a resposta dela.
- O topo não foi guardado (o teste só mediu). O teste usou o modelo cheio de 4 bits da escola, 6 candidatas e o texto antigo das fichas.

## Por que não é só "ligar"
O Intelecto da conversa roda no llama-server (b13304), ligado SEM a opção de entregar o estado de dentro (hoje o caminho /embedding responde 501).
A documentação do llama-server diz da opção: "--embedding, --embeddings: restrict to only support embedding use case; use only with dedicated
embedding models" — ou seja, pode ser que, ligada, ela deixe de RESPONDER (o /completion com o formulário, que é o que a conversa usa).
A documentação lida não diz se as duas coisas funcionam juntas nesta versão: **só medindo no PC**. E o servidor só entrega a ÚLTIMA camada
(não há escolha de camada) — o que serve, porque a 42 mede igual à 41.
(fonte: https://manpages.debian.org/unstable/llama.cpp-tools/llama-server.1.en.html — a página do README do servidor não abriu.)

## A proposta (usando o que já existe, sem caminho novo)
1. **O Intelecto da conversa passa a entregar o pensamento de dentro** (o mesmo servidor, a mesma leitura: o pedido já lido fica guardado
   por ele, então ler o estado depois da resposta custa pouco). Um lugar só: `maior.liga` e `maior.usa`.
2. **O topo mora no cérebro, ao lado do maior** (um arquivo pequeno em cerebro/intelecto). `maior.gaveta`, depois de ela escolher a ficha,
   pergunta ao topo "está certa?". Abaixo da régua = **DÚVIDA** — exatamente o caminho que já existe (gaveta devolve False, hesitou guarda as
   fichas, a frase sobe, quem pensa responde, vira aula). O topo não cria caminho: melhora a dúvida que hoje só olha a certeza do número.
3. **É aqui que o maior APRENDE** (a ligação solta E1): o topo é treinado na escola com as lições — as da colheita e as DA CONVERSA (o "é esta"
   e o "parece mas não é" de `ensina_gaveta`, que hoje só chegam ao menor). A cabeça dela fica parada (não esquece); só o topo muda.
   A trava "só entra se não esqueceu": a prova guardada das 300 não pode cair.
4. O topo é treinado com o estado que o servidor DA CONVERSA entrega (o mesmo arquivo .gguf, as 14 candidatas, o texto de hoje das fichas) —
   não com o do teste.

## O que precisa ser medido ANTES de implementar (nesta ordem; cada um é um estudo pequeno no PC)
a) O llama-server b13304 ligado com a opção do estado de dentro ainda RESPONDE o /completion com o formulário e as forças (n_probs)?
   (para medir, o Intelecto sai e volta: uns minutos sem ele na conversa.)
b) Ele entrega o estado da última palavra, cru (sem média, sem normalizar), de um modelo que gera?
c) Treinar o topo com ESSE estado e medir na prova guardada das 300: tem de passar dos 270 de hoje (ela pura + a dúvida).
d) Quanto tempo a mais por frase.
**Se (a) der "não":** não há caminho pronto para o B com este servidor. As saídas a estudar então: outro jeito de rodar o modelo que entregue
o estado, ou o juiz POR FORA (o A: 273 na guardada, mas é outro modelo e pesa na placa). Isso volta ao dono antes de qualquer passo.

## Não sei ainda
Se cabe no tempo da conversa; se o topo treinado no estado do .gguf mede igual ao do teste; o espanhol (nunca medido).

## MEDIDAS 1 e 2 — FEITAS (18/12 13:04–13:06, no PC; pedido traco-1218-servidor; escola/mede_dentro.py servidor)
Num servidor À PARTE (porta 8138), o mesmo programa (b13304) e o mesmo arquivo da conversa, 3 perguntas da prova guardada:
- **SEM a opção** (como a conversa está): responde; o estado NÃO vem (HTTP 501).
- **Com `--embeddings --pooling last`: (1) RESPONDE — SIM**, o /completion com o formulário e as forças, 3 de 3 iguais ao gabarito, 2,1–2,8 s.
  **(2) O ESTADO VEM — SIM**, por /embedding com embd_normalize −1: um vetor de 2.560 números da última palavra, CRU (norma ~217; pelo
  /v1/embeddings vem normalizado, norma 1,0), em **0,7 s**; o mesmo pedido duas vezes dá o mesmo estado; depois de pedir o estado ela responde igual.
- Com `--pooling none`: responde, mas o estado não vem (o pedido de 3.200 palavras não cabe no lote de 512; e seria um vetor por palavra).
**Conclusão:** o B cabe no programa que a conversa já usa: a opção `--embeddings --pooling last` e um pedido a mais de 0,7 s por frase.
A frase "restrict to only support embedding use case" da documentação NÃO vale nesta versão para o que a conversa usa.
O Intelecto da conversa saiu da placa durante a medida e voltou sozinho às 13:06 (4.235 MiB), puro, como estava.

## O QUE FALTA MEDIR
c) Treinar o topo com ESSE estado (as 2.000 lições) e medir na prova guardada das 300: tem de passar dos 270 (ela pura + a dúvida).
   Ler o estado das 2.300 perguntas leva ~2 h (≈3 s cada: a resposta dela + o estado), com o Intelecto fora da placa enquanto roda.
d) O tempo a mais por frase na conversa de verdade (medido à parte: 0,7 s).

## O TOPO DA CONVERSA — TREINADO E MEDIDO (18/12 15:20, no PC; pedido traco-1218-topo-3; escola/mede_dentro.py treina_topo)
- Lido o estado de dentro do Intelecto da conversa (o .gguf no llama-server, com `--embeddings --pooling last`): 2.300 × 2.560; 3,3 s por pergunta.
- Nas 2.000 lições ela acertou 1.691. O topo (força 0,1) diz certo/errado igual ao gabarito em 1.819 de 2.000 (julgadas por quem não as estudou).
- As réguas, escolhidas nas lições: o topo sozinho 0,42 · junto com a dúvida 0,15.
- **A PROVA GUARDADA (300, nunca estudadas):** ela pura **260** · ela + a dúvida **273** · ela + o topo **280** · ela + a dúvida + o topo **275**.
  A dúvida + o topo, em cima dela pura: derrubou 4 certas, consertou 19 erradas. A TRAVA (não ficar abaixo de ela + a dúvida): **PASSOU**.
- O que chama a atenção: o topo SOZINHO (280) foi melhor que os dois juntos (275) — nas lições também (1.801 × 1.792). A dúvida de hoje (a
  certeza do número) atrapalha um pouco o topo; o topo, sozinho, faz o papel dela e melhor.
- O topo está na ESCOLA (`escola/intelecto/juiz/topo-conversa.pt`, 43 KB; as notas em `topo-conversa-notas.json`). NÃO está no cérebro.
- NÃO medido: as 14 candidatas e o texto das fichas da conversa (o treino usou o formato da escola, 6 candidatas); o espanhol; o tempo a
  mais por frase na conversa; uma segunda prova guardada (300 é pouco: a diferença 273 → 280 são 7 perguntas).

## O JUIZ DENTRO DO INTELECTO — IMPLEMENTADO (18/12 tarde; ordem do dono: "a dúvida e a certeza vão para dentro do juiz, o juiz é parte do intelecto")
- **O uso** mora no Intelecto: `cerebro/intelecto/juiz.py` (a entrada = o estado de dentro + a certeza do número; `nota` → a nota e a régua;
  `entrega`/`entregue` = o arquivo do cérebro do PC, `cerebro\maior\juiz.json`). Contas simples, sem o torch.
- **A dúvida é a dele:** `maior.gaveta` pergunta ao juiz; abaixo da régua = dúvida, pelo MESMO caminho de antes (hesitou → o caso → o Estuda).
  Saiu `maior.DUVIDA` (a certeza sozinha abaixo de 0,5). Sem juiz no cérebro, sem estado ou sem certeza: não julga, a escolha vale.
- **O programa** nasce sempre entregando o estado (`maior.ESTADO`, em `maior.liga`); o plantão religa, com ninguém a usá-lo, o que estiver de pé
  ligado do jeito antigo (a mesma regra que religava o que ainda carregava um LoRA).
- **A escola** do juiz: `escola/juiz.py` (`le` = lê o que ela pensa, pela MESMA leitura da conversa; `treina [entrega]` = ensina, mede nas 300
  guardadas, a trava, e entrega). O juiz à parte (bge) e as medidas que levaram a este foram para `work/obsoletos/` (cópia: ramo
  backup-2026-12-18-antes-juiz-no-intelecto).

## MEDIDO E ENTREGUE (18/12 15:43–15:52, no PC)
- **Com a certeza dentro do juiz** (pedido traco-1218-juiz-mede): os MESMOS números do juiz sem ela — nas lições 1.819 de 2.000; nas 300 guardadas
  ela pura 260 → **com o juiz 280** (derrubou 1 certa, consertou 21 erradas); a régua 0,42. A certeza entrou e o juiz quase não a usa (o peso dela
  é 0,0098, igual à média dos outros 2.560): o estado de dentro já diz o que a certeza diria. Não piorou nem melhorou; ficou um lugar só.
- **Entregue ao cérebro** (traco-1218-juiz-entrega): `D:\LaFouch\Stella\cerebro\maior\juiz.json`; a 1ª nota lida de volta = a da escola (0,9800).
- **O plantão religou o Intelecto da conversa** entregando o estado (15:48:54), sozinho, com ninguém a usá-lo.
- **Na conversa** (traco-1218-juiz-confere, 15 frases pelo caminho da conversa, 14 fichas na mesa, só leitura): o juiz dá nota em todas as
  escolhas; 2 viraram dúvida — "gracias, eso era todo" (o juiz 0,04; a certeza dela 0,51: a dúvida de antes NÃO pegava) e "tá mas e o negócio
  lá de ontem" (o juiz 0,40; a certeza dela 1,00). **O que ele NÃO pegou:** "quem sou eu?" → ela leu "quem-e-o-robo" e o juiz deu 0,99.
- **O tempo por frase:** antes 1,5–2,1 s (o registro da ponte); agora 2,6–2,8 s (a do meio 2,8 s): ~1 s a mais, o pedido do estado.
- NÃO medido: uma prova com as 14 fichas da conversa e gabarito; o espanhol com gabarito (só 3 frases olhadas); o juiz foi ensinado com 6 fichas
  por pergunta. Não visto na conversa real do dono (só nesta conferência).
