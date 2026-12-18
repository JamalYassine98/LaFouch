# ESBOÇO · A DÚVIDA DELA NÃO É MAIS JOGADA FORA (TRACO, 18/12/2026) — IMPLEMENTADO em 18/12 (o dono: "Sim"); falta a prova no celular dele

Conserto por dentro: **nenhuma tela, botão ou texto do app muda.** Nada foi implementado.

## A ideia (do dono, 18/12)
A memória é EFICIÊNCIA — não gastar o motor caro no que é simples —, não uma prisão. O que prende o Argus é ela FORÇAR uma ficha.
Ela força porque a dúvida dela é jogada fora. Quem tem de responder a dúvida dela são as sessões que pensam; e a resposta volta para ela.

## HOJE — o caminho da dúvida existe e está desligado
O caminho inteiro foi feito em 14/12 e parou em 16/12, quando o Intelecto maior entrou no lugar do menor:

| Peça | Existe? | Como está |
|---|---|---|
| ela dizer "estou em dúvida" | NÃO, desde 16/12 | `intelecto/maior.gaveta` só lê o número e o "bate: sim/não"; `maior.hesitou()` devolve sempre "nada" ("por enquanto") |
| a certeza dela | existe e não é pedida | o servidor dá a força de cada pedaço escrito (`n_probs`), no mesmo pedido, sem tempo a mais (medido 18/12: 150 perguntas) |
| a conversa guardar a dúvida | sim | `aprende.hesitou` → o caso leva `hesitou` (`vigia.py`) — recebe sempre "nada" |
| a dúvida ir ao Estuda | sim | o item "é a X ou a Y?" (há 3.964 parados, de antes) |
| quem pensa responder a dúvida | sim | `estudo.faz_escolha`: o motor responde 3 vezes; só vale se as 3 concordam |
| a resposta voltar para ela | sim | `aprende.ensina_gaveta`: a frase vira mais um jeito da ficha certa e "parece mas não é" da outra |
| na dúvida, NÃO responder da memória | NÃO | `aprende._do_intelecto`: se ela diz "sim", a ficha responde, qualquer que seja a certeza |

As medidas de hoje (escola): quando nenhuma ficha serve ela força em 100 de 334; a certeza dela no número é 1,00 quando acerta e 0,22
quando força (o valor do meio, 150 perguntas); usada como régua, sem treino: 125 → 131 em 150.

## PROPOSTA — religar, não construir
1. **Ela diz a dúvida.** `maior.gaveta` pede a certeza junto com a resposta e devolve três resultados em vez de dois:
   esta ficha, com certeza · nenhuma · DÚVIDA (com as duas fichas entre as quais ficou — a escolhida e a segunda mais forte, que o servidor já dá).
2. **Na dúvida, a memória não responde: a frase sobe** para quem pensa (a escada), que responde ao dono. É o `None` que o caminho já entende.
3. **A dúvida vai ao Estuda** pelo caminho que já existe (`maior.hesitou` volta a devolver as duas fichas → o caso → o item "é a X ou a Y?").
4. **Quem pensa responde a dúvida e a resposta volta para ela** (`faz_escolha` → `ensina_gaveta`), como já está escrito.
   Na próxima vez, aquele jeito de dizer já é da ficha certa: ela não precisa mais subir.
5. **A régua da dúvida** (abaixo de que certeza é dúvida) mora num lugar só e é escolhida na escola; na incerteza, pende para SUBIR:
   subir à toa custa um pouco do plano; forçar custa o Argus preso.

