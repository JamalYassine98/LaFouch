# A colheita como FILA DE ENTRADA; a escola estuda da MEMÓRIA — análise da TRACO, 18/12 (NADA implementado)

## As palavras do dono (18/12)
"você usa colheita ou a memória?" · "a colheita devia ser como uma lista que você (claude) olha antes de colocar na memória para ela ter mais
fichas. O que acha? E depois de colocar ela fica limpa." · "Analize isso".

## Como é hoje (lido no código em 18/12)
- **A colheita** = 9.763 situações em arquivos do projeto (work/stella/escola/intelecto/colheita/<ofício>/<categoria>.jsonl, 21 MB): cada
  linha tem o ofício, a categoria, o grupo, a língua, para quem, a situação, o assunto, os jeitos de dizer e as respostas.
- **A entrada na memória** já é uma só: `estudo.junta_colheita(pasta)` → `aprende.colhe` (a situação vira a ficha, as respostas viram lições
  "colhidas"; a mesma situação de novo SOMA o que é novo). O que a memória não decide sozinha vai ao Estuda: o jeito que serve a duas
  situações (as 4.121 "dúvidas" que ninguém lê), a situação sem etiqueta e a marcada "para o dono".
- **A memória** tem hoje 9.271 situações (vista no PC) — NÃO as 9.763 dos arquivos: as duas já são diferentes (não conferi linha a linha por quê;
  parte é o que foi "para o dono"/sem etiqueta, parte são as junções feitas nos arquivos depois de entrar — juntar.py `mesmas`/`repetidas`
  mexe nos ARQUIVOS, e entrar de novo só soma: o que foi juntado ou tirado nos arquivos não sai da memória).
- **Quem lê os ARQUIVOS da colheita hoje (tudo da escola):** supergerar.py (as provas e lições de 5 matérias: montar, situação, limites, real,
  língua) · medir.py (a separação da prova) · mede_achar.py · treina.py (as aulas do menor) · micro.py · lora.py · mede_um_intelecto.py ·
  intelecto/ouvir.py · lingua_vocab.py (o vocabulário e os moldes). Nenhum programa da conversa lê os arquivos.
- **O precedente:** em 17/12 o catálogo passou a ser feito "da própria memória" (`treina.da_memoria`) porque "as gavetas do cérebro eram
  uma cópia da colheita de 14/12 e o livro novo ficava invisível". É o mesmo defeito, já consertado uma vez, numa peça só.

## O que a proposta resolve
1. Uma fonte só (a memória): acaba a segunda cópia que diverge.
2. O que ela estuda é o que ela usa: a prova monta a mesa como a conversa (as fichas de quem fala e para quem fala), e a limpeza da memória
   vale na prova na hora.
3. O erro é pego na porta: o jeito na ficha errada é corrigido uma vez, na entrada.
4. As 4.121 dúvidas ganham leitor: são exatamente "o que a memória não decidiu na entrada".

## Os cuidados (o que pode dar errado)
1. **A prova precisa de chão firme.** A memória muda todo dia; uma prova que muda junto não compara uma nota com a outra. A prova GUARDADA
   tem de ser uma lista parada (a fala + as fichas que valem, revista pelo professor) presa à CHAVE da ficha; só a lista de candidatas vem
   da memória viva.
2. **A ordem.** Os 9 programas da escola leem os arquivos. Esvaziar antes de trocá-los quebra a escola. Primeiro UM leitor da memória para a
   escola (o `da_memoria`, que já existe, vira o único) e cada programa passa a usá-lo — os que são medidas antigas vão para os obsoletos em
   vez de serem trocados. Só depois os arquivos saem (com a cópia da regra 8 e a conferência "o que está nos arquivos está na memória").
3. **O tamanho da leitura do professor.** 4.121 dúvidas não se leem de uma vez. Mas a maioria é "o jeito serve a duas situações" — e com a
   aula "quais fichas servem" isso deixa de ser conflito (um jeito PODE ser de duas fichas). O que sobra para ler é o jeito na ficha ERRADA.
   Medir antes: quantas das 4.121 somem com a regra nova.
4. **Quem não tem PC.** A memória mora na nuvem e no PC; a sessão (o professor) só a lê pela pasta do PC. A leitura do professor precisa de
   um jeito de ver a fila e a memória sem depender do PC ligado (ou aceitar que só se revisa com ele ligado — como o resto da escola).
5. **O que é da memória mas não é de estudar.** As fichas que o dono ensinou e as lições de uso não têm situação/categoria: a escola continua
   a usar só as da colheita (`aprende.na_escola`), como hoje.

## O que eu não sei (medir/ler antes)
- A diferença exata entre os arquivos (9.763) e a memória (9.271): quais situações e por quê.
- Quantos dos 9 programas ainda são usados (alguns são medidas feitas uma vez).
- Se o corpo da nuvem usa algo dos arquivos (li que não; não rodei).

## A ordem que eu faria (cada passo com o sim do dono)
1. A diferença arquivos × memória (só leitura). 2. O leitor único da memória para a escola + a prova guardada parada e revista.
3. A prova da situação montada como a conversa (quem fala, 14 fichas) — o juiz reaprende aí. 4. A fila de entrada com a leitura do professor.
5. Os arquivos saem (cópia antes).

## PARTES 1 E 2 — FEITAS NO CÓDIGO (18/12 noite; dono: "Ta errado, pq q colheita é só nossa folha para alimentar em grande quantidade a memória, os testes deviam ser da propia memoria" · "Sim" às partes 1 e 2)
- **Quem usava a colheita (lido):** o ciclo (joga os arquivos na memória quando mudam — o papel certo) · o treino automático do menor · as
  provas de 5 matérias do maior (supergerar) · as lições e a prova do juiz (feitas pelo LoRA, dos arquivos) · o vocabulário das línguas.
- **Parte 1 — o leitor único:** `escola/medir.da_memoria` (cada ficha da memória no formato das situações da escola). O catálogo
  (`treina.da_memoria`) lê por ele; saiu a leitura repetida.
- **Parte 2 — a prova da situação sai da memória, montada como a conversa:** `supergerar.gerar_situacao` não recebe mais a pasta da
  colheita: a fala é um jeito real de uma ficha da memória, de quem fala (o dono) ao robô que responde, e a lista é A MESA que a conversa
  monta (`aprende.mesa` — extraída do `_do_intelecto`, um lugar só; `aprende.candidata` = como a ficha aparece na mesa): até 14, a mais
  perto primeiro, sem as gêmeas. A escola do juiz (`juiz.perguntas`) faz as 2.000 lições e as 300 da prova guardada UMA vez e as deixa
  paradas no PC (juiz/perguntas-*.jsonl); o que ela lê fica em juiz/estado-memoria.pt; a trava só compara notas da MESMA prova.
- **O que a memória tem (visto no PC):** 9.271 situações, metade em português e metade em espanhol; a maioria "para o dono" (a escola
  antiga só usava ~300 de cliente da Lulinet em português).
- **Provado aqui:** o leitor e o gerador com uma memória de mentira (a mesa de 14, o treino × a prova, o "nenhuma"); prova_aprende 190/190.
  **NÃO rodado ainda com a memória de verdade** (precisa do PC e do catálogo): vem depois da leitura que está rodando.
- **Faltam:** as outras 4 matérias, o treino do menor (medir.separa) e o vocabulário (parte 3 e 4); a entrada com a leitura do professor (5).
- **A ver:** na mesa da conversa a ficha certa costuma vir no começo da lista (o catálogo põe a mais perto primeiro) — a prova fica como a
  conversa é; se isso facilitar demais, aparece na nota.

