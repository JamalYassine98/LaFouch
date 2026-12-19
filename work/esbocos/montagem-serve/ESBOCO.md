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
## Achado de passagem
- A parte B da medida (a prova da escola) QUEBROU: `gerar_montar` pede a situação `cliente-se-despede-dizendo-que-gostou-de-conversar`, que não existe mais na memória (KeyError). A prova da fala montada não roda com a memória de hoje.
## O que NÃO foi feito
- Nenhuma mudança no livro que vale, no código da conversa ou na memória. Nada testado na mesa (não há o que testar ainda).