## COMO FAZER (regra 12)
**Parte 1 — medir a régua na escola (nada na conversa).** Com as 1.000 perguntas da prova: pedir a certeza em todas (`escola/mede_dentro.py certeza`,
que já existe, com as 1.000 em vez de 150) e achar a régua: quantas forçadas viram dúvida, quantas certas viram dúvida à toa.
**Parte 2 — ela diz a dúvida.** `cerebro/intelecto/maior.py`: `usa()` passa a pedir a certeza; `gaveta` devolve a dúvida; `hesitou` devolve as
duas fichas (sai o "por enquanto None"). Um lugar só; o resto da conversa já lê daí.
**Parte 3 — na dúvida, sobe.** `memoria/aprende._do_intelecto`: dúvida = None (a frase segue para quem pensa). A trava no Argus: uma prova
com uma resposta de certeza baixa tem de subir, e uma de certeza alta tem de responder da memória.
**Parte 4 — as dúvidas respondidas.** Ligar a roda que já existe (`estudo.faz_escolha`) às dúvidas novas; decidir com o dono o que fazer
com as 3.964 paradas e quanto do plano o estudo pode gastar com isso (regra 23: sem gasto sem ele autorizar).

## O que NÃO muda
As telas · a memória e as fichas · o que ela responde quando tem certeza · o juiz e o B (ficam como reforço, para o que a régua não pegar).

## Não conferido
- A certeza foi medida em 150 perguntas, com a régua escolhida nelas mesmas (otimista). As 1.000 são a Parte 1.
- Não li `estudo.py` inteiro nem a tela do Estuda no app.
- O corpo da nuvem (PC desligado) não tem o maior: lá a memória continua pelas palavras; este esboço não muda isso.
- Nada disto foi testado: é esboço.

---

# O ESTUDO ANTES DE VALER (TRACO 18/12 — o dono: estudar a memória e o Intelecto para não repetir erro, função duplicada nem remendo)

**LIDO POR INTEIRO:** `cerebro/intelecto/__init__.py`, `maior.py`, `regua.py`, `modelo.py`; `memoria/estudo.py` linhas 1–250 (a fila, a rodada,
a lista do que ela não sabe) e `faz_escolha`; em `memoria/aprende.py`: `hesitou`, `ensina_gaveta`, `_do_intelecto`, `pronta`; quem chama
(`central/vigia.py` 324, `robos/argus/motor/pede_stella.py` 177); `escola/treina.py` 191–217 (a régua do menor).
**NÃO LIDO:** `intelecto/porta.py` e `juncao.py` (as palavras e a junção: não tocam a dúvida), `estudo.py` 250–454 fora do `faz_escolha`,
`escola/treina.py` por inteiro, a tela do Estuda no app.

## O que já existe — e por isso NÃO se cria
1. **A dúvida já tem nome, forma e lugar.** A escola mede uma régua de três resultados — CERTO · ERRADO · DÚVIDA — e a guarda junto do
   Intelecto (`regua.json`: a nota mínima e a margem entre a 1ª e a 2ª; `escola/treina.py`). Foi feita para o menor. Desde que o maior
   lê a conversa, ela continua sendo carregada (`modelo.ligado`) e ninguém mais decide com ela.
   → A régua da dúvida do maior é ESSA MESMA ideia, medida pela escola e guardada no mesmo lugar. Não se inventa outra régua nem outro arquivo.
2. **O caminho da dúvida está inteiro e ligado, ponta a ponta:** `maior.hesitou` → `aprende.hesitou` → o corpo guarda no caso (`vigia.py`,
   `pede_stella.py`) → `estudo.lista` cria o item "é a X ou a Y?" → `estudo.faz_escolha` (quem pensa responde 3 vezes) → `aprende.ensina_gaveta`.
   Só a PRIMEIRA peça devolve "nada". → O conserto é numa função só (`maior.py`: a certeza pedida em `usa`, lida em `gaveta`, dita em `hesitou`).
   Nenhuma função nova fora dali.
3. **"Na dúvida, não responde" também já existe:** `gaveta` devolver `None` já faz a frase seguir para quem pensa. Dúvida = o mesmo `None`.
   Não é preciso mexer em `aprende._do_intelecto` (o esboço acima dizia que sim: corrigido).
4. **Quem responde as dúvidas já está decidido no código:** o estudo pago só roda com o sim do dono; o plano dele estuda pelas sessões do PC.

