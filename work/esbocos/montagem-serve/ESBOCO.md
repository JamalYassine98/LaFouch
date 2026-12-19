# A MONTAGEM: quando a memória responde e quando sobe (o critério do "serve") — esboço da TRACO, 19/12

Dono 19/12: "Pode fazer, só toma cuidado para não criar função repetida, ou duplicada, leia e analise antes de implementar."
O estudo está em `work/stella/memoria/LEIA.md` §9.4–9.5. Aqui: o que foi tentado e medido. **O livro que vale NÃO foi mexido.**

## O que já existe (nada novo a criar)
- O lugar do critério é UM: o livro da aula `escola/intelecto/base/montar-frase/01-a-fala-montada.json` (o `maior.monta` usa o livro e o formulário dela; `aula()` pega o arquivo mais novo da pasta).
- A regra 5 do livro já diz "não força uma peça que não responde"; o passo 3 do pedido pergunta só pelo assunto ("leia o nome da situação").
- A prova da escola (`supergerar.gerar_montar`) só tem "subir" com situações de OUTRO assunto. Nunca provou "mesmo assunto, peças que não respondem" — o caso da mesa.

## Tentativa 1 — só texto no livro (candidata.json) · MEDIDA 19/12 09:41 do PC · NÃO RESOLVEU
A mudança: regra 6 nova ("mesmo assunto não basta: as peças têm de dizer o que a pessoa pediu") + dois exemplos (contas) + o passo 3 do pedido. O formulário igual.
Medida (`mede_serve.py`, pedido traco-1219-mede-serve): as 17 frases que a memória respondeu hoje, pelos dois livros.
- "poderia me dizer o que significa essa giria" → hoje: resposta · candidato: resposta (a mesma fala). Entendeu "quer saber o significado de uma gíria" e respondeu "Sim. O senhor fala, eu acompanho."
- "Poderia me dizer algumas frases que eu falei mais cedo?" → os dois: "Lembro do essencial. O resto, pergunto."
- "E poderia me dizer o que significa então?" → os dois: resposta.
- Em 14 das 17 a decisão foi IGUAL; nas 3 que mudaram, mudou a peça ou o lado sem ganho (uma até deixou de subir).
- CONCLUSÃO: uma regra a mais num livro de 7 mil letras não muda a decisão dele. O texto não basta.
## Tentativa 2 — a regra REESCRITA, sem contradição (as 4 regras do juntar do dono) · MEDIDA 19/12 ~10:20 do PC · NÃO RESOLVEU
A regra 5, a conferência A e os passos 2 e 3 do pedido reescritos numa regra só (o mesmo assunto E a peça diz o que foi pedido); saiu o "decide pelo nome". O formulário igual.
- As mesmas 17 frases: a decisão não mudou em nenhuma das que importavam ("o que significa essa giria" → "Sim. O senhor fala, eu acompanho.").
## Tentativa 3 — a 2 + UM campo no formulário antes do "serve": "entrega" (copiar a resposta que entrega o que foi pedido, ou "nenhuma") · MEDIDA 19/12 ~10:30 · NÃO RESOLVEU
- Ele SABE dizer o que a pessoa pede: na 10 escreveu "saber se o robô entende gírias"; na 11, "saber-o-significado-de-girias". Distingue as duas.
- E mesmo assim, na 11, no campo "entrega" copiou "Sim. O senhor fala, eu acompanho." — nunca escreveu "nenhuma", em nenhuma das 17.
- CONCLUSÃO DAS TRÊS: com este Intelecto, dada uma ficha do mesmo tema e as peças dela, ele SEMPRE acha que uma peça serve. Mudar o texto ou o formulário da montagem não o faz subir. O conserto não é neste passo, ou não é deste jeito. PAREI de tentar redação.
- O que a medida mostrou de BOM: ele separa "quer saber SE o robô sabe" de "quer a informação". Esse saber existe; hoje ninguém o usa.
## A SOLUÇÃO DO DONO (19/12 ~10:45): COMPLETAR, não recusar
Dono: "Tecnicamente ele não tá respondendo errado, só não considerou todos os detalhes." — "poderia me dizer o que significa essa gíria?" → o "Sim, senhor" responde o "poderia?"; faltou o detalhe (o significado). É a bola azul com pontinhos vermelhos (a regra 3 do juntar): a memória diz o que tem, o que falta é buscado e sai UMA resposta só — "Sim, senhor. Kd vc quer dizer cadê você."

