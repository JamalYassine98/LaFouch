# ESBOÇO — o fio da conversa por LÓGICA (partes 1 e 2) — CLAUDINHO 20/12/2026 — esperando o dono
O dono 20/12: "não tem como o fio da conversa ser por lógica em vez de tempo?" · "se eu tenho que repetir a MESMA conversa de novo, é gasto do
mesmo jeito" · "se a pessoa tem uma boa memória, ela não esquece tão facilmente dos assuntos falados" · "o ponto 1 é extremamente delicado,
então teríamos que analisar com calma" · "pode fazer" (o esboço).
O estudo que sustenta este esboço (o que existe, lido no código): `work/stella/memoria/LEIA.md`, seção 9.28. Aqui só o que se propõe.
NADA foi mexido. As partes 3 (a cabeça não esquece ao renascer) e 4 (os combinados com prazo) ficam para depois destas.

## O que se quer
Quem for responder — a memória, a cabeça, o Groq/Haiku — recebe a MESMA conversa de antes, e ela é escolhida pelo ASSUNTO, não pelo relógio.

## PARTE 1 — um fio só · por que é delicada (a análise)
Hoje "o que foi dito antes" é cortado em quatro lugares. Juntar parece simples, mas cada leitor foi feito para o SEU recorte:

| Quem lê | O que recebe hoje | O que quebra se eu só trocar o recorte |
|---|---|---|
| O Intelecto, ao LER a fala (`maior._entende`) | 4 falas da mesa, 10 min, no formato da aula ("cliente:", "robô:", "Stella:") | É o mais sensível. A aula do fio (situacao/03) foi provada com 4 perguntas, com 1 fala de antes cada. Com mais falas ele pode ler pior (toma uma fala antiga como o pedido) e demora mais (hoje 3–4 s). Cada fala a mais entra em TODA leitura. |
| O Intelecto, ao MONTAR a resposta (`maior._monta`) | o mesmo | A aula (montar-frase/04) foi provada com 6 perguntas, até 2 falas de antes. O mesmo risco. |
| A cabeça (o pedido que sobe) | o mesmo, colado em texto | Nenhum risco de entender mal: ela lê bem texto longo. O risco é só o tamanho do pedido (pouco). |
| O Groq/Haiku (`pede_stella.conversa`) | 5 falas só daquele robô, sem prazo, com "dono:" e o nome da sessão | Passando a receber a mesa, ele vê falas que não são dele (da Stella): pode responder ao assunto errado. E o mesmo histórico é usado para duas outras coisas: a trava das mãos (`toque_pedido`: "o alvo já foi dito antes?") e a conferência dos fatos (`fontes['conversa']`: o que ele afirma tem de estar na conversa). Encolher o histórico pode fazer a conferência estranhar fato verdadeiro. |
| A Reunião (a mesa ao vivo) | todas as mensagens daquela mesa, inclusive as das SESSÕES (que não estão no caderno) | Ela não cabe na mesma fonte: parte do que ela mostra não está no caderno. E decide "para quem é" por palavras (`quem.py`), não pela leitura. |

**O que a análise mostra — três conclusões:**
1. "Um fio só" não pode ser "um TEXTO só". É **uma ESCOLHA só** (quais falas de antes valem), e cada leitor continua recebendo no formato que
   aprendeu (o Intelecto no formato da aula; o Groq/Haiku no dele; a cabeça em texto). A escolha num lugar; o formato, de quem lê.
