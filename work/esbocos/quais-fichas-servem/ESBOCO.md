# "Quais fichas funcionam, e usar elas" — esboço da TRACO, 18/12 (NADA implementado)

## As palavras do dono (18/12, depois de ver o juiz derrubar uma certa)
"se tiver mais e mais fichas vai ter mais e mais divisões similares a essa" · "Nenhuma resolve a raiz" (às duas ideias de remendo: marcar
fichas vizinhas, juntar fichas) · "O que resolveria é justamente quais fichas funcionam e usar elas".

## O caso (registro do PC, 18/12 15:57:13)
"Ta ficando esperto ein, que orgulho de você" → ela escolheu `orgulho-do-robo` (certa); o juiz deu 0,40 (a régua 0,42; a certeza dela 0,70);
a outra que ela pesou: `brincar-que-robo-e-esperto` (também certa). Virou dúvida, subiu, o Haiku respondeu. As duas fichas serviam.
As três dúvidas "entre duas" de hoje eram de grupos DIFERENTES da biblioteca (orgulho × esperto · as duas da surpresa · agradecer × só isso).

## A raiz (lida no código e no livro)
- O livro da aula `situacao` (escola/intelecto/base/situacao/01-qual-e-a-situacao.json) manda: "sempre escolha uma" · regra 3: "se duas
  parecem servir, fica a que descreve mais de perto". O formulário só aceita UM número (`mais_proxima`) e um `bate` sim/não.
- `maior.gaveta` devolve UMA posição; `aprende._do_intelecto` devolve UMA ficha; `aprende._achados`, quando o Intelecto leu, devolve uma só
  (`if f: return [(0, f, q)]`).
- Mas a memória, daí para a frente, JÁ trabalha com VÁRIAS: `_achados` foi feito para devolver "os PEDAÇOS da frase que a memória reconhece,
  na ordem" (uma ficha por pedaço) e a junção monta a resposta com eles. O caminho das palavras sempre fez assim; foi a entrada pelo
  Intelecto que estreitou para uma.
- Com 9.271 situações em 205 grupos, quanto mais fichas, mais frases tocam duas. Obrigada a escolher uma entre certas, ela se divide por
  dentro — e o juiz lê a divisão como erro.

## A proposta (uma mudança, na raiz; usa o que já existe)
1. **A pergunta muda:** "QUAIS destas situações a fala toca?" — nenhuma, uma ou mais (um teto pequeno, 3). O livro troca a regra 3
   ("fica a mais de perto") por "marque cada situação de que a fala trata; a genérica só entra se nenhuma específica entra".
2. **O formulário:** no lugar de `mais_proxima` + `bate`, a lista `servem` (os números; vazia = nenhuma). Os passos de pensar antes
   (a interpretação, o assunto) ficam.
3. **`maior.gaveta` devolve as posições** (lista; vazia = False, como hoje "nenhuma bate"); `_do_intelecto` devolve as fichas;
   `_achados` devolve um pedaço por ficha — o formato que ele já tem. A junção e o montar seguem como estão (o montar recebe as peças
   das fichas escolhidas).
4. **O juiz** julga CADA ficha marcada ("esta serve?"), com o mesmo estado de dentro. A que ele não confirma sai; se não sobra nenhuma,
   é dúvida e sobe (o mesmo caminho). Duas certas deixam de competir: não há mais "ou esta ou aquela".
5. **O Estuda:** a pergunta "é a X ou a Y?" deixa de existir; fica só "a X serve a esta frase?".

## O que muda e onde (um lugar cada)
| O quê | Onde |
|---|---|
| o livro, o pedido e o formulário | escola/intelecto/base/situacao (uma aula nova, a 02; a 01 sai de uso) |
| a leitura | cerebro/intelecto/maior.py (`_entende`, `gaveta`, `hesitou`) |
| quem recebe | memoria/aprende.py (`_do_intelecto`, a linha do `_achados`) |
| o juiz | escola/juiz.py (o gabarito vira conjunto) e cerebro/intelecto/juiz.py (a nota por ficha) |
| a pergunta do Estuda | memoria/estudo.py (`lista`, `faz_escolha`) |
| as lições | a escola: as 3.300 perguntas de hoje têm UMA certa cada; faltam lições de fala com dois assuntos |