## PARTES 3 E 4 — FEITAS NO CÓDIGO; A MESA SORTEADA (18/12 noite; dono: "é só sortear as fichas na hora da prova" · "Continue as partes restantes e atualize a escola")
- **A mesa sorteada:** na prova da situação as fichas da mesa vão em ordem sorteada (o catálogo põe a mais perto primeiro).
- **Parte 3:** `medir.situacoes` = as situações da escola, da memória — a fonte de TODOS os geradores do supergerar (montar, limites, língua
  real, língua certa: os 5 laços que liam os arquivos saíram) e da separação da prova do menor (`medir.separa`: o treino automático do
  catálogo e o ouvido leem por ela). `lado.py` idem. As três medidas feitas uma vez (micro, mede_achar, mede_um_intelecto) → work/obsoletos.
  O gabarito das gavetas (lido pelo professor em 12/12) saiu da pasta da colheita: escola/intelecto/gabarito-das-gavetas-1.jsonl.
- **Parte 4:** o vocabulário das línguas e os moldes (`lingua_vocab.py`) leem `medir.situacoes`.
- **Quem ainda lê os arquivos da colheita:** só a ENTRADA (`cerebro/ciclo.py` → `estudo.junta_colheita`) e a ferramenta dela (`colheita/juntar.py`).
- **Provado aqui (memória de mentira):** o leitor, a separação, a prova da situação (mesa de 14 sorteada), a língua real, o vocabulário.
  Limites, língua certa e montar pedem situações de verdade (ex.: 'comparar-pecas'): só no PC. **NADA rodou com a memória de verdade.**
- **A CONFERIR NO PC (confere_escola.py, só lê):** o que a memória dá à escola; a diferença arquivos × memória; cada gerador; a separação;
  o vocabulário. A separação da prova do menor MUDA uma vez (os jeitos da memória não têm o nome da robô: outros 20% guardados) — a nota do
  menor de antes não se compara com a de depois.
- **Parte 5 (a entrada com a leitura do professor; a folha limpa): NÃO feita.** Só depois de o PC confirmar as partes 1–4 — esvaziar antes
  quebraria o que ainda não foi visto rodar. Cópia: ramo backup-2026-12-18-antes-escola-da-memoria.

## A "DICA DE OURO" DO DONO (18/12 19:1x) — a elaborar
"Lembra que você falou que a stella pode estudar com outra entrada? E se tudo ir para a colheita?"
- HOJE a memória tem várias portas: a colheita (em quantidade) · o aprender com o uso (o elogio que ela leu, as 3 iguais de cortesia) · as
  lições do Estuda · o que o dono ensina · os livros · as aulas da conversa (é esta / não é esta).
- A IDEIA: tudo o que é NOVO cai primeiro na folha (a colheita); o professor lê; só então entra. Uma porta só.
- O QUE RESOLVE: as ligações que faltam (5, 6, 7, 13: o que o motor acerta, a conferência que discorda, a resposta da sessão, o nunca visto)
  ganham destino simples — "vai para a folha"; nada entra sem leitura (a sujeira das 29 reescritas não teria entrado); menos gente
  gravando a memória (a briga dos dois gravando diminui).
- OS CUIDADOS: (1) a palavra do DONO não espera professor — o que ele ensina e o que ele julga entram na hora; (2) a folha precisa morar
  onde o cérebro consegue escrever (a conversa roda no PC e na nuvem, não escreve no projeto): um caderno da memória, não arquivos do git —
  aí "fica limpa" é natural (a linha sai quando entra); (3) a memória só aprende quando o professor lê (PC ligado e uma sessão acordada):
  mais devagar que hoje; (4) o tamanho da leitura.
- ACHADO À PARTE: provas/prova_ciclo.py travou aqui às 19:20 — a prova chama o resumo do dia, que chama um motor de verdade pelo plano
  (não é das mudanças de hoje: depende da hora em que roda). A ver.

## ANÁLISE: COMO É AGORA × "TUDO VAI PARA A COLHEITA" (dono 18/12 19:3x: "Analiza primeiro o jeito que é agora, e o que propus?")
### Como é agora — as portas por onde algo ENTRA na memória (lido em memoria/aprende.py e memoria/estudo.py: quem grava lições e fichas)
| # | A porta | Quem origina | O que entra | Quem deixa entrar | Quando |
|---|---|---|---|---|---|
| 1 | `ensina` · `decide`/`comando` · `fato` · `ficha` | o DONO | o que ele ensina, aprova ou recusa | ele | na hora |
| 2 | `veredito` (+ `ensina_pronta`) · `desaprende` | o DONO | o elogio ensina a resposta; a reclamação desfaz | ele (o Intelecto lê o veredito) | na hora |
| 3 | `ensina_gaveta` pelo veredito | o DONO | "é esta ficha" / "não é esta" (aula) | ele | na hora |
| 4 | `colhe` ← `estudo.junta_colheita` (o ciclo) | as SESSÕES (arquivos da colheita no projeto) | situações: jeitos + respostas, em quantidade | ninguém: o arquivo mudou, entra | sozinho |
| 5 | `le_livros` (o ciclo) | as SESSÕES (os livros do projeto) | o saber dos livros | ninguém: o livro mudou, entra | sozinho |
| 6 | `colhe` ← robos/argus/motor/mapa_telas | o ARGUS (o mapa das telas) | fichas das telas | ninguém | quando o mapa roda |
| 7 | `aprende_do_uso` (+ `ensina_pronta`) | ELA, na conversa | a resposta de cortesia que o motor deu 3 vezes igual | uma regra de programa (3 iguais, sem número) | na hora |
| 8 | `estudo.faz` / `faz_frase` | ELA, no Estuda | a lição (uma REGRA em texto) ou as frases de uma situação | uma regra de programa (3 respostas do motor concordam + a prova não piora) | no tempo livre |
| 9 | `ensina_gaveta` ← `estudo.faz_escolha` e ← pede_stella | ELA (o motor diz "qual era") | "é esta ficha" (aula) | uma regra de programa (3 concordam; ou quem pensou disse) | no tempo livre / na hora |
(Fora disso só há contas: os usos e as aulas estudadas.)

### O que o dono propôs
Tudo o que é novo cai primeiro na folha (a colheita); o professor (a sessão) lê; só então entra na memória; o que entrou sai da folha.

### O que muda em cada porta
- **1, 2, 3 (a palavra do dono): não mudam** — entram na hora (o professor não fica na frente do dono).
- **4, 5, 6 (o que as sessões e o Argus mandam): já são "folha"** — falta a leitura antes de entrar (hoje o arquivo mudou, entrou) e
  esvaziar depois.
- **7, 8, 9 (o que ELA aprende sozinha): é aqui que a proposta muda de verdade.** Hoje três regras de programa diferentes deixam entrar,
  direto na memória. Passam a ESCREVER NA FOLHA: a resposta que agradou, a lição do Estuda, o "era esta ficha". E as ligações que faltam
  (5, 6, 7, 13 do ESTUDO: o que o motor acerta, a conferência que discorda, a resposta da sessão, o nunca visto) entram pela mesma folha.

### O que se ganha
1. De 6 portas automáticas para UMA entrada (mais a palavra do dono). 2. Um só "quem deixa entrar": a leitura com a memória na frente, no
lugar de três regras de programa. 3. As ligações soltas ganham destino sem código novo de entrada em cada uma. 4. Menos gente gravando a
memória (hoje: a conversa, o ciclo, o Estuda, o Argus). 5. A sujeira é pega antes (as reescritas, o jeito na ficha errada).

