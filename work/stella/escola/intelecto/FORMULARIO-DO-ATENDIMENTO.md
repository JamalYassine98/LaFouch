# O FORMULÁRIO DO BOM ATENDIMENTO — e o método para o Intelecto aprender

Pedido do dono, 15/12 14:40: "em vez de remendar cada erro, formule um formulário decente e estruturado de como é um bom atendimento; dali estude a interpretação, o contexto e as opções, além das minhas propostas; com isso, formule o método de ensino."

Fontes (todas conferidas nesta sessão): o estudo de atendimento de luxo (Ritz-Carlton, 15/12) · docs/APP-MAPA.md "Comunicação entre os robôs" (Titan→Lulinet) · work/stella/robos/COMO-SAO-OS-ROBOS.md · work/stella/memoria/conhecimentos/06-loja.md (clientes sempre pela API) · decisão da escada do atendimento (12/12: memória, depois Groq, Haiku, Sonnet) · o esboço do atendente do site (v94, 28/11) · as palavras do dono de 15/12 (conversa do aviador, cancelamento, desconto, memória do cliente) · os resultados das aulas de hoje.

JÁ EXISTIAM e valem junto com este arquivo (não repetir aqui): `work/stella/robos/lulinet/identidade/PERSONALIDADE-LULINET.md` e a da Laulinet (quem ela é, como fala, o que nunca faz), `work/ideias/16-padrao-luxo/VOZ-LAFOUCH.md` (a voz da loja), `work/stella/robos/COMO-SAO-OS-ROBOS.md`. Este arquivo acrescenta só o que faltava: o formulário por campo e o método de ensino. A Parte 1 resume os padrões que vão virar critério de prova.

## PARTE 1 — O que é um bom atendimento (os 10 padrões, a régua de toda fala)

1. **Acolher:** cumprimento de volta, com calor; pelo nome quando a cliente está logada.
2. **Entender de verdade:** responde a TUDO o que a pessoa disse, na ordem, e usa as palavras dela.
3. **Antecipar:** oferece o que ela ainda não pediu e vale para ela (peça em oferta; o cupom de quem está logada). O dado vem do Titan, nunca de palavras.
4. **Assumir o problema:** "eu resolvo", nunca "não é comigo". Só promete a ação que existe (cadastro, botão, WhatsApp).
5. **Tom de luxo:** "Com prazer", "Certamente", "Lamento". Nunca "sem problema", nunca "posso ajudar?". Português oficial, sem gênero do cliente. Lulinet: cortês, discreta. Laulinet: carinhosa, paciente.
6. **Honestidade:** preço, prazo, estoque e desconto só do cadastro/Titan. Desconto "ganha, não se dá". Nenhum fato inventado.
7. **Uma pergunta só**, só sobre o que falta, e nunca sobre o que a pessoa já disse.
8. **Dar saída:** toda fala termina com um próximo passo (ver, provar com a câmera, falar com uma pessoa no WhatsApp).
9. **Despedida calorosa** e convite a voltar, com um agradecimento só.
10. **Na dúvida, não chuta:** pergunta elaborada ou passa ao dono. Dado de saúde (grau) só serve para recomendar, nunca é dito de volta.

## PARTE 2 — O formulário (o que o Intelecto preenche a cada fala do cliente, nesta ordem)