2. A escolha certa É o assunto (a parte 2). Se a parte 1 trocar os quatro recortes por um recorte novo qualquer (por exemplo "as últimas 8 da
   mesa"), troca-se um palpite por outro, mexe-se em todos os leitores de uma vez e não se ganha nada que a parte 2 não refaça. Por isso a
   parte 1, sozinha, NÃO deve mudar o que cada um recebe.
3. A Reunião fica FORA destas duas partes (ela tem mensagens que o caderno não tem e outra regra de "para quem"): mexer nela junto é misturar
   dois consertos. Fica anotada para depois.

**A parte 1, então, é só isto (o passo seguro):**
- Uma função-fonte no caderno (`memoria/conversa.py`, onde as falas moram): "as falas de antes desta conversa", que devolve as falas como
  elas são (quem disse, o texto, a hora, o lugar) para um pedido (quem responde, quantas, de quem). É a ÚNICA que escolhe.
- `bibliotecaria.fio` e `conversa.recente` deixam de escolher: passam a pedir a ela — com os MESMOS números de hoje (4 da mesa em 10 min para
  o Intelecto e a cabeça; as do robô, sem prazo, para a escada). Cada leitor recebe exatamente o que recebia. Sai a escolha repetida; o
  formato de cada leitor fica onde está.
- `aprende.segue` (a fala que continua herda o assunto da anterior) deixa de ter o nome "argus" escrito: vale para quem responde.
- O que se confere: que cada leitor recebeu a MESMA coisa de antes (comparar o texto que chega a cada um, antes e depois, com as conversas
  de 20/12 que já estão no caderno). Nada muda para o dono nesta parte — de propósito.
- O que a parte 1 dá: a parte 2 vira mudança em UM lugar, e não em quatro.

## PARTE 2 — a escolha passa a ser pelo assunto
**O que já existe e é aproveitado** (LEIA.md 9.28): a leitura já escreve o assunto de toda fala (`assunto_do_pedido`) e ninguém guarda · o
formulário da leitura já ganha um campo na hora quando precisa (o "para", da conversa de mesa) · a fala arrastada já chega ao PC (`responde`).

**Como funciona (em ordem):**
1. **O caderno passa a guardar o assunto de cada fala** — um campo a mais na linha da fala (`assunto`), escrito por quem a atendeu, com o que
   a leitura já disse. Nada mais muda no caderno.
2. **A leitura diz "continua ou é novo".** Ela recebe, junto com a conversa curta de hoje, a lista dos ASSUNTOS ABERTOS de hoje (o nome de
   cada um, com quem foi e quando — poucas linhas) e preenche um campo a mais: o número do assunto que a fala continua, ou "novo". É o mesmo
   molde do "para" (um campo que só existe quando há o que escolher) e precisa do parágrafo na aula, com o porquê.
3. **A fala arrastada decide sem perguntar:** se o dono arrastou uma fala para responder, o assunto é o dela.
4. **O fio de quem responde = as falas DAQUELE assunto**, de qualquer hora de hoje, as mais novas até um TETO — e é o mesmo para a memória,
   a cabeça e o Groq/Haiku (a função-fonte da parte 1 passa a escolher assim). Assunto novo = fio vazio, como hoje numa conversa nova.
5. **Sai o que isto substitui:** os 10 minutos (`FIO_MIN`), a contagem cega das 4 falas da mesa e as 12/6 do robô.

**Por que em dois tempos (ler → escolher):** para dizer "continua", a leitura precisa de um pouco de conversa; para responder bem, quem responde
precisa do assunto inteiro. São duas necessidades diferentes: a leitura recebe POUCO (as últimas falas + os nomes dos assuntos abertos); a
resposta recebe o ASSUNTO.

**O que é "aberto" e "de hoje":** aberto = um assunto com fala hoje (o app já separa "HOJE" de "ANTES" pelo dia — o mesmo corte). O assunto de
ontem não entra na lista da leitura; o caderno continua guardando tudo (a parte 3 trata de consultar o que é de antes).

## A ANÁLISE DO INTELECTO NA NOITE DE 20/12 (dono: "duvido muito, o intelecto acertou quase tudo com perfeição, vamos analisar isso antes")
Lido no registro do PC (`central/ponte.log`), as 27 falas de 20/12 que o Intelecto leu. O dono tem razão, e eu tinha dito errado ("leu 'me
diga as matérias' como 'como eu aprendo'"): são DUAS coisas diferentes que a leitura faz, e só uma falhou.
- **ENTENDER a fala (a interpretação): 27 de 27 certas.** Inclusive as que eu chamei de erro: "quer saber quais conhecimentos a Stella ainda
  não domina" · "está INSISTINDO para que o robô liste…" · "reclamando que a frase do robô (Stella) saiu cortada NOVAMENTE" · "notando que
  o robô repete padrões e não exibe informações esperadas". O "insistindo" e o "novamente" mostram que ele já acompanha a conversa de antes.
- **PARA QUEM é a fala:** certa em todas as que o registro mostra (Stella, Argus).
- **Escolher a FICHA da memória: 6 escolhas ruins em 27** — e em todas a ficha CERTA não existia na memória; ele ficou com a mais parecida e
  disse "bate": as matérias, 3 vezes → `robo-aprende` (a ficha `quais-sao-as-materias` só nasceu às 18:55; daí em diante ele a leu com 0,99) ·
  "refaça as provas de situação e contexto" → `refazer-o-que-desfiz` · "Stella? Sua frase saiu cortado" → `mensagem-cortada` (a ficha de quando
  a fala DO DONO chega cortada) · "você repete o mesmo padrão…" → `robo-se-perde-na-conversa`.
  Nas outras 4 em que não havia ficha (o ícone, "sabe o que vamos fazer hoje?"), ele disse "nenhuma bate" e a fala subiu — certo.
**O que isto muda:** "continua ou é assunto novo" é ENTENDER a conversa — o que ele faz bem —, não escolher ficha. O risco que escrevi abaixo
é menor do que eu disse. O que continua verdade: a linha nova nunca foi medida, e o defeito que apareceu ("bate" com a ficha parecida quando a
certa não existe) é da MEMÓRIA que falta, outro assunto.

## Os riscos, ditos com franqueza
- **A leitura errar "continua × novo".** Errar para "novo" = o robô esquece (o defeito de hoje, mas só naquela fala). Errar para "continua" =
  ele responde com o assunto errado na cabeça — pior. Só a aula e o uso dizem quanto ele acerta. Por isso a parte 2 pede: a aula escrita com
  casos de verdade (os de 20/12: o ícone no meio das matérias) e o dono vendo as notas antes de ligar.
- **A leitura ficar mais lenta ou pior** com a lista de assuntos na mesa. A lista é curta (nomes, não falas); ainda assim é texto a mais em
  toda leitura. Mede-se na escola antes.
- **O teto.** Um assunto longo não pode ir inteiro (o custo que o dono quer evitar do outro lado). Proponho 8 falas — a decidir.
- **Dois assuntos numa fala** ("faz o ícone e me diz as matérias"): a leitura escolhe um. Fica como limite conhecido.
- **Duas falas lidas ao mesmo tempo** (a Stella e o Argus pensando juntos): a leitura guarda "a última" num lugar só (`maior._ULT`,
  `aprende._DA_MESA`); o "continua" de uma pode ser lido pela outra, como já pode acontecer hoje com o "para quem". Tem de ser consertado
  ANTES de ligar a parte 2 (a leitura devolver o que leu a quem pediu, em vez de deixar num lugar comum) — entra como o primeiro passo dela.

## O que NÃO entra aqui
A Reunião · a cabeça ao renascer e a ferramenta de consultar as conversas (parte 3) · os combinados com prazo (parte 4) · a nuvem não muda
(é o mesmo código; lá vale o que a escada recebe).

## A decidir pelo dono
a) A parte 1 como "passo seguro" (uma escolha num lugar só, cada leitor recebendo o MESMO de hoje) — concorda, ou prefere já mudar o recorte?
b) O teto do fio por assunto: 8 falas?
c) "Aberto" = assunto com fala HOJE (o mesmo corte do app) — está certo, ou um assunto deve ficar aberto até você fechar?
d) A aula nova do "continua ou é novo": eu escrevo o rascunho com os casos de 20/12 e você lê antes, como na aula da frase elaborada?

## Como se testa
Sem simulação: compilar e chamar as funções com valores inventados; a aula medida na ESCOLA (as notas, vistas pelo dono); depois, juntos, no
app — repetir a noite de 20/12: falar do ícone com o Argus, das matérias com a Stella no meio, esperar 20 minutos e dizer "pode gerar agora?".