### O que não cabe direto / precisa de decisão
1. **Duas coisas diferentes entram hoje:** FRASES (jeito + resposta de uma situação — o formato da colheita) e REGRAS (a lição em texto do
   Estuda: "se o dono repete a pergunta, não repita igual" — vai aos motores como saber, não é resposta de ficha). A folha precisa aceitar
   os dois tipos, ou as regras continuam com a porta delas.
2. **Onde a folha mora:** as portas 7–9 escrevem de dentro da conversa (o PC ou a nuvem), que não escreve no projeto; as 4–6 vêm de
   arquivos do projeto. Uma folha só = um caderno da memória (a nuvem + a cópia do PC); os arquivos das sessões caem nele (o ciclo, que
   hoje os joga na memória, passa a jogá-los na folha).
3. **Como o professor lê e responde:** a sessão só alcança a folha pelo PC ligado (a pasta) — ler é fácil; o "pode entrar" volta como um
   pedido. Sem PC, a folha espera (como a escola toda).
4. **O que ela faz enquanto a folha espera:** nada muda na conversa — ela responde como hoje; só não usa ainda o que está na folha.
5. **O tamanho:** hoje as portas 7–9 produzem pouco (o Estuda: 5 itens em 18/12); a colheita em quantidade é que pesa (milhares): aí a
   leitura é por amostra + o que a memória marca como conflito.

### O que eu NÃO conferi
A porta 6 (mapa_telas) e a 5 (livros) em detalhe; quantas lições cada porta 7–9 já pôs na memória; o custo de ler a folha pelo PC.

## A PORTA 7 SAIU (dono 18/12 19:5x: "Tira esse cortesia repetida três vezes é inutil")
Feito no código: a resposta dada igual 3 vezes não entra mais sozinha na memória, e o Argus não pergunta mais "Guardo essa resposta?"
(`aprende.aprende_do_uso` ficou só com o ELOGIO do dono; saíram `APRENDE_EM`, o "sim/não" do `decide` e a chamada do vigia). Cópia: ramo
backup-2026-12-18-antes-tirar-tres-iguais. prova_aprende 176/176 (saíram os casos da porta; entraram os de que ela não existe mais).
Das portas automáticas ficam CINCO: a colheita, os livros, o mapa das telas, a lição do Estuda e o "era esta ficha".

## AS PORTAS QUE SOBRARAM, ESTUDADAS: HÁ COISA REPETIDA (dono 18/12 20:0x: "as outras 5 portas eu quero que estude pq sinto que é coisa repetida")
**Correção minha:** a porta "o mapa das telas" NÃO existe — `robos/argus/motor/mapa_telas.colhe` é outra função com o mesmo nome (mede o
código que roda nas telas; não grava na memória). As portas automáticas são QUATRO: a colheita, os livros, o Estuda (regra e frase) e a
dúvida respondida.

### O que ENTRA na memória são só DOIS tipos de coisa
- **FRASE** = uma ficha + jeito(s) de dizer + resposta(s). · **REGRA** = uma lição em texto (vai aos motores como saber).

### Quem ESCREVE cada tipo (lido em memoria/aprende.py e memoria/estudo.py)
| O tipo | A função | Quem a chama | O que faz |
|---|---|---|---|
| FRASE | `colhe` | a colheita (o ciclo) · o Estuda de frases (`faz_frase`) | N jeitos + N respostas → a ficha (nomes) + lições "colhidas"; confere o jeito que está em DUAS fichas (vira dúvida) |
| FRASE | `ensina_pronta` | o dono ("resposta: … = …") · o elogio dele | 1 pergunta + 1 resposta → a ficha (nomes) + 1 lição com a resposta; NÃO confere o jeito em duas fichas |
| FRASE | `ensina_gaveta` | o veredito do dono · a dúvida respondida (`faz_escolha` e `pede_stella`) | 1 jeito → nome da ficha certa, e "não é" das outras; NÃO confere o jeito em duas fichas |
| REGRA | `ensina` | o dono · o professor · os livros (`le_livros`) | 1 lição em texto, já valendo; a mesma de novo troca a anterior |
| REGRA | `estudo.faz` | o Estuda | monta a lição À MÃO e grava direto (não passa pelo `ensina`), com o próprio "aprimora a parecida" e a prova antes/depois |

### O que está repetido
1. **Três funções guardam FRASE** (pôr um jeito e/ou uma resposta numa ficha), cada uma com o seu código. Só uma (`colhe`) confere se o
   jeito já é de outra ficha — as outras duas podem criar exatamente o "jeito em duas fichas" que depois vira dúvida ou sujeira.
2. **Duas funções guardam REGRA:** `ensina` e o `estudo.faz` (que refaz a lição à mão em vez de chamar o `ensina`).
3. **A mesma dúvida ("é a X ou a Y?") é respondida de dois jeitos:** na hora, por quem pensou a resposta (1 resposta basta —
   `pede_stella`) e no Estuda (3 respostas têm de concordar — `faz_escolha`). Mesma pergunta, dois rigores.
4. **As travas de entrada estão espalhadas, cada porta com a sua:** "3 respostas concordam" (em `faz` e em `faz_escolha`, escritas duas
   vezes) · a trava do fato/cortesia (em `faz_frase` e em `aprende_do_uso`) · o jeito em duas fichas (só no `colhe`).

### O que isso muda na ideia da folha
A folha não precisa de "cinco portas": precisa de DOIS tipos de linha (frase · regra), cada linha com o carimbo (de quem veio · para quem
vale), e de UMA entrada por tipo, com as travas num lugar só. O natural: a FRASE entra por uma função (a `colhe`, que já sabe lidar com 1
ou N jeitos e respostas e já confere o conflito) — `ensina_pronta` e `ensina_gaveta` passam a chamá-la; a REGRA entra pelo `ensina` — o
Estuda passa a chamá-lo. A dúvida respondida fica com um rigor só.

### NÃO conferido
Rodar isso (é leitura do código); o detalhe de `aprimora`/`parecida` do Estuda e das contas de aulas (`aulas`, `nao_e`) que a função única
teria de carregar; quantas vezes cada porta já gravou na memória de verdade.

## JUNTAR AS FUNÇÕES REPETIDAS — PARTE A FEITA (a REGRA); ACHADO ANTES DA PARTE B (dono 18/12 20:0x: "Ok continue")
- **Parte A (feita):** a lição do Estuda entra pelo `aprende.ensina` (o caminho de quem ensina uma regra: o dono, o professor, os livros);
  o Estuda não a monta mais à mão. prova_estudo 72/72. Cópia: ramo backup-2026-12-18-antes-juntar-entradas.
- **ACHADO (visto na memória do PC, 18/12 19:57):** dos 119.408 jeitos guardados, **1.672 têm exatamente 60 letras — foram CORTADOS na
  entrada** ("ey , mira qué cambió entre la pantalla de antes y la de ahor"). E há jeitos com o resto do nome do robô tirado ("ey , …",
  "oye , ¡buenos días!"). Vem de "pôr um jeito na ficha" estar escrito em QUATRO lugares, cada um com a sua regra: `colhe` corta em 60 ·
  `ensina_gaveta` recusa o de 60 ou mais · `ficha()` (usada pelo `ensina_pronta`) tem a dela · e a limpeza do {robo} é só do `colhe`.
  Importa MAIS agora: a prova passou a sair da memória, então a fala cortada vira pergunta de prova.