## Onde este esboço podia virar remendo ou repetição
- **Três peças para o mesmo serviço.** Hoje nasceram na escola o juiz de fora (`escola/juiz.py`) e o topo do B (`escola/mede_dentro.py`), e
  agora a régua da dúvida. As três respondem "esta ficha serve ou não?". Na conversa só pode entrar UMA de cada vez, com medida:
  primeiro a dúvida dela (é a raiz e não tem modelo a mais); as outras ficam na escola até se provar que ainda falta algo.
- **A medida da Parte 1 não precisa de programa novo:** `mede_dentro.py certeza` já pede a certeza; falta só rodar as 1.000.
- **O último elo é fraco para o maior.** A resposta da dúvida volta como "mais um jeito de dizer" da ficha certa e "parece mas não é" da outra.
  O catálogo (o menor) usa os jeitos; o maior só lê o nome da ficha e dois jeitos dela, e o "não é" mostrado a ele não deu ganho (medido 17/12).
  Ou seja: a dúvida respondida melhora o que chega à mesa dela, mas ainda não a faz DEIXAR de duvidar daquele caso. Não resolvido aqui.
- **As 3.964 dúvidas paradas** são de outro tipo (jeito repetido em duas situações, da colheita), não dúvidas dela numa conversa. Não misturar.

## O esboço, corrigido pelo estudo
Fica só isto: **(1)** medir a régua da dúvida do maior nas 1.000 (programa que já existe); **(2)** `maior.py` pede e lê a certeza e volta a
dizer a dúvida, com a régua guardada no lugar da régua que já existe; **(3)** a trava no Argus; **(4)** conferir no celular do dono.
O resto do caminho já está ligado.

## IMPLEMENTADO (18/12, depois do "Sim" do dono) — como ficou
- `cerebro/intelecto/maior.py`: `DUVIDA = 0.5` (a régua, com os números da medida ao lado: ficou junto dos outros números do maior, e não no
  `regua.json` — esse arquivo é reescrito pela escola do menor) · `forca()` (a leitura da certeza, um lugar só; a escola usa a mesma) ·
  `usa().anota(forcas=…)` pede a certeza no mesmo pedido · `gaveta` devolve `None` na dúvida · `hesitou` diz as duas.
- `memoria/aprende.py`: `_do_intelecto` anota as duas fichas da dúvida; `hesitou` as entrega (saiu o formato antigo, do menor).
- A medida NÃO foi refeita (o dono: já foi feita): vale a das 150 de 18/12 — com 0,5 viram dúvida 11 das 18 forçadas e 8 das 92 certas.
- A trava: 9 provas novas em `provas/prova_aprende.py` (com respostas simuladas do servidor). 178/178.
- NÃO TESTADO: no celular do dono; o corpo da nuvem não tem o maior (lá nada muda).

---

# O ÚLTIMO ELO: ELA PERGUNTA AO ADULTO E APRENDE? (estudo, TRACO 18/12 — só leitura, nada mudado)

**LIDO:** `memoria/aprende.py` (`julga`, `veredito`, `ensina_gaveta`, `escolhas`, `_achados`, `_do_intelecto`); `robos/argus/motor/pede_stella.py`
(`_o_que_pede` e as linhas 316–350: a dúvida na mesma chamada); `memoria/estudo.py` (`lista`, `faz_escolha`); `cerebro/ciclo.py` 148–155 e
`escola/treina.refaz_gavetas` (o catálogo); `maior._entende` (o que ela lê de cada candidata).
**NÃO LIDO:** o resto de `pede_stella.py` e de `ciclo.py`; `escola/treina.material` (o estudo do menor).

## O que já existe (não se cria)
- **Perguntar ao adulto NA HORA** já está escrito (15/12, ideia do dono: aproveitar a ida ao Claude para atender a dúvida): quando ela hesita entre
  duas fichas, quem pensa recebe as duas opções junto com a mensagem e devolve "qual" (1, 2 ou 0 = nenhuma). Se a resposta for de uma das duas,
  `ensina_gaveta`: a frase vira mais um jeito de dizer da ficha certa e "parece mas não é" da outra — "aula na hora".
  Esteve morto de 16/12 até hoje (a dúvida nunca nascia) e voltou com o conserto de hoje.