### O que JÁ EXISTE para isso (lido 19/12, só leitura — nada a criar de novo)
1. **A junção** (`cerebro/intelecto/juncao.junta`): monta UMA fala de vários pedaços (um cumprimento só, um "senhor" só). Já junta os pedaços da memória e já limpa a fala do motor.
2. **O motor já recebe o que a memória sabe da frase, na mesma chamada** (`pede_stella.conversa`): "O QUE A FRASE PEDE (o intelecto entendeu…)", a consulta que a memória mandou fazer ("o motor já recebe o que ela achou e só diz ao dono") e a dúvida do Intelecto ("é esta ou nenhuma?"). O desenho "a memória entrega o que tem, o motor completa" já existe em três formas.
3. **A resposta que agradou entra na memória** (`aprende.aprende_do_uso`, 18/12): com o elogio que o Intelecto leu, a resposta do motor vira resposta pronta da ficha que ele leu.
### As duas ligações que FALTAM (onde o caminho se parte hoje)
- **A. É "ou um ou outro".** Em `vigia`, quando a memória tem resposta pronta, ela vira a resposta inteira e o motor nem é chamado (`if pr and pr.get('resposta'): pensa = lambda…`). Não há a saída "a memória disse a parte dela; falta o detalhe".
- **B. A resposta completa não entraria na memória.** `aprende_do_uso` desiste quando a memória já responde àquela frase (`ja = pronta(...)` → None). Como hoje ela "responde" (com o "Sim, senhor"), a resposta completa nunca é aprendida.
### A pergunta em aberto (não decidida)
- QUEM percebe que falta o detalhe? Medido: ele nunca diz que as peças não servem; mas diz com precisão O QUE a pessoa pede ("saber se o robô entende gírias" × "saber o significado de gírias"). E a ficha tem a descrição dela ("perguntar se ele entende gírias"). O detalhe que falta é a diferença entre as duas. Não medido ainda.
### QUEM PERCEBE: O JUIZ (dono 19/12 ~11:00: "não construímos quem percebe se respondeu analisando todos os detalhes, e isso é trabalho do juiz")
Lido (só leitura) em `cerebro/intelecto/juiz.py`, `maior.gaveta`/`_monta` e `work/esbocos/juiz-por-dentro/ESBOCO.md`:
- O juiz JÁ EXISTE e é parte do Intelecto: uma camada pequena que olha o ESTADO DE DENTRO dela e a certeza, e dá uma nota de 0 a 1. Abaixo da régua (0,42) = dúvida. Quem o ensina é a escola (`escola/juiz.py`), com lições de gabarito.
- Hoje ele julga UMA coisa só: a ESCOLHA DA FICHA, na leitura (`maior.gaveta`). Foi feito porque ela escrevia "bate: sim" mesmo forçando a ficha — e o juiz via por dentro o que o texto não dizia (pegou 21 das 28 fichas forçadas na prova guardada).
- A MONTAGEM não tem juiz: `_monta` chama o Intelecto sem pedir o estado nem a certeza (a leitura pede: `forcas=…, estado=True`). Ali ninguém olha por dentro.
- É o MESMO desenho da leitura: na montagem ela escreve "serve: sim" sempre (medido 3 vezes hoje) — mudar o texto não adianta, como não adiantava na leitura. O que falta é o juiz olhar também esse passo.
- Para isso o juiz precisa de LIÇÕES deste caso (pedido + peças → "cobre tudo" / "falta o detalhe"), que a escola ainda não tem: a prova da fala montada nunca teve o caso "mesmo tema, falta o detalhe".
- NÃO lido ainda: `escola/juiz.py` (como se ensina e se entrega um juiz; se o mesmo juiz pode julgar duas coisas ou são duas réguas).
### COMO A ESCOLA ENSINA E ENTREGA O JUIZ (lido 19/12 ~11:20 em `escola/juiz.py`, só leitura)
- **O que é de qualquer juiz (já serve para o da montagem, sem função nova):** `leitura(Q, arq, campos, uma, acertou, nome)` — faz as perguntas ao Intelecto de pé e guarda o estado de dentro de cada resposta (o texto dela diz: "o juiz de uma aula ou de outra lê por aqui") · `ensina(X, Y)` e `aprende` — ensinam a camada com exemplos certo/errado, julgando cada parte por quem não a estudou.
- **O que hoje é de UM juiz só:** `perguntas()` (2.000 lições + 300 de prova guardada, da memória, só da escolha da ficha) · `treina()` (a conta "ela pura × com o juiz", a régua, a TRAVA) · a entrega (`cerebro/maior/juiz.json`: UM arquivo, UMA régua) · `juiz.nota(estado, certeza)` lê esse arquivo.
- Logo: o juiz da montagem é a MESMA camada e a MESMA escola, com OUTRAS lições e a nota dele guardada ao lado da outra (não é outro programa). Como guardar duas notas no mesmo lugar: NÃO desenhado.
- **As lições que faltam** (pedido + peças → "cobre tudo" / "falta o detalhe"), com gabarito por construção, como as da leitura: a frase de uma ficha com as respostas DELA = cobre · a frase de uma ficha com as respostas de uma VIZINHA do mesmo tema (as que o catálogo põe ao lado) = falta o detalhe. É o mesmo truque que `supergerar.gerar_situacao` já usa para a leitura. NÃO feito, NÃO medido.
- **Uma coisa que preciso dizer:** nas 4 frases de hoje o juiz que existe OLHOU a escolha da ficha e deu nota de passar (0,71 · 0,97 · 0,75 · 0,93; a régua 0,42). Ele deixou passar a ficha vizinha. O juiz da montagem seria um segundo olhar, noutro momento e vendo as respostas — não sei se o estado de dentro, nesse momento, mostra a falta. Só um ENSAIO pequeno diz (umas 200 lições, ~10 min de leitura na placa, ensinado e medido na escola, sem entregar nada ao cérebro).
### E SE O DETALHE JÁ ESTÁ NA MEMÓRIA? (pergunta do dono 19/12 ~11:35; respondido pelo código já lido, sem medida nova)
Hoje a montagem NÃO o acharia em dois casos:
1. **O detalhe mora em OUTRA ficha.** Quando o Intelecto lê a frase inteira, a leitura escolhe UMA ficha e a montagem recebe só as respostas dela (`_achados` → `[(0, f, q)]`; `_intelecto_monta(pergunta, lido, suas)`). O livro da montagem ensina com várias situações na MEMÓRIA ([1], [2]); o código entrega uma. É o conflito 10 do fluxograma ("uma ficha por frase").
2. **O detalhe mora na MESMA ficha, mas não foi sorteado.** As respostas são embaralhadas e só 3 vão à montagem (`PECAS = 3`); a ficha das gírias tem 9.
Onde JÁ funciona: o fato da loja ou a resposta viva dentro da resposta (`{nome}` → `fatos`/`ferramentas.viva`): a resposta pronta é completada com o que a memória sabe.
Logo, "completar" tem uma ordem natural: primeiro procurar o detalhe NA MEMÓRIA; só o que ela não tem vai ao motor (e volta para ela). NÃO desenhado.
### A DIREÇÃO QUE O DONO APROVOU (19/12 ~11:50) E O TESTE PEQUENO DELA
A regra certa (dono: "Concordo com sua regra certa"): **a INFORMAÇÃO só vem da memória ou da conversa; as PALAVRAS ele monta à vontade.** E: a língua e o conhecimento geral ele pode usar; FATO DA CASA (ele mesmo, o app, o projeto, o que aconteceu, depois a loja) só da memória ou da conversa. As regras detalhadas da loja ficam para a hora da Lulinet (dono: "e se dermos as regras sobre as coisas da loja depois?").
**Teste pequeno (19/12 10:37 do PC; `ve_solta.py` + `solta.json`, pedido traco-1219-ve-solta, só leitura):** a frase "poderia me dizer o que significa essa giria", com a troca de antes na conversa.
| | a mesa | a fala |
|---|---|---|
| A · livro de hoje | só a ficha das gírias | "Pego, senhor. Se não pegar, pergunto." |
| B · livro SOLTO (regras 2 e 3 trocadas) | a mesma | a MESMA |
| C · livro de hoje | + uma 2ª ficha com o detalhe | **"Kd vc" quer dizer "cadê você".** |
| D · livro solto | + a 2ª ficha | a mesma da C |
- **Com o detalhe NA MESA ele já monta certo, com o livro de HOJE** (C). E com a conversa de antes ele entendeu que "essa gíria" era o "kd você".
- **Soltar a regra no texto não muda nada** (B): mesmo autorizado, ele não usa o que sabe de fábrica — escolhe uma peça da mesa. É a 4ª vez hoje que mudar o texto do livro não muda o que ele faz.
- Guardas (não inventar fato da casa): nas duas, hoje e solto deram igual — o saldo de crédito SUBIU (certo); "as frases que falei mais cedo" continuou "Lembro do essencial" (o caso do mesmo tema: é trabalho do juiz).
- CONCLUSÃO (uma frase só): o que decide a resposta é O QUE CHEGA À MESA dele, não a regra escrita. O caminho é pôr o detalhe na mesa — da memória; e o que a memória não tem, o motor traz e ENTRA na memória.
## Achado de passagem
- A parte B da medida (a prova da escola) QUEBROU: `gerar_montar` pede a situação `cliente-se-despede-dizendo-que-gostou-de-conversar`, que não existe mais na memória (KeyError). A prova da fala montada não roda com a memória de hoje.
## O que NÃO foi feito
- Nenhuma mudança no livro que vale, no código da conversa ou na memória. Nada testado na mesa (não há o que testar ainda).
