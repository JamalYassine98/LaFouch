# PASSAGEM — A ESCOLA E O MÉTODO DE ESTUDO DO INTELECTO MAIOR (o gerador pequeno)

Escrita pela sessão ESBOCO em 15/12/2026 11:10, a pedido do dono ("me passe todo o relatório para passar a outra sessão referente à escola e os métodos de estudo completo do intelecto maior — não deixe escapar nenhum detalhe").
Quem recebe: leia inteiro ANTES de qualquer passo. O que está marcado **[não conferido]** eu não verifiquei; o que está marcado **[de memória]** veio da conversa e não foi relido em arquivo agora.

---

## 1. O que é o Intelecto maior e para que serve

**As palavras do dono**
- "O intelecto nada mais é: o sistema que permite entender o contexto do que está sendo solicitado. Interpretação de texto."
- "SERÁ UM ÚNICO intelecto: menor e MAIOR dentro do mesmo intelecto." (15/12 04:35)
- O alvo não é gramática de linguista: "é entender perfeitamente a frase que está lendo. Quero um óculos polarizado → quer um óculos de sol polarizado → pega da memória palavras prontas e dali retorna uma frase bem elaborada de atendimento. Isso não requer motor, por mais que pareça que sim." (15/12 09:41)
- Por que as provas: "antes ele não conseguia fazer nada, literalmente retornava vazio." (09:43)
- "O gargalo agora é o intelecto; sem ele totalmente desenvolvido, não adianta testarmos o Argus agora."

**A ideia confirmada por ele ponto a ponto** (está na memória dos planos, linhas A a H; rodar e ler antes de tudo):

```
python3 work/stella/memoria/planos.py falas "o Intelecto da Stella: o porteiro, o grande e os cadernos (ideia em elaboração — NÃO é código)"
```

- **A.** O Intelecto é quem ENTENDE. Lê toda frase, sempre, em primeiro lugar. Não cria resposta: vai à memória e devolve a frase que serve ao que interpretou. O motor (Groq → Haiku → Sonnet → Opus) só escreve quando a memória não tem. O dado da loja quem dá é o Titan.
- **B.** Um Intelecto só, em dois tamanhos: o maior na placa do PC; o menor na nuvem ("melhor ter ele do que não ter nada"). O maior é um modelo já pronto que LÊ E INTERPRETA em vez de decorar: o gerador pequeno. Ele só interpreta e escolhe da memória; nunca redige a resposta (senão vira "um Groq mais burro").
- **C.** A Escada escolhe o motor certo ANTES de começar; para isso o peso e o tipo têm de vir da leitura do Intelecto.
- **D.** O plano, nesta ordem: 1) materiais novos da escola + metodologia nova; 2) construir a base do novo Intelecto; 3) confirmar que aprendeu; 4) só então o teste das 40 frases da colheita (o gabarito dá a nota). **Nunca dar a prova antes de ensinar.**
- **E.** Os materiais novos = a BASE LINGUÍSTICA: as regras da própria língua, português do Brasil e espanhol da América Latina ("castellano").
- **F.** A metodologia: o professor (o Claude) explica; livro aberto; rodadas pequenas (ensina → prova com gabarito → ele declara dúvidas → o professor responde → próxima rodada). O dono não precisa ver os materiais antes.
- **G.** Como instruir (medido): quanto mais ambígua a regra, mais ele demora e inventa. Nunca dar um papel ao modelo. Não sobrar decisão para ele: o que entregar, em que forma, onde parar.
- **H.** Os ajustes: pela raiz, um conceito por aula; sanar a dúvida à parte sem mexer nas definições; ficar no conceito até acertar tudo.

**O que NÃO está feito (visto no código em 15/12):** o Intelecto maior só existe na ESCOLA. O cérebro (`work/stella/cerebro/intelecto/modelo.py`) ainda usa o pequeno (a base e5 treinada, as "gavetas"), e na nuvem não há Intelecto nenhum (valem as palavras soltas). Ligar o maior ao cérebro é passo futuro, só com o dono.

---

## 2. As máquinas e os arquivos

**O modelo:** Gemma 4 E4B, arquivo `gemma-4-E4B_q4_0-it.gguf` (QAT Q4_0, ~5,15 GB **[de memória]**; ~4 bilhões de parâmetros "efetivos"), oficial da Google, Apache 2.0.
**O programa que o roda:** llama.cpp (`llama-server.exe`, versão b13304, CUDA 12.4 **[de memória]**), uma pasta, sem instalar. O Ollama foi desinstalado pelo dono.
**A placa:** RTX 4060 Ti 8 GB. O gerador ocupa ~3,1 GB. Nas aulas: ~0,3 a 0,5 s por frase.