- **O catálogo acompanha:** o ciclo do cérebro refaz as gavetas da ficha que mudou (`refaz_gavetas`), então a ficha que ganhou o jeito novo
  passa a chegar mais fácil à mesa dela.
- **A frase IDÊNTICA na vez seguinte** é pega pela reserva das palavras (`_achados`: o jeito inteiro está na frase), mesmo que ela duvide de novo.

## Onde o elo é fraco (as medidas e o código)
1. **Em 3 de cada 4 dúvidas ela não pergunta nada.** A pergunta ao adulto só existe quando a dúvida é entre DUAS fichas. Na medida de hoje, em
   15 de 20 dúvidas a outra opção era "nenhuma" — aí a frase sobe, o adulto responde ao dono, mas ninguém pergunta "a ficha que eu pensei
   serve ou não?", e nada é aprendido.
2. **Só o Claude ensina; o Groq não** (de propósito, no código). Na conversa de hoje (09:58) a dúvida subiu e quem respondeu foi o Groq: sem aula.
3. **O que ela aprende não chega aos olhos dela.** Na hora de escolher, ela lê de cada candidata o nome e os DOIS PRIMEIROS jeitos da ficha — em
   ordem alfabética (`nomes[:2]`, e os nomes são guardados ordenados). O jeito que o adulto acabou de ensinar só aparece se cair entre os dois
   primeiros do alfabeto. Por isso a certeza dela naquele caso não sobe: ela continua vendo a mesma coisa.
4. **As aulas juntadas treinam o menor** (o catálogo), não ela (já sabido).

## Onde dá para avançar (a decidir com o dono; nada proposto como feito)
- A pergunta ao adulto valer também para "esta ficha ou nenhuma?" (o caso de 3 em cada 4 dúvidas).
- Ela ver, de cada candidata, os jeitos MAIS PARECIDOS com a frase, e não os dois primeiros do alfabeto: aí o que o adulto ensinou aparece na
  mesa dela na vez seguinte, e a certeza tem de onde subir. (Não medido.)

---

# ESBOÇO 2 · O ÚLTIMO ELO: ELA PERGUNTA E GUARDA O QUE OUVIU (TRACO 18/12) — esperando o dono

Conserto por dentro: nenhuma tela muda. Nada implementado. Os dois pontos trabalham em cima de ideias que JÁ existem.

## OS FIOS LIDOS (para não duplicar)
`maior.gaveta`/`hesitou`/`_entende` · `aprende._do_intelecto`, `hesitou`, `caso`, `ensina_gaveta`, `escolhas`, `colhe`, `DA_COLHEITA`, `_nome_colhido` ·
`estudo.lista`, `ESCOLHA`, `faz_escolha`, `junta_colheita` · `pede_stella._o_que_pede`, `_segue_a_memoria`, a dúvida na mesma chamada (316–350) ·
`escada.USO` · `escola/supergerar.gerar_situacao` (como a escola monta as candidatas) · o livro e o pedido da aula da situação · a colheita
(`escola/intelecto/colheita`, contada: 9.613 linhas). **NÃO LIDO:** `junta_colhido` e por onde a junção roda no PC; `porta.semelhanca` por dentro.