- Os arquivos da colheita ainda têm as frases INTEIRAS (não foram esvaziados): dá para consertar a memória a partir deles.
- **Parte B (a fazer, com o sim do dono — muda o que fica guardado):** UMA função põe o jeito na ficha (sem cortar frase; a mesma regra
  para todos) e as três de FRASE passam por ela; depois, consertar os 1.672 cortados a partir dos arquivos (com cópia).

## PARTE B FEITA NO CÓDIGO (dono 18/12 20:1x: "Sim"): UM LUGAR PÕE O JEITO NA FICHA
- `aprende._jeito` = a regra de um jeito de dizer (a frase INTEIRA, sem o lugar do nome do robô nem a vírgula dele, até 200 letras; comprido
  demais ou só o nome: não é jeito) · `aprende._poe_jeitos` = o lugar único que o põe na ficha (não repete as mesmas palavras).
  A colheita (`colhe`), a ficha que o dono ensina (`ficha`, usada pelo `ensina_pronta`) e a aula do "é esta" (`ensina_gaveta`) passam por ele;
  saíram os três cortes em 60 e a recusa do "60 ou mais"; o Estuda de frases não corta mais em 200.
- LIDO: o limite de 60 não servia a nada na busca (os nomes são lidos palavra a palavra): era só o tamanho de um "nome de assunto".
- Provas: prova_aprende 180/180 (4 casos novos do lugar único) · estudo 72/72 · chat_pc 28/28 · casos 15/15 · cérebro 35/35 · uma_stella 13/13.
- **O conserto da memória** (os 1.672 cortados e as vírgulas soltas): `conserta_jeitos.py` — troca, na ficha, a forma antiga de cada jeito
  pela inteira, a partir dos arquivos da colheita. A rodar no PC depois da fila, com cópia de assuntos.jsonl e a contagem antes/depois.
  Cuidado conhecido: outro programa pode gravar a memória antiga por cima (foi o que desfez a limpeza das 170) — conferir de novo depois.

## A ESCOLA COM A MEMÓRIA DE VERDADE — CONFERIDA NO PC (18/12 20:12, confere_escola.py, só leitura)
- A memória dá à escola **9.271 situações**: para o dono 3.112 pt + 3.120 es · para cliente 1.315 pt + 1.371 es · para todos 175 + 178.
  Sem resposta valendo: 0 · **sem nenhum jeito: 16** · **sem o assunto em palavras: 833**.
- **Arquivos × memória:** os arquivos têm 9.568 situações. Só nos arquivos: 323 = 164 "para o dono olhar" + 159 "sem etiqueta" (nunca
  entraram, como desenhado). **Só na memória: 26** — situações que foram JUNTADAS nos arquivos depois de entrar (as gêmeas de 17/12:
  "diz-ate-a-proxima", "cliente-diz-tchau-simples"…) e continuam separadas na memória: a junção feita na folha não chegou à memória.
  Jeitos: 145.284 nos arquivos · 119.408 na memória (os que estão em duas situações não entram).
- **Os 5 geradores rodam com a memória:** situação (a mesa de 14, sorteada), limites, língua real, língua certa, montar a fala.
- A separação da prova do menor: pt 4.602 situações (46.675 jeitos de treino · 10.729 guardados) · es 4.669 (48.862 · 11.572).
  O vocabulário das línguas: pt 1.089 · es 704.
- **A contagem do conserto dos jeitos (conserta_jeitos.py, sem gravar):** hoje 119.408 jeitos, 1.672 com 60 letras exatas e 5.569 com a
  vírgula solta. O conserto mexe em 3.557 fichas e troca 6.913 jeitos; ficam 118.701 jeitos (707 viram repetidos e somem), 205 com 60
  letras (não vêm da colheita ou têm 60 de verdade) e 27 com vírgula solta.

## DECISÕES DO DONO (18/12 20:2x) — a ordem e a folha
- "antes de mexermos o juiz proponho terminar a questão da colheita" → a colheita primeiro, o juiz depois (ele se ensina com a memória limpa).
- A ordem: 1 a trava dos dois gravando (o A, "pela vez") · 2 o conserto dos jeitos · 3 a folha (o carimbo, as portas escrevem nela, a
  entrada com as travas num lugar só) · 4 esvaziar os arquivos antigos.
- As REGRAS do Estuda também passam pela folha: "1. Sim".
- A leitura do professor: "proponho ele encher até certo ponto, e dali você faz" — a folha enche até **100 linhas** e aí o plantão do PC
  abre sozinho o pedido da leitura para a sessão no PC ("Concordo" ao ponto e a autorizar o disparo; gasta do plano só na hora da leitura).
  "essa revisão ou dúvida infelizmente não acho que tenha forma de fazer de forma automática."

## O CONSERTO DOS JEITOS — FEITO NA MEMÓRIA (18/12 20:57, pedido traco-1218-jeitos-conserta; dono: "sim")
- Cópia antes: central/aprendizado/copias/assuntos-antes-consertar-jeitos-2026-12-18.jsonl (9.279 linhas, conferida igual).
- ANTES: 9.279 fichas · 120.535 jeitos · 1.691 com 60 letras exatas · 5.569 com a vírgula solta.
  (Eram 119.408 às 20:14: a entrada nova, sem o corte, já tinha somado as frases inteiras ao lado das cortadas.)
- Mexidas 3.557 fichas, trocados 6.913 jeitos, gravado PELA VEZ (guarda.muda).
- DEPOIS, relido da memória: 9.279 fichas · **118.702 jeitos · 205 com 60 letras · 27 com a vírgula solta** · o jeito mais comprido: 98 letras.
- Conferido de novo 2 min depois na cópia do PC: igual (ninguém gravou a memória velha por cima). A conferir outra vez mais tarde.

## A FOLHA, PARTE 1 — O CARIMBO: O QUE JÁ EXISTE (lido 18/12 21:0x; nada mexido)
- O dono (18/12 21:0x): a sessão da nuvem ("cofre") se chama Claudinho "e é você" — as regras da nuvem para o caderno da folha são trabalho
  desta sessão, pelas regras desse papel (a prova das regras; publicar só pelo caminho aprovado).
- **Quem chega à memória hoje:** só a conversa do DONO (o app: central/vigia.py, ponte_stella.py, robos/argus/motor/pede_stella.py). Nenhum
  deles passa `quem='cliente'`; o `quem` que aparece no pede_stella é "de quem são as mãos". O site dos clientes não usa esta memória hoje
  (lido; não segui as funções da nuvem).
- **O carimbo já existe em parte: o campo `de` da lição** (dono · professor · livro · stella · uso · colheita) e `fonte`/`de` da ficha.
  Os buracos: (1) `ensina` e `ensina_pronta` têm `de='dono'` como PADRÃO — quem esquece de dizer vira "o dono"; (2) o CASO não guarda quem
  falou; (3) o JEITO posto numa ficha não diz de onde veio (a aula do dono e a do motor ficam iguais).
- **A proposta (melhorar o que existe, sem campo novo):** o carimbo é o `de`; deixa de ter padrão (quem grava diz quem é); o caso passa a
  guardar a porta (`quem`); a aula do "é esta ficha" leva o `de` de quem ensinou. Precisa ler um a um os que chamam `ensina`,
  `ensina_pronta` e `ensina_gaveta` antes de mexer.

## A FOLHA, PARTE 1 — O CARIMBO: FEITO NO CÓDIGO (18/12 21:2x; dono: "segue aqui")
Lidos um a um os que chamam as três funções (são 10 chamadas, mais as das provas). Melhorado o que existia, sem campo novo de carimbo:
- `ensina` e `ensina_pronta`: o `de` é OBRIGATÓRIO (saiu o padrão 'dono'). Os comandos do dono dizem `de='dono'`; o Estuda `stella`; os
  livros `livro`; o elogio `uso`.
