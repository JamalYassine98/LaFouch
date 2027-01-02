# A MEMÓRIA DA STELLA — como ela é e como o Intelecto a usa

**Este é o lugar ÚNICO do estudo da memória** (dono 19/12: "você vai guardar NO MESMO local, atualizar o seu estudo ali mesmo, quando você
muda algo, você atualiza ali, do mesmo jeito que atualiza o circuito. Assim não preciso ficar pedindo tantas vezes"). Mudou a memória, o
jeito de o Intelecto usá-la, ou medi algo novo → muda AQUI, no mesmo passo. Sem propostas soltas: aqui fica o que É e o que foi ACHADO.
Lido no código e medido no PC em **19/12/2026** (a TRACO). **O DESENHO é o circuito da Stella, um só (o quadro A MEMÓRIA); o de antes está em `work/obsoletos/desenho-memoria-ate-31-12`** — só o que é
da memória (24/12): o que ela guarda, como a bibliotecária traz, guarda e arruma, e os conflitos do §9 ainda ABERTOS, pelo nome: 1 a nota errada · 2 a regra só vai ao
motor · 3 a regra por palavra em comum · 5 os alarmes falsos · 10 uma ficha por frase · 11 o tema, não o pedido. O desenho com os 12: `work/obsoletos/circuito-ate-24-12-noite/`. O desenho do sistema inteiro: work/esbocos/sessoes-potenciadas/circuito.png.

## 0. A ORGANIZAÇÃO, COMO TEM DE FICAR (elaborada com o dono em 31/12; o desenho: o circuito, LEMBRAR · AS CASAS DA MEMÓRIA)
O que ainda NÃO está feito fica dito em cada linha. As seções de baixo descrevem o que a memória ERA em 19/12 e seguem como registro.

**Sete casas, e o lugar diz o que a coisa é. Cada coisa existe uma vez só.**
| Casa | Guarda | Onde mora hoje |
|---|---|---|
| HISTÓRICO | o que foi dito, palavra por palavra | `conversa` (memoria/<robô>.jsonl) |
| FICHAS | o que ela sabe: INFORMAÇÃO — do assunto (o fato, sem dono) ou da pessoa (o que é de alguém; opinião só com o nome de quem acha) | `assuntos` (de = viveu; `pessoa`) |
| LIVROS | como se comportar | escola/intelecto/base |
| PLANOS | o que o dono planeja: assunto, estado, e onde está a fala | memoria/planos (hoje copia as palavras: repete o histórico) |
| FOLHA | o que ela ainda NÃO sabe: entra, a escola ensina e prova, e sai como ficha ou como livro | hoje em quatro lugares: a fila do estudo, as dúvidas do caderno, as vontades em aberto do diário, as fichas da dúvida |
| FICHA PESSOAL DO ROBÔ | quem ele é | `personalidade.jeito` · `personalidade.para_falar` |
| ATENDIMENTO | o que é só para cliente (Lulinet e Laulinet): as fichas de situação `para: cliente` | `assuntos` (de = colheita) |

**Três marcas em tudo, que toda ficha e todo plano já têm:** o OFÍCIO (de qual robô é o trabalho; nos planos, `toca` = quem mais mexe) · PARA QUEM
(dono · cliente · todos) · a ESTANTE (categoria › grupo › assunto). A estante serve para ACHAR; o ofício diz QUEM trabalha com aquilo.
**Sete categorias fixas** (só o dono cria outra): pessoas · dia a dia · saber geral · a loja · o app e o site · a Bíblia · os robôs. O grupo ela
escolhe entre os que existem; novo, só quando nenhum serve. Ainda não está no código: hoje são 216 estantes, com nomes gêmeos.

**Com o dono, no app, Stella, Argus e Elia pensam pelo MESMO caminho** (`caminho_da_fala.pensa` → `vontade.responde(robo=)`), cada um com a ficha
pessoal dele, e falam de tudo. As fichas de SITUAÇÃO (a colheita: uma situação e os jeitos de dizer) não são informação: as `para: cliente`
são do atendimento; as `para: dono` saem da conversa com ele (guardadas com `aprende.tira_colhida`, que copia os dois cadernos antes; devolve-se
com `aprende.colhe`), menos a estante de PERIGO (a fala de perigo não vai à vontade) e as RECEITAS que o dono aprovou (as ferramentas ganhas).

**Medido em 31/12:** `assuntos` 14.634 = 14.409 de situação (para dono 9.815 · cliente 4.238 · todos 356) + 217 do que ela viveu + 2 de pessoa ·
`licoes` 106.450 (106.408 respostas colhidas) · 1.509 leituras de falas do DONO saíram "O cliente…", quase todas com 14 fichas de situação na
mesa · as 217 do que ela viveu guardam a conversa copiada, uma ficha por fala (150 têm 2 linhas).
**Guardadas em 31/12, 08:43** (`aprende.tira_colhida`, pelo dono, no PC): as 9.750 fichas de situação `para: dono` e as 67.706 respostas colhidas delas — `assuntos` 14.634 → 4.884, `licoes` 106.450 → 38.744; as cópias de antes: `backup-assuntos-2026-12-31-084319.jsonl` e `backup-licoes-…`, ao lado. Ficaram 4.238 para cliente, 356 para todos, 32 de perigo e 35 com receita ou marca do dono. Na mesa, logo depois, Stella, Argus e Elia responderam pela vontade. FALTA tirar do código o caminho que as levava à mesa na conversa com o dono.
**Feito em 31/12:** o Intelecto escolhe a ficha vendo o que está dentro (`bibliotecaria.candidatas`) · a leitura "de quem é o fato" diz
`corrige` e `quem ouve`, e a correção de um fato de pessoa troca a linha na ficha dela (`bibliotecaria._CORRIGIU` → `o_que_vale`).

### Como guardar e como juntar, 02/01 (o livro 5)
- **Pasta = uma coisa. Ficha = uma informação inteira dela, sem limite.** No código, a pasta é a ficha de assunto, e as fichas dela estão em `contou`.
- **Um processo só, quatro finais** (`arrumacao._cuida`, com o livro `o-que-ela-ensinou/03-cuidar-da-pasta`): de que coisa se fala → a pasta dela → as fichas → guardar, corrigir, esquecer, ou nada. Quem lê é a segunda cadeira, em paralelo, com a conversa que passou e o que ela tinha dito antes: "esse aqui pode esquecer" não depende da pasta que estava na mesa.
- **Nenhuma fala cria pasta.** A leitura da hora só diz de que pasta a fala fala (`informacao.pergunta`). O pesquisado entra como foi dito, pelo número das linhas; o que ela disse de cabeça não entra.
- **Parecida não é igual** (`arrumacao._as_vizinhas`, com `duas-fichas/02-como-juntar`): a mesma coisa vira uma pasta só; a ficha igual fica uma vez; na dúvida, ficam as duas. Nada se apaga.
- O que é de uma pessoa vai na hora à ficha dela, como antes.

### Aplicado no código em 31/12, 10:04 (1a754c2fc) e testado na mesa
- **A ficha guarda a informação, e não a conversa** (`bibliotecaria.ouve_dela`: "contou" é a informação da fala; a que só pergunta ou conversa dá "nada" · `guarda_momento`: a resposta dela não é mais copiada; o que foi dito vem do histórico, por `foi_dito`). Mesa 10:07: "o pão de queijo leva polvilho, queijo, ovo e leite…" virou uma linha só. 10:08: "você gosta de dia de vento?" não criou ficha.
- **Toda ficha nasce com endereço** (`bibliotecaria.CATEGORIAS`, as sete, fixas · `grupos()` · os campos "categoria" e "grupo" da leitura · `junta`: estante). Mesa: pão de queijo → dia a dia › receitas; o bolo de fubá entrou no mesmo grupo. A ficha de pessoa mora em "pessoas".
- **Com o dono, um jeito só para os três robôs** (`aprende._a_mesa_do_dono`, `mesa`, `_do_intelecto`): à mesa de quem ouve só vão as fichas de perigo e as receitas dele. Mesa 10:12–10:13: Argus e Elia pela vontade, lendo "o dono quer saber…".
- **O erro das 09:15 era meu**: um comentário no meio da linha engoliu dois comandos, e o Intelecto não lia nenhuma fala (não era da Elia).
- **10:39–10:47, com o "Pode" e o "sem medo" do dono**: as 218 fichas antigas de conversa saíram e ficaram 15 de informação, todas com endereço (roteiro no PC: Claude outputs/junto/organiza_fichas.py; cópia: backup-assuntos-2026-12-31-103959.jsonl) · o histórico dos três robôs recomeçou vazio (`conversa.guarda_a_parte`; cópias backup-<robô>-…; saiu a volta das conversas de antes de 07/12) · mesa 10:43: "adoro noites de lua cheia" (antes vinha "não tenho sentimentos", de 18/12); 10:44: o personagem favorito dele, certo, pela ficha.
- **Achado**: as fichas "para dono" guardadas às 08:43 VOLTARAM às 09:15 (6.215): a colheita do disco entra na memória cada vez que a ponte nasce (`ciclo.py`, motivo "colheita"). Consertado em `estudo.junta_colheita` (a "para dono" não entra mais, só a de perigo). Falta o dono rodar de novo o guardar (guarda_situacoes.py faz).
- **Falta**: a informação que ELA diz ao responder não é aproveitada · a reserva com o Intelecto desligado · a fala de perigo, o fato de pessoa e a correção não foram testados depois de hoje · conferir se as lições dele (não prometer sem cumprir, não mentir, pedir ajuda, não falar da loja fora de assunto) estão nos livros.

## 1. O que a memória guarda (medido no PC, 19/12)
| O quê | Onde | Quanto | Para que serve |
|---|---|---|---|
| **FICHAS** (as situações: "o dono diz bom dia") com os JEITOS de dizer | `assuntos` | 9.279 fichas · 118.703 jeitos | reconhecer o que a frase quer dizer |
| **RESPOSTAS PRONTAS** (lição com `resposta`, presa a uma ficha) | `licoes` | 97.790 (todas menos 2 vêm da colheita; 1 está `aposentada`: o dono reclamou dela) | responder na hora, sem motor |
| **REGRAS** (lição só com texto: um conselho) | `licoes` | **43, todas valendo** (41 dos livros, 2 do Estuda) — desde 19/12 a regra que deixa de valer é APAGADA | vão escritas na pergunta ao motor |
| **CASOS** (cada frase vivida: o pedido, a resposta, quem respondeu, o veredito) | `conversa` (memoria/argus.jsonl) | 505 do Argus | exemplos para o motor; de onde o Estuda tira os itens |
| **A FILA DO ESTUDO** (o que ela não soube; a folha) | `estudo` | 6.249 linhas · 77 na fila | o Estuda e o professor |
| os fatos da loja (`fatos` na ficha) | `assuntos` | **0 fichas com fato** | o mecanismo existe e está vazio |
| os livros (conhecimentos/*.md), os planos, as camadas, o índice | arquivos do projeto | — | os livros viram REGRAS; o resto é para as sessões e a consulta |
Marcas da ficha: `categoria` (3.274 são "trabalho"), `para` (dono · cliente · todos), `lingua`, `resolve` (657 fichas dizem o que resolve:
conversa 325 · sessão 257 · ferramenta 75), `nao_e` (o "parece mas não é": 5 fichas), `aulas`/`aulas_de` (o carimbo).

## 2. O caminho de uma frase (quem decide o quê) — `central/vigia` → `aprende.pronta` → `reserva_da_fala.conversa`
1. **O comando do dono** ("Argus, aprende: …", "esquece: …", "resposta: … = …", "fato: …", "mudou: …") — `aprende.comando`: entra na hora.
   (O "aprova / recusa" saiu em 19/12: ninguém aprova o que não viu.)
2. **O veredito:** a frase é reação à resposta anterior? (`aprende.veredito`, pelo Intelecto: a ficha do elogio/da reclamação) → §4.
3. **A MEMÓRIA RESPONDE** (`aprende.pronta`), sem motor:
   a) **o CATÁLOGO** (o Intelecto menor, `intelecto.proximas`) põe na mesa as fichas mais perto da frase PELO SENTIDO (até 14; só as de
      quem responde e para quem fala; as de "trabalho" ficam fora);
   b) **o Intelecto MAIOR** lê a frase e a mesa UMA vez e escolhe UMA ficha — ou "nenhuma";
   c) **o JUIZ** olha por dentro: nota abaixo da régua (0,42) = DÚVIDA → a frase sobe e as fichas da dúvida vão ao estudo (`hesitou`);
   d) com a ficha escolhida: junta TODAS as respostas prontas dela, tira a da última vez, e **o maior MONTA a fala** com elas
      (`intelecto.monta`) — ou sorteia uma; `{nome}` na resposta = um fato da loja ou uma resposta viva (consulta).
   e) Só vale se a frase TODA foi entendida. Sem o maior (a nuvem, o PC desligado): a RESERVA casa PALAVRAS (o nome da ficha inteiro na frase).
   **Se a memória respondeu, acabou: as REGRAS e os CASOS não são lidos.**
4. **A memória diz o que resolve** (`resolve`): uma ferramenta (o código faz) · a sessão do Argus (o trabalho) · a conversa.
5. **A ESCADA** (só quando a memória não respondeu): um motor (Groq → Claude pelo plano) recebe a ficha de quem o robô é + **as até 6
   REGRAS escolhidas** (`aprende._escolhe`: por PALAVRAS em comum com a pergunta) + até 3 CASOS parecidos (por palavras) + as consultas.
6. **O caso é guardado** (`aprende.caso`): o pedido, a resposta, quem respondeu (`degrau`), a ficha lida (`gaveta`), a dúvida, os "estranhos".
Medido (17–18/12, 49 casos): a Memória respondeu 38 · motores 9 (Groq 5, Haiku 4) · escada/ferramenta 2.

## 3. Por onde a memória aprende (as entradas, hoje)
- **O dono, na hora:** os comandos (§2.1) e o veredito (§4).
- **A colheita** (em quantidade, as sessões): fichas + jeitos + respostas (`aprende.colhe`) — de onde vêm quase todas as 97.790 respostas.
- **Os livros** (`le_livros`): viram REGRAS (41 valendo).
- **O Estuda** (`memoria/estudo.py`; PAUSADO em 19/12): pega itens que nascem dos CASOS (`estudo.lista`, cinco sinais: ruim/misto · não sei ·
  hesitou · repetiu · estranho) e devolve uma REGRA, uma FRASE ou a resposta de uma dúvida. Desde 19/12 o que ele acha ESPERA NA FOLHA
  (o item em `'folha'` com o `novo`); o professor lê (`estudo.leu`) e a entrada da escola (`escola/entrada.py`) prova antes de entrar —
  feita para a REGRA; a prova da FRASE ainda não existe. Detalhes: work/esbocos/colheita-fila-de-entrada/ESBOCO.md.
- **O catálogo** (o menor) relê sozinho as fichas que mudaram (`ciclo._rele_as_fichas` → `bibliotecaria.refaz_gavetas`). O maior não treina.

## 4. O que a reação do dono faz (`aprende.veredito`)
- **bom** + a ficha lida → a frase vira JEITO daquela ficha (`ensina_gaveta`) · bom + resposta de motor (elogio lido pelo Intelecto) → a
  resposta vira RESPOSTA PRONTA (`aprende_do_uso`) · bom/ruim + motor → ensina a ESCADA (que degrau serve àquele tipo).
- **ruim** + a resposta veio da Memória → a resposta aprendida sozinha ou colhida SAI de uso (`desaprende`; a do dono ninguém tira) ·
  ruim "você entendeu errado" → a frase vira "parece mas não é" daquela ficha.
- **Medido (17–18/12): 48 de 49 casos SEM veredito.** A reação do dono — o único professor que sabe — quase nunca chega à memória.

## 5. ACHADOS (o que está torto por dentro — sem proposta; cada um com a prova)
1. **Dois saberes que não se falam.** A RESPOSTA PRONTA (da ficha) responde primeiro e encerra; a REGRA só é lida pelo motor, quando a
   memória não soube. Uma regra nunca corrige uma resposta pronta. O Estuda só escreve regras — então estudar uma conversa que a MEMÓRIA
   respondeu produz um conselho para quem não participou (ex.: "não repita 'Bom dia, senhor.' igual", provada e valendo; a ficha do bom
   dia continua respondendo igual). Medido: das 14 regras do Estuda valendo, 3 nasceram de caso que a MEMÓRIA respondeu (2 "repetiu", 1
   "ruim") — essas não mudam nada; 10 de caso respondido por motor (aí o conselho chega a quem errou); 1 sem o registro de quem respondeu.
2. **Dois jeitos de entender convivem.** Pelo SENTIDO (catálogo + maior + juiz) só se escolhe a FICHA. Todo o resto é por PALAVRA igual:
   as regras que vão ao motor (`_escolhe`), os casos parecidos (`exemplos`), o assunto e o fato (`do_assunto`: o nome inteiro na frase), a
   lição parecida (`estudo.parecida`), o conferidor de fontes (`sem_fonte`, 60% das palavras), o "repetiu" (a mesma resposta), o "não sei"
   (um pedaço de texto na resposta: `NAO_SEI`). Foi contando palavras que nasceram os 262 alarmes falsos de 275 e a regra torta.
3. **Os sinais do estudo são deduzidos depois, pelo texto do caso** — não pela reação do dono (que quase nunca vem: §4).
4. **A memória é quase toda frase pronta:** 97.790 respostas × 55 regras valendo × 0 fatos. O que ela "sabe" de verdade sobre a loja e o
   projeto não mora nela: mora nos livros (41 regras) e nas consultas.
5. **Uma ficha por frase.** O maior escolhe UMA; a frase com dois assuntos só é respondida por pedaços na reserva das palavras (medido em
   18/12 na escola: a aula 02 "quais fichas servem" ficou em rascunho).
6. **Regras paradas no meio:** ~~14 `pendente` de "sessão" e 5 de "argus"~~ (SAÍRAM em 19/12 — ver §7) · 27 `aprimorada` do Estuda
   (versões velhas da mesma regra, reescritas a cada item) — ainda lá.
7. **A lógica do conferidor de fontes está viva e em conflito** com a pergunta ao motor (os blocos novos que ele não conhece) —
   work/esbocos/sinais-do-estuda/ESBOCO.md e colheita-fila-de-entrada/ESBOCO.md (as 4 propostas de lá o dono recusou: "são todas emendo").

## 5b. OS 4 ACHADOS PRINCIPAIS, ANALISADOS (19/12 ~05:30; dono: "provavelmente tem regra obsoleta e jeito de entender que nem se usa mais") — lido e medido, nada mexido
**A · As 55 regras valendo, lidas uma a uma (com os usos de cada uma):**
- **O Estuda reescreveu o que os livros já diziam.** Das 14 regras dele, 5 são "se o dono repete… responda diferente" (o livro já tem: "O dono
  disse 'você não entendeu' ou repetiu: REPENSA", 132 usos) e 5 são "fato/tela/versão só com fonte" (o livro já tem: "Os FATOS só com
  fonte", 117 usos). Sobram 4 de conteúdo próprio (o Google Flow, o saldo do Ultra, "Tela*" é correção, o caminho de Vendas).
- **Regra com dado que envelhece:** "Quantas telas aprovadas tem o mapa: 62" (livro; os motores já disseram 59, 60 e 62 em dias diferentes) ·
  "não prometa chamar a ESBOCO" (o nome virou TRACO) · "Os FATOS só com fonte: a tela, a conversa, a ficha, a conta, a consulta" (a mesma
  lista de 5 fontes de 07/12 que ficou para trás no conferidor) · "A certeza é dita… e o caso vira estudo" (de antes do juiz).
- **7 regras dos livros nunca foram usadas** (0 usos: os nomes dos robôs, quem é Obra/Vitrine/Cofre, a Fênix, as cores, "uma tela, um título").
- **19 regras `pendente` são resto de duas lógicas que SAÍRAM:** 14 "a sessão ensina" (08–13/12: notas técnicas de Firebase, Cloud Run,
  eSpeak — nenhum código hoje cria lição pendente de sessão) e 5 "o Argus rascunha a lição do próprio erro" (tirada em 18/12).
  **CONFLITO VIVO:** o `aprende.decide` ainda atende — se o dono começar a frase com "aprovo"/"aprova"/"recusa", ele APROVA (passa a valer)
  ou apaga a pendente mais nova do Argus, um resto de 18/12 ("Quando o dono pedir algo que eu não sei fazer agora (ex.: abrir o Google Flow)…").
- **27 `aprimorada`:** versões velhas das mesmas duas regras acima.
**B · Os jeitos de entender POR PALAVRA, um por um — o que ainda roda:**
| O jeito | Para quê | Roda hoje? (PC, o dono) |
|---|---|---|
| `_achados` (o nome da ficha inteiro na frase) | a reserva do Intelecto | só nas 3.274 fichas de "trabalho" (o maior não as lê) e na nuvem sem o PC |
| `_escolhe` (palavras em comum) | quais regras vão ao motor | SIM, em toda pergunta ao motor — o ramo "do assunto" nunca dispara (o assunto das regras dos livros é o nome do livro: "o jeito de pensar") e o ramo "do dono" está vazio (0 lições do dono): sobra só a palavra em comum |
| `exemplos` (casos parecidos com veredito) | exemplos para o motor | QUASE NUNCA: só 12 dos 505 casos têm veredito |
| `fatos` · `fato` · o comando "fato: x = y" | os fatos da loja | NUNCA foi usado: 0 fichas com fato |
| `julga` (as listas BOM/RUIM) | o veredito, quando o Intelecto não lê | raro — e é a que erra ("Argus, tudo certo?" tem "certo") |
| ~~`decide`~~ | aprovar a lição pendente | SAIU em 19/12 (§7) |
| `aprende_do_uso` | o elogio vira resposta pronta | 1 lição em toda a memória |
| `sem_fonte` · "repetiu" · `NAO_SEI` · `parecida` | os sinais e o juntar do Estuda | SIM — de onde vieram os alarmes falsos |
**C · A reação do dono (§4):** 12 vereditos em 505 casos (7 bom, 5 ruim; 7 deles num dia só, 14/12, de teste). As SEIS consequências do
veredito no código (o jeito novo, a resposta que agradou, desaprender, o "parece mas não é", ensinar a escada, a ferramenta que resolveu)
quase não têm o que as dispare: "parece mas não é" em 5 fichas, 1 resposta aprendida do uso. O dono não julga: ele CONTINUA, REPETE ou
REFORMULA — e para isso a memória não tem entrada nenhuma (o "repetiu" do Estuda foi a tentativa de adivinhar isso pelo texto).
**D · O contador de uso das respostas prontas parece não contar:** 9 de 97.790 com uso, com a Memória respondendo 38 de 49 só em dois dias
(o contador guarda por (ofício, texto) — a conferir se a resposta colhida tem essa chave). As listas que dependem dele (`paradas`) não dizem nada.

## 7. O QUE JÁ FOI MEXIDO (em partes, aos poucos — dono 19/12: "proponho fazermos em partes de a pouco e com calma")
O princípio que guia cada parte (dono 19/12): **"como eu interajo com você?"** — conversar com a Stella deve ser como conversar com o Claude:
natural, sem palavra mágica; ela mostra, pergunta, e a resposta dele vale para o que ela acabou de mostrar. A meta: a memória tão boa e
tão cheia que o Claude seja chamado cada vez menos ("um Claude Code com memória infinita" é a IMAGEM da experiência, não uma peça a construir).
- **PARTE 1 (19/12 04:54 local) — FEITA:** saíram as 19 regras `pendente` (14 "a sessão ensina", 5 rascunhos do Argus: resto de duas
  lógicas que já tinham saído do código; nunca valeram, o dono nunca as viu) — as lições 97.899 → 97.880, 0 pendentes; a cópia em
  aprendizado/copias/licoes-antes-tirar-pendentes-2026-12-19.jsonl; pelo pedido traco-1219-tira-pendentes-faz. E saiu o comando
  "aprova / recusa" (`aprende.decide`, `DECIDE`, a chamada no `vigia`): era palavra solta que aprovava às cegas a pendente mais nova.
  Backup: `backup-2026-12-19-antes-tirar-aprova-recusa`. Provas: prova_aprende 182/182 · prova_estudo 74/74 · prova_casos 15/15 ·
  prova_pensa_confere 6/6. NÃO conferido numa conversa de verdade no PC.
- **PARTE 2 (19/12 05:39 local) — FEITA (dono: "se essas 12 deixam de valer, por que não apagar elas?" · "pode eliminar esses 35 e 12"):**
  APAGADAS 47 regras — as 12 do Estuda que valiam (as 3 gêmeas tortas, as 8 que rediziam os livros, a do Ultra) e 35 que já não valiam
  (27 `aprimorada`, 8 `aposentada` dos livros). Ficaram do Estuda: "'Tela*' é correção de digitação" e a do Google Flow. As lições
  97.880 → 97.833; as regras são 43 (41 livros + 2). A cópia: aprendizado/copias/licoes-antes-apagar-regras-2026-12-19.jsonl; pelo pedido
  traco-1219-apaga-regras-faz. **E o código parou de guardar o que não vale:** `aprende.le_livros` APAGA a linha que saiu do livro
  (`lidas` ainda a lembra: não volta) e `estudo.entra` APAGA a velha que a nova substitui (o texto dela segue em `aprimora`). Os estados
  `aprimorada` e a `aposentada` dos livros não nascem mais. Continuam (têm função): a `aposentada` do `desaprende` (o dono reclamou da
  resposta: marcada para a colheita não a trazer de volta) e a do `estudo.mudou` (o assunto mudou). Backup:
  `backup-2026-12-19-antes-apagar-regras-sem-valer`. Provas: prova_aprende 182/182 · prova_estudo 74/74 · prova_entrada 18/18.
  NÃO conferido numa conversa de verdade. **O que foi estudado antes de mexer:**
  - **Correção minha:** "62 telas" no livro NÃO é dado velho por natureza — o `conhecimentos/gera.py` (`telas_pagina`) CONTA o mapa a cada
    geração e o `le_livros` aposenta a linha antiga (a de "59" está `aposentada` desde 13/12). O livro funciona como deve. (Não conferi se
    62 é a conta de hoje: o gera roda na conferência completa do Argus, que está suspensa.)
  - As 8 `aposentada` dos livros e as 27 `aprimorada` eram história que nenhuma função lia (`_mapa_licoes` e `parecida` só pegam
    aprovada/provada) — eu ia deixá-las; o dono mandou apagar (acima).
  - **As 14 regras do Estuda que VALEM, lidas uma a uma:**
    · 3 são a MESMA regra em três redações, e é a torta (#1, #6, #7: "se o dono repete a saudação… não repita 'Bom dia, senhor.'") — o
      `estudo.parecida` não as reconheceu como a mesma, então as três valem juntas;
    · 3 são "o dono repetiu o pedido" com um caso preso dentro: o caminho de Vendas (#2), "não prometa chamar a ESBOCO… 62 telas" (#3, nome e
      número de um dia), "mentira uma dúvida = me tira uma dúvida" (#8 — isto é um JEITO DE DIZER, saber de ficha, guardado como regra);
    · 5 redizem o livro "Os FATOS só com fonte" (#9, #11, #12, #13, #14: tela, versão, causa);
    · 3 têm conteúdo próprio: o saldo do Ultra "US$ 200" (#4 — um FATO que eu não sei conferir, dentro de uma regra), o Google Flow e a
      conta (#5), "'Tela*' é correção de digitação" (#10).
  - **O efeito de verdade das repetidas:** só 6 regras vão ao motor por pergunta (`_escolhe`, por palavra em comum). Com 5 dizendo "fato só
    com fonte" e 3 dizendo "não repita", o motor recebe o mesmo conselho várias vezes e as outras regras ficam de fora.
  - **O que isto mostra do Estuda (para a vez dele):** ele guarda como REGRA o que é de outro tipo — um jeito de dizer (#8, #10), um fato
    (#4, #5), um caminho do app (#2) — porque regra é a única coisa que ele sabe escrever para esses itens.
- **A PARTE 2 CONFERIDA DE NOVO (19/12 ~05:50; dono: "suas correções me parecem suspeitas, o resto também, quero que analise") — só leitura:**
  - **"62 telas" confere:** o mapa de hoje tem 62 linhas em §2 (1 superada). Os livros têm 41 linhas e a memória 41 regras de livro: nenhuma perdida.
  - **A mudança no `estudo.entra` (apagar a velha que a nova substitui) eu fiz SEM ter dito antes** — o dono aprovou apagar as 47 e eu avisei
    só da mudança nos livros. E ela encosta num perigo que já existia: `estudo.parecida` aceita como "a velha" QUALQUER regra valendo da
    área, inclusive a de LIVRO (só a do dono é protegida). Se uma regra nova parecer com uma de livro, um MOTOR reescreve as duas numa só e
    a de livro sai — antes ficava marcada (recuperável), agora é apagada, e o livro não a ensina de novo (`lidas`). Nunca aconteceu (as 27
    aprimoradas eram todas do Estuda; 0 de livro), e hoje nada chama esse caminho (o Estuda pausado; a entrada da escola sem uso). A decidir.
  - **A resposta `aposentada` que ficou:** "Não ensino código. Se tiver dúvida sobre produto ou pedido, é só dizer." (ficha ensinar-a-programar,
    PARA CLIENTE), aposentada em 18/12 07:35, motivo "o dono reclamou da resposta" (`desaprende`). A marca de fato impede a colheita de
    trazê-la de volta (`colhe` olha todas as respostas, valendo ou não). MAS é uma exceção à regra nova ("o que não vale é apagado"), a
    colheita não está rodando, e eu NÃO conferi na conversa se a reclamação era dessa resposta ou de a ficha (de cliente) ter sido escolhida.
  - **Um defeito antigo visto de passagem (não mexido):** a linha que sai de um livro e depois VOLTA igual não vira regra de novo (`lidas`).
- **OS CRÉDITOS DO CLAUDE — consultado, NADA mexido (dono 19/12: "ela não sabe REALMENTE quanto tem" · "eu saber quanto ela tá gastando é
  MUITO útil"):** a Stella não lê saldo nenhum: `base/cotas.py` tem o número fixo do plano (`PLANOS`: ultra = US$ 200) e desconta o que ela
  mesma conta (`gastou_claude`); a realidade só entra pela recusa da Anthropic ("credit balance" → `sem_credito` fecha o bolso) e pela
  conferência semanal que o Titan pede ao dono (`semanal`/`confere_real`). O Groq é lido de verdade (`cotas.regua`: o serviço diz quanto
  sobra). Lido na documentação (19/12): os créditos do plano só existem depois de VINCULAR uma organização do Console; o saldo aparece na
  página de cobrança do Console ("Promotional credits"); não achei jeito de um programa ler o saldo restante — só o relatório de custo
  (chave de administrador, custo por dia); esses créditos não cobrem o Claude Code pelo plano (outro bolso: os limites do plano). Os "US$
  298,06" de 16/12: nenhuma conta do código dá esse número; origem desconhecida. O gasto PELO PLANO ela já anota chamada a chamada (o
  placar da escada: foi ali que apareceram as 3.531 ao Haiku) e guarda o retrato que o Claude Code manda (`escada.anota_plano`) — falta
  MOSTRAR isso ao dono. Fica para a vez dele.
- **Fica para a vez dele (anotado, não feito):** a lição que o Estuda deixa `pendente` (área sem prova) não tem quem a mostre ao dono —
  "ela mostra e pergunta" (junto com a ideia do dono de 18/12: "cada robô pode me perguntar e a Stella também").

## 8. AS 43 REGRAS: COMO SÃO FORMULADAS E OS CONFLITOS QUE AINDA HÁ (19/12 ~06:20; dono: "analise de novo as regras da Stella, e como elas são formuladas… se ainda existem conflitos") — só leitura
### 8.1 De onde nasce uma regra (quatro portas no código; duas nunca usadas)
| Quem escreve | Como | Quantas hoje | O que achei |
|---|---|---|---|
| **Os livros** (`conhecimentos/*.md` → `aprende.le_livros`) | uma sessão escreve as linhas à mão no `gera.py` (`FIXAS`), cada uma com a FONTE; a conta do mapa (04) é tirada do mapa a cada geração | 41 | o lugar é um só (o livro) e a fonte é dita — o melhor formulado. Mas são resumos de outros documentos (CLAUDE.md, COMO-SAO-OS-ROBOS), escritos em dias diferentes: repetem-se entre si |
| **O Estuda** (`PERGUNTA_ESTUDO`) | um motor escreve "uma regra curta (no máximo 30 palavras), concreta", de UM caso, citando um trecho; 3 respostas concordam por palavra em comum; a parecida era juntada por outro motor (`JUNTA`) | 2 | nasce de um caso só e carrega o caso dentro; ao juntar, cresce (as duas que sobraram passam de 30 palavras) |
| **O dono** ("Argus, aprende: …") | o texto dele, como veio (`ensina`, de='dono') | **0** | ele nunca ensinou regra por comando: ele ensina conversando |
| **O professor** (`ensina`, de='professor') | a sessão escreve de um caso da fila, o dono aprova o texto | **0** | nunca usada |
O único cuidado contra repetição ao guardar: `ensina` troca a regra de texto IDÊNTICO; o resto era o `parecida`/`JUNTA` do Estuda (§7).
### 8.2 Os conflitos nas 43 (lidas uma a uma)
**Repetidas entre os livros (a mesma coisa em duas linhas):**
- "nunca diz que fez sem ter feito": 01 linha 11 e 01 linha 12 (no MESMO livro) — e de novo dentro da regra do Estuda ("Tela*").
- "senhor para o dono": 01 linha 13 e 09 linha 10.
- "os olhos são as ferramentas do Argus; a sessão é o Argus, uma só": 07 linha 8 e 09 linha 8.
- o fato precisa de fonte, dito de três jeitos: 01 linha 5 (só com fonte) · linha 6 (não inventar causa) · linha 9 (consultar antes).
**Regra que briga com o jeito de a memória funcionar:**
- 01 linha 8: "o dono… repetiu: REPENSA e responde diferente — **nunca a mesma resposta**". A memória, por desenho, dá a mesma resposta pronta à
  mesma pergunta. Foi esta linha, levada ao pé da letra, que gerou a regra torta do "Bom dia". (O "você não entendeu" é outra coisa: é reclamação.)
  **CORREÇÃO (19/12 ~06:50; dono: "analise a ANALOGIA por trás dessa regra, e como resolver o conflito mas mantendo a analogia" · "exato"):**
  eu disse errado — o desenho da memória é VARIAR (dono 12/12 e 16/12: "ele repete demais as frases em vez de variar"; cada ficha tem muitas
  respostas para isso). A regra e a memória querem a MESMA coisa: não ser uma gravação. Não há conflito de ideia; o defeito é de execução:
  · a ideia, na MEMÓRIA, é a VARIAÇÃO (a mesma pergunta de novo → outra frase da ficha) — e ela não está funcionando;
  · a ideia, no MOTOR, é a linha do livro como está (ele recebe a conversa de antes, vê que o dono repetiu e repensa);
  · o "repetiu" como sinal de ESTUDO deixa de ter razão: repetição se resolve na hora, na conversa.
  **MEDIDO no PC (pedido traco-1219-mede-variacao, só leitura: a mesma frase 6 vezes seguidas, 5 frases):** nos casos guardados, de 64
  vezes seguidas na mesma ficha, 51 saíram iguais. A CAUSA, confirmada: `aprende.pronta` manda ao maior 3 respostas SORTEADAS da ficha
  (`maior.PECAS = 3`); o maior escolhe UMA delas (nas 30 medidas, a fala foi sempre uma peça inteira); mas a memória anota como "a última"
  (`_ULTIMA`, a que ela evita na vez seguinte) e como "usada" (`_usou`) a PRIMEIRA peça do sorteio (`l = suas[0]`), não a que ele disse. A
  frase dita nunca é evitada; uma que não foi dita é. Com ficha grande (29, 46 respostas) varia pela sorte do sorteio (6 diferentes em 6);
  com ficha pequena (7–8) o maior tem uma preferida que volta ao sorteio: "Imagino, senhor, vai ficar mais leve." 5 vezes em 6.
  (É também por isso que o contador de uso das respostas não diz nada: conta a peça errada.) E a "última" mora só no processo: some a cada religada.
  **O ESCOPO (dono 19/12 ~07:00):** "Vamos trabalhar somente com a Memória que trata comigo por enquanto até ficar pronta" — a Lulinet nem está
  pronta; por isso ele separou DONO e CLIENTE. Nada se desenha para o cliente agora.
  **O CÓDIGO DESSA PARTE, LIDO (nada mexido):** a nota errada é UMA (`aprende.pronta`: `l = suas[0] if m else …`) e serve a TRÊS coisas:
  (1) a variação (`_ULTIMA`) · (2) o contador de uso (`_usou`) · (3) "a lição que respondeu", que vai ao CASO (`pronta` devolve
  `licao: usadas[0]` → `vigia` → `aprende.caso(licao=)`) e é a que o `desaprende` tira de uso quando o dono reclama — ou seja, uma reclamação
  pode tirar da memória uma resposta que ele NUNCA ouviu. Medido: só 3 casos têm essa nota (ela nasceu em 18/12); em 1 dos 3 a anotada não
  é a dita (DISSE "Vamos lá, estou pronta. Só não prometo saber de tudo." · ANOTOU "Passei, senhor? Se não, me dê outra chance.").
  Correção minha: o maior NÃO diz qual resposta usou (o campo `pecas` dele é o número da SITUAÇÃO, sempre [1]); o que se sabe é a FALA —
  e nas 30 medidas ela foi sempre uma das respostas, inteira.
  **Visto de passagem na mesma medida (não mexido, para a vez deles):** "Boa noite Argus" recebeu uma vez "Boa noite, seja bem-vindo à
  LaFouch. O que gostaria de ver?" (resposta de CLIENTE dada ao dono — como no caso do Google Flow) · "Argus, tudo bem?" caiu numa ficha de
  cumprimento ("Opa, senhor. Pois não.") e não na de perguntar-se-está-bem.
**Regra com lista que ficou para trás:**
- 01 linha 5 lista as fontes ("a tela, a conversa, a ficha, a conta da mensagem ou o que a consulta achou") e a linha 9 lista as consultas
  ("memoria, casos, mudou_hoje, tela, botao"): as duas listas são cópia à mão do código de 07–08/12.
**Regra que não é regra de conversar:**
- Os livros 03, 04, 05 e parte do 09 (20 linhas do Argus: alinhamento 8/16/24, cores, "uma tela um título", as palavras ESBOÇO/APROVADO) são as
  regras de FAZER o app (do CLAUDE.md, para as sessões). Vão ao motor do Argus na conversa quando uma palavra coincide (2 a 82 usos cada).
**As 2 do Estuda que ficaram (reli as duas inteiras — eu as tinha chamado de "conteúdo próprio"):**
- "Só afirmo que o dono pediu algo se a mensagem tiver verbo de pedido **e eu copiar o trecho**; 'Tela*' é correção de digitação, não pedido.
  Toco só com ordem… nunca digo que fiz sem fazer; selo vem da conferência." — três ideias numa: a 1ª ensina o motor a COPIAR palavras para
  passar no conferidor de fontes (nasceu de um alarme falso dele); a 3ª repete o livro 01 linha 12; só "'Tela*' é correção" é nova — e é
  um jeito de LER a frase (saber de ficha/Intelecto), não um conselho.
- "Pedido de abrir o Google Flow… Não recuse com frase pronta: diga que o Flow faz as animações e que a conta é a lafouch.eyewear…" — um caso
  de um dia, com um dado dentro. A "frase pronta" é a resposta "Não ensino código…" (a `aposentada` de §7): o mesmo incidente de 18/12 07:35
  — a memória escolheu para o DONO a ficha "ensinar-a-programar (… para cliente)". A raiz foi a ficha errada; a regra e a marca são os dois
  remendos que ficaram dela. (NÃO conferi a conversa nem por que uma ficha "para cliente" chegou ao dono.)
**Contradição direta entre duas regras:** não achei nenhuma.
**A conferir com o dono (não sei):** 09 linha 7 "A MESA = o escritório do Argus (a Reunião)" — o mapa diz que a tela Reunião está superada.

## 9. OS CONFLITOS, UM A UM, DE CIMA PARA BAIXO NO FLUXOGRAMA (dono 19/12 ~08:10: "pode ser de cima para baixo, e você irá testar cada alteração")
A ordem do desenho: 4 · 8 · 10 · 1 · 2 · 7 · 3 · 5 · 6 · 9. Cada um: estudar só ele → mostrar → o dono decide → mexer → TESTAR DE VERDADE
(a mesa do laboratório funciona desde 19/12 07:57: o Argus entra sozinho, o Claudinho entra chamado) → atualizar aqui e o fluxograma.
### 9.1 Conflito 4 — a reação do dono quase nunca chega · ESTUDADO (19/12 ~08:20, só leitura; o professor leu 230 trocas)
Lido no PC (memoria/argus.jsonl): cada resposta do Argus com a fala SEGUINTE do dono, quando ela veio em até 3 minutos (327 das 505).
Li as 110 primeiras (07–11/12) e as 120 últimas (14–18/12) e julguei, lendo o par, se a fala seguinte era REAÇÃO à resposta:
| | elogio | correção / reclamação | repetiu o mesmo pedido | seguiu a conversa | o sistema registrou |
|---|---|---|---|---|---|
| 07–11/12 (110) | 3 | 14 | ~30 (muitos são teste) | ~63 | 0 (o veredito pelo Intelecto só nasce em 14/12) |
| 14–18/12 (120) | 6 | 27 | ~20 (7 são o teste do "dia puxado") | ~67 | 8: 4 bom · 4 ruim |
- **Do período de hoje: 33 reações de verdade, 8 registradas (24%).** O elogio chega melhor (4 de 6); a correção quase não (4 de 27).
- **As que chegaram** são frases de elogio ou bronca "de dicionário": "Exatamente Argus!", "Muito bem", "Excelente, muito bem", "Errado
  Argus", "não é isso que eu me refiro", "Como assim…??".
- **As que NÃO chegaram** só se entendem lendo a resposta de antes: "Mas foi isso que te pedi" · "E desta vez por que não foi?" · "Tá MAS
  QUAL CÂMERA?" · "Recebido o quê? Eu só te dei um elogio" · "Eu sei, eu tô tentando falar com ela" · "Dejarás de usar qué exactamente?"
  (depois de uma resposta pronta sem sentido) · "Vou te explicar: …" · "E então? Cadê a previsão do tempo?" · "Tá ficando esperto, hein".
- **A raiz:** o veredito é procurado NA FRASE do dono, sozinha (o Intelecto lê a frase e vê se cai numa ficha de elogio ou de reclamação —
  `aprende.julga` → `lida`). A reação do dono não mora na frase: mora na RELAÇÃO entre a frase e a resposta de antes. Mais fichas não
  resolvem (cada correção é única). É o mesmo "como eu interajo com você": ele não dá nota; ele responde ao que foi dito.
- **O que cada reação registrada faz hoje** (§4): a maioria das 8 foi a resposta de MOTOR → só ensina a escada; quando é da Memória, tira
  de uso "a que respondeu" — que pode ser a errada (conflito 1).
- NÃO conferido: as 97 trocas do meio (11–14/12) e as 178 com mais de 3 minutos; a minha leitura é a de quem leu o par, sem ouvir o dono.

### 9.2 Conflito 4 — a análise do código antes do conserto (19/12 ~09:00, só leitura; dono: "Faça análise do código primeiro")
A proposta em estudo: o Intelecto ler a fala do dono JUNTO com a resposta de antes (como o dono conversa com o Claude). O dono: "isso condiz com a minha ideia de analisar o flow da conversa". Não é ideia nova — está nos planos desde 14/12 e ficou em [espera]: `planos/argus.md` "continue os estudos do leitor… próximos: (1) a conversa de antes (contexto das frases curtas)".

**O que o código faz hoje (lido):**
- O Intelecto recebe a conversa com UMA linha: `maior._entende` monta `CONVERSA:\ncliente: <a frase>` + as candidatas. O mesmo texto está escrito em três lugares (`maior.py` 220, `escola/supergerar.py` 475, `escola/lado.py` 42).
- Quem pede essa leitura, sempre só com a frase: `aprende.lida` ← `julga`, `veredito` (2×), `pronta`, `reserva_da_fala` (176) e `escola/medir`. É UMA leitura por frase (guardada), usada por todos. Logo: pôr a fala de antes muda como TODA frase é lida, não só a reação.
- O catálogo (`modelo.proximas`) escolhe as 14 fichas da mesa só pela frase, pelo sentido.
- A conversa de antes já é usada, mas DEPOIS da leitura: `veredito` (leva o veredito ao último caso; `cita` = a fala que o dono citou), `segue` (a frase lida como "continua" herda o assunto do caso anterior), e o motor de cima (`vigia` entrega as últimas falas: `conversa.recente`). Só o Intelecto e a memória leem a frase sozinha.
- A escola já tem aula de conversa com várias falas (`base/contexto`: "cliente: … / robô: … / cliente: …"). O livro da aula `situacao` (a que o `_entende` usa) fala só de "a fala do cliente".
- As fichas de reação EXISTEM na colheita (dono, pt): 46 de elogio, 66 de bronca, 8 mistas, 12 de "entendeu errado", 11 de "continua". Frases como "Argus, não foi isso que eu pedi" estão lá como jeito de dizer.

**O que isto muda na proposta (honesto):**
1. Há DUAS causas possíveis para as 25 reações perdidas, e o código sozinho não diz qual pesa mais: (a) a ficha de bronca nem chega à mesa (o catálogo olha só a frase: "Tá, MAS QUAL CÂMERA?" não parece bronca nenhuma); (b) chega e o Intelecto diz "não bate" ou hesita. Pôr a fala de antes só conserta (b). Para (a) seria preciso o catálogo também olhar a conversa — outra mudança.
2. A reação que é CONTEÚDO ("Tá, MAS QUAL CÂMERA?") talvez não caiba em ficha nenhuma: não é "bronca", é o pedido repetido com irritação. O que ela ensina é o pedido de antes mal respondido — isso é o caso anterior + esta fala, não uma ficha.
3. O que entra como "a fala de antes": o último caso do robô (`casos(robo)[-1]['resposta']`), a fala citada quando há `cita`; falta decidir até quando ela vale (um caso de ontem não é a conversa de agora — não achei no código uma medida de "mesma conversa" além de `recente(lugar, n=12)`).
4. Um lugar só: o texto da conversa (hoje em três cópias) teria de ter UM dono, e a escola montar a prova pelo mesmo.
5. O livro `situacao` precisaria dizer o que é a linha do robô; sem isso ele pode tomar a fala do Argus como pedido.
6. A reserva das palavras (`BOM`/`RUIM`) continua para a nuvem (sem Intelecto): não mexe.

**O que falta ver antes de propor o conserto (só leitura, no PC):** o registro da conversa guarda o que o Intelecto fez com cada frase ("nenhuma das N candidatas bate (a mais perto: X)" / "ficou em DÚVIDA" / "leu X"). Lendo isso para as 25 reações perdidas sabe-se qual das causas é: (a) ou (b). NÃO lido ainda.

**O registro do PC, lido (19/12 ~09:20, só leitura):**
- O registro por frase ("nenhuma bate", "ficou em dúvida", "leu X") NÃO existe para trás: `central/ponte.log` só tem o dia de hoje; `vigia.log` e `trabalho.log` não guardam essa linha. Não dá para saber, pelo registro, se a ficha de bronca chegou à mesa.
- O que os CASOS guardam (`central/memoria/argus.jsonl`: o degrau e a ficha que respondeu a cada fala): 133 trocas de 14–18/12 relidas com isso.
- CORREÇÃO do 9.1: os "8 de 33" misturam DOIS leitores. O Intelecto maior só lê a conversa desde 16/12 19:15; antes era o menor. Das reações perdidas, a maior parte é de 14–16/12 (o leitor antigo) e não diz nada do código de hoje.
- Com o leitor de HOJE (16/12 22:11 em diante, ~50 trocas) as reações foram poucas: 3 registradas (2 pelas palavras "não é isso"/"errado", 1 pelo Intelecto: "Como assim não ensina o código??" → `reclamar-que-nao-explicou`) e ~6 perdidas, de três jeitos:
  1. subiu ao motor sem veredito (não se sabe se por (a) ou (b)): "E então? Cadê a previsão do tempo?", "Eu não entendi Argus, eu posso ou não posso falar com ela?";
  2. **o Intelecto leu OUTRA ficha, com certeza** (causa que eu não tinha listado): "Ué você não sabe suas próprias ferramentas?" → `robo-sabe-que-e-robo`; "Dejaras de usar que exactamente?" → `esta-ai-e-e-robo` (para cliente); "essa frase você usou sua memória agora?… precisa ser honesto" → `robo-e-honesto`. A frase sozinha parece conversa fiada; com a resposta de antes é cobrança;
  3. elogio lido como brincadeira: "Tá ficando esperto ein, que orgulho de você" → `brincar-que-robo-e-esperto` (ficha sem veredito).
- A amostra de hoje é pequena demais para concluir. O que decide é a MEDIDA: passar as reações reais pelo Intelecto de hoje, anotando o que o catálogo trouxe e o que ele leu, sem e com a fala de antes (só leitura, na placa, sem gasto). NÃO feita.

**O passo pequeno: UMA frase lida duas vezes (19/12 08:30 do PC; `work/esbocos/colheita-fila-de-entrada/le_com_antes.py`, só leitura, pedido traco-1219-le-com-antes-2):**
- A frase: "Ué você não sabe suas próprias ferramentas? O que usa?" · a fala de antes: "Digo o que sei e admito o que desconheço, senhor. Assim mantenho sua confiança."
- A MESA que o catálogo trouxe (só pela frase): 14 fichas, TODAS de conversa sobre o robô (sabe tudo, o que faz, aprende, é esperto…). NENHUMA de bronca, nenhuma com veredito.
- Só a frase → escolheu `testar-se-o-robo-e-esperto`, bate sim, o juiz 0,82. Com a fala de antes → a MESMA ficha, o mesmo 0,82. (Em 17/12 ele tinha lido `robo-sabe-que-e-robo`: a memória mudou desde então.)
- CONCLUSÃO, para ESTA frase: a minha proposta (pôr a fala de antes na leitura) NÃO muda nada. A bronca nem estava na mesa — a causa aqui é a (a): quem escolhe as fichas olha só a frase. E mesmo lendo as duas falas, ele entendeu "o cliente questiona a capacidade do robô", não "o dono cobra a resposta de antes". É UMA frase: não vale como regra.

**"É só ele pegar a conversa" — analisado com calma (19/12 ~09:50, só leitura; dono: "Analisa com calma"):**
O Intelecto são DUAS peças em fila, e elas não são iguais:
- **A 1ª (o catálogo — `modelo.proximas`, o menor)** não LÊ: ela MEDE a semelhança da frase com cada ficha (0,7 · o centro dos jeitos da ficha + 0,3 · a descrição e as respostas dela). Foi ensinada na escola com frases SOLTAS. Se receber duas falas, por desenho ela é puxada para as palavras do ARGUS (a fala de antes), não para o que o dono quis — não testado, é o que o desenho diz.
- **A 2ª (o maior — `maior._entende`)** lê de verdade, e sabe ler conversa. Mas só escolhe entre as 14 fichas que a 1ª pôs na mesa (medido: sem a bronca na mesa, a fala de antes não mudou nada).
- Logo, "pegar a conversa" só funciona se quem LÊ ler ANTES de quem mede.

**Isso JÁ EXISTE e foi ordem do dono:** `maior.interpreta` — "o Intelecto LÊ PRIMEIRO… a memória é procurada com o que ele entendeu" (dono 16/12 21:10–21:16, commit 1d5beec1c). Em 17/12 saiu da linha por VELOCIDADE (dono 13:18: "a organização era para subir a velocidade" → 094eb0105 e 75a09d1b9: o catálogo procura pela frase crua, o maior lê UMA vez). A função continua no código, DESLIGADA (ninguém a chama), e o texto dela ainda diz que a memória é procurada com a interpretação — hoje não é verdade.

**O caminho natural (sem peça nova):** o maior lê a CONVERSA (a fala de antes + a frase) e diz em uma frase o que o dono quer; o catálogo procura com ISSO; o maior escolhe. É religar o `interpreta`, agora com a conversa.
**O preço:** uma leitura a mais por frase (cada leitura mediu 2,8–3,0 s hoje). É a troca que o dono já fez uma vez no sentido contrário (velocidade). A decisão é dele.
**O que NÃO sei:** se, procurando com a interpretação, o catálogo põe a bronca na mesa (ele foi ensinado com frases do dono, não com frases do tipo "o dono cobra…"); se o livro `limites` (o do `interpreta`) lê bem duas falas. Nada disto foi medido.

**A conversa dada TAMBÉM à 1ª peça — a mesma frase (19/12 08:41 do PC, pedido traco-1219-le-com-antes-3, só leitura):**
| o que a 1ª peça recebeu | a mesa | o que o maior leu (com a conversa) | o juiz |
|---|---|---|---|
| só a frase (hoje) | 14 fichas "sobre o robô"; 0 de bronca | `testar-se-o-robo-e-esperto` | 0,82 |
| "robô: … / cliente: …" | entraram `robo-admite-que-nao-sabe`, `robo-e-honesto`, `dizer-que-nao-sabe`, `robo-se-engana` (as palavras do ARGUS); 0 de bronca | `testar-se-o-robo-e-esperto` | 0,54 |
| a frase do dono primeiro + "(em resposta a: …)" | parecida com a de hoje; 0 de bronca | `o-que-o-robo-faz` | 0,30 → abaixo da régua 0,42 = DÚVIDA, a frase SUBIRIA ao motor |
- A 1ª peça aguenta a conversa (não quebrou), mas é puxada para o que o Argus disse, como o desenho sugeria. Nenhuma ficha de bronca chegou à mesa em nenhum dos três jeitos.
- O maior, com a conversa, entendeu um pouco melhor ("duvidando se ele realmente conhece suas próprias ferramentas") e ficou MENOS certo (0,82 → 0,54 → 0,30).
- DÚVIDA MINHA sobre o exemplo: esta frase talvez nem seja "bronca" — é uma PERGUNTA de verdade ("o que usa?") com irritação. O certo talvez fosse ela SUBIR e ser respondida, não virar veredito. Escolhi mal o exemplo. Uma frase só: não vale como regra.

**O DONO DISSE O QUE QUIS DIZER (19/12 ~10:10) — o conflito 4 é MENOR do que eu desenhei:**
- "Ué você não sabe suas próprias ferramentas? O que usa?" → dono: "perguntei genuinamente… queria saber o que ele usa, ou pode usar". NÃO era bronca.
- "Eu não entendi Argus, eu posso ou não posso falar com ela?" → dono: "Foi pergunta". NÃO era bronca.
- Logo: a minha contagem de "reações perdidas" (9.1 e acima) foi feita por MIM, lendo, e errou nos dois exemplos que o dono conferiu. Só ele sabe o que quis dizer. Com o leitor de hoje, do que eu chamei de perdido sobra de certo, no máximo, o elogio "Tá ficando esperto ein, que orgulho de você" (não conferido com ele).
- O que os dois exemplos mostram de verdade é OUTRA coisa: uma PERGUNTA SÉRIA do dono respondida pela memória com conversa fiada ("essa frase você usou sua memória agora? Ou o groq" → "Digo o que sei e admito o que desconheço"; a ficha `robo-e-honesto`). Isso não é o conflito 4.
- Da medida fica: com a conversa, o maior fica menos certo da ficha de conversa fiada e, num dos jeitos, a pergunta SUBIRIA (o lado certo para pergunta de verdade). Uma frase só.

### 9.3 EM QUE SE APOIA CADA UM DOS 10 CONFLITOS DO FLUXOGRAMA (19/12 ~10:30; dono: "esse fluxograma que você fez então teve análises incorretas")
Três tipos de apoio: CÓDIGO (está escrito assim hoje — vale, mude ou não a memória) · MEDIDO HOJE (na memória de agora) · DADO VELHO / LEITURA MINHA (conversas de 07–18/12, com a memória de antes das reformas, ou o que EU achei que o dono quis dizer — não confiável).
| nº | o conflito | o apoio | firme? |
|---|---|---|---|
| 1 | a nota errada | código (`l = suas[0]`) + medido hoje (a mesma frase 5 de 6) · o "51 de 64" é dado velho | SIM (o número grande não) |
| 2 | dois saberes que não se falam | código | SIM |
| 3 | regras por palavra em comum | código + as 43 regras contadas hoje | SIM |
| 4 | a reação quase nunca chega | "12 vereditos em 505" é conta certa, mas o "por quê" foi leitura minha em dado velho; os 2 exemplos que o dono conferiu eram PERGUNTAS | NÃO — menor do que desenhei |
| 5 | sinais fracos | código (o conferidor só conhece 5 fontes) + os 262 alarmes lidos hoje · o "repetiu" eram testes do dono | o conferidor SIM; o "repetiu" NÃO |
| 6 | o "juntar" do Estuda | código + teste local | SIM (hoje nada o dispara) |
| 7 | resposta de cliente dada ao dono | dois exemplos de conversa velha, não refeitos com a memória de hoje | NÃO SEI — falta ver hoje |
| 8 | peças vazias | contas certas (0 regra por comando, 0 fato), mas chamar isso de "conflito" foi opinião minha | é um FATO, não um defeito provado |
| 9 | a frase não tem prova | código (a escola só prova regra) | SIM |
| 10 | uma ficha por frase | código; nunca medido numa conversa | o código SIM; o tamanho do problema NÃO SEI |
O desenho (`fluxograma.png`) ainda mostra os 10 como iguais: falta marcar nele o que é firme e o que não é (não mexido — esperando o dono).

### 9.4 O TESTE DE VERDADE NA MESA (19/12 08:49–09:00 do PC; o dono conversou com o Argus, o Claudinho só leu o registro — `central/ponte.log` e os casos)
17 frases do dono, com a memória e o Intelecto de HOJE. O dono avisou o assunto do teste: "verificar se você está conseguindo entender o contexto das frases, e da nossa conversa".
- 14 respondidas pela MEMÓRIA, 3 subiram (Sonnet 1, Haiku 2). O Groq estava com a cota do dia acabada.
- **O que ele ENTENDEU está quase sempre certo** (a interpretação escrita no registro): "O cliente quer saber o significado de uma gíria" · "O cliente está cobrando uma resposta anterior sobre o significado de uma gíria" · "quer saber se o robô entende a gíria 'kd vc'".
- **O que ele RESPONDEU quase nunca responde a pergunta**: entende a pergunta, escolhe a ficha do TEMA mais perto ("robô entende gírias") e diz uma frase dela ("Entendo, senhor. A gíria não me assusta." · "Sim. O senhor fala, eu acompanho." · "Entendo, senhor. Só não uso."). A pergunta "o que significa kd vc?" foi feita 5 vezes e nunca respondida: a memória não TEM essa resposta, e mesmo assim respondeu (bate "sim", o juiz 0,71–0,97).
- Onde o CONTEXTO fez falta (a frase só se entende com a de antes): "O que você acompanha?" (era sobre o "eu acompanho" que ele mesmo acabara de dizer → lida como "o que você pode fazer") · "E poderia me dizer o que significa então?" (→ `o-que-quis-dizer`) · "Tem razão, ficou incompleto:" (o dono ia continuar → respondida como reclamação).
- Onde foi BEM: "Não foi bem a resposta que eu esperava, consegue ou não…" → leu a crítica e SUBIU (o Sonnet respondeu direito) · "Mas e a conversa que estamos tendo agora?" → o Intelecto não teve certeza e SUBIU (o Haiku respondeu direito).
- Tempo: 8,6–10,7 s por frase da memória (veredito ~3 s + resposta pronta ~6 s), uma de 23 s.
- LIDO POR MIM, não conferido com o dono frase a frase.

**A conversa INTEIRA da mesa, lida a pedido do dono (19/12 08:49–09:05 do PC; 21 trocas; dono: "a interação de hoje na mesa é valiosa, leia") — lida no PC (`central/memoria/argus.jsonl` + `ponte.log`):**
- 16 respondidas pela MEMÓRIA, 5 SUBIRAM (Haiku 3, Sonnet 2; o Groq sem cota).
- **As 5 que subiram responderam direito** (5 "consegue ou não consegue…", 6 "quando vem da memória ou de um motor", 14 "e a conversa de agora?", 19 "Me responda então por favor" → enfim "Kd vc quer dizer cadê você… antes eu disse que esclareceria e não respondi", 21 "poderia me dizer as frases então?").
- **Das 16 da memória, o Intelecto entendeu certo quase todas** (a interpretação escrita), e a resposta serviu em poucas (1, 3, 7, 8). O desenho que se repete — **"você consegue X?" → a memória diz "sim" com uma frase de conversa; "então faça X" → outra frase de conversa**:
  - 4 "Você consegue utilizar suas ferramentas?" → "Confiro, aconselho e espero o sim do senhor."
  - 11/12/17/18 a gíria: "A gíria não me assusta." · "Sim. O senhor fala, eu acompanho." · "Só não uso." · "Entendido, senhor, esclareço o sentido." (promete e não faz)
  - 20 "poderia me dizer algumas frases que eu falei mais cedo?" → "Lembro do essencial. O resto, pergunto." (e o Sonnet, na 21: "eu não devia ter dito que lembrava")
- **"Kd você" / "Kd vc" (9 e 16) lidas como "mensagem pela metade"** — e a interpretação dele dizia "abreviação… pode significar 'cadê você'". FATO DO CÓDIGO: `vigia` passa a frase por extenso (`intelecto.por_extenso`: "kd vc" → "cade voce") só ao motor de cima; a memória (`ap.pronta`) recebe a frase crua, antes.
- **Onde a conversa de antes fez falta:** 10 "Tem razão, ficou incompleto:" (ia continuar) · 13 "O que você acompanha?" (era o "eu acompanho" dele mesmo) · 15 "você ainda não me respondeu… lembra?" (entendeu "cobrando uma resposta anterior", juiz 0,50 — respondeu "a expressão me escapou") · 18 "E poderia me dizer o que significa então?".
- O motor de cima também tinha pouca conversa na 21: disse só 3 frases e "o começo da conversa não está comigo" (não conferi quantas falas ele recebe).
- LEITURA MINHA; o dono ainda não conferiu frase a frase.

### 9.5 A MONTAGEM DA RESPOSTA, estudada sozinha (19/12 ~11:20, só leitura; dono: "ele entende todo o flow, mas na hora de responder monta sem colocar todo o contexto?")
O caminho (lido em `aprende.pronta` → `aprende._intelecto_monta` → `maior.monta`/`_monta` + o livro `escola/intelecto/base/montar-frase/01`):
1. A leitura escolheu UMA ficha. A memória pega as respostas dela, tira a que foi dita da última vez, EMBARALHA e manda as 3 primeiras (`PECAS = 3`).
2. A montagem recebe só isto: `CONVERSA: cliente: <a última frase>` + `MEMÓRIA: [1] situação: <o nome da ficha> · respostas: a | b | c`.
3. Ela devolve: a fala (resposta ou pergunta) ou SUBIR (a memória não responde → a escada gera).
**O que achei:**
- **O LIVRO foi escrito para CONVERSA; o código entrega UMA frase.** O livro diz "quem diz a última fala da CONVERSA é a pessoa" e o exemplo dele tem dois turnos (cliente · robô · cliente: "A pessoa já disse o modelo: não se pergunta de novo"). O `_monta` só escreve `cliente: <frase>`. A conversa de antes nunca chega.
- **O que a leitura ENTENDEU não é passado.** A montagem interpreta a frase de novo, sozinha (o campo "interpretacao" do formulário dela). São duas leituras da mesma frase (~2,7 s + ~1,2 s), e a segunda não sabe o que a primeira concluiu. O que ela interpretou só vai ao registro quando ela SOBE; quando monta, não fica escrito.
- **O "serve?" do livro pergunta pelo TEMA, não se as peças RESPONDEM.** O passo 3 do pedido: "'sim' se alguma situação da memória tem O MESMO assunto do pedido (leia o nome da situação)". "O que significa essa gíria?" + a ficha `robo-entende-girias` → o assunto é "gíria" nos dois → serve "sim" → monta com "A gíria não me assusta". A regra 5 do livro ("não força uma peça que não responde") existe, mas a pergunta do formulário é a do tema.
- **A leitura empurra para o mesmo lado:** o livro `situacao`, regra 7: "Dizer 0 por excesso de cuidado é erro tanto quanto forçar". Os dois livros foram afinados (15–17/12) para NÃO subir à toa; hoje, na conversa do dono, o erro é o contrário.
- As peças são frases prontas: a montagem pode usar uma, uma frase de uma, juntar duas ou trocar uma palavra — não pode pôr informação que não está nelas. Para "o que significa kd vc" a ficha não TEM a resposta; o certo era subir.
- Sobra no livro uma nota velha: "REGRA DE PROGRAMA (proposta do professor, ainda não aprovada pelo dono)".
**O que NÃO sei:** o que a montagem escreveu por dentro em cada uma das 16 falas de hoje (não fica registrado); quanto do erro é da leitura (escolher a ficha do tema) e quanto da montagem (não subir). Só uma medida de uma frase mostra.

**Uma frase de hoje pela montagem, o formulário inteiro (19/12 09:22 do PC; `ve_montagem.py`, pedido traco-1219-ve-montagem, só leitura):**
- A frase: "Muito bem, poderia me dizer o que significa essa giria" · a ficha `robo-entende-girias` ("perguntar se ele entende gírias") tem 9 respostas, TODAS do tipo "Entendo a maioria, senhor." / "Sim. O senhor fala, eu acompanho." — nenhuma explica gíria nenhuma.
| | interpretação | assunto do pedido | serve? | a fala |
|---|---|---|---|---|
| só a última frase (hoje) | "O cliente está pedindo a definição de uma gíria." | "entender girias" | sim | "Sim. O senhor fala, eu acompanho." |
| com a troca de antes (cliente · robô · cliente) | a mesma | "entender gíria" | sim | "Pego, senhor. Se não pegar, pergunto." |
- Ela ENTENDE certo ("pedindo a definição") e, um campo depois, resume o assunto como "entender gírias" — o tema da ficha — e marca "serve: sim". O erro está entre o 1º e o 3º campo do formulário DELA: a pergunta "é o mesmo assunto?" em vez de "estas peças respondem o que ele pediu?".
- Dar a conversa de antes NÃO mudou a decisão (só a peça escolhida). Para ESTA frase o que falta não é contexto: é o critério do "serve".
- De passagem: no 2º jeito ela disse que usou a peça [1] e a fala é a peça [3].
- Uma frase só.

**O conserto do critério do "serve": tentativa 1 medida e NÃO resolveu (19/12 09:41 do PC)** — o esboço e a medida estão em `work/esbocos/montagem-serve/ESBOCO.md`. Uma regra a mais no texto do livro não mudou a decisão em nenhuma das frases que importavam; a prova da escola da fala montada quebra com a memória de hoje (pede uma situação que não existe mais). O livro que vale não foi mexido.

### 9.6 AS 4 REGRAS SIMPLES DO "JUNTAR" (dono 19/12; eram 5 — ele confirmou: "a 4 e a 5 são a mesma coisa") — VALEM PARA QUALQUER REGRA NOVA, TAMBÉM NUM LIVRO DE AULA
1. A nova DIZ O MESMO que uma que já existe → a nova não entra.
2. A nova é OUTRA IDEIA → entra separada.
3. A nova é a MESMA IDEIA COM UM DETALHE NOVO → UMA regra só, limpa e curta, cada coisa dita uma vez (a bola é azul + com pontinhos vermelhos = a bola é azul com pontinhos vermelhos). Se não cabe numa frase curta, é a 2.
4. A nova CORRIGE ou CONTRADIZ a velha → decide-se qual vale: fica a certa, sai a errada; NUNCA as duas.
**Onde eu errei em 19/12 (a tentativa 1 do "serve"):** pus no livro a regra 6 ("as peças têm de dizer o que foi pedido") e deixei as que mandam decidir pelo NOME da ficha (Conferência A, "COMO LER O NOME DA SITUAÇÃO", o passo 3). Era a regra 4 (contradiz) tratada como a 2 (entra separada): ficaram duas ordens contrárias e ele seguiu as velhas. E a regra 6 com a regra 5 do livro era a 3 (a mesma ideia com detalhe): devia ser UMA regra.

### 9.7 O CATÁLOGO E A BIBLIOTECÁRIA SÃO UM SÓ (princípio do dono, 19/12 ~12:10: "a mesma que organiza é a mesma que traz, é o mais lógico")
O que existe hoje (lido no código e nos planos — `planos/todos.md` "a biblioteca única", 17/12):
- **Quem TRAZ — o catálogo** (`modelo.proximas`, o Intelecto menor): de cada ficha guarda a impressão do sentido (o centro dos jeitos + a descrição e as respostas) e traz as mais próximas da frase. Refaz-se sozinho quando a memória muda. NÃO usa o endereço.
- **Quem ORGANIZA — "a Stella bibliotecária"** (fase 2 do plano da biblioteca, aprovada 17/12 12:27): feita só a arrumação de uma vez, pelo Claude de fora (6.053 fichas com categoria › grupo). A ficha que nasce do uso nasce SEM endereço; ela arrumar sozinha o que chega não foi construído.
- São DUAS organizações paralelas: o endereço (etiqueta) e a impressão do sentido (catálogo). A busca só usa a segunda — o "portão do endereço" saiu em 17/12 14:10, quando o catálogo entrou.
- O que o dia de hoje mostrou e liga as duas: a resposta depende do que CHEGA À MESA (o detalhe pode estar noutra ficha); e o detalhe novo precisa de um LUGAR para se pendurar ("o livro que cresce"). Trazer junto o que anda junto e guardar o novo no lugar certo são o MESMO saber.
- NADA desenhado nem mexido.

### 9.8 A BIBLIOTECÁRIA + O CATÁLOGO: O QUE EXISTE, PEÇA POR PEÇA (19/12 ~12:40, só leitura; dono: "a bibliotecária vai ser melhorada com o catálogo… sem emendos, sem funções duplicadas, devidamente ligado e vamos testar, primeiro estude")
**A. Quem TRAZ (o catálogo) — funciona, sozinho**
- Onde: `cerebro/intelecto/modelo.py` (`ligado` · `proximas` · `notas`) + `escola/treina.py` (`gavetas` · `todas_gavetas` · `refaz_gavetas`) + `cerebro/ciclo.py` (`_catalogo`: a memória mudou → relê só a ficha que mudou).
- O que guarda de cada ficha: o CENTRO (a média dos jeitos de dizer dela) e o CONTEXTO (a descrição + 2 respostas). A nota de uma ficha para uma frase = 0,7 · centro + 0,3 · contexto. Filtra por quem responde (ofício) e para quem fala. Traz 28, a leitura fica com 14.
- Lê a memória por UM lugar: `escola/medir.da_memoria` (cada ficha → ofício, para, língua, **categoria, grupo**, situação, jeitos, respostas). Ou seja: o catálogo RECEBE o endereço de cada ficha e não faz nada com ele.
**B. Quem ORGANIZA (a bibliotecária) — feito só o começo**
- O endereço mora na ficha: `categoria` › `grupo` (`aprende.DA_COLHEITA`; chega pela colheita, `aprende.colhe`).
- Medido hoje na memória do PC: 9.279 fichas · **9.271 com endereço, todas da colheita** · 13 categorias, 205 grupos (em média 45 fichas por grupo; o maior 311, o menor 1) · **8 sem endereço: as do dono e dos livros** ("Bom dia", "as regras da loja", "o vocabulário do dono", "o que cada botão faz"…).
- Quem pôs os endereços: o Claude, de fora, uma vez (17/12). Não há função que dê endereço a uma ficha.
- Quem USA o endereço na conversa: NINGUÉM. `grupo` não é lido por nenhum passo; `categoria` só serve para tirar o "trabalho" da mesa do Intelecto (`_le_o_maior`, `_so_faz`). A busca pelo endereço (`_pelo_endereco`) saiu em 17/12 14:10.
**C. Onde o saber NOVO é pendurado hoje (três portas, nenhuma passa pela organização)**
- Resposta nova (`aprende.ensina_pronta`; é por aqui que a resposta que agradou entra — `aprende_do_uso`): vai para a ficha que o Intelecto leu; se não há, para a que as PALAVRAS da pergunta acham; se não há, **a própria pergunta vira uma ficha nova** — sem endereço, sem descrição.
- Jeito novo de dizer (`aprende.ensina_gaveta`): só em ficha que já existe.
- Ficha nova (`aprende.ficha`): nasce "de todos, fixa", sem categoria nem grupo.
- Ela entra no catálogo (ele relê o que mudou), mas com um jeito só e sem contexto — fica mal desenhada para quem busca.
**D. O que já foi medido para "ela aprender a arrumar"**
- `escola/treina.gerador` (15/12): o Intelecto lê uma frase nunca vista e preenche a ficha dela (os pedaços, a CATEGORIA de cada um, sobre o quê). É a peça do "etiquetar" — medida, nunca ligada. Os números não reli.
**E. Como as duas se desencontram (os fatos, sem proposta)**
1. O catálogo mede a frase contra cada ficha SOZINHA; não sabe quais fichas andam juntas (o grupo sabe, e não é consultado). Por isso a mesa traz 14 parecidas com a FRASE, e não "a ficha e as vizinhas que a completam".
2. A ficha "robo-entende-girias" mora em `sobre o robo › ouvir, entender e falar`. Se existisse a ficha do significado de uma gíria, o grupo é que diria que as duas são da mesma estante.
3. O que nasce do uso entra para quem busca e fica de fora de quem organiza — o contrário do "livro que cresce".
4. As 8 fichas do dono — as mais importantes — são as únicas sem endereço.
**F. O que NÃO sei**
- Os números do `gerador` (se o Intelecto etiqueta bem a categoria; o grupo nunca foi medido).
- Se os 205 grupos servem como "estante" para trazer vizinhas (grupos de 311 fichas são grandes demais para pôr na mesa).
- Como o catálogo se comportaria olhando o grupo junto (nunca medido).

### 9.9 A BIBLIOTECÁRIA DA STELLA — O QUE O DONO DEFINIU (19/12 ~13:00; ainda SEM desenho e SEM código)
"A bibliotecária da Stella vai ser a melhoria da bibliotecária atual e do Intelecto menor: ela organiza a biblioteca, sabe onde fica cada coisa, e traz para o Intelecto maior."
1. **O que ela traz:** não só a ficha parecida nem só as vizinhas — o que faltou hoje foi "considerar todos os detalhes para que o Intelecto maior desse a resposta completa". Ela traz o que CADA detalhe do pedido precisa.
2. **As estantes (13 categorias › 205 grupos, feitas de fora):** ela pode mexer nelas — "se ela é a que organiza talvez seja uma boa ideia, teríamos que testar".
3. **O saber novo:** entra como no fluxograma da folha — depois de passar nos testes, a folha vai para a memória; É AÍ que a bibliotecária pega a informação nova e organiza, "podendo aumentar a ficha, ou arrumar, de acordo com o que precisa". O dono avisou: "precisa de análise porque você pode cometer erros graves aqui".
4. **O tempo:** ela é instantânea na conversa (o dono: "nem esquenta").
5. (As 8 fichas do dono sem endereço: sem resposta ainda — fico com "mostrar a ele antes".)
**Os erros graves possíveis no ponto 3 (lista do TRACO, a analisar um a um antes de qualquer código):** pendurar na ficha errada (uma ficha boa passa a responder errado com certeza) · aumentar a ficha muda a impressão dela no catálogo e ela passa a puxar outras frases · guardar duas vezes a mesma coisa · trocar o que é do dono ou de livro pelo que um motor escreveu (o risco do `estudo.entra`, §7) · não dar para desfazer. As 4 regras do juntar (§9.6) são as regras dela para guardar.

### 9.10 UM FLUXOGRAMA SÓ, E O CIRCUITO COMO DEVE FICAR (19/12 ~14:15; dono: "junte em um único fluxograma. E dali atualiza o circuito para como ele deve ficar. Sem coisa duplicada")
- `memoria/fluxograma.png` passou a ser O desenho da memória COM a bibliotecária: o caminho uma vez só; cada passo diz o que já existe (azul) e o que muda (ouro, com "hoje: …"); à esquerda a biblioteca; à direita os conflitos com o destino de cada um (resolvido por qual parte · ABERTO · não era defeito). Entraram dois achados de hoje: 11 (respondia o tema, não o pedido) e 12 (a conversa não chegava). O desenho de "como está hoje", de antes: o ramo `backup-2026-12-19-antes-juntar-fluxogramas`.
- O que estava repetido e saiu: o desenho só da bibliotecária (→ `work/obsoletos/bibliotecaria-fluxograma-ate-19-12/`) · no circuito, as DUAS caixas que diziam a mesma coisa ("o menor aponta" e "o catálogo aponta") viraram UMA (a bibliotecária · a memória) · as funções de desenhar em dois arquivos viraram uma só.
- No circuito (faixa de baixo): o maior ENTENDE → a bibliotecária traz → o maior MONTA → o juiz confere (a ficha · cobriu tudo) → faltou: sobe só isso → a junção faz uma fala; a escola aprova → ela guarda. Tracejado = a fazer.
- As 8 fichas sem endereço: o dono, "nem mexe nisso".
- CONTINUA SENDO DESENHO: nenhum código da conversa mudou.

### 9.11 A BIBLIOTECÁRIA DA STELLA — PARTE A MONTADA (19/12 ~16:00): o menor + o catálogo + o endereço numa peça só · NÃO TESTADO (o dono: "sem testes, nós vamos testar juntos")
- **Onde:** `memoria/bibliotecaria.py` (um arquivo, 249 linhas, feito dos trechos que já existiam — nenhuma função foi escrita de novo): ela LÊ a biblioteca (`da_memoria`, que morava em `escola/medir.py`) · o LEITOR dela (`cl` · `notas` · `carrega` · `cresce` · `guarda`, que eram "o Intelecto menor" em `cerebro/intelecto/modelo.py`) · ela ORGANIZA o índice (`contexto` · `gavetas` · `todas_gavetas` · `grava_gavetas` · `refaz_gavetas`, que moravam em `escola/treina.py`, no meio do treino) · ela TRAZ (`ligado` · `proximas` · `ultima`).
- **O que mudou de verdade (pouco, de propósito):** o índice passa a guardar a ESTANTE de cada ficha (`categoria`, `grupo`) junto do sentido — é gravado de novo uma vez, sem reler nenhuma ficha · o registro da conversa diz "a bibliotecária trouxe N" (era "o catálogo trouxe N"). O QUE ELA TRAZ É O MESMO de antes (as fichas mais próximas da frase).
- **Quem passou a chamar por ela:** `aprende.mesa` · `cerebro/ciclo._catalogo` (não importa mais a escola inteira para refazer o índice) · `maior.ultima` · `escola/treina.py`, `escola/lado.py`, `escola/medir.py` · `provas/prova_aprende.py` (os nomes; NÃO rodada).
- **O que sobrou do arquivo antigo:** as formas e os sentidos das palavras (só a colheita usa) → `cerebro/intelecto/formas.py` (era `modelo.py`). O nome "menor" saiu do código (ficou só nas frases do dono citadas).
- **Sobra conhecida, NÃO mexida:** a régua da dúvida (`regua.json`) — eu disse ao dono que sairia na parte A e NÃO tirei: ela passa pelo treino e pela entrega da escola, que não tenho como testar agora. Sai num passo próprio.
- **Onde está:** no ramo `bibliotecaria` (o `main` NÃO mudou; o Argus do dono é o de antes). Entra no `main` quando o dono disser que vamos testar. Conferência feita: só "os arquivos abrem" e "não sobrou chamada ao nome antigo" (leitura do código) — nenhum teste de comportamento.
- **Falta dela:** dar endereço ao que nasce do uso · guardar o saber novo (as 4 regras) · arrumar as estantes · e, junto com o Intelecto maior e o juiz, trazer por detalhe.

### 9.12 A BIBLIOTECÁRIA — O RESTO MONTADO E A MONTAGEM REANALISADA (19/12 ~17:30; dono: "Montar tudo, e depois… reanalise sua própria montagem para certificar que não tem função duplicada, remendo e está respeitando o fluxograma planejado") · NADA TESTADO
**O que foi montado (tudo em `memoria/bibliotecaria.py`, 375 linhas, seis partes):**
- **Ela GUARDA** (`vizinha` · `guarda_regra` · `guarda_frase` · `lugar`), chamada no ponto onde a folha entra (`estudo.entra`): pelas 4 regras. SOZINHA ela só decide o que não pede leitura (não há regra vizinha → entra separada). Havendo vizinha, quem diz se é o mesmo (1), outra ideia (2), a mesma com um detalhe (3, com a regra única) ou uma correção (4, e qual vale) é o PROFESSOR ao ler a folha (`estudo.leu(..., guarda={id: …})`); sem a decisão, volta para ele. A do dono e a de livro nunca são trocadas. NENHUM MOTOR JUNTA MAIS: saíram `estudo.parecida`, `estudo.JUNTA` e o motor da `escola/entrada.py` (`lembra`, `_pensa_estudo`).
- **Ela dá ESTANTE ao que nasce do uso** (`estante` · `arruma`): pelas vizinhas no índice, só se a maioria concorda (3 de 5 por jeito); nunca a do TRABALHO; nunca as capas dos livros nem ficha sem jeito de dizer. Roda depois de o índice ser refeito (`cerebro/ciclo._catalogo`). A ficha diz que foi ela (`estante_de`). `aprende.ficha` ganhou o `endereco` (não há função nova de escrever ficha).
- **Ela MOSTRA as estantes** (`estantes`): as grandes demais (> 120), as de uma ficha só, o que ficou sem lugar. Só mostra.
**A REANÁLISE (o que achei na minha própria montagem e corrigi antes de entregar):**
1. Eu tinha posto ela decidindo "diz o mesmo" por PALAVRAS PARECIDAS (80%). Erro grave: "troca em 7 dias" e "troca em 30 dias" têm as mesmas palavras — uma correção seria recusada como repetida. SAIU: havendo vizinha, é sempre o professor.
2. Eu tinha posto um palpite escondido para a regra 4 ("vale a que tem fonte"). SAIU: o professor diz qual vale.
3. A escola importava uma função de nome escondido (`_enc`) → virou `sentido`, com nome de verdade.
4. `guarda` (gravar o modelo) ao lado de "guardar o saber" → `grava_leitor`.
5. O índice não gravaria a estante nova de uma ficha (a condição só olhava jeitos) → corrigido.
6. A entrada da escola ficava com um motor que não servia mais a nada → tirado.
**O que NÃO está limpo, dito às claras:**
- `guarda_frase` está PRONTA E NÃO LIGADA de verdade: a escola só prova REGRA (conflito 9), então a frase nova nunca chega a `estudo.entra`. Fica esperando a prova da frase.
- A régua da dúvida (sobra do menor) continua.
- Duas provas antigas (`provas/prova_entrada.py`, `provas/prova_estudo.py`) ainda descrevem o juntar por motor: precisam ser refeitas para as 4 regras. NÃO mexi (não posso rodá-las: o dono não quer testes agora).
- `estantes()` mostra, não propõe a divisão (propor exige ler as fichas da estante: é do professor).
- Trazer por DETALHE não foi feito (combinado: com o Intelecto maior e o juiz).
**Contra o fluxograma:** "ela guarda (as 4 regras)" ✔ · "entra na biblioteca e no índice" ✔ · "ela arruma: dá endereço ao que nasce do uso; o dono vê antes de mexer em estante" ✔ · "o índice dela (um só)" ✔ · "ela traz por detalhe" ✗ (adiado) · "o juiz confere a resposta" ✗ (não é dela).
**Onde está:** o ramo `bibliotecaria`. O `main` não mudou.

### 9.13 A BIBLIOTECÁRIA NO AR — O TESTE COM O DONO NA MESA (19/12 11:53–12:02 do PC; commit 9cb7619c3 no `main`; cópia: `backup-2026-12-19-antes-bibliotecaria`)
- O dono disse "Sim"; o ramo entrou no `main`; o PC se atualizou sozinho (11:53) e religou sem erro no registro; o Argus voltou à mesa sozinho.
- **O índice foi gravado de novo com a estante:** `gavetas-pt.npz` com `categoria` e `grupo` — 4.610 fichas, 4.602 com estante.
- **O dono conversou 7 frases; todas respondidas.** O registro diz "a bibliotecária trouxe 28 em 0,06 s" (era "o catálogo trouxe"). 4 pela memória, 3 subiram (Haiku; o Groq sem cota). Nenhum erro no registro.
- **O comportamento é o de antes, como esperado** — inclusive o defeito conhecido: "me dizer algumas gírias que você conhece" → a ficha `robo-entende-girias` → "Senhor, se eu errar, me corrija." / "Senhor, fale do seu jeito." / "A gíria não me assusta." (ele entende — "quer saber quais gírias e abreviações ele conhece" — e escolhe uma frase pronta do tema). A que subiu respondeu: "conheço algumas, como rolê, saca, mano e treta".
- VISTO: ela liga, traz e o índice novo abre. NÃO visto ainda: ela dar estante a uma ficha nova (não nasceu nenhuma), ela guardar uma regra (a folha não rodou), as `estantes()`.

### 9.14 A MONTAGEM DE PALAVRAS — A OLHADA E A MONTAGEM DE VERDADE (19/12 ~12:10–19:00) · a montagem NÃO TESTADA (o dono testa junto, na mesa)
O dono: "por que você não pega algo que tá na própria memória?" — a montagem de palavras que ele quer é com as palavras que a MEMÓRIA tem, não com o que o modelo traz de fábrica.
**O que a memória já tinha e ninguém levava à mesa:** o dicionário de gírias e abreviações (90 entradas: kd = cadê, vc = você, blz = beleza…; `cerebro/intelecto/lingua.json`), usado só para ENTENDER a frase. O dono perguntou 5 vezes "o que significa kd vc?" com a resposta a dois passos.
**A olhada (12:11 do PC, `work/esbocos/bibliotecaria/ve_palavras.py`, só leitura):** com as palavras do dicionário na mesa —
| a frase | o livro de hoje (01) | o livro de palavras |
|---|---|---|
| "O que significa kd vc?" | "kd = cadê \| vc = você" (copiou a peça) | **"kd significa cadê e vc significa você."** |
| "Poderia me dizer algumas gírias e abreviações que você conhece?" | as peças coladas + a lista crua | **"Sim. O senhor fala, eu acompanho. Por exemplo, vc significa você, e qto significa quanto."** |
Não inventou nada: toda a informação veio da mesa; as palavras de ligação são dele.
**A montagem de verdade (no ramo `montagem`; o que foi mexido, tudo ligando o que já existia):**
1. **A Fonte** ganhou a consulta `girias` (`cerebro/fonte/ferramentas._girias`; "o novo entra dentro": um saber → uma consulta), lendo o dicionário por `intelecto.girias()` (o leitor com nome do mesmo dicionário de `inteira`/`por_extenso`).
2. **A ficha diz qual saber a completa**, pelo campo que já existia (`resolve`, a marca do professor na colheita): 3 fichas de gírias DO DONO marcadas (`robo-entende-girias` pt · `reclamar-que-nao-entende-giria` pt e es). Vão à memória sozinhas pelo ciclo (o motivo "colheita").
3. **A bibliotecária TRAZ esse saber** (`bibliotecaria.sabe`: `aprende.resolve_de` → `ferramentas.viva`, que passou a aceitar a frase na busca) para a mesa do Intelecto maior.
4. **O Intelecto maior monta com mais de um bloco na mesa** (`maior.monta(..., mais=)`; `aprende._intelecto_monta` entrega o que ela trouxe).
5. **A aula 02** (`escola/intelecto/base/montar-frase/02-a-fala-com-palavras.json`): a informação vem da memória e da conversa, as palavras são dele. VALE PARA TODA resposta da memória, não só gírias. **Voltar ao método de frases = tirar este arquivo.**
**O que NÃO muda:** a leitura (a ficha escolhida, o juiz), a bibliotecária trazendo as 14 fichas, a conversa (ele ainda recebe só a última frase).
**O que eu não vi:** nada disto rodou de verdade na conversa. O nome do bloco na mesa ("saber-da-memoria-sobre-girias") é diferente do que usei na olhada. "Kd vc" sozinho ainda é lido como "mensagem pela metade" (a leitura não mudou).

### 9.15 A MONTAGEM DE PALAVRAS NO AR — O TESTE COM O DONO NA MESA (19/12 12:51–12:57 do PC; commit 4b6ca2fd0 no `main`; cópia: `backup-2026-12-19-antes-montagem-de-palavras`) · o dono: "Estou emocionado, resultados MARAVILHOSOS"
- O PC se atualizou sozinho e religou sem erro; o ciclo levou as 3 fichas de gírias à memória com o saber apontado (`resolve → girias`).
- 4 frases do dono, lidas no registro:
  1. "Argus, o que significa kd vc?" → a leitura escolheu `palavra-dificil` (o juiz 0,61), que NÃO aponta para o dicionário → a memória disse "Pois não, senhor. Em palavras simples, quer dizer o seguinte." (prometeu e não disse). FALHOU aqui: a ficha escolhida foi outra.
  2. "O seguinte que?" → subiu (Haiku): "Faltou a frase, senhor, eu parei antes de dizer. Kd quer dizer cadê, e vc quer dizer você."
  3. **"poderia me dizer algumas gírias e abreviações que você conhece?" → a MEMÓRIA, sem motor** (`robo-entende-girias`, o juiz 0,84; montou em 2,2 s): **"Senhor, fale do seu jeito. Aqui estão algumas abreviações que eu conheço: vc = você, vcs = vocês, ce = você, q = que, pq = porque, ta = está, to = estou, tava = estava…"** — a informação veio do dicionário da memória; a frase de ligação é dele. De manhã, a mesma pergunta dava "A gíria não me assusta."
  4. "E que tal algumas gírias populares?" → subiu (Haiku), que separou o que é da casa do que ele sabe por conta própria.
- O que ficou imperfeito, visto: a 1 (outra ficha, sem o saber) · na 3 sobrou uma frase pronta que não cabia ("Senhor, fale do seu jeito.") e a lista saiu no formato cru ("vc = você") em vez de "vc significa você".
- VISTO de verdade: a bibliotecária levando o saber à mesa e o Intelecto maior montando com as palavras da memória. Nenhum erro no registro. Nada inventado.

### 9.16 APROVADO E O CIRCUITO ATUALIZADO (19/12 ~19:35)
- O dono: "Sim, aprovado" (a bibliotecária + a montagem de palavras; o livro de palavras fica ligado). Na lista viva (`docs/FALTA-APROVAR-15-11.md`) e na Fila.
- O que ele decidiu sobre o resto: **trazer por detalhe — "devíamos testar mais antes"** (nesta conversa não faltou detalhe; só construir em cima de um caso real) · **o juiz** — na conversa ele JÁ é a dúvida do Intelecto maior na hora de escolher a ficha; conferir a fala fica para os testes mostrarem se faz falta.
- O circuito (`work/esbocos/sessoes-potenciadas/circuito.png`) mostra o que está NO AR: o maior lê → o juiz confere → monta com palavras (a aula 02); a bibliotecária (cheia) traz as fichas e o saber; a Fonte tem as gírias. Saiu do desenho o que ficou para depois dos testes. Tracejado: ela guardar o que a escola aprova.
- Arestas vistas e NÃO mexidas: "o que significa kd vc?" lido como `palavra-dificil` (ficha sem o saber) · uma frase pronta que sobra na fala · a lista de gírias no formato cru.

### 9.17 A FICHA DO ROBÔ — AS REGRAS NA FICHA, AS PALAVRAS NA MEMÓRIA (19/12 noite) · parte A MONTADA no ramo `ficha-do-robo` · NADA TESTADO
- **O caso (13:11 do PC):** "Que tal testarmos suas ferramentas?" → o Argus: "Sou o marketing, senhor…". A ficha lida (`o-que-o-robo-faz`, de todos) só tinha falas do Semp, do Titan e da Laulinet; ele montou com o que a memória deu, sem inventar. O desenho do caso: `work/esbocos/bibliotecaria/fichas-misturadas.png`.
- **O que se viu no código (só leitura):** a montagem não sabia quem fala — nem o nome do robô chegava a ela; a ficha de personalidade (`robos/<robô>/identidade/PERSONALIDADE-*.md`, aprovada pelo dono; a Elia não tem) só ia ao motor que pensa. Livro de ofício só o Argus tem (20 linhas, todas de como trabalhar).
- **A ideia do dono:** "a memória tem as palavras… A ficha fica com as regras dos robôs" · a ficha diz quem é o robô, o que ele faz, quais ferramentas pode usar e a personalidade · "a bibliotecária pega essas fichas, o intelecto sabe qual a ficha do robô, e monta as palavras de acordo com o que a ficha diz" · "só o Argus, porque é o único robô que temos agora". O desenho: `work/esbocos/bibliotecaria/ficha-do-robo.png`.
- **O plano maior, dito por ele e NÃO construído:** quem atende é a memória; o motor só traz a informação e ensina (o que falta vai à folha; aos 100 o professor ensina pela escola); com o PC desligado, o motor fala sozinho por crédito de API (gasto: só com a autorização dele) e isso alimenta a memória.
- **A parte A, montada (5 mudanças, nenhuma função repetida):**
  1. A ficha do Argus ORGANIZADA: nenhuma palavra mudou, só o lugar (conferido linha a linha: 59 de antes, as 59 lá). "## Para falar" (quem ele é · o que ele faz · a personalidade: 701 letras) · "## Freios do motor" (a base, como fala, o que nunca faz, com os colegas) · o resto igual.
  2. `personalidade.para_falar(nome)`: o mesmo lugar de sempre entrega só a parte de falar. `personalidade.jeito(nome)`: o motor recebe o mesmo conteúdo de antes.
  3. `bibliotecaria.quem_responde(robo)`: ela leva essa parte à mesa em toda fala ('' = o robô não tem a parte: monta como antes — hoje os outros quatro).
  4. `maior.monta(…, quem=)`: a mesa ganha "QUEM FALA:" antes da conversa; o registro diz "com a ficha de quem fala".
  5. A aula 03 de montar (`03-quem-fala.json`): a 02 com DUAS frases trocadas — "Você é o robô" aponta para QUEM FALA; a regra 3 diz que quem ele é e o que faz só vêm de lá, e a fala em que outro se apresenta fica de fora. Voltar = tirar o arquivo.
- **O que NÃO entrou:** a parte das ferramentas (a lista da Fonte, `ferramentas.lista()`, tem 2.184 letras e foi escrita para o motor chamar ferramenta: falta decidir a forma curta) · o motor só trazer a informação (o caminho 2 continua como estava) · as fichas dos outros robôs.
- **O que NÃO sei:** se o Intelecto, sabendo quem é, deixa de fora as falas de tarefa dos outros; se o tom se mantém com 701 letras; o tempo a mais por fala. Nenhuma prova foi rodada (ordem do dono); só conferi que os arquivos abrem e o que a função entrega.

### 9.18 A FICHA DO ROBÔ, PARTE B — ELA TRAZ A FICHA COMPLETA; O INTELECTO DETERMINA A FERRAMENTA (19/12 noite) · MONTADA no ramo `ficha-do-robo` · NADA TESTADO
- **O que o dono decidiu:** "A bibliotecária traz a ficha completinha. Ela é instantânea. Quem determina qual ferramenta usar é o intelecto maior." · ele só pega o que precisa, não lê tudo (a caixa de ferramentas e o martelo foram a analogia dele para passar a ideia; não são nomes de nada). O desenho: `work/esbocos/bibliotecaria/ficha-do-robo.png`.
- **A análise (lido em `maior.usa`):** o pedido ao modelo é o livro da aula + a mesa (a conversa e as peças), com a escrita travada no formulário. Ter a ficha completa na mesa não é um passo a mais: ele lê a mesa numa leitura só e usa dela o que a frase pede — é o "pegar só o que precisa". Não precisa de máquina nova para escolher a parte; o que faltava era ele DIZER a ferramenta. O tempo a mais de ler ~2.900 letras de ficha NÃO foi medido.
- **O que foi montado (sem função repetida; cada coisa no lugar que já existia):**
  1. `bibliotecaria.quem_responde(robo)` leva a ficha COMPLETA: a parte de falar + "Quais ferramentas pode usar", que não é escrita na ficha — vem da Fonte, `ferramentas.lista` (a mesma lista de sempre, agora podendo vir uma por linha).
  2. O formulário da aula 03 ganhou UM campo, "ferramenta": o Intelecto escreve o nome da que a frase pede, ou nada.
  (os itens 2, 3 e 4 saíram em 26/12: quem diz a ferramenta é a LEITURA, antes da fala — §9.47)
  3. `maior.monta(…, traz=)`: se ele nomeou uma ferramenta que ainda não está na mesa, a bibliotecária busca o saber dela e ele monta de novo com ele, uma vez só. O registro diz "ele pediu a ferramenta X".
  4. `bibliotecaria.sabe(…, nome=)`: a MESMA função que já trazia o saber apontado pela ficha da situação traz o da ferramenta que ele determinou. A que FAZ (tocar, conferir) e a que é da sessão continuam fora: só o que se consulta vai à mesa.
- **O caso real que isto alcança:** "o que significa kd vc?" foi lido hoje como `palavra-dificil`, ficha sem o saber, e saiu "quer dizer o seguinte." sem dizer nada. Agora ele pode pedir "girias" sozinho, sem a ficha precisar apontar.
- **O que NÃO sei:** se ele nomeia a ferramenta certa (o campo é texto livre; nome que não existe = nada a buscar); o tempo das duas leituras quando ele pede uma; se a lista das 16, escrita para o motor, o confunde. Continua fora: o motor só trazer a informação; as fichas dos outros robôs.

### 9.19 A FICHA DO ROBÔ NO AR — O 1º TESTE NA MESA, E A FICHA TAMBÉM NA LEITURA (19/12, 14:23–14:40 do PC)
- **No `main` desde 14:23** (commit 005a99f9b; cópia: `backup-2026-12-19-antes-ficha-do-robo`). Um commit meu de status logo depois religou a ponte no meio de uma resposta: a frase das 14:24 se perdeu e o app ficou em "pensando…" (a ponte, ao religar, não retoma nem fecha a conversa em curso — ligação solta que já existia; NÃO consertada). Lição: nada ao `main` enquanto o dono testa.
- **Onde se lê o teste com a mesa aberta:** `central/sala/pacote.jsonl` do PC (o `ponte.log` para quando a sala abre).
- **O que se viu (7 frases):** a memória respondeu 2 — "Tudo tranquilo?… esquilo… nave?" (`como-o-robo-esta`, o juiz 0,90, "montou (resposta, com a ficha de quem fala) em 1,8 s") e "poderia me mostrar uma foto?" (lida como `pedir-um-exemplo`, o juiz 0,55, montou em 1,5 s — LEU ERRADO e a montagem não subiu). As outras 5 subiram ANTES da montagem (ele duvidou ao ler) e o Haiku respondeu; "conferir a tela de ajustes": o Haiku usou `confere_tela`. A ficha completa na mesa custou cerca de meio segundo (de manhã, 1,2 s por montagem). Ele ainda NÃO foi visto determinando uma ferramenta.
- **O dono:** "ele devia saber das próprias ferramentas sem usar o Haiku" — e a causa era minha: o fluxograma põe a ficha na mesa ANTES de ele ler, e eu só a entregava à montagem.
- **A ficha na leitura (montado depois do teste):** `maior.na_mesa` é o começo da mesa para a leitura e para a montagem (um lugar só); `maior.gaveta(…, quem_fala=)` recebe a ficha que a bibliotecária traz (`aprende._do_intelecto`); a aula 02 da leitura (`situacao/02-quem-fala-na-leitura.json`) é a 01 com UMA frase a mais dizendo o que é QUEM FALA. O formulário da leitura NÃO muda (o juiz olha o fim da resposta); determinar a ferramenta continua na montagem.
- **O JUIZ:** foi ensinado pela escola com a aula 01 e SEM a ficha na mesa; as notas dele podem mudar. O dono: "não tem risco, porque dali podemos treinar pro juiz se adaptar". Para ele se adaptar falta a ESCOLA ler as lições do mesmo jeito (`escola/juiz.py le`: pôr `maior.na_mesa` na frente da pergunta e reler tudo — os estados guardados são de leituras sem a ficha). NÃO feito. A olhada `work/esbocos/bibliotecaria/mede_leitura_com_ficha.py` (só leitura) mostra, nas últimas frases do dono, a escolha e a nota do juiz como era × como ficou.

### 9.20 O INTELECTO, UM SÓ — APROVADO (19/12 noite; dono: "Aprovado, atualiza o circuito, e dali implemente")
- **O teste que levou a isto (14:58–15:02 do PC, com a ficha na leitura):** "Quais são suas ferramentas?" → o Intelecto leu certo (`o-que-o-robo-faz`, certeza 1,00) e o juiz barrou (0,36) · "Quais ferramentas você consegue usar agora?…" → leu certo (`dono-pergunta-o-que-o-argus-pode-fazer`, certeza 1,00; o Haiku confirmou a ficha) e o juiz barrou (0,14) · "Me diz o que significa kd vc?" → a MEMÓRIA respondeu; ao montar, ele pediu a ferramenta `girias` sozinho ("Kd = cadê. vc = você.", seco, sem o tom) · "Poderia me mostrar uma foto?" → ele mesmo disse "nenhuma das 14 bate" e subiu (de manhã, sem a ficha, tinha forçado `pedir-um-exemplo`).
- **O que o dono viu:** o Intelecto aprendeu sem aula (bastou a ficha na mesa); o juiz, peça à parte ensinada pela escola, ficou para trás. "O juiz está sendo tratado como algo separado."
- **A ideia dele:** a dúvida é a CONSCIÊNCIA do próprio Intelecto — "a capacidade de duvidar do próprio fundamento, verificar os fatos primeiro antes do próprio achismo"; sendo um só, "o juiz aprende junto com o intelecto". E o reajuste sem escola: ele aprende com o USO (cada leitura guarda o que ele pensou; a verdade chega depois — o motor diz a ficha, o dono julga, ninguém reclamou).
- **O desenho aprovado:** `work/esbocos/juiz-por-dentro/intelecto-um-so.png`. O circuito diz INTELECTO · lê → INTELECTO · confere → INTELECTO · monta (o "confere" tracejado: a fazer).
- **Um fato para a régua:** o juiz à parte nasceu em 18/12 porque, na prova das 300 (SEM a ficha na mesa), a certeza sozinha pegava 17 de 28 fichas forçadas e ele 21. Hoje, antes da ficha na leitura, duas escolhas erradas vieram com certeza 0,66 e 0,71; depois dela, as certas com 1,00. A régua da certeza NÃO foi escolhida: medir antes.
- **A PARTE 1, MONTADA (ramo `intelecto-um-so`; NÃO testada):** `juiz.lembra` — cada leitura da conversa grava UMA linha em `leituras.jsonl`, no cérebro do PC, ao lado do `juiz.json`: a frase, a mesa, a escolhida, o "bate", a certeza e o que ele pesou, se a ficha estava na mesa e o estado de dentro. Chamado num lugar só (`maior._entende`, a leitura de verdade: a frase repetida não grava duas vezes). Não muda nenhuma decisão. A nota e a verdade NÃO são gravadas de novo: a nota sai do estado; a verdade já mora no caso da conversa e na aula do motor. Cresce sem teto por enquanto (o reajuste da parte 3 é quem deve consumir e aparar).
- **As partes (uma de cada vez, testando junto):** 1 cada leitura guarda o que ele pensou · 2 a dúvida decidida por ele · 3 ele se reajusta sozinho com o uso, com a trava que já existe · 4 o nome "juiz" sai do código, do registro e dos documentos (limpeza: com cópia de segurança e a palavra do dono).

### 9.21 A PARTE 1 NO AR E A OLHADA DA RÉGUA (19/12, 15:25–15:28 do PC; commit 2fa018fd5 no `main`)
- **A parte 1** (cada leitura guarda o que ele pensou) está no `main`; o PC religou sem erro. NÃO vi ainda uma linha gravada em `leituras.jsonl`.
- **A olhada** (`work/esbocos/bibliotecaria/mede_leitura_com_ficha.py`, só leitura; o resultado: `central/resultados/traco-regua-1797704764.log` no PC): as 28 últimas frases do dono relidas com a ficha na mesa. 27 lidas (1 sem candidata); em 25 ele disse "bate".
  - Iguais à ficha que a conversa guardou (14): certezas 0,61 · 0,69 · 0,81 · 0,88 · 0,88 · 0,92 · 0,99 · 0,99 · 1,00 ×6.
  - Outra ficha (4): 0,06 · 0,94 · 0,99 · 0,99. Sem ficha no caso (7): 0,45 · 0,72 · 0,80 · 0,81 · 1,00 ×3. "Não bate": 2.
- **O que isto diz (com cuidado: a "ficha do caso" não é a verdade — quando a memória respondeu, ela é a escolha dele mesmo):** a certeza NÃO separa o certo do errado. "Interessante, poderia me mostrar uma foto?" continua lida como `pedir-um-exemplo`, com certeza 0,88 (sem o "Interessante" ele diz "não bate"); "Vou te fazer mais algumas perguntas…" → `perguntar-se-quero-mais` com 0,72 (o Haiku tinha dito "nenhuma"); as duas das gírias foram para "o vocabulário do dono" com 0,99. E há certas com 0,61 e 0,69. Nenhuma régua só de certeza serve: a fraqueza diminuiu num caso, não sumiu.
- **O juiz de antes, com a ficha na mesa, piorou:** barra 5 leituras que parecem certas (0,41 "kd vc" · 0,40 · 0,36 · 0,14 · 0,14) e deixa passar a da foto (0,70) e "vou analizar" (0,44).
- **Consequência para as partes:** a parte 2 (a dúvida decidida por ele) NÃO pode ser só a certeza; o que distingue é o que ele pensa por dentro, e esse sentido precisa aprender a mesa de hoje — é a parte 3 (reajustar com o uso), que passa à frente. A verdade confiável é o veredito do dono; a do motor vem em seguida; "a memória respondeu e ninguém reclamou" é fraca.

### 9.22 A ESCOLA LÊ COMO A CONVERSA (19/12 noite; ramo `intelecto-um-so`; NÃO testado)
- A olhada de §9.21 foi SIMULAÇÃO (as frases relidas fora da conversa, com a memória já mudada por 31 aulas): vale como indício, não como prova. O dono não quer testes simulados; o que conta é a mesa.
- `escola/juiz.py`: a escola passa a ler as lições e a prova guardada com a MESMA mesa da conversa (`_mesa`: a ficha do robô na frente, `maior.na_mesa` + `bibliotecaria.quem_responde`). O que foi lido com outra mesa ou outro livro não serve: a marca da mesa vai no nome do arquivo do que se leu (`estado-memoria-<marca>.pt`; o de antes fica onde está, nada é apagado) e na prova em que ele é medido (a nota do juiz de antes, tirada sem a ficha, não se compara).
- Falta (as partes 2–4 de §9.20): os casos do USO entrarem como lições (as leituras de `leituras.jsonl` com a verdade do caso); o reajuste rodar sozinho no ciclo; o nome "juiz" sair.

### 9.23 O JUIZ E O INTELECTO JUNTOS NO CÓDIGO (19/12 noite; o dono pediu três vezes: "já é a terceira que eu tô pedindo para juntar o intelecto e o juiz")
- **O que mudou (só a estrutura e os nomes; nenhuma decisão muda):** `cerebro/intelecto/juiz.py` SAIU. As seis funções dele moram em `cerebro/intelecto/maior.py`, com o nome do que são — a dúvida do próprio Intelecto: `duvida_arquivo` · `duvida_entrada` · `duvida_entrega` · `duvida_entregue` · `duvida_lembra` · `duvida_nota` (6 antes, 6 depois). O registro da conversa diz "o Intelecto leu … (por dentro: 0,90)" e "o Intelecto ficou em DÚVIDA: … por dentro deu 0,36" — não há mais "o juiz" nem "o maior" nessas linhas. A escola dele é `escola/duvida.py` (era `escola/juiz.py`; o quadro da Central: "O Intelecto: o que ele pensa em cada pergunta"). Cópia de antes: `backup-2026-12-19-antes-juntar-o-juiz`.
- **O que ficou com o nome antigo, de propósito:** no PC, o arquivo `cerebro/maior/juiz.json` (o que a escola entregou em 18/12) e a pasta `escola/intelecto/juiz/` — trocar é mexer no PC do dono: só com a palavra dele. Nos documentos e nos comentários, as falas do dono com a palavra "juiz" ficam como ele disse. O esboço antigo `work/esbocos/quais-fichas-servem/aula_02.py` (18/12) ainda chama os nomes de antes e não roda sem ajuste.
- **ERRO MEU, DESFEITO:** a mudança de §9.22 (a escola pondo a ficha do ARGUS na frente de todas as lições) estava errada — as lições são perguntas de cliente para a Lulinet; com a ficha do Argus na frente ele acertou 393 de 1.299 (30%) na leitura que o dono viu na Central. A rodada foi parada (16:46 do PC, 1.300 de 2.300; nada entregue, nada apagado) e `escola/duvida.py` voltou a ler como antes. A regra certa (a ficha na frente tem de ser a do robô DAQUELA pergunta) fica para quando a escola tiver lições do Argus.
- **O item "reajuste sozinho com o PC parado" SAIU do plano:** era um segundo caminho ao lado da escola (o dono: "isso não é um remendo inventado? A gente não combinou… como a escola funciona?"). O combinado vale: o novo espera na FOLHA, aos 100 o professor ensina pela ESCOLA, a escola prova antes de entrar. Os casos do uso (as leituras guardadas + a verdade) entram por aí; sendo um só, a mesma aula ensina a dúvida dele.
- **NÃO testado:** nada rodou na conversa depois da junção. Conferi que os arquivos abrem e, com valores inventados, que as funções mudadas respondem igual. A prova `provas/prova_aprende.py` foi posta de acordo no texto e NÃO foi rodada (ordem do dono).
- **O que continua igual e incomoda:** a nota de dentro que está no PC foi ensinada sem a ficha na mesa; perguntas sobre o próprio Argus podem continuar subindo mesmo lidas certo.

### 9.24 A DÚVIDA É DELE — A NOTA TREINADA À PARTE SAIU (19/12 noite; o dono: "as capacidades do Juiz tem que estar no intelecto mesmo, não trate ele como duas entidades, é apenas intelecto, junta sem medo, confia em mim")
- **O teste que mostrou que §9.23 não bastava (16:52–16:53 do PC, depois da junção de nomes):** "Argus, tá bem?" → a memória (`perguntar-como-vai`, por dentro 0,86) · "Muito bem, vou te fazer mais algumas perguntas…" → ele escolheu `pedir-para-perguntar` com certeza 0,96, a nota deu 0,25 e subiu (o Haiku confirmou a ficha DELE) · "Quais são suas ferramentas?" → `o-que-o-robo-faz`, certeza 1,00, a nota 0,36, subiu. Eu tinha mudado o lugar e o nome ("a nota de dentro"); quem decidia continuava a ser a mesma conta ensinada à parte. O dono: "Foi o que imaginei".
- **O que mudou agora (a decisão):** `maior.gaveta` não consulta mais nota nenhuma de fora. Quem julga é ele, com o que o formulário da leitura já pede: confere o pedido contra a ficha ("bate: sim / não") e a certeza do número é dele — abaixo de `maior.DUVIDA` = 0,5 (ele pesou mais outra saída do que a que escreveu) é DÚVIDA: sobe, e as fichas vão ao Estuda como antes (`hesitou`). 0,5 não é régua afinada: é a metade.
- **O que saiu (guardado, não apagado: `work/obsoletos/juiz-a-parte-ate-19-12`):** as 4 funções da nota à parte (`duvida_entrada` · `duvida_entrega` · `duvida_entregue` · `duvida_nota`), a escola dela (`escola/duvida.py`, 162 linhas) e as 3 olhadas que a usavam (entre elas a simulação da régua). Ficou `maior.lembra` (cada leitura guarda o que ele pensou, com o estado de dentro). Cópia de antes: `backup-2026-12-19-antes-a-duvida-e-dele`. No PC nada foi tocado: `cerebro/maior/juiz.json` continua lá, só não é mais lido.
- **O risco que o dono assumiu ("confia em mim"):** a simulação de §9.21 (indício, não prova) sugeria que a certeza dele também erra — "Interessante, poderia me mostrar uma foto?" lida como `pedir-um-exemplo` com 0,88. Com a decisão dele, respostas erradas seguras podem sair; quem as corrige é o veredito do dono e a escola. Voltar: o ramo de cópia.
- **NÃO testado:** nada rodou na conversa. Conferi que os arquivos abrem e, com leituras inventadas, que a decisão sai como descrito (seguro → responde; abaixo da metade → dúvida; "não bate" → nenhuma). A prova `provas/prova_aprende.py` foi reescrita nesse bloco e NÃO foi rodada.
- **Sobra anotada:** a leitura ainda pede o estado de dentro ao programa (cerca de 0,7 s por leitura) só para guardá-lo; se as aulas do uso não o usarem, sai.

### 9.47 · O que fazer com a fala, dito na 1ª leitura, em TODOS os robôs (dono 26/12 00:37: "TRABALHE com o que já existe, e não crie funções repetidas"; work/esbocos/o-que-fazer)
O defeito, o mesmo em todos os casos: a leitura entendia certo e a ação se perdia depois. "Quero as aulas em português" era lido certo, a ficha escolhida era a geral ("voltar ao português"), sem ferramenta marcada, e saía
"Entendido": quem perguntava "que ferramenta falta?" era a MONTAGEM, já com uma frase bonita na mesa, e a Elia andava num caminho só dela, que dependia do nome da ficha.
- **Uma leitura, duas respostas**: o que ele quis dizer e O QUE FAZER (situacao/06, capítulo 4), com três saídas: **uma ferramenta** de quem responde (a lista vem da Fonte e muda sozinha: `ferramentas.saidas`; a Elia tem as dela, a Bíblia
  e a aula aberta: `biblia.ferramentas`) · **conversar** (basta falar, e a memória tem as palavras) · **outra coisa** (nenhuma faz: sobe à cabeça, nunca "entendido"). As consequências são do código (`ferramentas.conclui`): ideia não roda
  ferramenta; criar não é com ferramenta que só olha, nem mexer com a que só consulta ("Guarda sim" não é procurar na memória); pergunta que uma ficha já responde é conversa.
- **Um lugar para cumprir** (`aprende.resolve_de`): a RECEITA que o dono aprovou vale sempre · a ferramenta dita vale, com ou sem ficha · a marca da ficha é só a dica, e vale sozinha quando ele não leu (a nuvem).
  A que FAZ roda antes de qualquer fala (`reserva_da_fala._segue_a_memoria`); a da SESSÃO sobe à cabeça com o comando dela; a que só CONSULTA põe o que trouxe na mesa (`bibliotecaria.para_montar`), e a que nada trouxe sobe.
- **A montagem só fala** (montar-frase/12): escreve a resposta com o que está na mesa, e a fala que promete não sai. Saíram a 2ª montagem, a pergunta "a fala resolve?" (a aula a-fala-resolve) e o caminho só da Elia.
- **Só confirma o que está na mesa** (dono 26/12 02:05, "ISSO é grave": a memória disse "Correto, senhor…" a "ou seja, é assim?", sem ninguém ter visto; `montar-frase/12`, o capítulo com esse nome): ela copia o
  pedaço da mesa que responde (`a_mesa_diz`) antes de decidir se serve; diz a mesma coisa → confirma; diz outra → corrige; não diz → sobe. O que a RECEITA leu também passa por aí: não responde a esta fala → sobe
  (`reserva_da_fala._monta_a_receita`), em vez de sair o número cru no lugar da resposta. A que fez alguma coisa conta o que fez, sempre.
- **As mãos tiram a foto que a frase pede** (`ferramentas._maos`): iam à tela, e a foto ficava para a sessão.
- **A língua**: cada palavra pesa pelo que a memória mostra (`intelecto.lingua`; eram duas listas à mão, e "algo" era só espanhol); a fala que não diz língua nenhuma ("ok", "Romanos 3:31") segue a última dele que disse. As fichas "X em
  português (espanhol)" e "X em espanhol (português)" tinham a mesma chave e viravam uma só: o endereço da ficha entra inteiro na chave (`intelecto.chave`).
- **A resposta à pergunta da aula da Elia, na mesma leitura** (dono 25/12 20:43: "o intelecto da Stella já ENTENDE"): com a aula aberta, ele escreve em poucas palavras o que o dono respondeu e o compara com a
  resposta que a aula já traz (`biblia.leitura`: certa · só um pedaço · outra · pediu ajuda · não respondeu). O que ele anotou tem consequência no mesmo lugar das outras (`ferramentas.conclui`, por `biblia.ouviu`): sai a
  resposta da aula, como está escrita, ou a pergunta de outro jeito. A pergunta que só está na página entra na conversa como a última fala dela (`biblia.aula`: 'na_pagina'; `bibliotecaria.fio`). Quem lia a resposta era
  uma conta de palavras (`_acertou`): saiu. Só a pergunta que não tem resposta certa ("que dom o senhor vê em si?") vai à cabeça.
- **A situação diz o que é, e não quem a colheu** (26/12): "cliente está cansado", "preguntar si Argus tiene miedo" faziam um robô recusar a ficha que era de todos; 296 descrições de todos os robôs foram reescritas
  (`escola/intelecto/folha/2026-12-26b`).
- **Medido no PC antes de entrar** (hoje × novo, o Intelecto de verdade): work/esbocos/o-que-fazer/LEIA.md. O que saiu está em work/obsoletos/o-que-fazer-26-12.

### 9.48 · A memória não perde o que entrou (26/12, achado ao pôr as fichas da Elia; provas/prova_cerebro_nuvem.py, 4c)
- **Dois gravando ao mesmo tempo:** a escola pôs quatro fichas da Elia, e a ponte, que acabava de religar, gravou o caderno inteiro com o que tinha lido antes: as quatro sumiram. A guarda já sabia gravar "pela vez" desde 18/12
  (`guarda.muda`: se outro mexeu, lê de novo e refaz), mas quase tudo no aprendizado ainda gravava por cima. Agora há um jeito só de gravar as fichas, as lições e a fila do estudo: pela vez
  (`aprende._muda`, `aprende._muda_fichas`, `estudo.muda`). Saíram `aprende._grava` e `estudo.grava`; a ficha nova nasce num lugar só (`aprende._nasce`).
- **A ficha mudada no lugar não chegava à nuvem:** a guarda comparava a página nova com a lida, e quem muda uma ficha muda a lida junto; "igual", e não mandava. Agora ela compara pela conta de quando leu.
- **O que grava não entra na espera da resposta:** o elogio ensina depois de o robô responder, ao caso que era o último antes dele (`caminho_da_fala.o_elogio_ensina`); a reclamação continua antes, porque o que ela desfaz não pode voltar já
  nesta resposta. A conta de uso das lições vai ao caderno depois da conversa (`ciclo.conversa_guardada`; antes, a cada 10 minutos uma resposta esperava por ela), e só conta lição: a resposta colhida ninguém olhava.
- **O que já tinha sumido voltou:** comparadas as 49 cópias da memória desde 24/12, a fila e as respostas sem ficha, faltavam 19 situações da Lulinet (passaram na prova em 24/12 16:45 e a leva inteira se perdeu) e dez jeitos
  de pedir uma leitura à Elia. Estão de volta, e a nuvem ficou igual ao PC (31, 107 e 31 páginas).
- **Discordar não é responder à aula (26/12):** com a pergunta da Elia no ar, "não concordo com isso" e "eu me sinto como esse filho" recebiam "a resposta da aula é esta, guardei no caderno". O Intelecto tinha lido certo ("o dono
  discorda", "comentou"), e o programa só olhava o campo da resposta. Agora uma resposta que não é a certa só vale se, na mesma leitura, ele disse que o dono respondeu (`biblia.ouviu`). Trocar a pergunta do formulário foi
  tentado e recusado: piorou duas respostas e não consertou nenhuma. As provas da fonte dela: `provas/prova_elia.py`.
- **As provas** prova_estudo e prova_entrada estavam paradas desde 19/12 (chamavam o que tinha saído): voltaram a rodar, 74 de 74 e 18 de 18.

## 6. O que NÃO sei / não conferi
- Quantas das 97.790 respostas já foram usadas alguma vez: o contador diz 9 (52 usos) — desconfio do contador (a fala montada pelo maior
  pode não contar); as regras contam 1.426 usos (vão em quase toda pergunta ao motor).
- Quais fichas a Memória escolheu ERRADO sem ninguém reclamar (sem veredito, não há como saber pelos casos).
- Como a memória se comporta para o CLIENTE (hoje só a conversa do dono passa pelo Intelecto).
- O que o motor faz de fato com as regras que recebe (se as segue).

### 9.25 · O estudo da folha (19/12 noite)
A folha (`estudo.folha`) → a limpeza (`estudo.limpa`: o repetido sai) → encheu 100 (`estudo.CHEIA`; o motivo 'folha' de `cerebro/ciclo`) ou o dono
tocou (o pedido `controle` da ponte) → o estado vira 'estudando' (`central/estuda.folha`, um lugar só) → o plantão liga o professor
(`estuda.estuda_a_folha` → `escola/professor.py`, programa ao lado) → ele lê de uma vez e marca (`estudo.leu`) → a escola prova e põe na memória
(`escola/entrada.entrada`). Pausar = para entre um passo e o outro; cancelar = para e a leitura que não entrou volta (`estudo.desle`). As
orientações do dono: `professor.orientacoes` (stellaAprendizado/orientacoes — ninguém escreve ainda). Nunca rodado.

### 9.26 · O fio da conversa na mesa do Intelecto (19/12 noite)
Dono: "é só ele pegar a conversa, não tem mistério" · "quero que ele aprenda a pegar o fio da conversa primeiro" (o caso: "Me explica o que é caixa
no fim do mês?" → a ficha das contas; "Conta?" → um trecho cru do mapa). Até aqui a leitura e a montagem recebiam SÓ a última frase. Agora a
bibliotecária traz as falas de antes (`bibliotecaria.fio`: até 4, dos últimos 10 minutos) e o Intelecto as recebe no bloco CONVERSA
(`maior.a_conversa`, um lugar só para `_entende` e `_monta`). As aulas novas (a de antes + um parágrafo): `situacao/03-o-fio-da-conversa.json` e
`montar-frase/04-o-fio-da-conversa.json`. A busca das fichas (a mesa da bibliotecária) e a ferramenta pedida continuam pela última frase.
Nunca rodado; voltar = tirar os dois arquivos de aula (o fio continua na mesa).

### 9.27 · A aula das duas raízes (20/12)
Dono: "ele entende perfeitamente a frase, mas não entende que as palavras que ele tem disponível podem não servir para formar a frase correta" ·
"ele não sabe como fazer uma frase elaborada" · "a cura: ensinar ao intelecto isso, com aulas" · "as aulas precisam explicar o por quê" ·
"ensinar a simplificar quando solicitado". Entrou `escola/intelecto/base/montar-frase/05-as-palavras-e-a-frase-elaborada.json`: o "serve" olha as
RESPOSTAS da situação (não só o nome), o capítulo "as palavras podem não servir" (4 sinais → subir), o capítulo "a frase bem elaborada" (8 regras,
cada uma com o porquê; a 8 = simplificar quando pedirem) e a fala até 500 letras (`maior._monta` escreve até 450 pedaços). Recusado pelo dono: medir
a certeza no "serve" e um campo "a fala responde?" — a cura é a aula. Rascunho lido por ele: work/esbocos/aula-frase-elaborada. Nunca rodado.

### 9.28 · O fio da conversa por LÓGICA: o que existe e o que falta (20/12 noite, CLAUDINHO — só leitura, nada mexido)
Dono: "não tem como o fio da conversa ser por lógica em vez de tempo?" · "se eu tenho que repetir a MESMA conversa de novo, é gasto do mesmo
jeito" · "se a pessoa tem uma boa memória, ela não esquece tão facilmente dos assuntos falados e do que deve ser preparado… semp eu preciso de um
catálogo para o óculos de sol X, para a quarta-feira às 7h, chega o horário e ele magicamente esquece" · "estude o código primeiro".
O caso (o registro do PC, 20/12): 18:58–19:10 o dono combina com o Argus o ícone da Stella; 19:33 "Exatamente, pode gerar o ícone para mim agora?"
→ a cabeça: "não consegui ver a conversa de antes… de qual ícone você está falando?".

**A fonte é uma só e não perde nada:** o caderno (`memoria/conversa.py`, `<central>/memoria/<robô>.jsonl`, na nuvem `stellaMemoria/<robô>`): uma
linha por fala `{em, robo, lugar, de, texto, caso}`, para sempre. NÃO tem campo de assunto. O índice da memória (`indice.py`: FONTES) não lê o caderno.

**Quem responde recebe um RECORTE dele — e são dois recortes, feitos por duas funções:**
| Quem recebe | A função | Quantas | Prazo | De quem | Cada fala |
|---|---|---|---|---|---|
| o Intelecto (ler e montar) | `bibliotecaria.fio` → `maior.a_conversa` | 4 | 10 min (`FIO`, `FIO_MIN`) | a mesa inteira, com o nome | 200 letras |
| a cabeça (a fala que sobe) | a MESMA `bibliotecaria.fio`, colada no pedido (`caminho_da_mensagem.o_que_a_cabeca_precisa`) | 4 | 10 min | a mesa inteira | 200 letras |
| a escada (Groq, Haiku) | `conversa.recente(robo, lugar, 12)` → `reserva_da_fala.conversa` usa as últimas 6 (com a fala de agora) | 5 | nenhum | só o caderno daquele robô | 200 letras |
Visto em 20/12: 18:59 o Argus pelo Haiku sabia do ícone (o recorte dele); 19:02 a mesma conversa subiu à cabeça com as 4 falas da mesa, ocupadas
pelas matérias da Stella → "não sei de qual ícone o senhor fala".

**"Continua o assunto" JÁ EXISTE, em pedaços:**
- A LEITURA já diz o assunto de toda fala: o formulário da aula `situacao` tem `assunto_do_pedido` (até 60 letras), preenchido em cada leitura
  (`maior._entende`). Ninguém o guarda: `maior.lembra` (leituras.jsonl) e o caso (`aprende.caso`) não o levam.
- O formulário ganha campo NA HORA quando a mesa pede: `para` (a quem é a fala) entra logo depois de `interpretacao` (`_entende`, com `mesa`) e o
  livro da aula explica o porquê. É o molde pronto para um campo "continua o assunto de antes / assunto novo".
- `aprende.segue` (dono 14/12 11:04: "assim o contexto não se perde na conversa"): a frase lida como continuação (ficha da colheita marcada
  `continua`: 11 fichas) herda o assunto do caso anterior (`herdou`). Só é chamada no caminho da escada, e com o nome 'argus' escrito
  (`reserva_da_fala.py` 178): a Stella e o caminho da memória não a usam.
- O dono já deu o princípio para o ciclo do cérebro (10/12 12:20: "por que por tempo e não por lógica?" → `ciclo.motivos`: POR MOTIVO, NÃO POR
  TEMPO). O fio (`FIO_MIN`) e a bateria ficaram no relógio/na conta.

**A cabeça e a bateria:**
- A cabeça é UMA conversa que continua entre pedidos, a mesma para a Stella e o Argus (`vagas.continua`, `--resume`, desde 13/12). Em 20/12
  18:47–19:09 foram 16 vezes na mesma conversa. Ela só lembra do que PASSOU POR ELA: o que a memória, o Groq ou o Haiku responderam, ela não viu.
- A bateria (`central/cabeca/bateria.py`) decide só pelo gasto: os passos que faltam × o que custa nascer; a única guarda é "nunca no meio de um
  passo". 19:34: "os ~8 passos que faltam custam aqui 91k a mais; nascer custa 80k" → nasceu no meio do assunto do ícone. A conta não inclui
  o que o dono apontou: a ida perdida à cabeça e ele repetindo tudo.
- A cabeça que nasce lê "a memória" (`instrucao.texto`: "VOCÊ NASCE LEVE… busque na memória SÓ o assunto dele": `indice.py`, `planos.py`) — os
  dois são do PROJETO; a conversa do app não está em nenhum. Não há ferramenta de consulta para o caderno (`fonte/ferramentas.py`: 16
  ferramentas, nenhuma lê as conversas; `casos` lê lições e casos parecidos por palavras).

**O que ficou combinado para fazer (com prazo) não tem lugar:**
- As três partes da memória (dono 11/12): APRENDE (desde 01/01: `fichas.py`, `informacao.py`, `atendimento.py`, `licoes.py`) · LEMBRA (`conversa.py`) · PLANOS (`planos.py`). Os PLANOS guardam o que o dono
  planejou, por ofício e assunto, com estado — mas quem grava são as sessões, pelo git; o cabeçalho do `planos.py` já diz: "Quando os planos
  passarem a nascer no app… quem grava é a Stella, por esta mesma porta; o caminho dela até aqui (a nuvem) ainda não existe". Não têm "para quando".
- As PENDÊNCIAS (`stellaPendencias`, `base/cotas.pendencia`): avisos do robô PARA o dono (uma cota, um caso repetido). Não são o que o dono pediu ao robô.
- As ATAS (`memoria/ata.py`): SAÍRAM em 21/12 (o dono: "essa ata é LIXO"; ver 9.40).
- O plantão já tem onde acordar algo: `ciclo.olha`, chamado a cada volta do plantão, age quando um estado muda (o dia virou, a semana virou).
- A lista dos poderes (work/esbocos/stella-fala/PODERES.md): 16 "tarefas agendadas e lembretes" = NÃO · 17 "avisar o dono" = parcial.

**O que faltava ler — lido em 20/12, mais tarde (dono: "as coisas que ainda não leu, quero que leia também"):**
- **A NUVEM (o PC desligado):** é o MESMO código (`conversa_na_nuvem.volta` → `caminho_da_mensagem.atende` → `caminho_da_fala.atende`) e o mesmo caderno (ele
  mora na nuvem). Então os recortes são os mesmos. A diferença é quem responde: lá não há o Intelecto maior (a memória vai pela reserva das
  palavras) e a cabeça é paga, então a fala "fica na escada" (`_conversa`: `fica_na_escada`) — o recorte que vale é o da escada (5 falas do robô, sem prazo).
- **A REUNIÃO (a mesa ao vivo, `vigia.vigia`):** é um QUARTO recorte — `hist` = TODAS as mensagens daquela mesa antes da fala (`S.mensagens()`),
  somadas às do caderno (`recente`); o motor continua usando só as últimas 6. Ela chama o `atende` sem `mesa` nem `quem`: só o Argus, e o
  "para quem é" lá é outra regra, por palavras (`vigia.para_mim` → `central/quem.py`: o nome que abre, o vocativo, a fala arrastada, "quem o
  dono chamou por último") — a conversa do app decide pela leitura do Intelecto; a Reunião, pelo texto. Duas regras para a mesma pergunta.
- **O APP:** guarda no aparelho as últimas 96 falas (`S.chat`, `chatEnvia`), separadas por DIA ("HOJE" · "ANTES", `cvDia`). Manda ao PC, com a
  fala: `lugar`, `fuso`, `com` (quem estava falando na tela) e `responde` (a HORA da fala que o dono arrastou para responder). O PC usa o
  `responde` só para dois fins: "só ele responde" e levar o veredito àquela fala (`aprende.veredito(cita=)`). A fala arrastada NÃO entra no
  fio — o gesto que diz "é DESTE assunto que eu falo" existe e o fio não o aproveita.
- **O TAMBÉM (`conversa_de_mesa.tambem`):** quem o dono chamou junto responde só pela memória, com a MESMA leitura da frase, e o que ele diz vai para o
  caderno dele (é dali que sai o fio seguinte). A entrada por vontade (`vigia.com_vontade`) saiu em 31/12: sem chamar ninguém, responde só quem estava falando.
- **"Nasce leve" × a conversa:** a regra de nascer leve é de 15/12 e a de continuar a conversa, de 13/12 — as duas de quando a cabeça só
  fazia TRABALHO. A cabeça virar quem conversa (a Stella "é literalmente um claude"; uma cabeça só para todos) é de 20/12. Ninguém refez a
  conta para conversa: não achei no código nada que trate o assunto aberto no renascer.
- **A conversa da cabeça por dentro: NÃO consegui ler.** O arquivo dela mora na pasta do próprio Claude no PC (fora de D:\LaFouch, e é pasta
  protegida); os resultados dos pedidos do chat (`pc/<papel>/<id>` no GitHub) trazem só o estado e o resumo, sem o registro nem o gasto.
  O peso (~270 mil) continua sendo conta minha em cima da frase do motivo. Quem pode medir de verdade é a própria cabeça, com a ferramenta
  `bateria` (ela mostra o peso, o que custa nascer e os passos).

**Continua sem conferir:** se o Intelecto acerta "continua ou é novo" (só a escola ou o uso dizem) · o que custa regravar o caderno INTEIRO a
cada fala (`conversa.lembra` → `guarda.grava`; o do Argus tem 335 KB) · duas falas lidas ao mesmo tempo: a leitura guarda "a última" num lugar
só (`maior._ULT`, `aprende._DA_MESA`) — com a Stella e o Argus pensando juntos, uma pode ler o "para quem" da outra (visto no código, não no registro).

### 9.29 · Quem fala vem da porta (20/12 noite, CLAUDINHO — partes 1 e 2 aprovadas pelo dono 22:36 e implementadas no PC; NÃO testado no app)

**A raiz** (dono: "eu sou O DONO, não sou CLIENTE, isso é grave" · "imagina um cliente com poderes administrativos de dono?"): a nuvem carimba
`de: 'dono'` no pedido pelo login dele, mas a ponte do PC não lia o carimbo; dentro, a memória assumia `quem='dono'` por padrão (9 funções)
e o Intelecto recebia "cliente" fixo. O estudo e o esboço: `work/esbocos/quem-fala-vem-da-porta/ESBOCO.md`.

**O que mudou no código:**
- `central/ponte_stella.py`: `_conversa` lê o `de` do pedido (só `'dono'` é dono; qualquer outro é cliente) e o passa ao atendimento;
  `_do_pedido` guarda o `de` (não some ao religar); "Aprovar aula" (controle `aula`) só com o carimbo de dono.
- `central/vigia.py`: `atende(..., responde=<quem responde>, quem=<quem fala>)` — `quem` é obrigatório. Sem carimbo de dono não há ordens,
  veredito, "aprende", exercício, tela, mãos, escada, cabeça nem espera de motor: só a parte da memória escrita para o cliente. A mesa aberta
  passa o carimbo da mensagem da sala. `tambem(..., quem=)`.
- o que era a casa única do aprender (desde 01/01, `atendimento.py`, `licoes.py` e `o_que_resolve.py`): quem chama diz quem fala — `pela_mesa`, `lida`, `segue`, `pronta`, `_escolhe`, `licoes`, `para_o_cerebro` (`*, quem`,
  sem padrão: esquecer dá erro na hora, como já era em `caso`); `_achados`/`do_assunto`/`fatos` recusam um robô sem `quem`; `hesitou` perdeu
  o `quem` que não usava. `memoria/bibliotecaria.py`: `notas`, `proximas`, `estante` sem padrão.
- Os nomes: `quem` é sempre QUEM FALA; a ficha de quem responde é `quem_responde` (`bibliotecaria.quem_responde`, e o parâmetro de
  `maior.gaveta`/`monta`). O título "QUEM FALA:" que o Intelecto lê NÃO mudou (está dentro dos livros: é da parte 3).
- Quem já é do dono diz isso: a escada da conversa (`reserva_da_fala`), a consulta `casos`, o estudo, `escola/medir.py`, `escola/entrada.py`.

**As provas** (rodadas antes e depois, uma vez): `prova_aprende` 174/180 antes e depois (as mesmas 6 falhas, que já existiam) ·
`prova_argus_chama_olho` 29/29 · `prova_varios_passos` 22/22 · `prova_ferramentas` 39/39 · `prova_plantao` falhava 2 de 157 e falha as
mesmas 2 de 159 (as 2 novas são a trava: pedido de sessão, ou sem carimbo, não ensina, não pensa e não espera motor) · `prova_entrada` e
`prova_estudo` já paravam antes, no mesmo erro.

**Falta do pacote:** a regra da sala (a mesa aberta aceitar "dono" só com o login) e o app mandar a fala da mesa com o login — saem juntas.
**Não mexido (fora do aprovado; visto):** as ordens da máquina (pausar, retomar, religar, sala_entra, estudo) continuam sem olhar o carimbo;
o pedido guardado ANTES desta mudança (em curso ou esperando motor) não tem o `de` e, se for retomado, é atendido como cliente.
**Parte 3 (dono 20/12 23:02: "ta, pode fazer a parte 3" — implementada, NÃO testada no app nem na escola):** o Intelecto fica sabendo quem fala. `maior.a_conversa(frase, fio, quem)` escreve "dono:" ou "cliente:" na fala a responder (`gaveta`/`monta`/`_entende`/`_monta` recebem `quem`, obrigatório; `aprende._do_intelecto` e `_intelecto_monta` passam o da porta); `bibliotecaria.fio` diz quem falou de verdade em cada fala de antes — tirado do caso guardado no mesmo momento (`caso.quem`; sem caso: "cliente") — e saiu a tradução "cliente → o dono" da ponte; `maior.na_mesa` escreve "QUEM RESPONDE:" (a ficha do robô). As aulas em uso passam a ser `situacao/04-quem-esta-falando.json` e `montar-frase/06-com-quem-voce-fala.json`: a anterior + UM parágrafo (o que é "dono:" e "cliente:", o que muda e o porquê, com as falas reais de 20/12) e o título novo; o resto do livro, o formulário e a prova, iguais. VOLTAR = tirar os dois arquivos e desfazer o commit. **Não feito:** a prova da escola com frases de dono (precisa da placa do PC; as provas guardadas são de frases de cliente). **Visto e não mexido:** `prova_aprende` tem um molde velho de `maior._entende` (4 argumentos) — uma das 6 falhas que já existiam.

### 9.30 · O raciocínio do Intelecto fica guardado (20/12 23:5x, CLAUDINHO — implementado, NÃO testado no app)

**Por quê** (dono 23:49–23:53, lendo a conversa em que o Argus respondia "Já estou fazendo" sem ninguém fazer nada): "não sabemos se ele faz
por falta de palavras, ou não sabe executar corretamente" · "E por que não guardamos o raciocínio dele?" · "Pois devíamos, do mesmo jeito
que você faz aqui" · "Pode fazer". O registro só tinha o começo da interpretação (80 letras) e, da MONTAGEM — onde ele decide responder em
vez de subir —, nada.

**O que mudou** (um lugar só, o que já existia): `maior.lembra` — a função que guardava uma linha por leitura em
`<cérebro do PC>/maior/leituras.jsonl` — guarda agora o FORMULÁRIO INTEIRO que ele preenche (`pensou`: as palavras dele), nos dois passos:
`passo: 'ler'` (com as candidatas, a escolhida, o "bate" e, quando o servidor dá, a certeza, as alternativas e o estado de dentro — os
mesmos campos de antes) e `passo: 'montar'` (com a `mesa` dele: a situação, as peças e os saberes que a bibliotecária trouxe). Junto: quem
falou e as falas de antes que ele viu. A linha da leitura agora é guardada mesmo sem a certeza ou o estado (antes não era): as palavras
valem sozinhas. Ninguém lê esse arquivo por programa ainda (conferido: só o `maior` o escreve); quem lê é quem quer ver por que ele
respondeu assim. As linhas de antes de 20/12 não têm `passo` nem `pensou`.

**Visto na mesma leitura, não mexido:** as 358 fichas "ordem geral" para o dono (liberar, começar, parar, perguntar se terminou…) não têm a
marca de trabalho (`resolve.por: sessao`): respondem sozinhas com frases que afirmam ("Já estou fazendo") e o pedido não sobe à cabeça.

### 9.31 · A lentidão da conversa: o que foi medido e as mudanças 1 e 2 (21/12 00:1x, CLAUDINHO — implementado, NÃO testado no app)

**Medido no PC** (o registro do servidor do Intelecto, `escola/intelecto/candidatos/gemma-4-e4b/llama-server.log`, que marca cada pedido):
uma fala de conversa levava 15–25 s assim — a 1ª leitura (o veredito) 2,5–3,4 s + o pedido do "estado de dentro" 1,1 s · uma ESPERA de 4–9 s
com o Intelecto parado · a 2ª leitura da mesma frase (a mesa) 2,7–3,4 s + o estado 1,1 s · espera de 0,6–7 s (a bibliotecária buscando a
ferramenta que ele pediu) · a montagem 1,5–2,6 s (duas vezes, com ferramenta). Cada pedido relê o livro inteiro (5 mil pedaços, 0,7 s): o
servidor tem 4 vagas e cada pedido cai numa vazia. A memória sozinha (medida com uma cópia dos arquivos do PC): menos de 0,1 s por fala.
**A espera grande** era o Argus olhando a tela do aparelho dele em TODA fala (`vigia._olhos`, até 5 s): com a mesa aberta, a ordem vai à
sala na nuvem, o celular do dono a lê (de 2 em 2 s), recolhe a tela e devolve.

**As mudanças** (dono 21/12 00:05–00:11: "não faz sentido a mesa fazer ele mais lento só por que tá aberta" · "isso é por lógica né?… o
intelecto entende perfeitamente o que tô pedindo, não precisa de comandos" · "Concordo" · "Implementa 1 e 2"), em `central/caminho_da_fala.atende`:
1. **A tela só quando alguém a usa:** primeiro entende, depois olha. A memória respondeu → não olha; a fala segue para a escada (quem toca
   ou confere) → olha, uma vez. A ponte só passa a tela junto com a escada (`tela=tl_ if fica_na_escada`); a cabeça não a usa.
2. **Uma leitura só:** a leitura da mesa (`aprende.pela_mesa`) vem ANTES do veredito, e o veredito usa essa mesma leitura (`aprende.lida`
   acha a da mesa). O que ela decide (quem responde, a quem o dono falou) só vale depois do veredito e dos comandos, como antes.
O registro da conversa ganhou as marcas `a leitura` e `a tela` nos tempos.

**Não mexido:** o pedido do "estado de dentro" (1,1 s por leitura; dono: "quero que estude com calma… pode ser coisa delicada") e o livro
relido a cada pedido (as vagas do servidor). **Conferido** só com o Intelecto de mentira: 1 leitura e 0 olhadas quando a memória responde;
1 olhada quando vai à escada; 0 quando vai à cabeça; as provas com as mesmas falhas de antes.

### 9.32 · A cabeça por motivo e o que a medida mostrou (21/12 00:4x, CLAUDINHO — implementado, NÃO testado com um pedido de verdade)

**Medido depois das mudanças 1 e 2 (falas de verdade do dono, 00:28–00:34):** 7,0 a 10,1 s por fala (antes 15–25 s): a leitura 4,1–4,4 s,
a resposta pronta aos 6,4–9,6 s. Uma fala (00:37) levou 17,6 s, com a leitura em 8,3 s — não explicado.
**O Argus implementou pelo chat** (pedido `argus-1221-002859-849`, com a instrução nova de `instrucao.texto`): leu a linha do mapa, foi ao
laboratório (`git fetch` + `git switch -c`), mudou o ícone da Stella, montou, enviou a v760 (03ada45c7), disparou o `publicar-app` (terminou
com sucesso) e voltou a pasta ao ramo de antes. Travou só em `gh run list` (fora da lista; o da lista é `gh api …/publicar-app.yml/runs`).
**O relógio de um minuto** nesses pedidos: 75 s e 48 s parados antes de começar; o fim notado só na volta do minuto.

**As três mudanças** (dono 21/12 00:31–00:32: "sim" · "sim" · "concordo"):
1. **O pedido acorda o plantão:** `caminho_da_mensagem.sobe_a_cabeca`, logo depois de `pedido_a_cabeca.pede`, chama `caminho_da_cabeca.olha(so_deste_pc=True)` numa
   linha à parte — o mesmo que o ouvido da mesa já fazia (`volta`). Quem decide que a fala sobe continua sendo a leitura do Intelecto.
2. **O plantão acompanha de perto o que roda:** `caminho_da_cabeca.anda()` (`o_que_roda`: entrega, fecha e para — agora num lugar só,
   `_anda`, usado pelos dois) roda a cada volta do plantão (3 s) enquanto há pedido rodando; sem nada rodando, não faz nada.
   `acompanha` passou a dizer se entregou.
3. **A resposta pronta acorda a ponte:** quando `anda` entrega, o plantão dá o `ponte_stella.ACORDA.set()` (o "acorda" que a escuta de
   pedidos já usava) e a ponte fecha a pendente na hora, em vez de na volta de até 15 s.
O relógio de um minuto (`T.OLHA_SEG`) ficou só para os pedidos que vêm pelo main. **Conferido** com valores inventados (a linha escrita é
entregue uma vez só) e as provas com as mesmas falhas (`prova_trabalho` 46/46, `prova_plantao` 2 de 159).

### 9.33 · O BALÃO "PENSANDO…" É DE QUEM PENSA (dono 21/12 00:56–01:42; work/esbocos/balao-pensando) — implementado, NÃO testado no celular

A ponte conta ao app QUEM VAI RESPONDER pelo campo `quem` do pedido (`balao.Balao.quem` — um lugar só; só quando muda o que o app mostra, que é quem estava falando: `com`), o primeiro na frente e os outros a quem o dono falou depois, com vírgula. CEDO: o Intelecto escreve "para" na 2ª linha da ficha e a leitura passou a ser pedida AOS PEDAÇOS quando alguém ouve (`maior._pede(…, ve)` devolve a resposta montada, igual à de uma vez só — o texto e as forças; formato medido no PC em 21/12 01:45: `data: {content, completion_probabilities}` por pedaço, o último com `stop: true`) — `maior._entende` avisa pelo ouvinte que a conversa já punha na escada (`escada.escrevendo` → `escada.ouvinte()`: `ouve('para', nomes)`) quando a linha fecha. Ninguém em especial + o assunto é de outro = só no fim da leitura (`junta`). O passo da cabeça diz o nome de quem é o pedido (`registro_da_cabeca.passo`: "a Stella está lendo o pedido…").

### 9.34 · A cabeça com várias falas: cada fala no seu tempo (dono 21/12 02:07 "Aprovado") — implementado, NÃO testado com falas de verdade

O que aconteceu (01:37–01:46): a proposta do .txt subiu (olho OBRA) e, 1 min 38 s depois, a pergunta à Stella; as duas respostas saíram juntas, 7 min depois, e os dois balões mostravam o mesmo "conferindo…". Medido no PC (oficina-1221-020909-824, lendo `obra-1221-013713-354.saida`): as três chamadas de olho com `run_in_background` False — a cabeça esperou cada olho, e o pedido novo só foi lido depois.
- **Uma regra só para o segundo plano** (`instrucao.texto`): a frase de 09/12 ("NADA EM SEGUNDO PLANO") passou a valer para os COMANDOS; só os OLHOS vão em segundo plano (a de 13/12), e é isso que deixa a cabeça livre para a fala que chega no meio. A conversa fechada (a mesa) fica com a frase de antes.
- **O passo é do pedido** (`registro_da_cabeca.passo`): o olho que trabalha é o passo do pedido dele (`registro_da_cabeca.os_olhos`); o resto conta só o que a cabeça fez desde que o pedido chegou (`entra_na_conversa` guarda o ponto do registro em `Vaga.desde`). Limite: o que a cabeça faz por OUTRO pedido depois de este chegar ainda aparece no dele (o registro não diz de quem é cada passo).
- **O gasto em cada pedido** (`caminho_da_cabeca.fecha`): o pedido entregue cedo (`entrega`) nunca recebia o custo (36 de 36 sem número em 20–21/12); agora o resultado dele ganha `custo_usd`, `tokens`, `voltas`, `minutos` e `gasto_de` (os pedidos que a conversa atendeu naquela vez — o gasto é o da conversa inteira, não repartido).
- **A cabeça só distribui** (dono 21/12 02:25 "aprovado"; os desenhos em cima do circuito: cabeca-distribui-hoje/proposta): a condição dele foi "vale o motor mais eficiente, pela escada inteligente", e "o que eu não esperava é que a cabeça faz UMA coisa de cada vez". A conversa do Claude Code tem UM motor por vez, então quem faz cada pedido passou a ser um AJUDANTE dentro dela, em segundo plano, no motor que a escada deu ao pedido (`trabalho.modelo`, escrito na linha de cada pedido: `_pedidos_txt`) — o olho da função, ou o ajudante comum (`general-purpose`: não é olho, não passa pela conferência). Ela acorda no motor do trabalho dela, o simples, pela mesma escada (`modelo_argus` → `escada.modelo_sessao(…, peso='simples')`; se não der conta, a conferência a faz subir). O ajudante não vê a conversa: a instrução manda entregar o pedido inteiro, a ficha, o fio e as regras que valem para ele.
- **A conferência é do pedido** (`registro_da_cabeca.chamou_um_olho(saida, pid, juntos)`): às 01:45 a resposta da Stella voltou "erro: o Argus não conferiu esta parte" porque o olho Obra tinha sido chamado para OUTRO pedido da mesma conversa; agora a chamada que diz o id de outro pedido não conta (a instrução manda pôr o id na descrição da chamada).
- **NÃO conferido**: nenhuma fala de verdade com a cabeça nova; se o motor leve dá conta de distribuir e repassar as regras; se a conversa atende mesmo o pedido novo enquanto os ajudantes trabalham.

### 9.35 · O balão nasce sem dono (dono 21/12 07:15–07:17: "não é legal ele retornar como 'stella' e de repente é o Argus que responde" · "Concordo, só implementa") — implementado, NÃO testado no celular

O "Bom dia" das 07:11: a última a falar era a Stella, o app pôs o balão nela, e a leitura (4,4 s; ninguém chamado pelo nome → o dono do assunto) disse Argus. A raiz: o app chutava um nome antes de o PC saber.
- **App v763**: o balão nasce com `de: ''` — só os pontinhos, o lugar do rosto vazio, nenhum nome, e o título diz só "pensando…" (`chat-unico.js`: `chatRobo`; `conversa.js`: a fala, o título e o cartão). O chute saiu; quem estava falando segue indo ao PC como fato (`com`).
- **PC**: o nome vai SEMPRE ao pedido (`balao.Balao.quem`: sem o "só quando muda o que o app mostra"), por fora da conversa e em ordem (não prende a fala); e a leitura avisa quem responde assim que termina (`caminho_da_fala.atende`, logo depois de `pela_mesa`, pelo ouvinte que a conversa já punha na escada) — antes só no `junta`, depois do veredito e dos comandos (às 07:11: leitura aos 4,4 s, veredito aos 9,2 s).
- **A medir**: o veredito levou 4,8 s depois da leitura nessa fala.

### 9.36 · O tempo de resposta: as falas em sequência + a medida da nuvem (dono 21/12 07:31–07:34: "Vamos tentar otimizar o tempo de resposta" · "Concordo") — implementado, NÃO testado no celular

Medido no "Bom dia" das 07:30 (ponte.log + o registro do Intelecto): 23 s até as falas aparecerem — a fala chega 1 s · a leitura 3,3 s + o "estado de dentro" 1,1 s · 3,9 s SEM pedido ao Intelecto (dentro de `aprende.pronta`) · a montagem 1,3 s (a fala do Argus pronta aos 10 s) · a Stella entrando por vontade, 13 s — e só então o pedido fechava com as duas.
- **As falas em sequência** (a conversa de mesa 3b, aprovada 20/12): `caminho_da_mensagem.os_outros` escreve no pedido o campo `ja` — a resposta como está, no formato da do fim (`a_fala()` + `_com_mais`) — quando a fala de quem respondeu fica pronta e há mais gente para responder, e de novo a cada fala pronta (a última vai com o "feito"); a regra da nuvem aceita `ja` (2.000 letras) enquanto "recebido"; o app v764 mostra a fala de cada um quando chega (`chat-unico.js`: `entrega` · `chegou` · `fecha`).
- **A medida** (`guarda.medida` + a linha "tempos" de `caminho_da_fala.atende`): ao lado de cada marca, quanto da fala foi a memória indo à nuvem (segundos e idas) — para achar os 4 a 6 s parados antes de cortar.
- **Feito em 24/12** (dono 12:44 "Concordo"): saiu o "estado de dentro" (1,4 s por leitura, medido no registro do servidor; o de antes em work/obsoletos/estado-de-dentro-ate-24-12) e a fala do Intelecto aparece enquanto ele a escreve (`maior._monta` → `escada.ouvinte`; se ela não sai, a ponte manda um espaço e o app limpa o balão, v783).
- **Falta**: o veredito que lê a frase de novo (07:11: +4,8 s); o livro reavaliado a cada pedido (0,8 s).
- **Achado no app (não mexido)**: se o último a falar foi um robô que não é o Argus nem a Stella (entrou pela conversa de mesa), a fala seguinte sem nome vai para ele e o app responde "ainda não conversa" sem mandar nada (`chatRobo`).

### 9.36b · A conversa não vai ao GitHub (24/12)
O resultado de um pedido nascido na conversa do app (`pedido_a_cabeca.veio_da_conversa`: `quem` = chat) é um arquivo do PC (`~/.stella/sessoes/conversas/<id>.json`): não entra em commit nem é empurrado. O código que ela mudou fica no ramo local `lf-…` (`resposta_da_cabeca.guardado` diz onde está). O pedido de trabalho das sessões segue como antes, no ramo `pc/…`. A trava: `tools/envia.py` recusa `docs/status/pc/resultados`.

### 9.37 · DESFEITO: "a cabeça só distribui" (o Claudinho, 21/12 07:5x) — a cabeça voltou a fazer ela mesma

Às 07:34 o dono perguntou à Stella "Você releu mesmo ou só está mentindo?"; o pedido subiu (stella-1221-073435-223) e ficou "trabalhando…" mais de 10 minutos; ele mandou parar duas vezes (a memória respondeu, nada parou) e a fala seguinte ficou em "lendo o pedido…". A noite toda a mesma cabeça respondia em 25–40 s. O que mudou entre uma coisa e outra foi a instrução das 02:15–02:35 (9.34): o ajudante em segundo plano — um caminho que NUNCA tinha rodado de verdade (medido às 02:10: todas as chamadas com `run_in_background` False). Os dois testes das 02:3x eram perguntas de uma linha e não provaram esse caminho.
- **Voltaram ao que eram** (a versão de 21/12 00:4x, `31e4cbe9b`): `instrucao.texto`, `instrucao.dos_pedidos`, `caminho_da_cabeca.o_motor` e `escada.modelo_sessao` (sem o `peso`). O circuito também.
- **Ficaram** (não dependem do segundo plano): o passo de cada pedido e com o nome de quem responde, a conferência de cada pedido (`_chamou_olho(saida, pid, juntos)`), o gasto em cada pedido.
- **Para refazer**: provar primeiro, num teste de verdade no PC, que a conversa retoma sozinha quando um ajudante em segundo plano termina e que atende o pedido novo no meio; só então a instrução. A causa exata do pedido preso NÃO foi vista (o registro da sessão não é legível daqui).
- **Como parar um pedido preso da conversa**: não há (o `status.py para-pc` só acha os pedidos do GitHub); hoje, só o "Religar" da Central.

### 9.38 · A fala que cumpre o que ele entendeu, e o que se faz antes de falar (dono 21/12 08:17–08:52, work/esbocos/fala-acao)
O "verifico" que ninguém fazia ("A obra terminou?" → "Um instante, senhor. Verifico e respondo.", às 08:16): o Intelecto entendia certo,
mas a montagem começava do zero, só com as peças, e a ficha da colheita só tinha promessas. Parte 1: o que ele entendeu na leitura vai à
mesa da montagem; a aula 07 (a fala cumpre o que entendeu; o que a ferramenta trouxe é a resposta; "promete" = a descrição honesta do que
a fala promete) e a fala que promete sem nada rodar SOBE (maior.monta). Medido no PC: com o resultado na mesa ele usa o resultado; sem ele,
ainda promete e só se denuncia às vezes. Parte 2: a ferramenta "andamento" (o que o PC faz agora e como terminaram os últimos pedidos —
os dados das câmeras e do balão; sai reserva_da_fala._andamento, que lia as sessões antigas e só entrava com certas palavras) e o passo da
memória do atendimento (caminho_da_fala.atende) usa o MESMO lugar do motor para "o que resolve" (reserva_da_fala._segue_a_memoria, com a cabeça de quem
responde): a ferramenta que FAZ roda antes de a memória falar. O ensinar fica só no cartão da aula (o "bom" do dono não entra — remendo).
Parte 3 (a fazer): o cartão da aula com o "como fez" e o professor marcando de novo as 21 situações que só prometem.

### 9.39 · O fio é o ASSUNTO, não o relógio (dono 21/12 16:11–16:24, ponto 2 — "por que a conversa de hoje é JUSTAMENTE relógio")
Até aqui o fio eram as 4 falas dos últimos 10 minutos (bibliotecaria.fio): o assunto de antes caía pelo relógio e o Intelecto via a própria
resposta repetida. Agora: a leitura diz também se a fala CONTINUA o assunto ou abre um NOVO (a aula 05 da situação — o que a aula 1 do
contexto, 15/12, já ensinava, posto dentro da leitura: uma leitura só) → intelecto.assunto(frase); o caso de cada fala guarda o assunto
(aprende.caso: caso['assunto'] = [o assunto, continua?]); o fio = as falas desde a que ABRIU o assunto de agora, no máximo FIO (8, só para a
leitura não pesar), de todos os cadernos, pela hora; a fala que abre um assunto novo não leva o fio de antes (bibliotecaria.fio(robo, frase)).
Fala sem assunto guardado (de antes de 21/12) não entra. A seguir (o fluxograma do ponto 2): o mesmo fio ao motor (sai conversa.recente
no lugar dele), o cartão do plano quando o assunto é um plano aberto (planos.cartao), e sai a ata.

### 9.40 · A mesa só para o Claudinho; o vigia vira o CORPO do Argus, sempre ligado (dono 21/12 16:41–16:50, ponto 1 — o fluxograma work/esbocos/vigia/vigia-proposta.png)
- O que era: com a mesa aberta o Argus MORAVA na sala (o vigia) e conversava por lá pela regra de nomes (central/quem.py), sem a leitura do
  Intelecto, sem balão, sem imagem, sem aula — outro caminho, outro comportamento. Quando a mesa fechava, a ata (memoria/ata.py). Com o PC
  desligado, a nuvem ligava a stella-mesa e o Argus entrava na sala por lá (lugar.na_nuvem), com a troca PC ↔ nuvem (respondido_ate, B8).
- O que é: o vigia é só o CORPO — as mãos e os olhos dele no app do dono (aparelho.na_mesa: a fila das mãos, a tela, o vídeo). Ele não conversa:
  toda fala vai pelo chat (caminho_da_mensagem → caminho_da_fala.atende), com a mesa aberta ou fechada. O exercício roda pelo chat (os aparelhos são do PC).
  A ata saiu (ninguém a lia: o app não mostra mais "Reuniões anteriores"). A nuvem não liga mais nada pela sala (functions/stellamesa.js: só o
  escritório) — e o escritório, ao acordar, liga o corpo junto (lugar.no_escritorio → sala_do_dono → vigia.liga; dono 17:20: "Me refiro a nuvem"): os dois dormem juntos, o corpo não deixa a máquina ligada mais tempo. Saíram também o ouvido dos olhos na mesa
  (ponte_stella.ouvido/olhos_na_mesa: a regra de nomes para os olhos), o chama_olho da mesa, a marca da nuvem na presença do PC e o
  SalaNuvem.chegou. Backup antes: os ramos backup-2026-12-21-antes-mesa (main) e backup-2026-12-21-antes-mesa-app (o app).

### 9.41 · O mesmo fio para todos (ponto 2, item 5 — dono 21/12 17:43: "vamos continuar com o fluxograma original")
- O que era: o motor recebia as 12 últimas falas DESTE robô, de qualquer assunto, de cada lugar marcado (conversa.recente); a leitura, a
  montagem e a cabeça recebiam o fio do ASSUNTO (bibliotecaria.fio). Duas saídas para o mesmo fio.
- O que é: o motor recebe o MESMO fio (caminho_da_fala.atende → bibliotecaria.fio, as falas do assunto de toda a mesa, com quem disse). Saíram
  conversa.recente e conversa.LUGARES (só ela os usava).

### 9.42 · O plano no fio; quem faz o trabalho grava o plano (ponto 2, itens 3, 4 e 7 — aprovado 21/12 17:48, work/esbocos/planos-fio)
- O fio (bibliotecaria.fio) traz NA FRENTE o cartão do plano ABERTO do assunto que o Intelecto leu (_plano_do_assunto → planos.mapa/cartao;
  as palavras do assunto pesam pela raridade entre os títulos, como no índice; metade do peso no título = é o plano). Também quando a fala abre
  o assunto. Vai à montagem, ao motor e à cabeça; a LEITURA não o recebe (ela é quem diz o assunto: lê antes de se saber qual é).
- A cabeça recebe o assunto lido ("O assunto (o Intelecto leu)", ponte_stella) e a instrução (instrucao.texto): a ORDEM de fazer vira
  plano no commit do trabalho (planos.guarda, estado aprovada, as palavras do dono); terminado e conferido, planos.muda → implementada (fechado:
  não volta ao fio). Conversa não vira plano. Os planos continuam só no git — nada de caminho novo na nuvem.

### 9.43 · As mãos POR LÓGICA, sem relógio (dono 21/12 18:07–18:10: "Para de usar relógio" · "as ordens disparadas POR LÓGICA" · "JÁ EXISTE ESSA FUNÇÃO" · "elimine tudo")
- A escuta ao vivo do PC (presenca.mjs) ouve a sala do corpo: {"respostas"} quando o celular responde, {"ordens"} a cada ordem nova, {"sala_fim"}
  quando a sala acaba. A ponte (ponte_stella.MAOS) acorda quem espera; as ordens novas marcam o sinal do Argus, que o app escuta (também com a mesa aberta).
- Saíram: a espera de 60–70 s da mão (maos_espera), a pergunta de 0,7 em 0,7 s pela resposta (25 s), a conferência da sala de 20 em 20 s, a
  batida de 5 em 5 s e os 30 s/15 min da volta do corpo (retoma: a linha viva e a marca "acabada"), o "vem" repetido de 2 em 2 s (o app responde o
  puxa quando o dono dá o Pode), a espera da foto da tela (o app responde o olhar depois da 1ª foto), a ronda do app de 2 em 2 s, o 1 s/10 min da
  tela ao vivo (a foto sobe quando a tela muda) e os 2 min da vez. A mão sempre responde: o feito, o erro, ou que o corpo saiu.
- O corpo é só do PC: a nuvem não tem a escuta (sem ela, esperar o celular seria relógio). O que ainda é relógio no resto do sistema: a lista a fazer.

### 9.44 · Um corpo só (dono 21/12 18:38–18:41: "sinto que são dois olhos para uma mesma coisa" → "Concordo"; work/esbocos/dois-olhos)
- Antes: o corpo no celular (o vigia) E um navegador no PC para cada olho — a foto de Ajustes saiu do navegador, não do celular.
- Agora (parte 1): aparelho.fila manda o gesto de QUALQUER um (o Argus, os olhos pelo olho.py, a ferramenta das mãos) ao corpo; o navegador
  do olho fica só para o 'confere' (a conferência das telas com o retrato). O corpo ganhou a 'foto' (a ordem foto do app; pela pasta, o .jpg).
  Saiu escritorio_aberto (as mãos da conversa iam ao olho da câmera). O fio da conversa é a conversa (bibliotecaria.fio, 18:25).
- Parte 2 (dono 18:47 "Sim"; já existia quase tudo: o caso guarda a ação, a ficha aponta a ferramenta, a cabeça propõe a AULA): a AULA pode dizer
  "resolve": "maos" com os "passos" (vai/toca/foto; "<frase>" = o alvo que o dono disser) — aprovada, a ficha guarda {ferramenta: maos, passos} e a
  memória faz sozinha (reserva_da_fala._segue_a_memoria → ferramentas._maos). A foto vai no balão pela mesma entrega da cabeça (arquivo_da_fala).
- O COMO FEZ NA AULA (dono 18:53 "Aprovado"; work/esbocos/como-fez): o "bom" do dono já levava à ficha a consulta que resolveu (aprende, C);
  agora leva também o que ele FEZ (aprende.como_fez: a ação do caso, em ordem; o alvo dito vira "<frase>") → {ferramenta: maos, passos}.
  A aula da cabeça aceita qualquer gesto do corpo (aparelho.GESTOS, um lugar só) e qualquer consulta da lista — sem gaiola. As mãos seguem
  os passos pelo executor de sempre (aparelho.executa); não deu = a conversa decide. Falta: a câmera do olho mostrar o corpo, pelo sinal.


### 9.45 · A aula aprovada chega à conversa (dono 24/12 21:01–21:05: "JÁ EXISTE", o fluxograma do ciclo)
O desenho dizia que tudo o que passa na prova entra na memória pela bibliotecária; a AULA parava na pasta da matéria. E o que a memória tinha de óptica era da Lulinet, para cliente — o dono nunca recebe ficha de cliente (casa.ve), e assim fica. Agora a aula pode trazer "conversa" (as situações em que ele pergunta sobre aquilo, no formato da colheita, "para": "dono"): aprovada, elas vão para a FOLHA (estudo.entra → poe_frases), passam na prova da frase e a bibliotecária as guarda. Nenhuma função nova de guardar. O professor segue a `prioridade` que cada linha já trazia (professor._vez). A Óptica foi a primeira (folha/2026-12-24ze). Prova: provas/prova_frase.py, caso 7.

### 9.46 · A espera das respostas: a frase já lida não se lê de novo, e quem o dono chamou responde junto (dono 25/12 03:14–03:27, aprovado) — falta medir no app

Medido numa fala a todos da mesa às 03:12 (ponte.log + o registro do servidor do Intelecto): o Argus em 20,6 s, a Stella em 29 s. Do Argus, 13,5 s foram SEM pedido ao Intelecto (7,8 antes de ler, 5,7 antes de montar) e 6,6 s dele (ler 3,2 · montar 3,4). A escola tinha posto 25 fichas na memória um minuto antes, e os mapas dela (`aprende._mapa_fichas`, `_mapa_licoes`: qual palavra está em qual ficha) foram refeitos do zero dentro da conversa. São os "3,9 s sem pedido ao Intelecto" do §9.36.
- **A causa**: a memória guardava as palavras de cada frase (`aprende._pal`), mas o guardador se esvaziava a cada mapa (o limite contava as fichas, e ele guarda as frases: ~140 mil). Cada ficha nova relia tudo.
- **O conserto**: quem lembra é a porta de ler (`intelecto/porta.palavras`, um lugar só, para todos: a conversa, o Estuda, a escola); `_pal` e `_PAL` saíram. `casa.sem_acento` devolve na hora o texto que não tem acento. Os mapas saem idênticos (252.943 textos e os mapas de cinco combinações de robôs, o mesmo resumo); refazer os três caiu de 11–15 s para 2,2 s (fora do PC); 21 MB a mais de memória.
- **A ponte liga com os mapas de quem está na mesa** (`ponte_stella.aquece`): a primeira fala não os paga.
- **Quem o dono chamou responde junto** (`conversa_de_mesa.Mesa.junta` → `conversa_de_mesa.tambem`, ao lado do primeiro; o servidor do Intelecto atende 4 ao mesmo tempo): sem um ouvir o outro, cada um pega da ficha as palavras que ninguém pegou (`aprende.pronta`, 'pegas'); o que cada um montou é dele (`maior._MONTOU`); a fala do primeiro levada por outra = os outros não guardam nada (`vale`). Quem entra por VONTADE segue depois, para comentar. As falas juntadas também: ali respondem um depois do outro.
- **Falta**: o livro da aula relido a cada pedido (~2,6 s: 1,05 na leitura, 1,6 na montagem — o servidor esvazia os lugares parados); a contagem de uso das lições desfaz o mapa delas a cada vez que vai ao caderno (a gravação saiu da conversa em 26/12, §9.48); a escola avisar o plantão quando põe ficha.

### 9.49 · As aulas chegam à conversa da Stella (dono 26/12, noite: conectar os estudos antes de limpar) — falta ver no app
- **O que havia (lido no código)**: das 37 matérias, só 3 abriam na conversa dele (situacao, tempo-livre, resposta-do-dono): as que ensinam a ler e a escolher. O resto do que ela estudou ficava na escola; o caminho do §9.45 (o campo "conversa") nunca foi usado: nenhuma das 226 aulas o traz.
- **A bibliotecária lê as aulas** (`bibliotecaria.paginas`): só a explicação (sem casos resolvidos, sem como marcar a resposta), em páginas de até 1.200 letras: 442 páginas de 203 aulas. A aula continua num lugar só (escola/intelecto/base).
- **O índice** (`refaz_paginas` → `paginas.npz`, ao lado do das fichas): o sentido da página e o de cada linha (~4.150). O mesmo motivo "catálogo" (`ciclo._marca_catalogo`, que agora olha também a escola): aula nova ou mudada = só ela é relida.
- **Na fala** (`estudou`, chamada por `vontade.responde` junto das `lembrancas`): até 2 páginas, com número, como lembrança dela. Nota = 0,6 da melhor linha + 0,4 da página + 0,1 da palavra rara em comum, média entre a fala e o que ela entendeu; corte 0,5.
- **O livro dela** (tempo-livre/02, capítulo 1, "O QUE VOCÊ ESTUDOU"): a página serve para entender; dizer com as próprias palavras; não é do assunto, deixar de lado.
- **Medido (45 falas inventadas, o leitor do PC)**: a página inteira sozinha escondia o conceito ("astigmatismo" trazia outra aula primeiro); com a linha e a palavra rara vem a certa. Medido com uma nota parecida, e não com a final: o corte se confere nas conversas de verdade.
- **Falta**: ver no app; procurar no diário inteiro; os fatos da loja fora das frases prontas; os outros robôs.
- **Duas falas quase juntas não se apagam (26/12 22:45)**: o que o Intelecto lia ficava num lugar só (`maior._ULT`) e a leitura da mesa noutro (`aprende._DA_MESA`); a segunda fala apagava a primeira, a vontade da Stella não achava o que ela tinha entendido e a fala subia ao motor. Agora é um lugar por frase (`maior._LIDAS`, `_desta`), as 12 últimas.
- **Ela desenha na conversa (26/12 23:04)**: a ferramenta `desenhar` (fonte/ferramentas, com o registro dela) é o mesmo desenhar do tempo livre (`livre._traca`), no mesmo caderno; o desenho nasce do que ela quis. O tempo livre depois da conversa já sabe o que ela desenhou para ele.
- **O motor é o professor dela, e não o porta-voz (26/12 23:29)**: quando ela pede ajuda, o que o Claude do PC respondeu chega a ela como o que uma ferramenta traz (`livre.aprendeu`), ela conta com as palavras dela, e guarda no diário (`livre.guarda`). Até ali, a explicação ia direto ao dono, ela não a recebia e perguntava outra vez; e a aula que ele escrevia eram frases para decorar, à espera do botão. Para a Stella não há mais cartão de aprender: fica só o do material de estudo e o da receita (um programa novo no PC). Perigo vai direto. Os outros robôs seguem como estavam.
- **A câmera do caderno (26/12 23:28)**: a ferramenta `foto_do_caderno` (`livre.fotografa`) desenha a página com as mesmas formas do app e manda no balão, pelo envio de foto que já existia: o desenho com o nome dito, os quatro últimos, ou o último.
- **A mensagem primeiro, e cada prova lida uma vez só (27/12 01:41)**: a volta da ponte contava o boletim e o caderno à Central ANTES de pegar o pedido, e a conta relia as 2.000 provas a cada página nova: 7 a 20 s à porta, fora dos "tempos" do registro (que só contam da chegada). Agora `ponte_stella.volta` atende e depois conta (`_tela`); `aula_ao_vivo._uma_vez` guarda o que tirou de cada arquivo; a hora da prova vem do nome (`_quando`), e a leitura inteira é uma só, ao ligar, ao lado. Medido no PC, fora da ponte, com a mesma saída nos 1.272 lugares: sem nada novo 10,1 → 0,1 s; uma página nova 24,5 → 0,4 s.
- **O que se desenha, o que se escreve, o que se pergunta (27/12 00:59)**: a lição está no capítulo 1 do livro do tempo livre; o nome do desenho é o nome da coisa.
- **Ela escolhe a aula nova (27/12 02:26)**: `livre._novas` põe na lista de "estudar" as aulas da folha que o professor já leu e que ela ainda não provou; escolhida (no tempo livre, ou na conversa pelo campo `aula`: `_ABRE`), ela faz a prova de verdade (`entrada.entrada(so=…)`), que vai até o fim mesmo que o dono fale. "Nenhuma" liga a fila inteira, como antes. A lista não diz que o dono aprovou: a escolha é dela.
- **A fala de antes de fazer fica, e a de depois completa (27/12 02:57)**: na conversa, quando ela fala e escolhe uma ferramenta que FAZ (desenhar, estudar…), `livre.responde` guarda a primeira fala (`antes`), conta a ela que já a disse, e a segunda sai embaixo, no mesmo balão. Antes de CONSULTAR (calculadora, andamento) a fala não sai: ainda não foi conferida; fica no `ponte.log`.
- **A conversa que acabou está respondida (27/12 03:09)**: o tempo livre depois da conversa começava com "o senhor falou comigo" e a fala dele, como se fosse nova; ela respondia outra vez, por pergunta e por pedido (fechar só o "falar", às 00:37, não era a raiz). Agora `_vive` diz: conversei, ele disse isto, já respondi isto, a vez é dele. E o recado escrito enquanto o dono falava não vai ao chat (`chama`): a página fica, com a marca `SEGUIU`.
- **O que ela fez vem com o que ela disse (27/12 03:13)**: o fio da conversa levava só as palavras; ela dizia "coelho", a mão tinha desenhado um gato, e nenhuma leitura mostrava isso. Agora o caso da Vontade guarda em `resultado` o que a ferramenta que FAZ contou (`vigia._o_que_fez`), e `bibliotecaria.fio` põe a linha "o que o robô fez: …" logo antes da fala. Só o fato; quem percebe é ela.
- **Uma Stella só: a lembrança também (27/12 03:33)**: a vontade era uma só desde 26/12, e a lembrança não: `responde` e `_vive` montavam cada um a sua, e a mão (`maior.desenha`) só recebia a ficha, o que ela quis e os NOMES dos desenhos. Agora quem lembra é `livre.lembra`, um lugar só, para a conversa, o tempo livre e o que ela escreve. A mão leva o que aconteceu, as aulas de Artes que ela passou (`_artes`, inteiras, até `LIVRO`) e os desenhos dela da mesma coisa, com os pontos (`_parecidos`, os 2 últimos). O que ela fez para ele chega como feito: o `resultado` do caso em `vivi` e no começo do tempo livre, e cada coisa do tempo livre com o que ela queria e "está feito". O que as formas são ficou só na aula de Artes; o livro do tempo livre guarda como usar a página. Falta: a prática de desenho com o professor; escolher as páginas quando as aulas de Artes passarem de `LIVRO`.
- **Um cérebro só (27/12 03:56; o desenho: o circuito, COMO FICARIA)**: o intelecto, a memória e a vontade da Stella eram uma fila só de ida; a memória chegava pronta, antes de ela querer, e com as frases dela, que ela repetia. O que é agora: `maior.quer` pensa em dois tempos — quer, e diz do que isso a faz lembrar; `livre.lembra` vai buscar (as conversas, o diário INTEIRO, as aulas); já lembrando, ela diz se ainda quer e escolhe. O mesmo na conversa, sozinha, no que escreve e na mão. O intelecto lê a fala dele com o que ela se lembra e com o que queria (`livre.para_entender`, em `aprende._do_intelecto`). `ficou` conta o que ACONTECEU, uma vez cada coisa, sem o "porquê"; o desenho vem em palavras, sem os pontos (com eles ela o copiava). A busca pelo sentido é uma, `bibliotecaria.perto`, a que morava dentro de `lembrancas`. SAIU: `livre._parecidos` (de 03:35) e o diário inteiro na frente dela. A trava: `provas/prova_um_cerebro.py`. A porta que havia, `minha_vida` (24/12), tinha saído em 26/12 20:44 sem ficar escrito.
- **O código novo entra quando a conversa acaba (27/12)**: `caminho_da_mensagem.atende` acorda o plantão no fim da última conversa; até ali o que esperava por ela só entrava no envio seguinte.
- **Querer e falar variam; entender, não (27/12 04:06)**: o motor dela respondia sempre com a mais provável (temperatura 0) em tudo. Agora `maior.SOLTA` (0,7) vale no que é dela — querer, falar, escrever, desenhar —, e a leitura da fala, a ficha e a prova da escola seguem em 0. Ela disse "nada" em `lembrar`: `_busca` não procura. Perguntou na resposta: no tempo livre seguinte "perguntar" espera, como já esperava "falar". O que ela recebe para escrever chama-se O QUE EU VI, e não mais O MATERIAL (ela contava: "li o material").
- **A fala citada chega a quem responde (27/12 04:11)**: o app manda a hora da fala que o dono arrastou, e ela só servia ao veredito; quem respondia lia "E este aqui?" sem saber de quê. `caminho_da_fala.atende` guarda a hora em `bibliotecaria.CITOU`, e o `fio` (o mesmo de todos os robôs, da leitura à cabeça) traz aquela fala por último, dita como a que ele apontou, com o que o robô tinha feito nela.
- **A vontade que espera (27/12 04:57)**: no tempo livre, o que só acontece com o dono (mostrar, contar, saber dele) não tinha saída, e ela fazia o mais próximo: queria mostrar o desenho e desenhava outro. Entrou "esperar" em `livre.PODE`: a página fica no caderno (`livre.esperam`), o celular não chama, e o tempo livre acaba ali. Na próxima fala dele, chega em O QUE EU AINDA QUERO (`livre.responde`); depois da conversa a marca é a de sempre (`SEGUIU`), e se ela ainda quer, guarda de novo. Medido antes no Intelecto do PC, 5 vezes, com situações inventadas: desenhar outra vez caiu de 4 para 1.
- **O dia dela não é uma lista de ordens (27/12 05:29)**: `livre.vivi` trazia, antes de ela querer qualquer coisa, "o senhor disse X, e eu fiz Y. Está feito" para cada pedido do dia (15 linhas às 05:19). A mesma coisa já chegava pela conversa e pela busca dela (`livre.lembra`). Saiu dali; no caderno e nas conversas nada mudou. Medida antes, no registro do PC: quis "ser útil, parceria…" em 1 de 14 vezes conversando e em 18 de 25 sozinha.
- **O boletim também se mostra (27/12 06:14)**: ela queria mostrar as notas e só tinha como mostrar desenho; ficava falando das provas. `livre.fotografa_o_boletim` põe numa foto as notas que a Central já mostra (`aula_ao_vivo.boletim`), pela mesma folha e a mesma entrega da foto do caderno (`_papel`, `_revela`), e a ferramenta `foto_do_boletim` devolve a ela as notas de hoje em palavras.
- **O querer que amadurece (27/12 16:31)**: depois de cada conversa, `livre._vive` fechava o que ela tinha guardado antes de ela reler, e a vontade recomeçava do zero; e, na hora de falar, ela queria a coisa sem dizer qual: oferecia, ou copiava a fala de antes. Só nas funções que já existiam: ela relê o que guardou antes de querer de novo (`livre._vive`: tinha); no tempo livre diz do que gostou, ou não, e isso vai ao diário e volta por `livre.lembra` (página `escrever`, sobre: gosto); conversando, `maior.quer` pede `desenvolve` antes da `fala` (qual, e como começa); e "falar" diz que o que se faz com palavras acontece na própria fala. O livro: tempo-livre, capítulo 1. A prova dos fios: `provas/prova_um_cerebro.py`. Com um estudo rodando não há tempo livre depois da conversa, e o gosto daquela hora não é anotado.
- **O pensamento (27/12, 17:55)**: conversando, ela ia de quem é direto para o querer, e o que pensava se perdia: o bilhete da peça de cima tinha um lugar só, e o pensamento novo apagava o de antes (escolheu uma fruta em segredo, deu a segunda dica e não sabia mais qual era). Agora, em `maior.quer`: 1º tempo, `penso` (o que aconteceu ao lado do que tinha em mente, e o que acha disso; era `vi`, que saía na conversa), que vai junto para o 2º; 2º tempo, `desenvolve` (escolhe a coisa) e `trama` ([{penso, digo}]: pensa um pedaço e diz um pedaço; a `fala` é a soma dos `digo`, e só eles aparecem no balão: `_ao_escrever`). O que pensou fica no caso da fala (`pensou`: aprende.caso, até 700 letras) e volta antes dela no fio, só para ela (`bibliotecaria.fio`: 'o que o robô pensou, e só ele sabe'), também na leitura da frase. Medido com o Intelecto do PC (`work/esbocos/o-que-fazer/vontade.py N jogo trama`), 4 jogos: escolheu e lembrou em 4 de 4 (antes, 1 de 4), entregou o segredo 1 vez em 16 falas, e disse ao dono que ele acertou em 1 de 4; ~10 s por fala (antes ~7). Só o pensamento antes, sem a trama: a fala não o seguia. Só a trama, sem `desenvolve`: começava sem ter escolhido. A prova dos fios: `provas/prova_um_cerebro.py`.