| # | Campo | Pergunta que responde | De onde vem o dado | Como se confere |
|---|---|---|---|---|
| 1 | interpretacao | O que ela quer? (um ou mais pedidos) | a frase + conversa | leitura do professor |
| 2 | situacao | Qual das situações da colheita? ou "nenhuma" | colheita (394 em pt) | gabarito da situação |
| 3 | etapa | A conversa continua ou é nova? Em que passo do fluxo estamos? | conversa | aulas de contexto 1 e 2 |
| 4 | ja_disse | O que já foi dito (em qualquer fala)? | conversa | leitura |
| 5 | falta | O que o pedido ainda precisa? ou nada | "precisa de" da situação (A COMPLETAR) | critério fixado antes |
| 6 | para_quem | Quem fala, com quem, logada ou não, app ou site | etiqueta + sessão | automático |
| 7 | dados | O que a casa entrega agora: preço, oferta e cupom da conta (Titan); peças, descrições e campanhas (Semp); estoque | Titan, Semp e cadastro | código (nunca palavras) |
| 8 | opcoes | O que oferecer: modelos, saídas, recomendação | catálogo da Semp + dados + situação | leitura |
| 9 | forma | resposta · pergunta · resposta+pergunta · ação · passar ao dono | receita da situação | tipo + leitura |
| 10 | confianca | Tenho certeza? Se não: pergunta elaborada ou dono | acerto nas provas | limiar a definir |
| 11 | pecas | Quais peças (abertura, reconhecimento, conteúdo, pergunta/saída, ação) | gaveta do robô | leitura |
| 12 | fala | A fala montada | peças + palavras do cliente + dados | os 10 padrões |
| 13 | conferencia | Um segundo passe lê a fala: responde a tudo? repete? inventa? tom? | a própria fala | os 10 padrões |

Regras do formulário: os campos 1 a 6 são **leitura** (o Intelecto menor, na nuvem, já pode fazer). Os campos 7 e 8 são **dados** (código lê do cadastro; o Intelecto não os escreve). Os campos 9 a 13 são **montagem** (o Intelecto maior, no PC). O que não fecha em 10 sobe a escada do atendimento (memória, Groq, Haiku, Sonnet); o plano do dono nunca atende cliente.

## PARTE 3 — As receitas (quais funções entram, por tipo de situação) — cortadas à mão em 15/12, 63 falas, 8 tipos

1. **Procurar** (clássico, praia, cor): abertura · reconhecimento · pergunta ou convite.
2. **Dúvida** (tamanho): abertura · dica da loja · pedido de dado.
3. **Consultar e pedir dado** (cancelar reserva, reservar, trocar): abertura · "vou conferir" · pedido do dado.
4. **Lamentar e resolver** (defeito): "Lamento" · assumir · pedido do detalhe.
5. **Desconto** (corrigida pelo dono 15/12 14:14): informar as peças em oferta + o cupom de quem está logada; não conceder desconto novo ("ganha, não se dá"; oferta não soma com cupom). Dados do Titan.
6. **Despedida:** acolher · agradecer · convidar a voltar. Sem pergunta.
7. **Comparar:** abertura · pedir o critério (ou as peças, se ainda não foram ditas).
Variações: a abertura muda de tom (Com prazer / Lamento / Boa pergunta / nenhuma). A receita muda com a etapa (cancelar tem 3 turnos). Cobertura: 8 tipos de 394 situações.

## PARTE 4 — Quem decide o quê

- **Titan** (finanças): os PREÇOS, as ofertas, os cupons e as regras de desconto (a tela Ofertas é da área do Titan no mapa). **Lulinet só comunica.** Desconto fora da regra vai ao Titan e ao dono.
- **Semp** (marketing e catálogo; dono 15/12 14:42): os modelos, as descrições, as fotos e as campanhas. É dele o que a Lulinet mostra quando oferece ou recomenda peças (campo 8, opções). Semp e Titan combinam campanha × margem; a Lulinet devolve à Semp o que as clientes procuram.
- **Cadastro:** peças, estoque, cor, polarização. Se o atributo não está no cadastro, ela pergunta, não afirma.
- **Intelecto menor** (nuvem): lê, entende, situação, etapa, já disse, falta. Sempre ligado. **Intelecto maior** (PC): monta a fala e a pergunta elaborada. UM Intelecto só, uma gaveta por robô (dono 15/12).
- **Escada do atendimento:** memória primeiro; sem resposta, Groq, Haiku, Sonnet. O Intelecto existe para o atendimento não ficar caro.
- **Público:** app = com o dono (todas as situações); site = com clientes (só as de cliente).