- `caso(…, quem=)`: o caso guarda a PORTA por onde a fala chegou; o vigia (o app do dono) diz `quem='dono'`.
- `ensina_gaveta(…, de=)`: a aula leva quem ensinou — o veredito do dono (`dono`), o Estuda (`stella`), quem pensou a resposta na conversa
  (`motor`); a ficha conta as aulas de cada um (`aulas_de`, pela função única `_aula`).
- Provas: prova_aprende 183/183 (3 casos novos: sem carimbo ninguém grava; o caso guarda a porta; a aula do dono e a do motor ficam
  diferentes) · estudo 72/72 · cérebro-nuvem 34/34 · chat_pc 28/28 · casos 15/15 · uma_stella 13/13 · cérebro 35/35 · pensa_confere 6/6.
- NÃO conferido: no PC, numa conversa de verdade (o caso com `quem`); os casos e as aulas de ANTES ficam sem a marca (não há como saber).

## A FOLHA, PARTE 2 — ONDE ELA MORA: ESTUDO ANTES DE MEXER NAS REGRAS (18/12 21:3x; nada mexido)
Lido: o cérebro mora na CASA DA STELLA (projeto lafouch-stella); as regras dela (firestore.stella.rules) são MONTADAS do firestore.rules pelo
tools/regras-teste.py, provadas pelo Argus da nuvem (setor_nuvem/casa_vivo.mjs: a lista dos cadernos permitidos, com as travas) — e NENHUM
robô as publica: o `publicar-nuvem.yml` só publica na loja e no teste. Um caderno novo ('folha') pede: mudar o firestore.rules, remontar,
acrescentar os casos na prova da casa, e o DONO publicar as regras da casa à mão.
**A alternativa, sem caderno novo:** a folha morar no caderno que já existe para "o que espera antes de entrar" — a fila do Estuda
(`stellaAprendizado/estudo`), com um estado próprio. É lá que já estão as 4.121 dúvidas da entrada da colheita. Precedente: em 12/12 o
caderno à parte `colhido` SAIU ("a memória é uma só", "você não vai criar função duplicada"). O Estuda só pega os itens em 'fila': o que
estiver em outro estado ele não toca. Sem regra nova, sem publicar nada.
A decidir com o dono.

## A ESCOLA ANTES DA MEMÓRIA (dono 19/12 — viu no fluxograma "uma falha grave": "se ela errar por conta do novo conhecimento?")
As palavras dele: "ONDE TEM ENTRADA: em vez de ele pôr diretamente na memória → ele passa pela escola → ela pega aulas e estuda; se ela
passar entra na memória e esvazia a folha; DAÍ a MESMA escola que dá memória, para testar o conhecimento total. A ESCOLA É UMA SÓ."
- O desenho (fluxograma.png, refeito): … o professor confere → **A ESCOLA** (1 ela estuda o que é novo · 2 a prova do novo: ela acerta? ·
  3 a prova de tudo: piorou em algo?) → passou: entra na memória e a linha sai da folha · não passou: não entra, volta ao professor com o
  que ela errou. A escola é a MESMA que já tira as aulas e as provas da memória (feito em 18/12): recebe o novo de um lado e o que ela já
  sabe do outro.
- O que JÁ EXISTE desse desenho: o Estuda já faz isso para a REGRA (`estudo.faz`: a prova antes e depois; piorou, a lição sai) — "a escola
  só deixa entrar o que não fez esquecer". Falta fazer igual para a FRASE e num lugar só.
- A elaborar (NÃO medido): a prova do novo precisa de uma memória DE ENSAIO (a de verdade + as linhas novas) para a escola montar as
  perguntas e o catálogo sem ainda ter entrado; o tempo no PC por folha de 100 linhas (a prova do novo + a prova guardada); quem "estuda":
  o Intelecto maior não treina — quem aprende é o catálogo e o juiz.

## A PROVA NÃO PODE CRESCER COM A MEMÓRIA (dono 19/12: "se a memória dela ficar gigantesca, ela demoraria uma eternidade… mais eficiência" · "sim")
O plano (a elaborar com a medida):
1. **Não perguntar de novo o que não pode ter mudado.** Ela é exata (a mesma pergunta com a mesma mesa dá a mesma resposta): a escola guarda,
   de cada pergunta feita, a mesa e a resposta, e só pergunta de novo onde a mesa mudou. A prova custa o tamanho do que ENTROU.
2. **A prova do novo é a da vizinhança:** as frases das fichas que o catálogo põe na mesma mesa do que entrou.
3. **Um termômetro de tamanho fixo:** a prova guardada (300), que não cresce.
A MEDIR PRIMEIRO (mede_mesas.py, só leitura): em quantas mesas uma ficha aparece — o que diz quanto custa uma folha de 100 linhas.
Conta de cabeça (não medida): cada mesa tem 14 fichas; numa prova de P perguntas sobre F fichas, uma ficha aparece em ~14·P/F mesas.

### MEDIDO (19/12 ~00:00 local, no PC; mede_mesas.py, 1.500 frases sorteadas, só leitura)
- A memória que o dono vê (sem as ordens de trabalho): 4.486 fichas · 57.780 frases · 12,9 por ficha. Montar uma mesa: 0,064 s.
- Uma ficha aparece, em média, em 4,9 das 1.500 mesas (a do meio 4 · 9 em 10 até 9 · a que mais aparece 25).
- **Quanto uma ficha NOVA mexe:** 0,9 pergunta da prova guardada (300) · 7,2 das 2.300 do juiz · 180 de TODAS as 57.780 frases.
  → 100 fichas novas: 5 min na prova guardada · 36 min nas 2.300 · 15 HORAS se a prova fosse a memória inteira.
  Conclusão: a prova tem de ser um banco de tamanho FIXO + só o que mudou; nunca a memória inteira.
- **ACHADO À PARTE, que pesa:** a ficha da própria frase está na mesa em só **80%** das vezes (1.199 de 1.500). Em 1 de cada 5 frases que
  a memória JÁ TEM, o catálogo não põe a ficha certa entre as 14 — e aí ela não tem como escolher certo (só "nenhuma" → sobe à escada).
  É um teto para a memória responder sozinha. NÃO conferido: quantas dessas são frases repetidas em duas fichas (aí outra ficha serve), nem
  quanto sobe com as 28 que o catálogo traz antes do corte.

### O TETO DO CATÁLOGO, OLHADO (19/12 00:0x local, mede_catalogo.py, 1.500 frases, só leitura) — os "80%" estavam mal contados
- A ficha EXATA da frase está nas 14 em 80,7% (em 1º: 57,5% · do 2º ao 5º: 19,5% · do 6º ao 14º: 3,7%).
- Mas em mais **13,2%** a MESMA SITUAÇÃO está na mesa, noutra ficha: 9,3% numa ficha irmã (a mesma situação "para o dono" e "para todos",
  ou de outro robô) e **3,9% porque a frase está guardada na ficha da OUTRA LÍNGUA** (frase em espanhol dentro da ficha em português).
- **A situação certa chega à mesa em 93,9%** (95,2% se a mesa lesse as 28). Não chega: 4,8% nem nas 28 · 1,3% do 15º ao 28º.
- Por língua (a ficha exata): português 90,7% · espanhol 71,8% — a diferença é quase toda das frases em espanhol guardadas em ficha portuguesa.
- O que isso mostra da MEMÓRIA: (1) ~3,9% das frases (umas 2.200) estão na ficha da língua errada; (2) a mesma situação existe em fichas
  irmãs (para o dono × para todos) que competem na mesa. Entra na lista da sujeira (SUJEIRA-DA-MEMORIA.md).