## O que eu NÃO sei (medir antes de implementar)
1. Quantas frases de verdade tocam 2+ fichas (olhar os casos e as 4.121 dúvidas "o jeito serve a N situações": já são desse tipo).
2. Se ela, com a pergunta nova, marca DEMAIS (põe fichas que não servem): medir nas lições de hoje (que têm uma certa só) — não pode
   cair abaixo dos 260/280 de 300 da prova guardada.
3. Como o estado de dentro se lê por ficha (hoje é um estado só, depois da resposta inteira): pode pedir uma leitura por ficha marcada
   (0,7 s cada) ou um juiz que olha o estado no ponto em que ela escreve cada número. Só medindo.
4. O tempo por frase com a lista (mais pedaços escritos).
5. As lições novas (fala com dois assuntos): de onde vêm — a escola gera (supergerar) ou os casos reais.

## A ordem que eu faria (cada passo com medida; nada na conversa até passar)
1. Medir o item 1 (só leitura). 2. Escrever a aula 02 e medir na escola com as lições de hoje (item 2). 3. O juiz por ficha (item 3).
4. Só então a conversa.

## A AULA 02 EM RASCUNHO, MEDIDA NA ESCOLA (18/12 17:13–17:30, no PC; aula_02.py; pedidos traco-1218-aula02-300 e -duplas)
O rascunho (aula-02-rascunho.json, feito pelo aula_02.py a partir da aula 01) troca só o que obrigava a escolher UMA: o começo, as regras 3, 4, 6
e 16, o pedido e o formulário (a conferência "a mais próxima + o assunto em comum + bate" vira uma LISTA de até 3, uma por assunto da fala).
Medido no Intelecto que estava de pé (só leitura; nada mudou na conversa):
- **As 300 da prova guardada (uma ficha certa ou nenhuma):** aula 01 = 260 · **aula 02 = 265**. Das 196 com ficha: só a certa 185 (a 01: 184) ·
  nenhuma 8 · outra 3. Das 104 sem nenhuma: disse nenhuma 80 (a 01: 76) · forçou 24 (a 01: 28). **Marcou mais de uma: 0 vezes** (não marca
  demais quando o assunto é um só). Consertou 12, estragou 7. 1,7 s por pergunta (sem o pedido do estado).
- **100 falas com DOIS assuntos (certas por construção: a fala de duas perguntas juntas, a ficha certa da 2ª na lista da 1ª):** marcou as DUAS
  87 · só uma 13 · nenhuma 0 · marcou alguma que não era 3 (ao menos 1 destas é defeito da construção: a lista já tinha outra ficha do mesmo
  assunto). 2,5 s por fala.
- NÃO medido: o juiz com a lista (a nota por ficha); as 14 fichas da conversa; falas reais do dono com dois assuntos (as 100 são coladas com
  "E outra coisa:"); o espanhol à parte; a aula 01 nas mesmas 100 duplas (para dizer quantas ela perdia).

## O JUIZ DAS VÁRIAS FICHAS (dono 18/12 17:3x: "Pq não o juiz para várias fichas?" · as três possibilidades · "Concordo")
UM juiz, UMA NOTA PARA CADA FICHA marcada. As possibilidades (do dono, mais a 4ª): 1 ela acerta as várias → a memória responde com elas ·
2 dúvida em uma → as outras valem e só aquela parte sobe · 3 ela erra uma e o juiz barra só essa · 4 nenhuma serve → sobe tudo.
- Hoje o juiz tem UMA régua (confirma ou não): não separa "dúvida" de "errado". Na prática as duas dão no mesmo (a parte sem ficha sobe).
- LIDO NO CÓDIGO: `aprende.pronta` já responde por pedaços (uma ficha por pedaço, na ordem), mas "só responde se entendeu a frase TODA".
  O caso MISTO (um pedaço da memória + um pedaço da escada na mesma resposta) NÃO existe hoje: faltando uma parte, a frase inteira sobe.