**No PC do dono** (`D:\LaFouch\Stella`; da ponte do app aparece como `$HOME/mnt/LaFouch/Stella`):
- `escola\intelecto\candidatos\gemma-4-e4b\` — o arquivo do modelo, `ORIGEM.txt`, `llama-server.log`, e os resultados: `aula-<matéria>-NN[-paralela|-superN]-<data>.json`, `sondagem-<data>.json`, `medida-<data>.json`.
- `ferramentas\intelecto\llama-cpp\` — o programa.
- `central\pedidos\` — onde se deixa o pedido; `central\resultados\<id>.log` e `<id>.json` — a saída.
- `D:\LaFouch\chaves` — **nunca abrir** (regra 22).

**No projeto** (`work/stella/escola/`):
- `treina.py` — tudo num lugar: `aula`, `sondagem`, `gerador`.
- `supergerar.py` — o super teste (frases geradas por moldes).
- `intelecto/RECEITA-DE-AULA.md` — a receita aprovada (ler).
- `intelecto/sondagem.json` — a sondagem do nível.
- `intelecto/base/portugues/NN-*.json` e `intelecto/base/espanhol/NN-*.json` — as aulas.
- `intelecto/colheita/` — o material de conversa (9.640 situações), de onde sai o teste final.
- Superados: `work/obsoletos/intelecto-base-15-12/` (as duas aulas da manhã; o `LEIA.md` diz por quê) e `work/obsoletos/intelecto-base-uma-pasta-so/`.
- Backups: ramos `backup-2026-12-15-antes-refazer-base` e `backup-2026-12-15-antes-separar-materias`.

---

## 3. Como o gerador é chamado (em `treina.py`, `_gerador_ligado`)

- Liga o servidor: `-ngl 99 -c 24576 --host 127.0.0.1 --port 8137 --no-webui --reasoning off`.
  O contexto subiu de 8192 para **24576** no commit `f812c12`, porque os livros crescem (7 aulas ≈ 21 mil letras ≈ 7 mil pedaços).
- Cada frase: `POST /apply-template` (monta o texto com o molde do próprio modelo) e depois `POST /completion` com `json_schema` (o formulário), `temperature 0`, `cache_prompt true`, `n_predict` = o teto.
- **A escrita é travada no formulário desde o primeiro pedaço.** Sem isso ele "pensa por escrito" antes de anotar: na 1ª medida, 22 de 50 respostas vieram vazias.
- Se esse caminho falhar, vai pelo chat (`/v1/chat/completions`) e fica anotado `pelo_chat` e `pensou`.
- A mensagem de sistema = os livros + o pedido; a mensagem do usuário = só a frase.

---

## 4. Como se roda um estudo na placa (o pedido "estuda")

1. Escrever ou alterar o `.json` da aula. **Commit e push no main** (o plantão só roda commit que está no main).
2. Deixar o pedido em `D:\LaFouch\Stella\central\pedidos\<id>.json`:

```
{"id": "aula-pt-05-prova-d", "acao": "estuda", "dados": {"commit": "<hash do main>", "materia": "intelecto", "script": "work/stella/escola/treina.py", "args": ["aula", "portugues", "05"], "quem": "ESBOCO", "porque": "..."}}
```

   Para a paralela: `"args": ["aula", "portugues", "05", "paralela"]`. Super teste: `["aula", "portugues", "01", "super", "5000"]`. Sondagem: `["sondagem"]`. Medida: `["gerador"]`.
3. O plantão roda com o python da matéria, naquele commit. Estados do `<id>.json`: esperando · rodando · pronto · erro · parado. "esperando" traz o `motivo`.
4. **A voz tem prioridade na placa.** Hoje 8 pedidos esperaram ~10 min atrás de pedidos de voz (`fala-*`). Cada aula leva ~0,3 min.
5. Um estudo por vez. Parar: um pedido `{"acao": "para_estudos"}` ou o dono dizer "Stella, para os estudos".
6. **Usar sempre um id novo** (um id que já tem resultado não roda de novo).
7. Pela ponte do app: cada chamada dura no máximo 180 s; esperar com `sleep` de até 175 s e olhar de novo. Sem PC ligado e com o app do Claude aberto, não há como ler os resultados.

---

## 5. O formato de uma aula (`base/<matéria>/NN-nome.json`)

```
{"_sobre": "de onde veio, o que foi lido de verdade, o que mudou",
 "aula": "o numeral",
 "livro": "o texto da aula (uma língua só)",
 "pedido": "a pergunta, curta",
 "formulario": {esquema JSON que trava a resposta},
 "prova": [{"frase": "...", "gabarito": {"numerais": ["sete"], "duvida": ""}}],
 "paralela": [o mesmo conceito, frases diferentes],
 "respondido": [{"rodada": "a", "resposta_do_professor": "..."}]}