- O que isso muda na PROVA: a ficha irmã na mesa não pode contar como erro (como as gêmeas): sai da mesa ou vale como certa.
- Dos exemplos que "não vieram", vários o catálogo trouxe coisa melhor que a ficha de origem ("vaya, genial, otra vez el mismo error":
  guardada em "robô entende sarcasmo"; o catálogo trouxe "reclamar que errou de novo").

## A PROVA DAS REGRAS ENTRA NA ESCOLA ÚNICA (dono 19/12 03:xx: "Lembra da questão dos estudos da memória… Isso condiz também com os planos" · "Sim") — ESBOÇO, nada mexido
**De onde veio:** o dono pediu de onde vinha o gasto do plano. Lido no placar do PC (aprendizado/placar.jsonl, linhas de 'escada'):
de 18/12 12h a 19/12 03h, 3.531 chamadas ao Haiku e 45 ao Sonnet (~350 por hora); nos dias antes, 30 a 140 por dia.
**A causa (lida em memoria/estudo.py `faz` + `exame_area` e provas/prova_raciocinio.py):** cada lição do Estuda roda a prova de raciocínio
do Argus INTEIRA (21 casos, pela conversa de verdade: `vigia.pensa_argus`) duas vezes — antes e depois. A prova foi escrita para a escada
grátis (Groq); com o Groq sem cota, cada caso sobe ao Haiku, pelo plano. 3 chamadas para estudar + ~40–60 para se provar.
**Achado pior que o gasto — a nota BALANÇA sozinha** (lido em estudo.jsonl, os 40 itens provados em 18–19/12): a nota "antes" foi 0,76 ·
0,81 · 0,86 · 0,90 de item para item, sem nada sair da memória (16 a 19 de 21). "0,86 → 0,90" (9 vezes) e "0,81 → 0,86" (5) cabem no
balanço. Barrou 2 de 40. Ou seja: a trava de hoje mede em boa parte a sorte do motor — pode deixar passar lição ruim e barrar lição boa.
(NÃO conferido: quais casos balançam; quanto pesa cada chamada no medidor do claude.ai.)

**O que proponho (é o mesmo plano da escola, valendo para a REGRA):**
1. A lição do Estuda cai na FOLHA (já decidido: "1. Sim"), com o carimbo 'stella', em vez de entrar provada uma a uma.
2. **A prova do novo = só o que a regra toca:** os casos do banco cujo assunto bate com a lição (pela mesma busca que já existe —
   `estudo.parecida`/o catálogo; nada novo). Poucos casos, antes e depois.
3. **O banco fixo (os 21 do Argus; depois o de cada robô) roda UMA vez por folha**, não por lição — com todas as regras da folha na memória
   de ensaio. Compara-se CASO A CASO com a última rodada guardada (não a nota somada).
4. **Contra o balanço:** só o caso que MUDOU de certo para errado é perguntado de novo (2 de 3 decide). Se confirmar, acha-se a regra
   culpada tirando metade das regras da folha por vez; essa volta ao professor com o que ela errou; as outras entram.
5. A rodada guardada do banco serve de "antes" da folha seguinte — ninguém paga a mesma prova duas vezes.
**A conta (de cabeça, NÃO medida):** hoje ~50 chamadas por lição → folha de 100 lições = ~5.000. Proposto: 100 × (poucos casos tocados,
digamos 2 × 2) + 21 + as repetidas ≈ 450. Uns 10× menos, e a trava passa a medir a regra, não a sorte.
**O que NÃO muda:** a prova continua sendo a conversa de verdade (um motor que pensa) — a regra não se prova na placa; o gasto cai, não zera.
**Função repetida a evitar:** o "antes/depois, piorou sai" já existe em `estudo.faz`; ele MUDA de lugar (vai para a entrada da escola, onde
a frase também passa) e sai do `faz` no mesmo passo — não se escreve um segundo.
**A decidir com o dono:** enquanto a folha não fica pronta, o Estuda segue como está (gastando) ou espera.

## O CÓDIGO POR DENTRO, RELIDO PARA O FLUXOGRAMA (19/12 03:3x; dono: "estude o código por dentro, atualize o fluxograma") — só leitura
(A conversa de antes do resumo não existe mais palavra por palavra nesta máquina: o registro são as frases do dono guardadas acima.)
- **Quem entra direto na memória hoje, sem ser o dono** — tudo passa por TRÊS funções do `memoria/aprende.py`:
  `colhe` (a colheita: `ciclo` → `estudo.junta_colheita` → `junta_colhido`; o Estuda de frases: `faz_frase`) · `ensina` (os livros:
  `le_livros`, de='livro'; a regra do Estuda: `estudo.faz`, de='stella') · `ensina_gaveta` (a dúvida respondida: `estudo.faz_escolha`
  de='stella' e `pede_stella` de='motor'). O carimbo (`de`) já vem em todas. **O corte natural da folha é nessas três**: com o carimbo
  que não é do dono, a linha vai à folha em vez de gravar.
- **O ENSAIO já tem o jeito pronto na escola:** `escola/medir.mede` monta uma memória à parte (`aprende.PASTA` = pasta nova + `colhe`) e a
  escola lê tudo por `aprende._le`/`aprende.fichas` (`medir.da_memoria`). A memória de ensaio é o mesmo jeito: a cópia + as linhas da folha.
  Não se escreve outro.
- **A prova guardada** (os 20% dos jeitos, `medir.GUARDA`/`separa`) existe; **"só repetir o que mudou" NÃO existe** (nenhuma prova guarda
  a mesa e a resposta de cada pergunta).
- **A prova das regras** (`estudo.exame_area` → `provas/prova_raciocinio.py`, 21 casos do Argus) é a única prova por conversa de verdade;
  hoje roda inteira 2× por lição (ver a seção acima). O Estuda sozinho está PAUSADO desde 19/12 03:20 (`pausa-estuda.json` na caixa).
- **Não existem ainda:** a folha · a limpeza automática num lugar só · o disparo do professor aos 100 · a entrada da escola.
O fluxograma (fluxograma.mmd/.png) foi refeito com isso: verde = existe · laranja tracejado = falta · vermelho = sai.

## A FOLHA, PARTE 1 — FEITA NO CÓDIGO (19/12 03:5x; dono: "Sim"): a regra do Estuda espera na folha
- **Onde a folha mora:** na fila do estudo, sem caderno novo nem regra da nuvem: o item estudado fica no estado `'folha'` levando o `novo`
  (`{'tipo': 'regra', 'de': 'stella', 'texto', 'fonte', 'toca'}`). O Estuda só pega `'fila'`; `estudo.folha()` mostra o que espera.
  (Uma linha solta, sem `pergunta`, não serviria: o `estudo.le` a tiraria da fila — por isso a linha da folha é o próprio item.)
- **`estudo.faz` (regra)** agora só ACHA a lição (3 respostas concordam + o trecho existe nas fontes) e devolve `'folha'`. NÃO grava na
  memória e NÃO roda a prova do Argus. **`estudo.entra(item)`** recebeu, sem mudar, o que o `faz` fazia depois: aprimora a parecida, a do
  dono manda, `aprende.ensina` com o carimbo, a prova antes/depois (piorou: sai). Ainda ninguém a chama: é a entrada da escola (parte seguinte).