## PONTO 1 — a pergunta ao adulto vale também para "esta ficha ou nenhuma?"
**A ideia que já existe:** "a dúvida na mesma chamada" (15/12): quem responde ao dono recebe as situações da dúvida numeradas e devolve "qual"
(0 = nenhuma); a resposta ensina a ficha (`ensina_gaveta`). As opções já são uma lista numerada (`aprende.escolhas`) e o 0 já existe.
**O que a prende a DUAS fichas** (os únicos lugares; é só deixar de exigir duas):
- `maior.gaveta`: quando a outra opção é "nenhuma", não diz a dúvida (`hesitou` fica vazio) → passa a dizer a ficha da dúvida, sozinha.
- `aprende.hesitou`: exige duas → as fichas da dúvida (uma ou duas).
- `estudo.lista`: exige duas e pergunta "entre X e Y" → com uma, pergunta "é a X ou nenhuma?" (o `ESCOLHA` já aceita 0).
- `pede_stella` (a frase ao motor e a aula): hoje o 0 não ensina nada → com 0, a frase vira "parece mas não é" daquela ficha (`ensina_gaveta(nao=…)`,
  a aula que o veredito "você entendeu errado" já dá).
**QUEM ENSINA: a ESCADA INTELIGENTE decide — não uma lista fixa** (corrigido em 18/12: o dono lembrou que a escada existe e que o Groq às vezes
acerta; a minha pergunta "a dúvida começa no Haiku?" estava errada — só a escada escolhe o motor, regra dele de 11/12).
- Hoje, em `pede_stella`, só ensina quem está numa lista fixa (`escada.USO['estudo']`: Haiku, Sonnet, Opus). O Groq nunca ensina, acerte ou não.
- A escada JÁ sabe quando o Groq é de confiança: tem o placar por TIPO de resposta (`escada.placar`), alimentado pela conferência do Claude numa
  amostra das respostas do Groq (`_audita`) e pelo veredito do dono (`anota_dono`); o tipo em que o Groq erra com certeza é "arriscado" e sobe
  sozinho para o Claude conferir (`arriscado`).
- A proposta, na ideia que já existe: a resposta à dúvida é mais um TIPO do placar da escada. O Groq ensina quando o placar desse tipo diz que
  ele acerta; enquanto não há experiência (ou se o tipo ficar arriscado), o Claude confere — e aí quem ensina é o Claude. A lista fixa sai;
  a pergunta "este degrau pode ensinar este tipo?" fica na escada, num lugar só.
- A decidir com o dono: no começo, o Claude confere TODAS as respostas do Groq às dúvidas, ou só a amostra de sempre (10%)? Todas = a escada
  aprende depressa e gasta mais do plano; a amostra = barato e lento (10 conferências pedem ~100 dúvidas).

## PONTO 2 — ela lê na conversa o que aprendeu a ler na escola (o achado dos fios)
**A ideia que já existe, e se perdeu no caminho:** o livro dela diz que cada candidata tem "um número, um nome e o ASSUNTO EM PALAVRAS".
A escola monta assim (`gerar_situacao`: `[1] cliente-chega-animado — chega empolgado`), e TODAS as medidas dela (os 86%) foram com isso.
A colheita tem esse assunto em palavras nas 9.613 linhas. Mas a memória não o guarda (a lista do que a colheita passa à ficha, `DA_COLHEITA`,
não o inclui) e a conversa põe no lugar os dois primeiros JEITOS da ficha em ordem alfabética (`aprende._do_intelecto`: `nomes[:2]`).
Exemplo real: a situação "abrir-aos-domingos" tem o assunto "abrir los domingos"; na conversa ela lê
"Titan, ayúdame a pesar costo y ganancia del domingo · Titan, estoy pensando en abrir el domingo, ¿qué opinas?".
Ou seja: na conversa ela lê outra coisa, que nunca foi medida.
**A proposta, em duas partes:**
- **2a — a fidelidade (sem comportamento novo):** a ficha guarda o assunto em palavras (mais um nome em `DA_COLHEITA`; a junção da colheita, que
  só soma o que é novo, preenche as fichas que já existem) e a conversa mostra a ela "nome — assunto em palavras", igual à escola. A ficha que
  o dono ensinou (sem colheita) continua como hoje.
- **2b — o que o adulto ensinou chega aos olhos dela (MEDIR ANTES):** depois do assunto, o jeito da ficha mais parecido com a frase
  ("como dizem: …"), pela semelhança que o Intelecto já tem. Muda o que ela lê em relação ao que estudou: mede-se na escola (a prova guardada
  das 300, com o mesmo formato) e só entra se a nota não cair.