- Para medir sem função repetida (dono: "tome cuidado para não usar funções repetidas"): a leitura e o ensino do juiz ficaram num lugar só
  na escola (`juiz.leitura`, `juiz.ensina`), o estado e a certeza de CADA conferência saem da mesma leitura da conversa (`maior.usa`
  estado=o ponto; `maior.forca` = uma força por vez que o campo foi escrito). Conferido: a escola arrumada dá os mesmos 280 de 300.
- A LEITURA RODA (pedido traco-1218-aula02-le, 17:44): 2.800 perguntas (2.000 lições + 400 falas com dois assuntos feitas delas; 300
  guardadas + 100 falas com dois assuntos feitas delas), 3,3 s cada, ~2 h 30, no Intelecto que está de pé (a conversa segue atendida).
  Depois: `aula_02.py juiz` ensina e mede (minutos).

## O GABARITO REVISTO PELO PROFESSOR (dono 18/12: "algumas respostas ela acertava e o sistema dava como errado" · "você é o gabarito, lembra?")
Li uma a uma as 47 perguntas da prova guardada em que ela discordou do gabarito (aula 01 ou 02). Resultado (gabarito-revisto-prova.json):
- 37 o gabarito está certo (quase todas: ela FORÇOU uma ficha quando nenhuma servia — "quero óculos de sol" → "quer mudar o visual").
- 2 ELA estava certa e o gabarito errado (#157 "acho q gostei dos dois" → gostou de muitas opções · #283 "como eu navego aqui" → dificuldade
  com o aplicativo) · 8 a fala aceita mais de uma leitura (retangular × quadrados; vista cansada; posso pensar com calma).
- A nota revista nas 300: aula 01 = 268 (era 260) · aula 02 = 273 (era 265).
- Nas falas com dois assuntos COLADAS por mim o defeito é maior (das 13 "erradas", ao menos 5 são da colagem): a colagem põe na lista uma
  ficha melhor que a "certa", ou duas fichas do mesmo assunto.
- FALTA: rever do mesmo jeito as lições em que ela discorda (309 das 2.000) antes de ensinar o juiz — é com elas que ele aprende; e o
  gabarito passar a aceitar "as que valem" (um conjunto) na escola do juiz.

## O OUTRO LADO: O GABARITO ERRAR E ELA "ACERTAR" (dono 18/12: "tem algum perigo do gabarito errar e ela acertar?" · "Sim" à amostra)
Das 253 em que ela (aula 01 e 02) CONCORDA com o gabarito, li 50: 30 das 70 em que os dois dizem "nenhuma" (o risco maior: ninguém conferiu
se havia ficha boa na lista) e 20 das 183 em que os dois apontam a mesma ficha. **As 50 estão certas** (nenhuma ficha da lista servia nas 30;
a ficha apontada é a da fala nas 20). Não li as outras 203.

## A COLHEITA × A MEMÓRIA (dono 18/12 18:2x: "você usa colheita ou a memória?" · "Concordo, a colheita devia ser como uma lista que você
## (claude) olha antes de colocar na memória para ela ter mais fichas")
- LIDO: a escola monta as perguntas da situação a partir dos ARQUIVOS da colheita (escola/supergerar.gerar_situacao: só Lulinet · cliente ·
  português · 6 candidatas); a conversa usa a MEMÓRIA (as fichas de quem fala e para quem fala, 14 na mesa). O que ela estuda não é o que usa.
- A DECISÃO DO DONO: a colheita é a LISTA DE ENTRADA — o professor (o Claude da sessão) olha antes de entrar na memória. A memória é a
  única fonte do que ela usa E do que ela estuda.