- `rodada` aceita `'folha'`; `mudou(assunto)` devolve à fila o que esperava na folha (o novo era do assunto velho).
- **Efeito:** com o Estuda solto, cada item gasta 3 chamadas (antes ~50) e a regra fica esperando; nada entra na memória sem a escola.
- Backup: `backup-2026-12-19-antes-folha-parte1`. Provas: prova_estudo 75/75 (3 casos novos da folha; os 10 da regra passam pelo caminho
  inteiro faz → entra) · prova_cerebro_nuvem 34/34. NÃO testado no PC (o Estuda está pausado).
- **Falta:** as outras entradas (a frase do Estuda, a dúvida respondida, a colheita, os livros) · a limpeza automática · o disparo do
  professor aos 100 · a entrada da escola (o ensaio, a prova do que toca, o banco uma vez por folha).

## A ENTRADA DA ESCOLA PARA A REGRA — FEITA NO CÓDIGO (19/12 04:xx; dono: "Vamos deixar a escola pronta")
`escola/entrada.py` (novo) — o que a folha tem lido pelo professor passa por aqui antes da memória:
1. **O ensaio** (`ensaio`): cópia das lições, das fichas e dos casos vividos numa pasta desta máquina (nunca a nuvem: `guarda._de_verdade`)
   + as linhas entradas nela pelo MESMO `estudo.entra` que as põe de verdade. O interruptor é o que a escola já usava (`aprende.PASTA`).
2. **Só o que a regra toca — exato, não palpite:** uma regra só muda a resposta de um caso se passa a ir no que o motor lê para ele
   (`aprende._escolhe`, as até 6 lições escolhidas para a pergunta). Compara-se as escolhidas antes × no ensaio, caso a caso do banco
   (conta sem motor); só o caso em que mudaram é perguntado.
3. **O antes não se paga duas vezes:** a resposta de cada caso fica no placar da escola (linhas de `'entrada'`, pela porta única
   `placar.anota`) com a MARCA das escolhidas; a mesma marca = já se sabe.
4. **2 de 3** no caso que mudou de certo para errado; confirmado, a regra que passou a ir naquele caso fica na folha sem o "lido", com
   `novo['errou']` (volta ao professor); as outras entram e saem da folha. A área sem banco: entra `pendente` (como sempre foi).
- **O professor:** `estudo.leu(ids, serve=True|False)` — serve: marca `lido`; não serve: `'recusada'` (sai da folha, não entra).
- **Saiu (12d):** a prova antes/depois de dentro do `estudo.faz`/`entra` e o `estudo.exame_area` (rodava a prova inteira por subprocesso).
  `provas/prova_raciocinio.py` ficou importável (`casos`, `responde`, `julga`); rodada à mão dá o mesmo (20 de 21 com --falso, igual a antes).
- Backup: `backup-2026-12-19-antes-entrada-da-escola`. Provas: prova_entrada 18/18 (nova) · prova_estudo 72/72 (os 3 casos da prova
  antes/depois mudaram para a prova_entrada) · prova_aprende 183/183 · prova_cerebro_nuvem 34/34 · prova_placar 5/5.
- **NÃO testado:** no PC com o cérebro de verdade (a folha de lá está vazia: o Estuda está pausado). A conta "10× menos" continua de cabeça.
- **Falta para a escola ficar pronta:** a FRASE pela folha (o ensaio + as mesas que mudaram, na placa) · as outras entradas escreverem na
  folha (a dúvida respondida, a colheita, os livros) · a limpeza automática · o plantão chamar o professor aos 100 · a prova de tudo
  (o banco fixo) rodando de tempos em tempos.

## A FRASE E A DÚVIDA RESPONDIDA DO ESTUDA TAMBÉM ESPERAM NA FOLHA — FEITO NO CÓDIGO (19/12 04:3x; dono: "Sim")
- `estudo.faz_frase` devolve `'folha'` com `novo = {'tipo': 'frase', 'de': 'stella', 'colhido': {jeitos, respostas}}`; `estudo.faz_escolha`
  devolve `'folha'` com `novo = {'tipo': 'gaveta', 'de': 'stella', 'jeito', 'certa' (ou None = nenhuma delas), 'nao'}`. Nenhum grava mais.
- `estudo.entra` reparte pelo tipo: frase → `junta_colhido` (a entrada única da frase, `aprende.colhe`) · gaveta → `aprende.ensina_gaveta`
  · regra → como estava. O ensaio da escola troca também a pasta da fila do estudo (a dúvida que nasce no ensaio fica nele).
- A entrada da escola (`escola/entrada.py`) continua só pegando a REGRA: **a frase e a gaveta ficam esperando na folha até a prova delas existir**.
- Backup: `backup-2026-12-19-antes-frase-na-folha`. Provas: prova_estudo 74/74 (2 casos novos) · prova_entrada 18/18 · prova_cerebro_nuvem 34/34.
- **A PROVA DA FRASE — lido, NÃO feito (precisa do PC, com o torch e a placa):** o que "estuda" uma frase nova é o CATÁLOGO (o menor relê só
  as fichas que mudaram: `escola/treina.refaz_gavetas(pasta=…)`, que já aceita outra pasta, e `todas_gavetas` lê a memória que estiver
  valendo). O ensaio da frase = a memória de ensaio + um catálogo de ensaio (as gavetas copiadas e relidas só no que mudou) → perguntar ao
  Intelecto maior, na placa: (1) cada jeito novo cai na ficha certa? (2) as frases guardadas das fichas vizinhas (as que dividem a mesa
  com o que entrou) continuam certas? A conferir no PC: como apontar a conversa para o catálogo de ensaio sem copiar o modelo inteiro
  (`STELLA_CEREBRO_INTELECTO`, `modelo.ligado`), e o tempo de uma folha de 100.

## A FILA DO ESTUDA: OS 275 "ESTRANHO" SÃO LÓGICA TORTA E FICADA PARA TRÁS (19/12 05:xx; dono: "talvez seja uma lógica antiga que ficou para trás ou lógica torta, vale a pena conferir") — só leitura
Medido no PC (estudo.jsonl e memoria/argus.jsonl): fila 339 = 275 "estranho" · 41 "não sei" · 23 "hesitou". Repetidos de verdade (a mesma
resposta dela): só 15. Dos 505 casos do Argus, 235 (47%) trazem "estudar"; por dia: 08–16/12 cerca de metade dos casos; 17–18/12 só 5 de 49
(a memória e o Intelecto respondem sem motor: não há "fatos").
**De onde nasce** (`pede_stella.sem_fonte` → `aprende.caso(estranhos=)` → `estudo.lista`, sinal `estranho-N`): o motor devolve "fatos" com
a "fonte"; o conferidor diz que é estranho se menos de 60% das PALAVRAS do fato estão no texto daquela fonte.
1. **Fonte que o conferidor não conhece = sempre estranho.** Ele só tem 5 textos (tela · conversa · mensagem · ficha · consulta); o motor
   responde também "memoria" (38 dos 300), "foto" (5), "casos", "onde_estou", "status" — coisas que ele passou a LER depois (a memória, onde
   está) e ninguém pôs nem na lista da pergunta nem no conferidor. `if not txt: ruins.append(f)` marca todos. Ficou para trás.
2. **Palavra igual não mede paráfrase.** "o dono cumprimentou em espanhol" (fonte: mensagem) × "Buen dia Argus": verdade, 0% das palavras.
   "mensagem" 88 e "conversa" 58 dos 300 são quase todos isso. Torta por natureza.