## COMO FAZER (em partes, cada uma com a palavra do dono)
1. O ponto 1 (quatro lugares, acima) + a trava na prova. 2. A parte 2a (a lista `DA_COLHEITA`, a junção, `_do_intelecto`) + a trava.
3. A parte 2b: medir na escola; ligar só se não piorar. 4. A prova no celular do dono.

## Não conferido
- Por onde a junção da colheita roda no PC (quem grava na memória da nuvem): preciso ler antes de implementar a 2a.
- Quantas fichas de hoje não vieram da colheita (ficam sem o assunto em palavras).
- Nada disto foi medido nem testado: é esboço.

## IMPLEMENTADO DO ESBOÇO 2 (18/12, depois do "Gostei" do dono) — só as duas primeiras mudanças
- **Ela pergunta "é esta ou nenhuma?":** `maior.gaveta`/`hesitou` dizem a ficha da dúvida mesmo quando a outra opção era "nenhuma"; `aprende.hesitou`
  entrega uma ou duas; `pede_stella` leva a pergunta a quem pensa na mesma chamada; `estudo.lista` cria o item com uma ficha.
- **Ela anota a resposta também quando é "não":** o 0 de quem pensa vira "parece mas não é" da(s) ficha(s) da dúvida (`pede_stella` na hora e
  `estudo.faz_escolha`), pela mesma `ensina_gaveta` de sempre.
- Provas: prova_aprende 179/179 · prova_ferramentas 37/37 · prova_estudo 73/73 (5 provas novas, 1 ajustada).
- **NÃO FEITO (espera o dono):** quem ensina continua a lista fixa (só o Claude; o Groq responde e não ensina) — a escada decidir, com a
  concordância, é a 3ª mudança; a ficha guardar o assunto em palavras (2a) é a 4ª; o jeito mais parecido (2b) fica para medir.
- NÃO TESTADO no celular do dono.
- **A 3ª MUDANÇA IMPLEMENTADA (18/12, o dono: "Já faça a mudança"):** quem ensina a dúvida é a escada que diz — `escada.quem_ensina(degrau, qual)`,
  um lugar só, no lugar da lista fixa da conversa: o Claude sempre; o Groq quando CONCORDA com o que o intelecto pensou (ensina na hora, sem
  gastar o Claude); o Groq que discorda não ensina e a dúvida segue para o Estuda (o caminho que já existia: lá o Claude decide).
  DIFERENTE do que eu tinha explicado: o desempate do Claude não é na hora — fica com o Estuda, para não criar uma segunda chamada nem um
  trabalho em segundo plano gravando na memória. Provas: prova_ferramentas 39/39 (+3), escada_inteligente 23/23, cérebro 35/35.
  FALTA: a 4ª (o assunto em palavras) e o Estuda rodar de fato (nunca estudou um item).
- **A 4ª MUDANÇA IMPLEMENTADA (18/12, o dono: "Sim") — a parte 2a, a fidelidade:** a ficha guarda o assunto em palavras da colheita
  (`em_palavras`, mais um nome em `aprende.DA_COLHEITA`; `estudo.junta_colheita` o passa) e `aprende._do_intelecto` mostra ao Intelecto cada
  candidata como a escola mostra — o nome e o assunto em palavras; a ficha sem ele (a que o dono ensinou) mostra dois jeitos, como antes.
  As fichas que já existem são preenchidas sozinhas: o ciclo do cérebro junta a colheita de novo quando o corpo nasce (o plantão recomeça com
  o código novo). Conferido com a colheita de verdade numa memória de mentira: 9.245 fichas, as 9.245 com o assunto; juntar de novo não repete nada.
  Provas: prova_aprende 180/180 · prova_estudo 74/74 · ciclo 28/28. NÃO TESTADO no PC nem no celular do dono.
  FALTA: a 2b (o jeito mais parecido — medir antes) e o Estuda rodar.