```

- **Livro aberto e acumulado:** ao rodar a aula NN, o gerador recebe os livros de todas as aulas da matéria até a NN. Depois do livro de cada aula entram as respostas do professor dela, cada uma numa linha "- CASO RESPONDIDO PELO PROFESSOR: …". Por último, o pedido da aula NN.
- **O pedido padrão:** "Quais palavras desta frase são X? / Em "x": escreva só as palavras que estão escritas na frase e são X, na ordem em que aparecem. / Se a frase não tem nenhum X: deixe "x" vazia e escreva em "duvida": não encontrei X. / Se você não sabe dizer se uma palavra da frase é X: escreva essa palavra em "duvida". / Se não tem dúvida: deixe "duvida" vazia."
- **O formulário padrão:** `{"<chave>": lista de até 8 textos (até 16 letras; 30 no substantivo, 12 no artigo), "duvida": texto de até 140 letras}`. Chaves: substantivos · artigos · adjetivos · numerais · adverbios · preposicoes · conjuncoes.
- **A nota** (`aula()` em `treina.py`): a lista conta certa se tem as mesmas palavras (comparadas sem acento, minúsculas, ordenadas); o campo de texto conta certo se for igual. `"*"` no gabarito = ele tem de dizer alguma coisa.

---

## 6. O método de ensino (a RECEITA + o que o dono corrigiu)

A receita completa, com 13 passos, está em `intelecto/RECEITA-DE-AULA.md`. O essencial, com as palavras dele:

1. **Um conceito por aula, pela raiz.** Definição simples, uma ideia só, sem termo que ainda não foi ensinado. ("de forma ambígua você disse o que é um artigo")
2. **Mostrar cada caso do conceito numa frase**, apontado, inclusive o caso "não tem". ("você nem sequer mostrou os artigos")
3. **O pedido é uma pergunta só**, curta, sem "aplique", sem ordem dupla. ("o pedido precisa ser preciso mas ao mesmo tempo simples de entender; quanto mais precisa a instrução, menor a margem de erro"). Ele segue o pedido ao pé da letra: "aplique a definição de artigo à frase" fez ele *colocar* artigo na frase. "Encontre O artigo" fez ele achar que só havia um.
4. **Opção de escolha se escreve NO pedido.** Opção que está só no formulário ele não "vê" (visto na sondagem, degraus 5, 6 e 7).
5. **Cada língua o seu livro.** Português do Brasil e espanhol da América Latina são matérias separadas, cada uma com a sua nota. ("o coitado não sabe a diferença entre espanhol e português")
6. **Nunca testar antes de ensinar; nunca ensinar o gabarito.** Nenhuma frase da prova ou da paralela pode estar no livro, nem um trecho de 4 palavras seguidas igual (conferir por programa).
7. **O que está certo não se mexe.** ("se está certo ele não desaprende o que está certo"). Reescrever uma definição que funcionava deixou a regra ambígua e ele perdeu respostas certas.
8. **A DÚVIDA DO ALUNO SE RESPONDE — SEMPRE.** É a correção mais recente e a mais grave (15/12 10:19–10:20):
   - "Você não sancionou as dúvidas do aluno."
   - "Refazer o teste, desta vez você tem que explicar toda vez que ele tem dúvidas."
   - Como fazer: a dúvida declarada NÃO é erro. O professor responde só aquele caso, À PARTE (no campo `respondido` da aula), na língua da frase, com detalhe, sem reescrever o livro. Depois roda de novo. Repetir até não sobrar dúvida. Só então olhar a nota.
9. **Falta de conteúdo se conserta COMPLETANDO O LIVRO**, não com corretivo à parte. ("temos que refazer, o objetivo é ele ter material de alta qualidade"). À parte é só para dúvida declarada e caso raro.
10. **Antes de dizer "o erro foi do material", conferir.** ("Como você sabe que foi no material e não no aluno?"). Para cada erro: abrir o livro e ver se a informação estava lá. Não estava → completar o livro. Estava → é capacidade dele ou jeito do pedido → o conserto é outro. Antes de culpar o aluno, olhar o que o professor pediu ("talvez o problema esteja nas instruções").
11. **Ficar no conceito até acertar tudo**, com prova paralela (frases diferentes) depois de cada correção. Nunca repetir a mesma prova depois de corrigir.
12. **Nunca dar papel ao modelo** ("thinking like Stella"). A instrução é só da língua.
13. **Ler uma fonte e já ensinar.** ("Não adianta você ler as fontes, você vai esquecer depois. Leia uma e ensine.")
14. **Fonte única e só dado.** ("Use a mesma fonte de estudo. Não existe opinião — o que existe é informação e dados.") Se a fonte não decide um caso, a frase fica fora das provas e o caso vai como dúvida.
15. **Aulas em paralelo** só com a regra 14. O dono aprovou ("Sim") 4 ajudantes para numeral, advérbio, preposição e conjunção. Os ajudantes são sub-agentes da sessão (tipo `esboco`, pelo plano, sem chave paga), **não são olhos do Argus** e o dono não os vê pela câmera.
16. **Tom com o dono:** responder ao que ele perguntou; dar **palpites marcados como palpite** (só para entender, nunca para agir sem o "sim" dele); ele acha o Sonnet sério demais.

---

## 7. As fontes (a hierarquia combinada)

- **Nomes e classes:** Nomenclatura Gramatical Brasileira (Portaria MEC 36/1959). As 10 classes: substantivo, artigo, adjetivo, numeral, pronome, verbo, advérbio, preposição, conjunção, interjeição.
- **Explicação de cada ponto:** Bechara (Moderna Gramática Portuguesa); Cunha & Cintra e Cegalla quando concordam.
- **Ortografia:** o Acordo (Decreto 6.583/2008, planalto.gov.br).
- **Espanhol:** Nueva gramática de la lengua española (RAE/ASALE).
- **Uso e sentido:** Neves, Bagno. **Intenção:** atos de fala (Austin, Searle).
- **A verdade sobre o que foi lido:** o texto original da NGB **não abriu** (cópias atrás de login; o link da USP devolveu só a página inicial). Bechara e Cunha & Cintra foram lidos **só por citações em teses e artigos, e por resumo de ferramenta** — nunca o texto completo. Toda aula diz isso no `_sobre`. Conferir com o original quando houver.
- Não achei contradição concreta entre Bechara e Cunha & Cintra. As diferenças vistas (Azeredo: numeral dentro dos nomes; material da USP) são propostas de outra classificação: **não entram no livro**.
- **Direito autoral:** as aulas são escritas com palavras próprias, sem copiar trecho dos livros.

---

## 8. As decisões fixas para todas as aulas de classe

- "um, uma, uns, umas" contam como **artigo** nas provas. No livro do numeral: a função decide (antes do substantivo sem contar = artigo; contando = numeral).
- **Contrações** (do, da, no, na, pelo, ao, à, num…) e a palavra "a" ficam **fora** de toda prova e paralela. A contração ganha aula própria depois da preposição.
- **Palavras de função dupla ficam fora das provas:** que, como, quando, se, mais, menos, muito, pouco, só, até, ainda, logo, pois, segundo, meio, tudo, bastante, nada, também, apenas, aliás, inclusive, então, "por que".
- Pronome ainda não foi ensinado: pode aparecer na frase, nunca como alvo.
- Nenhuma frase reaproveitada de outra prova. 12 + 12 frases por aula; cerca de 3 em cada 12 sem o alvo.
- "sim" saiu das provas do advérbio (a fonte não decide).
- Locução ("de couro") não conta como adjetivo.
- A lista das preposições é atribuída a **Bechara** (não à NGB).

---

## 9. O que já foi feito e as notas

**De manhã (superado, só para saber):** duas aulas (tipos de frase; verbo e complemento): 18 de 18; 19 de 20 e 21 de 25. Mostraram que a rodada pequena funciona. Foram a obsoletos porque ensinavam sem dizer o que é cada classe.

**A medida do gerador** (`treina.py gerador`, rascunho, imprecisa — o dono mandou parar): com um papel ("você é o Intelecto da Stella") → 22 de 50 vazias; só "leia e interprete a frase" → 8 a 9 s por frase e palavras inventadas; formulário curto, sem pensar → 1,2 a 1,7 s. Categoria certa 44% sem ter estudado nada, contra 69% do Intelecto pequeno, que fica em dúvida em 67% das mesmas frases.

**A sondagem** (`treina.py sondagem`; livro fechado; 7 degraus: 1 ler · 2 entender o enunciado de 3 jeitos · 3 palavras · 4 a frase · 5 o sentido · 6 as opções em outra ordem · 7 as opções escritas no pedido). O boletim está no PC (`sondagem-*.json`). **[os números não estão comigo agora]**

**As aulas (commits no main):**

| Aula | Português | Espanhol |
|---|---|---|
| 01 classe de palavras e substantivo | feita; 48 de 48 nas duas línguas na 1ª série de rodadas | feita |
| 02 artigo | feita (3 dúvidas respondidas à parte) | feita (3 respondidas) |
| 03 adjetivo | prova 11/12 → livro completado → **12/12 e paralela 12/12** | não escrita |
| 04 numeral | prova 11/12 · paralela 12/12 | não escrita |
| 05 advérbio | prova 11/12 · paralela 10/12 | não escrita |
| 06 preposição | prova 11/12 · paralela 9/12 | não escrita |
| 07 conjunção | prova 11/12 · paralela 11/12 | não escrita |

**Super teste da aula 01** (5.000 frases geradas): 93,3% no total (espanhol 97,1%, português 89,5%) — medido com um erro dentro do livro, depois corrigido.
**Teste de 100 por língua:** espanhol 100/100; português 93/100. O livro do português foi completado depois (commit `57c1851`) e **o teste de 100 do português não foi rodado de novo**.

**Os erros das aulas 04 a 07 (primeira rodada, commit `f812c12`):**
- 04 prova: "vieram vários clientes" → lista vazia e "não encontrei numeral". Está CERTO; contou como erro por causa do corretor (ver 10).
- 05 prova: "não quero lente grossa" → não achou "não". Paralela: "não chegaram as lentes" → não achou "não"; "agora a loja abre" → não achou "agora" (advérbio no começo da frase).
- 06 prova: "quero uma lente com filtro azul" → ["com", "de"] (inventou "de"; levou 1,40 s). Paralela: "Rafa, fecha o caixa" → vazia e duvida "duvida"; "li um texto sobre armações" → ["um"] (não achou "sobre", marcou "um"); "o cliente voltou amanhã" → vazia e duvida "duvida".
- 07 prova: "o relógio dourado chegou cedo" → ["duvida"] na lista. Paralela: "o motoboy deixou o pacote ontem" → ["duvida"].

**O que foi feito depois (commit `d16471e`, 10:21):** as 5 dúvidas respondidas à parte (`respondido`, rodada "a"): uma na aula 04, duas na 06, duas na 07. A aula 05 não teve dúvida declarada.

---

## 10. O QUE ESTÁ PARADO AGORA (começar por aqui)

1. **8 pedidos esperando ou já rodados no PC**, no commit `d16471e18694ab0d76b22c835c3d6a9260f9d964`: `aula-pt-04-prova-c`, `aula-pt-04-paralela-c`, e o mesmo para 05, 06 e 07. O PC caiu (luz ou internet) logo depois de eu deixá-los. **Não sei se rodaram.** Ao voltar o PC: olhar `central\resultados\aula-pt-0N-*-c.json`; se não rodaram e não estão mais em `pedidos\`, mandar de novo com outro id.
2. **Ler os resultados separando:** (a) dúvida declarada → responder à parte e rodar de novo; (b) erro com certeza → conferir no livro se a informação estava lá (regra 10 do método) e só então decidir: completar o livro, ou mudar o pedido/exemplos.
3. **Já se sabe (ainda sem conserto):**
   - "sobre" estava no livro da preposição e ele errou: não é falta de material.
   - Ele escreveu a palavra "duvida" como resposta. Pode ser falha de formato (repetiu o nome do campo) ou o jeito dele de dizer "não achei". O pedido não deixa claro o que escrever ali quando a dúvida é "não sei se tem".
   - "não" e "agora" no começo da frase: olhar o livro do advérbio.
4. **Defeito de medição, sem decisão clara do dono:** o pedido manda escrever "não encontrei X" quando não há nenhum, mas o gabarito espera `duvida` vazio. A resposta certa conta como erro. Eu perguntei se o corretor pode aceitar as duas formas; ele respondeu "Sim, mas tem um erro grave que você cometeu" e passou ao erro grave (as dúvidas). **O corretor NÃO foi mudado. Confirmar com ele antes de mexer.**
5. **O dono ainda não respondeu** se quer a conferência erro por erro (material × aluno) mostrada a ele.
6. **CAPACIDADE A ENSINAR — RECOMENDAR UM ÓCULOS (dono 15/12 14:04: "ela também pode recomendar um óculos… anota essa ideia para finalmente o intelecto ter uma dessas capacidades").** Esboço aprovado da atendente do site: `work/ideias/18-inicio-inteiro/esboco-18-v94-atendente-interacao.mp4` (28/11; ela já recomenda: "Temos a Céleste, em Rosé: leve e com proteção total. Quer ver de perto ou provar com a câmera?"). Conversa modelo do dono: Cliente "Bom dia… Estou procurando um óculos de sol" → "Bom dia! Claro, qual modelo você gostaria de ver?" → "aviador" → "Claro, aqui estão alguns modelos. Tem alguma preferência de cor?". Vídeo da conversa modelo no visual aprovado: feito em 15/12 (não está no projeto; falta o cartão do modelo real, que precisa do cadastro). Como a aula deve ser: (a) a PEÇA, o preço e o estoque vêm do cadastro, nunca de palavras montadas; o Intelecto escolhe qual peça combina com o que o cliente disse e escreve a fala; (b) o motivo usa as palavras do cliente ("para dirigir" → polarizada), e só afirma o que o cadastro diz (sem o atributo, pergunta); (c) a fala termina numa saída (ver de perto, provar com a câmera, falar com uma pessoa); (d) sem peça que combine = pergunta elaborada ou o WhatsApp do dono, nunca um palpite. Não começou; entra depois da aula de montar a fala (atendimento, Lulinet).
7. **DECISÃO DO DONO (15/12 14:07, "concordo"): UM Intelecto só, com uma gaveta por robô** (vale para o maior no PC e para o menor na nuvem). A voz de cada robô vem da colheita do ofício dele (etiqueta), não de outro modelo; cada chamada leva a etiqueta do robô e só abre a gaveta dele. Se a voz vazar de um robô para o outro nas aulas com frases novas, só então se pensa em ajuste leve por robô.
8. **MONTAR A FALA — O CORTE EM PEÇAS (15/12 14:12, feito à mão por mim, NÃO passou pelo Intelecto; dono: "Sim" a repetir o corte antes de escrever a aula).** Li 63 falas reais da colheita da Lulinet de 8 tipos de situação (procurar clássico/praia/cor, dúvida de tamanho, cancelar a reserva, despedida, trocar por defeito, reservar sem pagar, pedir desconto, comparar peças). As falas se cortam em PEÇAS com função, e a RECEITA (quais funções entram, em que ordem, se termina em pergunta) depende do TIPO de situação e da ETAPA da conversa. Achados: (a) 7 receitas cobrem os 8 tipos: procurar (abertura · reconhecimento · pergunta/convite), dúvida (abertura · dica da loja · pedido de dado), consultar+pedir dado (cancelar reserva, reservar, trocar), lamentar+resolver (defeito), não prometer+verificar (desconto), acolher+agradecer+convidar a voltar (despedida, sem pergunta), comparar (abertura · pedir as peças OU o critério). (b) A ABERTURA muda de tom pelo tipo: "Com prazer" (pedido), "Lamento" (problema), "Boa pergunta" (dúvida), nenhuma (despedida, desconto). (c) Cancelar tem 3 turnos (pedir o dado → motivo → encaminhar com o contato clicável): a receita depende da ETAPA (a aula de contexto já ensina). (d) PEÇA DE AÇÃO ("eu encaminho o cancelamento", "vou verificar") só pode ser usada se a ação existir (cadastro, cupom, botão do WhatsApp); sem isso, passa ao dono. (e) Peça de dica da loja ("o mais seguro é comparar com um óculos seu") é conhecimento da loja: só vale se o dono aprovar. (f) Preço, desconto e prazo nunca vêm de peça de palavras; vêm do cadastro. (g) Se o cliente já disse o dado (peça, modelo), a peça de pedir esse dado não entra. (h) Regras de código: um só agradecimento por fala; não repetir palavra; cobertura: só 8 das 394 situações foram cortadas.

---

**9. O FORMULÁRIO DO BOM ATENDIMENTO (dono 15/12 14:40) é agora o mapa de toda a escada do atendimento:** `FORMULARIO-DO-ATENDIMENTO.md` (os 10 padrões, os 13 campos, as 7 receitas, quem decide o quê, o método por campo e o que só o dono define). Ensinar na ordem dele; o material antes da aula. Resultados de 15/12 (leitura): aula 1 montar a fala 5/6 e a paralela 4/6; contexto 03 já disse e falta 3/8 (raiz: falta o "precisa de" por situação). **Série final (leitura, 100 conversas novas por rodada, gerador `supergerar.gerar_contexto`):** versão d5394be do material (formulário com `precisa`, `modelo_dito`, `apresentou_dito`, `ja_disse`, `falta` em lista fechada) → **100/100 três vezes seguidas** (15/12 à tarde). Antes, com o material em ajuste: 86, 88, 92, 100, 98, 99, 98, 100, 99, 98, 99, 98.
**10. O CICLO DO INTELECTO (ideia do dono 15/12 15:37, ainda para elaborar com outra sessão — NADA implementado):** o Intelecto tem as duas funções, ENTENDER e MONTAR a fala, mas só UMA decisão, no entender.
- **Entendeu** (achou a interpretação e as palavras na memória) → ele mesmo monta a fala. A escada não é chamada. Quando só o entender basta (ação no app, ex. "Argus, toque em Ajustes"), não há fala.
- **Não conseguiu interpretar, ou entendeu mas não achou as palavras** → sobe a escada (Groq → Haiku → Sonnet) levando a interpretação já pronta; a escada gera a fala e ela **entra na memória de todo jeito**, ligada à interpretação. Na próxima vez ele monta sozinho: é o ciclo que alimenta a memória e gasta IA paga só uma vez por situação.
- **Trava sugerida (não decidida):** a fala gerada entra como candidata e serve já; só vira fala fixa depois de lida (professor ou dono em lote), para uma frase torta não se repetir para todos os clientes. O dono decide quem aprova.
- **Para a escola:** a nota do entender passa a incluir "reconhecer que não entendeu" (dizer em vez de chutar); a aula montar-frase cobra "só monta quando achou as palavras". Campo 10 (confiança) do FORMULÁRIO vira o sinal único "achei as palavras?". **Não conferido no código:** como a escada de hoje trata o menor/maior.

## 11. O que falta na grade

1. **Português, classes:** pronome, verbo, interjeição. Depois: a aula da contração e a aula "mesma palavra, função diferente" (um/uma, que, como, para, a…).
2. **Português, o livro inteiro** (pedido dele: "TUDO que representa a linguística portuguesa do Brasil… acentos, crase, vírgula"). O índice proposto, em 8 capítulos: 1 sons e sílabas · 2 escrita (acentos, hífen, maiúsculas, s/z/x/ch, g/j) · 3 palavras (formação, as 10 classes, gênero/número/grau, verbos) · 4 frase (sujeito, predicado, complementos, orações, concordância, regência, crase, colocação pronominal) · 5 pontuação · 6 sentido (sinônimos, polissemia, ambiguidade, figuras) · 7 uso (registro, gírias) · 8 intenção (pergunta, pedido, ordem).
   **Palpite meu, não decidido:** como o livro inteiro não cabe num pedido só, cada capítulo vira um livro e o Intelecto consulta só os que precisa.
3. **O teste grande** (a proposta dele: "em vez de dar substantivo apenas, ou verbo apenas, faz várias aulas, e depois um teste grande"): classificar TODA palavra da frase. Formulário pensado: `{"palavras": [{"palavra", "classe" (lista fechada)}], "duvida"}` + "o que a pessoa quer / de quê". Para isso: reescrever o `supergerar.py` (hoje só gera substantivo, 12 moldes) para rotular cada palavra; a comparação precisa respeitar a ordem. **Não reaproveitar as frases das provas das aulas 01 e 02** (elas se repetem entre si e aparecem em livros posteriores).
4. **Espanhol** nas mesmas aulas (fonte RAE), e depois a aula de contraste português × espanhol nas duas matérias.
5. **Rodar de novo o teste de 100 do português.**
6. **Depois da grade:** construir a base no modelo, confirmar que aprendeu, e só então as 40 frases da colheita, comparando com o Intelecto pequeno (medido: ~41% hoje · 53% a base · 66,2% treinado em português). **[não conferido: quais são exatamente as 40 frases — perguntar ao dono ou achar na colheita antes de montar o teste]**
7. Os dois testes não são iguais: o do gerador é de resposta exata, sem múltipla escolha, com frases novas em duas línguas; mas a tarefa é estreita. A comparação justa é só a das 40 frases.

---

## 12. Regras do projeto que valem aqui

- No começo de cada pedido: `python3 tools/status.py ler ESBOCO`. Antes de mexer: `status.py comeco ESBOCO "assunto" arquivo…`. No fim: `status.py fim ESBOCO "o que fez"`. Nunca editar o STATUS.md à mão.
- Resposta ao dono: português, curta, dizendo o que foi testado e o que NÃO foi testado no celular dele.
- Sem teste de simulação em laço; o teste que vale do Argus é no celular dele. **As provas das aulas rodam só na placa do PC** — isso é o estudo, não teste do app.
- Estudar = ler tudo por dentro antes de responder. Quando ele manda estudar, só ler, sem propor.
- Correção é lógica, nunca remendo. Mover ou apagar só com ramo de backup. Superado vai para `work/obsoletos/`.
- Chaves nunca no projeto, no chat ou em arquivo. Sem gasto sem ele autorizar. Baixar algo no PC dele só com o "sim" dele.
- A bateria desta sessão mandou renascer em 15/12 11:10 (conversa pesada): por isso esta passagem.

### Montar a fala (aula montar-frase 01) — rodadas de 100 conversas novas (15/12, leitura do professor)
Séries com o material mudando a cada rodada (nenhuma "perfeita"; o critério foi fixado antes: tipo = resposta/pergunta/subir, fala só com frases das peças, sem repetir o já dito, saudação respondida):
- 64/100 (material antigo: a memória de "resposta" trazia falas que pedem dados) → corrigido o gerador (peça de resposta = só frases que não pedem);
- 73/88 (rodada cortada) → 76/100 (livro: conferir a situação, tipo acompanha a fala) → 90/100 (formulário em ordem: serve → peças → fala → tipo) → 93/100 (teto de 300 tokens: as falas saíam CORTADAS com 2 peças) → 91/100 (livro: como ler o nome da situação) → 85/100 (tipo deduzido só por "?": erro MEU, as falas que pedem sem "?" voltaram a errar) → **94/100** (tipo deduzido de "?" ou "me diga/conte/passe…").
- O que ainda erra (6/100): o modelo diz "serve = sim" e força uma peça de OUTRO assunto quando a situação certa não está na memória (devia SUBIR), e 1 caso de pedido sem dados que ele responde sem perguntar.
- Leitura: escolher "serve" é trabalho do ENTENDER (a situação do pedido), não do montar. Recomendação: o montar recebe só a(s) situação(ões) que o entender nomeou e a memória decide "subir" quando essa situação não existe (regra de programa); ao modelo fica escolher pergunta/resposta e montar a fala. Não decidido pelo dono.
- Testado só com conversas de molde (7 pedidos) e memória real da colheita; NÃO testado com clientes reais, nem no app.
- **Série final do montar-frase 01 (15/12 20:20–20:26, commit 1036439, material parado):** 100/100, 100/100, 100/100 (leitura do professor: amostra de 16 falas lida em cada série; o programa confere o tipo). Antes dela, 100/100 e 99/100 no commit 3d0a4a3 (o 1 erro foi "comparar duas peças" respondida sem pedir quais → regra D no livro).
- Mudanças que fecharam a série: (1) situação ausente na memória SOBE por regra de programa — o montar nem é chamado (proposta do professor, AINDA NÃO aprovada pelo dono); (2) o tipo é deduzido da fala (pede algo = pergunta); (3) formulário em ordem serve→peças→fala→tipo, teto 300 tokens; (4) livro: ler o nome da situação, tipo acompanha a fala, pedir o dado que falta.
- Testado só com 7 pedidos de molde (trocar, cancelar, óculos de sol, provar, comparar, despedidas) e memória real da colheita da Lulinet. A decisão "qual situação o pedido é" ficou para o ENTENDER (ainda não ensinado a nomear a situação). Não testado com clientes reais nem no app.

### ENTENDER nomeia a situação (matéria nova `situacao`, aula 01 "qual é a situação") — 15/12 20:30–20:40
Teste: frase = JEITO REAL da colheita da Lulinet (cliente, pt); o programa mostra 6 situações candidatas (a certa em 2/3 dos casos; em 1/3 a certa saiu da lista → o certo é 0 = nenhuma → sobe). Gabarito certo por construção.
- Rodadas de 100 (leitura do professor): 86/100 (1ª, sem sinônimos no livro) → 79/100 (livro: sinônimos contam, pistas) → 82/100 (campos "mais_proxima" + "bate", número deduzido). NÃO dominado; 3 rodadas perfeitas NÃO alcançadas.
- O que erra, lido caso a caso (18 na última): (a) ~8 — ele acha a candidata certa como "mais próxima" mas diz que "não bate" (rígido demais: "tô almoçando" × "cliente toma café"); (b) ~6 — frases da colheita sem contexto, que servem a mais de uma candidata ("armação parafusada", "um de backup", "Luna tengo una duda", "hay alguien ahí?"); (c) ~4 — espanhol misturado; ele escolhe a candidata de saudação errada.
- Leitura do professor: parte do erro é do MATERIAL de teste (jeitos da colheita que sozinhos são ambíguos: o gabarito "a certa" não é a única razoável). Antes de seguir, vale limpar/etiquetar esses jeitos ambíguos na colheita, ou aceitar duas candidatas como certas. NÃO feito; precisa da sua decisão.
- Não testado: clientes reais, app, espanhol puro (frases em espanhol só como mistura dos jeitos).
- **situacao 01, continuação (15/12 20:45–20:56, leitura do professor, 100 frases novas por rodada):** gerador agora só usa jeitos de 3+ palavras e candidatas de OUTRO assunto (sem palavra de assunto em comum) + regra do "bate" → **93/100** (commit 0d78de2). Acrescentei ao formulário "assunto_da_candidata" e "mesmo_assunto" (ele justifica o "bate") → 80/100 (log cortava a resposta: erro de medição, não do aluno) → 78/100 (teto de saída ainda curto) → **89/100** com teto 300 e log inteiro (commit 242180e). Não perfeito; 3 rodadas perfeitas NÃO alcançadas.
- Lendo os 11 erros da última: ~9 são o aluno FORÇANDO uma candidata de assunto frouxo quando o certo era 0 ("quero ver óculos" × "usa óculos o dia inteiro"; "metal é mais leve?" × "pede opinião honesta"); 2 são rótulo discutível do teste ("fiquei chateado com a compra" × "cliente chega triste" parece servir). A justificativa pedida não conteve o excesso: ele escreve um "assunto em comum" vago ("escolha de óculos") e diz sim.
- Decisão que é do dono (limiar de confiança): quanto aceitar de erro "forçou uma candidata fraca" (a fala sai levemente fora do tema) × "disse 0 e subiu sem precisar" (gasta IA paga uma vez e a memória aprende). O teste tem 1/3 de casos "0", mais do que a vida real (onde o programa traz candidatas por semelhança e a certa costuma estar). Não decidido.
- **situacao 01 reforçada (15/12 21:00–21:20, pedido do dono: mais detalhe, explicação e dificuldade):** livro ganhou o capítulo 2 (o teste do assunto em comum, 17 casos inventados com explicação, 6 erros típicos); a prova ficou mais difícil (60% das listas com candidatas da mesma família, sem palavra de assunto em comum; frases do livro nunca caem na prova). Rodada difícil sem conferente: **85/100** (15 erros, 14 deles "forçou uma candidata frouxa"). Com a 2ª leitura (o conferente: a candidata sozinha, as regras do capítulo 2): **79/100**, mas os erros mudaram de natureza: **17 "falso-zero"** (era a mesma situação e ele mandou subir) e **só 4 "forçou"** (candidata errada escolhida).
- Leitura: o conferente trocou o erro CARO (resposta de outro assunto ao cliente) pelo erro BARATO (sobe a escada uma vez e a memória aprende). Com a regra "melhor subir do que forçar" isso é o lado seguro, mas custa chamadas de IA paga (~17% das frases). Não é "domínio": nota de leitura 79/100; 3 rodadas perfeitas NÃO alcançadas. Quem decide o ponto é o dono (limiar), e o ciclo da memória é o que reduz os falsos-zero com o tempo.
- Lição de método: dois rodadas foram perdidas por medição (saída cortada em 80 tokens; log cortado em 260); o plantão do PC religou no meio de uma rodada (estado "erro", 52/100 lidas, descartada).


---

## 11. O PLANO EM TRÊS FASES (dono 16/12 01:14, aprovado)

1. **Montar** as aulas e as provas de TODAS as camadas (1 língua certa · 2 língua real · 3 sentido/situação · 4 conversa de várias falas · 5 falar · 6 ofício e luxo · 7 limites · 8 outros interlocutores · 9 ciclo da memória), antes de ensinar.
2. **Ensinar e testar** cada matéria até **95/100 três vezes seguidas** (100 frases novas por rodada; o professor LÊ cada resposta; livro parado nas 3 seguidas).
3. **Refazer** tudo o que ele aprendeu, mais difícil, até **100/100 três vezes seguidas**.
Decisões do dono desta data: o maior substitui o menor no PC; o menor fica na nuvem; o LoRA não vale (a memória muda todo dia); conversa limpa no dia seguinte (só conversa de várias falas dentro do dia, sem prova de dois dias); a ordem 5 (regra de segurança) → 2 (exemplos parecidos no pedido) → 4 (ler duas vezes e votar).
Estado em 16/12 01:14: camadas 1, 4 (frases curtas) e 5 têm prova; 3 está em 83–84; 2, 6, 7, 8, 9 e a conversa de várias falas não existem.
Lado a lado (16/12): mesmas 6 candidatas neutras para os dois → menor ~92, maior ~91 na situação (leitura do professor); falas: ~87 cada; os dois respondem em português a cliente em espanhol (a regra do idioma está no livro de montar-frase, sem prova própria).

## 12. Fase 1/2 — andamento (16/12 madrugada, ESBOÇO)
- Rodadas de 100 frases novas por matéria, lidas pela sessão; pt/es/contexto/montar chegam a 94–100 (nenhuma ainda 100×3). Situação: 83–84 (a matéria sem domínio).
- Lado a lado menor × maior (100 frases da colheita, mesmas 6 candidatas): escolher a situação empata (~92 × ~91); as falas servem ao cliente ~87 nos dois; o maior ganha quando precisa de pergunta específica.
- Camada 7 LIMITES (base/limites/01, gerar_limites em supergerar.py): 83 → 89 → 95 (livro reforçado entre elas) → 96, 96, 95 com o MESMO livro (commit e8cb2f5): **cumpriu 95 ×3**. Regras do livro vêm das 281 situações "fora do limite" da colheita; o dono ainda não leu.
- Próximas camadas: língua real (gíria/erro), exemplos parecidos na situação, conversa de várias falas, ofício e luxo, outros interlocutores, ciclo da memória.
- Camada 2 LÍNGUA REAL (base/lingua-real/01, supergerar.gerar_real: frase limpa da colheita + ruído de abreviação/letra/acento/caixa/repetição; gabarito = a limpa, nota = leitura do professor): 82 (1ª) → ~85, ~85 → ~85–88 → ~85 (três rodadas com 3 reforços de livro) → com a linha "Língua:" já decidida (oráculo da camada 1) ~86. **NÃO cumpriu 95.** O erro dominante é o 4B trocar de língua ou traduzir (ola→olá no espanhol, quero→quiero) e inventar palavra quando a letra foi comida. Achado do teste: algumas linhas da colheita têm a língua errada no rótulo (frase em português marcada "es") e contaminam a prova de língua; é preciso conferir o rótulo da colheita antes de a camada 1 (língua certa) valer.
- Camada 1 LÍNGUA CERTA (base/lingua-certa/01, supergerar.gerar_lingua: 30% limpa · 40% suja · 15% curta · 15% mistura; rótulo da colheita conferido pelo vocabulário — só 0,4% dos rótulos "es" eram português): livro v1 95/90/94 · v2 (casos difíceis) 95/94/97 e, na confirmação, 97/90/95 · v3 (regra "espanhol exige palavra só de espanhol") 92/97/92 · v4 (lista de sinais) 91 ×3 — as regras novas fazem o 4B gangorrar (puxa tudo para espanhol, depois tudo para português). Ficou o livro v2. Média ~94, **não segura 95 três vezes**. Nas frases não misturadas o erro é ~3%; as misturas valem pouco (gabarito arbitrário). Um voto por programa (vocabulário da colheita) dá ~92% no mesmo teste (suja 83%) — não melhora; fica como ideia de reforço (programa decide, o 4B só confirma) se o dono quiser.
- Camada 1 refeita com o SELETOR DO SITE (dono 16/12 03:11: "o próprio site tem separador de idioma"; "no flow" do idioma que o cliente usar): a entrada é "Site em: X / Fala: …"; 60% igual ao seletor · 25% o cliente muda · 15% sem sinal (ok, oi, risada, nome) → fica o seletor. O aluno lê SÓ a fala e diz a língua dela (ou "sem sinal"); o programa decide: língua da fala se tem, senão a do site. Notas: 1ª versão 94/91/93 (o aluno dizia "sem sinal" demais) → passo 1 só a fala **97/97/92 e 98/95/94** (média ~96). Tentativa de listar as palavras de cada lado e o programa contar: 92/91/91 — o 4B põe palavra de português na lista do espanhol; descartada. Ainda não 3 seguidas ≥95. Resta o canal sem seletor (WhatsApp etc.?): o dono respondeu "sim" sem dizer qual — não conferido.
- Língua no APP (dono 16/12 07:04: no app ele é bilíngue e "o menor detectava perfeitamente"): CONFERIDO no código — quem detecta a língua hoje NÃO é o menor treinado, é `cerebro/intelecto/porta.py: lingua()` (contagem de ~100 palavras e marcas ¿ ¡ ñ ã õ ç; o menor só recebe a língua já decidida, modelo.py:49,167). Medido no teste da camada 1 (1500 falas, seletor + fala): **93,5%** (frases do tipo "igual" 99%; as que mudam de língua erram 23% por falta de palavras na lista pequena). Medidas honestas com o que sobra fora do treino (10% da colheita guardado, rótulo conferido): vocabulário grande da colheita + marcas = ~4–5% errado e 12–15% sem sinal; naive Bayes de letras (1–4) = ~94% forçado; Gemma 4B com o livro = ~96. Nada chega a "perfeito" nas frases curtas/sujas; frases longas e claras já acertam >99% em qualquer método. O que resolve o resto é o fluxo da conversa (língua anterior), não outro detector.

### 16/12 (manhã) — livro por capítulos na língua real (ideia do dono: o livro aponta só ao que precisa)
- Feito: linhas do livro que só valem para uma língua levam [pt] ou [es]; `treina.py` → `livro_da_lingua(livro, frase)` (um lugar só, vale para qualquer matéria) tira as da outra língua do pedido. Livro 7.897 → ~6.500 caracteres. Commit 8c46e984f.
- Resultado (100 frases × 2 rodadas, notas LIDAS por mim; o programa deu 71 e 63 porque trata vírgula acrescentada como erro): ~90–92 e ~86–88 (antes ~82–88, ~86). Ganho pequeno, dentro do ruído. NÃO chegou a 95.
- O que mudou de verdade: a troca/tradução de língua (erro dominante antes) caiu para quase zero (sobram só linhas com rótulo errado da colheita: frase em português marcada es e o inverso).
- O que sobra: o 4B inventa palavra ao reconstruir letra comida ("freiado"→"friendo", "armazon"→"Amazon", "antejoos"→"Antojo"), troca pessoa/gênero ("canseiii"→"Cansada", "llamenme"→"llámame"), troca gíria ("tava"→"estava"), corta (emoji, "e também" repetido). Isso é capacidade do modelo, não de livro.
- Tempo: mediana 0,75 s (antes 0,61–0,68): a prova alterna pt/es e quebra o cache do começo do pedido. Em atendimento a língua da conversa é fixa, então não deve ocorrer; não medido.
- Próximos candidatos (não feitos): (a) o programa sugere palavras parecidas do vocabulário da colheita para cada palavra torta; (b) LoRA só para a língua real (travas do dono 16/12).
- LoRA da língua real (dono 16/12 09:50: "só liga se ajudar e não prejudicar"): `gerar_real(parte=)` divide a colheita por situação — 'prova' 10% (nunca vista no treino; ~1.685 frases limpas distintas), 'treino' 90% (~2.800+); 0 frase nos dois lados; as provas da língua real passam a usar só a parte 'prova'. PC conferido: tem torch 2.6+cu124, transformers 5.20.2, accelerate; faltam peft, bitsandbytes, os pesos HF do Gemma (só há o GGUF q4_0) e o convert_lora_to_gguf.py. Pedido ao OFICINA por recado (instalar/baixar + carregar em 4 bits sem treinar). Ainda NÃO treinado nada.