3. **Cada fato vira um item e todos pedem a mesma regra** ("só afirmo com fonte"), que ela já tem.
**O sinal "repetiu"** (`estudo.lista`): a mesma resposta duas vezes seguidas = "o dono repetiu porque não foi entendido" — mas a mesma
saudação em dois momentos (ou um teste) dá a mesma resposta certa. Gerou a regra torta "não repita 'Bom dia, senhor.' igual" (provada, valendo).
**A fazer (dono: "2. Concordo" · "3. Concordo"):** o professor lê os 275 de uma vez (cópia antes; os de invenção de verdade ficam) · consertar
os dois sinais · reler as 14 regras do Estuda que valem · os 41 "não sei" e os 23 "hesitou" ficam.

## O PROFESSOR LEU OS 275 "ESTRANHO" — FEITO NA FILA (19/12 04:17 local, pedido traco-1219-le-estranhos-faz; dono: "Pode começar")
Lidos um a um (a lista em aprendizado/copias/_estranhos-para-ler.json; a cópia da fila em copias/estudo-antes-ler-os-estranhos-2026-12-19.jsonl).
- **262 alarmes falsos → 'recusada'** (ficam guardados: apagados, o `estudo.lista` os recriaria dos casos). Por fonte dita: mensagem 83 (todos
  paráfrase verdadeira: "o dono pediu…", "cumprimentou em espanhol") · conversa 52 · consulta 37 (o relato do que a consulta achou) · tela 29
  · memoria 27 · ficha 25 · foto 5 · casos 2 · onde_estou 1 · conta 1.
- **13 ficam** (causa, número ou capacidade sem fonte nenhuma): "o Salvar só aparece quando há alterações" e "ausência de peças" (causa
  inventada) · "tenho acesso ao estoque, vendas e margens" e "conheço os modelos de óculos cadastrados" (capacidade que não tem) · "o plano
  tem limite de 5 horas por semana" · os óculos de leitura "com especificações de segurança"/"sem registro de falha" · os US$ 298,06 / 98,06
  (o dono mesmo perguntou "de onde você tirou?") · "Stella é referida como colaboradora" · "a lista é igual à das sobras de Ajustes" (pediu Dinheiro).
- A fila: 339 → **77** (13 + 41 "não sei" + 23 "hesitou"); o caderno continua com 6.249 linhas. Feito pela vez (`estudo.muda`).
**A LÓGICA QUE OS CRIOU (dono: "busque a lógica que os criou para ver se ela saiu ou se está tendo conflito") — NÃO saiu, está viva e em conflito:**
os três elos existem e rodam a cada resposta de motor: `pede_stella.conversa` pede os "fatos" e chama `sem_fonte` → `vigia` passa `estranhos`
ao `aprende.caso` (`estudar`) → `estudo.lista` cria o item. O conflito é dentro do mesmo arquivo (`pede_stella.py`): a pergunta ao motor foi
ganhando blocos (a memória, onde estou, o status das sessões, a foto, os casos parecidos) e o motor os cita como fonte; a lista de fontes
da própria pergunta e o dicionário do conferidor (`fontes = {tela, conversa, mensagem, ficha, consulta}`) ficaram com os 5 de 07/12. Dispara
menos hoje só porque o motor responde menos (17–18/12: 5 de 49 casos). Outros que usam: prova_pensa_confere e prova_ferramentas (a fonte "consulta").
**A fazer (esboço antes de mexer):** o conserto dos sinais "estranho" e "repetiu"; reler as 14 regras do Estuda que valem.

## O FLUXOGRAMA AJUSTADO AO CÓDIGO DE 19/12 À NOITE, COM OS PEDIDOS DO DONO (dono: "pegue o fluxograma original, quero que ajuste para o código atual, e com os ajustes solicitados")
O desenho é o mesmo (`fluxograma.mmd` / `.png`; o de antes está em `work/obsoletos/colheita-fluxograma-ate-19-12-noite/`). O que mudou nele:
- **As cores dizem o estado de hoje:** verde = existe e funciona · azul = existe, mas nada o chama sozinho · laranja = falta · roxo = pedido
  novo do dono (19/12), a fazer · vermelho = sai.
- **O que passou de "falta" para "existe" (azul: parado):** o professor ler (`estudo.leu`), a escola para REGRA (`escola/entrada.py`: o ensaio,
  a prova do novo, a prova de tudo), o "passou?", o entrar pela bibliotecária (as 4 regras) e o "não entra: volta à folha".
- **O que continua faltando:** a limpeza automática · o disparo aos 100 · a prova de FRASE e de escolha de ficha.
- **O que ainda entra direto (vermelho):** a colheita, os livros e a dúvida respondida na conversa. A lição do Estuda já espera na folha.
- **Os números de hoje (medidos no PC, só leitura):** a folha com 0 linhas; 106 coisas esperando o Estuda, que está pausado.
- **Os dois pedidos novos (roxo):** A STELLA NA CONVERSA (o dono orienta a escola: o material, a lógica, a pedagogia, a didática; ela conhece a
  escola pelo livro da escola — `work/esbocos/stella-fala/`) e O BOTÃO DA CENTRAL (aprovado: iniciar · pausar · cancelar o estudo —
  `work/esbocos/stella-controles/`), que é um segundo jeito de chamar o professor, além das 100 linhas.
- **A conversa, no fim:** o Intelecto, um só (lê sabendo quem fala, duvida sozinho, monta com palavras).
- **O FIO "ENTRA NA HORA" SAIU (dono 19/12 noite: "Quero que tire ela, até mesmo eu, cometo erros"; depois, com o fio marcado na imagem: "Você se
  confundiu um pouco, eu me referia este fio"):** saiu SÓ o fio do dono direto à memória. O resto do desenho ficou como estava (o dono conversa
  com a Stella e toca o botão; as orientações vão ao professor). Na 1ª tentativa eu tinha mudado mais do que ele pediu (liguei o dono e a Stella
  ao carimbo e mexi em duas caixas): desfeito. É o DESENHO: no código de hoje o que ele ensina ainda entra na hora.
- **O ESTUDO DA FOLHA MONTADO NO PC (19/12 noite; dono: "analize o código e implemente de acordo com o fluxograma… sem testes de simulação, vou testar
  quando você terminar"):** a limpeza (`memoria/estudo.limpa`: o repetido sai) · encheu 100 (`estudo.CHEIA`, o motivo 'folha' em `cerebro/ciclo`) ·
  o professor (`escola/professor.py`: o Claude do plano lê a folha de uma vez e marca com `estudo.leu`; depois `escola/entrada.entrada`) · quem liga
  (`central/plantao.estudo_da_folha`, um programa ao lado) · o estado, um lugar só (`central/estuda.folha`: estudando · pausado · parado) · o pedido
  `controle` {que: 'estudo', faz: inicia · pausa · continua · cancela} na ponte (`ponte_stella.atende`). Cancelar = parar e desfazer a leitura que
  ainda não entrou (`estudo.desle`); pausar só para. NADA foi rodado (só compila e importa). **Falta:** a regra da nuvem para `controle` (COFRE) e a
  tela do app; quem escreve as orientações (a Stella na conversa); a prova de frase e de dúvida respondida (ficam na folha, lidas, sem caminho); tirar
  as entradas diretas (a colheita, os livros, a dúvida respondida na conversa) — só depois de a prova de frase existir, senão a conversa para de
  aprender; parar o spam.
- **O FIO "ENTRA NA HORA" VOLTOU (dono 19/12 noite: "Ah, então pode colocar o fio de volta no fluxograma"):** ele é o que o dono ENSINA de propósito
  (entra na memória na hora, com o carimbo dele); as dúvidas que ela mesma anota das conversas são outra coisa (a caixa ELA MESMA → a folha).
