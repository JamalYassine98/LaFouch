# A MEMÓRIA DA STELLA — como ela é e como o Intelecto a usa

**Este é o lugar ÚNICO do estudo da memória** (dono 19/12: "você vai guardar NO MESMO local, atualizar o seu estudo ali mesmo, quando você
muda algo, você atualiza ali, do mesmo jeito que atualiza o circuito. Assim não preciso ficar pedindo tantas vezes"). Mudou a memória, o
jeito de o Intelecto usá-la, ou medi algo novo → muda AQUI, no mesmo passo. Sem propostas soltas: aqui fica o que É e o que foi ACHADO.
Lido no código e medido no PC em **19/12/2026 ~05:00** (a TRACO). O desenho do sistema inteiro: work/esbocos/sessoes-potenciadas/circuito.png.

## 1. O que a memória guarda (medido no PC, 19/12)
| O quê | Onde | Quanto | Para que serve |
|---|---|---|---|
| **FICHAS** (as situações: "o dono diz bom dia") com os JEITOS de dizer | `assuntos` | 9.279 fichas · 118.703 jeitos | reconhecer o que a frase quer dizer |
| **RESPOSTAS PRONTAS** (lição com `resposta`, presa a uma ficha) | `licoes` | 97.790 (todas menos 2 vêm da colheita) | responder na hora, sem motor |
| **REGRAS** (lição só com texto: um conselho) | `licoes` | 109 · **valendo 55** (41 dos livros, 14 do Estuda) | vão escritas na pergunta ao motor |
| **CASOS** (cada frase vivida: o pedido, a resposta, quem respondeu, o veredito) | `conversa` (memoria/argus.jsonl) | 505 do Argus | exemplos para o motor; de onde o Estuda tira os itens |
| **A FILA DO ESTUDO** (o que ela não soube; a folha) | `estudo` | 6.249 linhas · 77 na fila | o Estuda e o professor |
| os fatos da loja (`fatos` na ficha) | `assuntos` | **0 fichas com fato** | o mecanismo existe e está vazio |
| os livros (conhecimentos/*.md), os planos, as camadas, o índice | arquivos do projeto | — | os livros viram REGRAS; o resto é para as sessões e a consulta |
Marcas da ficha: `categoria` (3.274 são "trabalho"), `para` (dono · cliente · todos), `lingua`, `resolve` (657 fichas dizem o que resolve:
conversa 325 · sessão 257 · ferramenta 75), `nao_e` (o "parece mas não é": 5 fichas), `aulas`/`aulas_de` (o carimbo).

## 2. O caminho de uma frase (quem decide o quê) — `central/vigia` → `aprende.pronta` → `pede_stella.conversa`
1. **O comando do dono** ("Argus, aprende: …", "resposta: … = …", "fato: …", "mudou: …") — `aprende.comando`: entra na hora.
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
- **O catálogo** (o menor) relê sozinho as fichas que mudaram (`ciclo._catalogo` → `treina.refaz_gavetas`). O maior não treina.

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
6. **Regras paradas no meio:** 14 `pendente` de "sessão" e 5 de "argus" (ninguém aprova: o Argus não pede mais aprovação desde 18/12);
   27 `aprimorada` do Estuda (versões velhas da mesma regra, reescritas a cada item).
7. **A lógica do conferidor de fontes está viva e em conflito** com a pergunta ao motor (os blocos novos que ele não conhece) —
   work/esbocos/sinais-do-estuda/ESBOCO.md e colheita-fila-de-entrada/ESBOCO.md (as 4 propostas de lá o dono recusou: "são todas emendo").

## 6. O que NÃO sei / não conferi
- Quantas das 97.790 respostas já foram usadas alguma vez: o contador diz 9 (52 usos) — desconfio do contador (a fala montada pelo maior
  pode não contar); as regras contam 1.426 usos (vão em quase toda pergunta ao motor).
- Quais fichas a Memória escolheu ERRADO sem ninguém reclamar (sem veredito, não há como saber pelos casos).
- Como a memória se comporta para o CLIENTE (hoje só a conversa do dono passa pelo Intelecto).
- O que o motor faz de fato com as regras que recebe (se as segue).