## PARTE 5 — O MÉTODO DE ENSINO (uma aula por campo, na ordem do formulário)

Regra de ouro (nova, nascida dos erros de hoje): **o material vem antes da aula.** Se uma prova cobra algo que o livro e a memória não trazem, o erro é do material, não do aluno (regra 10 da RECEITA-DE-AULA). Por isso cada campo tem a sua coluna "material".

| Aula | Campo | Estado hoje | Material que falta | Quem fornece |
|---|---|---|---|---|
| Interpretar | 1 | ensinada antes desta sessão (não rerodei hoje) | — | — |
| Situação | 2 | não feita como aula (o programa escolhe) | gaveta com as 394 situações já existe | professor |
| Contexto 1 e 2 | 3 | feitas e aprovadas | — | — |
| Contexto 3: já disse e falta | 4 e 5 | rodada 15/12: 3 de 8 (leitura) | **"precisa de" por situação** (troca: número do pedido; frete: bairro…) | **o dono confirma**, o professor levanta |
| Dados e opções | 7 e 8 | não ensinável por palavras | ligação ao cadastro/Titan (ofertas, cupom da conta) | código/NUVEM |
| Forma e receitas | 9 | não feita | as 7 receitas acima | professor |
| Montar a fala | 10 a 12 | rodada 15/12: 5 de 6 e 4 de 6 (leitura); juntar peças funciona; repete pergunta já respondida (raiz = campo 5) | receitas + "precisa de" | professor |
| Conferência | 13 | não feita | os 10 padrões como checklist | professor |

Para cada aula, sempre: (1) sondagem; (2) o critério fixado ANTES da prova; (3) o livro traz o que a prova cobra; (4) um pedido curto; (5) prova com frases novas da colheita; (6) a nota é minha, por leitura (o programa é só filtro); (7) dúvida declarada = resposta à parte e prova nova; (8) paralela com outras frases; (9) não se avança enquanto não passar. Nunca ensinar o gabarito. Teste final: conversas inteiras da colheita, turno a turno, lidas por mim com os 10 padrões.

## O "precisa de" — RASCUNHO para o dono confirmar (campo 5; levantado em 15/12)
Marcado (L) = o que as falas da colheita já pedem; (S) = suposição minha, confirmar.
| Situação | Precisa de |
|---|---|
| trocar o pedido (cor ou modelo) | (L) o número do pedido e o que quer no lugar |
| entrega / frete | (S) o bairro (o seu exemplo da aula 3) |
| cancelar a reserva | (L) qual peça e em nome de quem |
| reservar uma peça | (L) qual peça e por quanto tempo |
| defeito | (L) o modelo e o que apresentou |
| dúvida de tamanho | (L) um óculos que já serve, ou o formato do rosto |
| provar antes | (L) qual modelo |
| comparar peças | (L) quais peças, ou o critério (conforto, estilo, uso) |
| procurar clássico, praia, cor | (L) nada é obrigatório; ajuda saber a cor ou a ocasião |
| comprar a armação | (S) qual armação |
| lente para ler | (S) o grau |
| despedida | nada |

## PARTE 6 — O que só o dono define (lista curta)

1. O "precisa de" de cada situação (começando pelos 8 tipos).
2. As dicas da loja que podem ser ditas ("o mais seguro é comparar com um óculos seu").
3. O que lembrar da cliente logada, por quanto tempo, e o consentimento.
4. Se o Intelecto maior pode falar direto com o cliente; o que acontece com o PC desligado.
5. O limiar de confiança (campo 10): abaixo dele, pergunta elaborada ou WhatsApp.
6. Se os nomes Lulinet/Luna e Laulinet/Lana aparecem para o cliente (hoje o site mostra "Atendimento LaFouch").