- O PRÓXIMO PASSO, depois do boletim do juiz das várias fichas (só elaboração por enquanto):
  1. A escola monta as perguntas a partir da MEMÓRIA, como a conversa monta a mesa (o mesmo caminho: o catálogo, as fichas de quem fala).
  2. A colheita nova passa pelo professor antes de entrar (o jeito na ficha certa; a ficha que repete outra não entra, soma-se a ela).
  3. O que JÁ entrou (9.271 situações) é revisto por onde há sinal de defeito — onde ela discorda do gabarito, as 4.121 dúvidas "o jeito
     serve a N situações" —, não tudo de uma vez.
- NÃO sei: quanto do plano custa o professor ler cada lote; se a lista de sujeira (da colheita) está igual na memória.

## A ESCOLA ESTUDA DA MEMÓRIA; A COLHEITA É A FILA DE ENTRADA (dono 18/12 18:2x — proposta, a elaborar depois do boletim do juiz)
As palavras do dono: "você usa colheita ou a memória?" · "Concordo, a colheita devia ser como uma lista que você (claude) olha antes de
colocar na memória para ela ter mais fichas. O que acha? E depois de colocar ela fica limpa."
- LIDO NO CÓDIGO: a prova e as lições da situação saem dos ARQUIVOS da colheita (escola/supergerar.gerar_situacao: só Lulinet, para
  cliente, em português, 6 candidatas). A conversa usa a MEMÓRIA (o catálogo põe 14 fichas de quem fala, para quem fala). O que ela estuda
  não é o que ela usa; o que muda na memória a escola não vê; o juiz aprendeu com falas de cliente e julga as do dono com o Argus.
- A PROPOSTA: (1) a memória é a ÚNICA fonte — a escola monta as perguntas dela, como a conversa monta a mesa; (2) a colheita vira a FILA DE
  ENTRADA: o que chega espera a leitura do professor (a sessão), que confere a ficha de cada jeito antes de entrar pela entrada única
  (estudo.junta_colheita → aprende.colhe); (3) o que entrou sai da fila (com a cópia da regra 8) — não fica segunda cópia para divergir.
- NÃO MEDIDO / A VER: o tamanho da leitura do professor numa colheita grande (a de 11/12 teve 10.909 situações); o que já entrou não é
  relido inteiro — a revisão vem pelas discordâncias (SUJEIRA-DA-MEMORIA.md); quem mais lê os arquivos da colheita hoje (treina, juntar).

## O JUIZ COM UMA NOTA POR FICHA — MEDIDO (18/12 20:12, no PC; pedidos traco-1218-aula02-le e -juiz; lições ANTIGAS, da colheita)
- Lidas as 2.800 perguntas (17:44–20:11, 3,1 s cada). Fichas marcadas: 2.198 de ensinar (1.996 certas) · 401 de medir (371 certas).
- O juiz diz certo/errado igual ao gabarito em 2.041 de 2.198 (força 0,1; julgados por quem não os estudou). A régua: 0,45.
- **As 300 da prova guardada** (gabarito sem revisão): a aula 02 pura 264 → **com o juiz 273** (estragou 2, consertou 11).
  Para comparar: o que está instalado hoje (aula 01 + o juiz de uma nota) faz **280** na mesma prova. O novo NÃO passou o de hoje.
- **As 100 falas com dois assuntos:** 87 → 87. O juiz não barrou nenhuma ficha ali (nem ajudou nem atrapalhou).
- **Ficha a ficha (401 marcadas):** barrou 14 — 12 das 30 erradas e 2 das 371 certas. Quase nunca derruba uma certa, mas pega só 40% das
  erradas (o juiz de hoje pega 21 das 28 forçadas).
- Leituras possíveis (NÃO conferidas): as falas coladas ensinam com gabarito ruim; o estado lido no fim de cada conferência diz menos que
  o lido no fim da resposta inteira; a aula 02 já erra menos sozinha e sobra menos para o juiz pegar.
- Decisão: NADA disso vai à conversa. O próximo juiz se ensina com as perguntas da MEMÓRIA (depois do conserto dos jeitos).
