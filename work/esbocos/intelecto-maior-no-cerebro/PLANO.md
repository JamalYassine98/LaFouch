# Instalar o Intelecto MAIOR inteiro no lugar do menor — plano · TRACO 16/12/2026 20:00

Palavras do dono (16/12): "Agora proponho instalar o intelecto maior no lugar do intelecto menor" (19:15) · "Não, instala todo ele, por que
assim, eu consigo ver ela estudando e melhorando cada dia" (19:17). Antes (15–16/12): "é um único intelecto, o maior"; "o maior SUBSTITUI o
menor no PC e o menor fica só na nuvem"; o menor desligado ("Desativa ele"); "se a Stella erra, ela re-estuda o que errou".
**Nada foi mudado ainda.** Isto é o estudo do que existe e a ordem das partes. É "por dentro" (nenhuma tela muda).

## O que existe hoje (lido por dentro)
- **O caminho da frase no PC**: `central/vigia.py` (linha ~329) chama `memoria/aprende.pronta(robo, texto)` → `_achados` → `_do_intelecto` →
  `cerebro/intelecto/modelo.gaveta(frase, robo, quem)`. Com `LIGADO = False` (15/12) a gaveta devolve sempre "nada" e valem as palavras
  soltas; a resposta sai SORTEADA entre as prontas da ficha; sem pronta, a frase vai pensar (a escada).
- **O maior** (Gemma 4 E4B no llama-server, porta 8137, ~3 GB da placa, 0,3–0,75 s por leitura) só existe na ESCOLA:
  `escola/treina.py: _gerador_ligado` liga o servidor, usa e DESLIGA a cada aula.
- **A corrente inteira do maior já está escrita uma vez**, em `escola/lado.py` (o lado a lado de 16/12): as candidatas de fonte neutra
  (a base e5 sem treino) → ENTENDER (o livro e o formulário da matéria `situacao`: a mais próxima e "bate"; não bate = 0 = sobe) →
  MONTAR (o livro da `montar-frase` com as respostas da situação escolhida: fala · serve · tipo resposta/pergunta/subir).
- **As notas** (PASSAGEM §11–12, lidas pelo professor): limites 96/96/95 · língua certa ~96 · língua real ~86–92 · situação 79–93 ·
  pt/es/contexto/montar 94–100; nenhuma 100×3. Lado a lado na situação: maior ~91 × menor ~92.
- **A aula ao vivo** (de hoje): cada aula rodada já conta ao app (`escola/ao_vivo.py`) — mas a aula só começa quando alguém roda o comando.

## As partes (cada coisa uma vez; a ordem)
1. **O maior vira ferramenta do cérebro** — o ligar/usar sai da escola para `cerebro/intelecto` (um lugar só): fica ligado enquanto o
   plantão do PC vive; a escola passa a usar o MESMO (não liga outro nem desliga o do cérebro). Precisa: a regra da placa (a voz tem
   prioridade; um estudo por vez; o uso do PC pelo dono) — é do plantão/OFICINA, **não lido**.
2. **ENTENDER pela porta que já existe** — `intelecto.gaveta()` passa a ser respondida pelo maior: candidatas neutras (a conta de
   `lado.py`, sem a certa "plantada" do teste) → o livro da situação (+ a 2ª leitura, o conferente) → a ficha, ou nada (sobe). O menor
   treinado (as gavetas e5 + a régua) sai do cérebro do PC no mesmo passo (com backup); `LIGADO` deixa de existir.
3. **MONTAR no lugar do sorteio** — em `aprende.pronta`, quando a ficha veio do Intelecto, a fala é montada pelo maior com as respostas
   da ficha (as peças da memória); "subir" = a memória não responde (vai à escada), como hoje quando não há pronta.
4. **As outras camadas na ordem do circuito** (língua certa → língua real → limites → contexto → situação → montar): cada uma é uma
   leitura a mais (~0,5 s). Qual entra na conversa e em que ordem está no circuito do dono (15/12 07:28) — **não reli**.
5. **O ciclo que faz ela melhorar a cada dia** — o que ela errou ou mandou subir na conversa de verdade vira material da aula do dia
   (a escola re-estuda o que errou) e a aula roda SOZINHA, por motivo (ex.: o PC livre e material novo), contando ao app — é isso que
   aparece na câmera. Hoje nada disso é automático.

## O que NÃO li / não conferi (antes de mexer em cada parte, ler por inteiro)
- `central/vigia.py` em volta da linha 329 (o que acontece depois da pronta: hesitou, crua, a escada) e `cerebro/escada.py`.
- O plantão do PC e a fila da placa (quem liga o quê, a prioridade da voz, o pedido "estuda").
- O circuito e o FORMULARIO-DO-ATENDIMENTO; os livros de cada matéria; `supergerar._PEDE`.
- Se o python do plantão tem o torch e a base e5 (as candidatas dependem deles).
- A nuvem: sem o maior (valem as palavras) — a decisão do dono para a Lulinet sem o PC continua em aberto.
- O Intelecto e a escola são da sessão ESBOCO: combinar por recado antes de tocar em `treina.py`, `lado.py` e `cerebro/intelecto`.

## Risco dito ao dono
Abaixo da régua dele (95×3): na situação, ~1 em 10 leituras erra; o conferente troca o erro caro (resposta de outro assunto) pelo barato
(sobe a escada). Fica só nas conversas DELE no app enquanto a régua não fechar? — **ele mandou instalar inteiro; o público (site) não foi dito.**

## Andamento
- **16/12 20:20 (dono 19:20: "Comece aqui mesmo") — parte 1a FEITA, por dentro:** `work/stella/cerebro/intelecto/maior.py` (GERADOR, PORTA,
  `ligado` → `anota`): o ligar-e-usar saiu de `escola/treina.py` (`_gerador_ligado` e `GERADOR` não existem mais lá); `treina.py` (3 chamadas),
  `micro.py` e `lado.py` chamam `maior.ligado`. Novo: se já há um servidor ligado na porta, usa e não desliga. Backup:
  `backup-2026-12-16-antes-intelecto-maior-no-cerebro`. Linhas (treina+micro+lado+cerebro/intelecto): 1289 → 1299. Recado à ESBOCO.
  Conferido aqui só com um servidor de mentira (o "já ligado" é usado e continua ligado; a resposta é lida). **NÃO testado no PC**: uma aula
  de verdade pelo caminho novo (o ligar/desligar é o mesmo código de antes, mudado de lugar).
- **Lido para a parte 1b** (`central/estuda.py` inteiro, `central/plantao.py` em parte): os estudos rodam como processo do Windows, um por
  vez; a voz e o gesto vêm primeiro; ao começar um estudo o motor da voz SAI da placa (dono 14/12 22:34); placa ≥ 60% por outro programa =
  o estudo espera. Já existe `estudo_sozinho` no plantão (não lido por dentro).
- **Falta para a 1b (o plantão manter o maior ligado):** ler `plantao.py` por inteiro (os motores, `estudo_sozinho`, `placa_ocupada`) e
  MEDIR no PC quanto a voz ocupa da placa junto com o maior (~3 GB) — a regra de hoje é "voz e cérebro revezam os 8 GB"; com o maior na
  conversa os dois são precisos na mesma hora. A decisão da regra da placa é do dono.
- **16/12 19:37 — A MEDIDA DA PLACA (foto do nvidia-smi mandada pelo dono):** 4751 MiB usados de 8188, uso 5%, com o motor da voz ligado
  (pid 33312) e sem o maior. Pelos registros das aulas: sem a voz a placa fica em ~930–1230 MiB → a voz ≈ 3,5 GB; o maior ≈ 3,2 GB
  (931 → 4128 MiB) e ≈ 3,47 GB nas rodadas mais novas (1218 → 4689). **Voz + maior ≈ 7,95–8,22 GB de 8,19 GB: não cabem com folga.**
  Uma leitura só; o pico da voz enquanto gera não foi medido. O olho do PC sem janela não pode rodar nvidia-smi (pede aprovação): o
  pedido de medida ocupou o olho 12 min e segurou duas respostas do Argus (parado às 19:36). A regra da placa espera o dono.
- **16/12 19:39 — as duas ideias do dono para a placa, CONFERIDAS no código (nada mudado):**
  1. "a voz mais lenta e ocupando menos": a ferramenta já existe — `cerebro/voz/cache.py` guarda os modelos na RAM e só os leva à placa
     durante o pedido (1–2 s), "a placa fica livre para o dono entre os pedidos" (dono 04/12). Mas a voz em uso, `chatterbox-mtl`
     (`geracao/fala.py:73`), é pedida com `troca=False`: nasce na placa e FICA lá — são os ~3,5 GB da foto. O Qwen ficou assim porque a
     troca dele "não pegou" (medido 04/12); do chatterbox não há medida: **não sei se a troca funciona nele**.
  2. "o maior diminuir e ir para a memória/CPU": o programa que o roda aceita dizer quantas camadas vão à placa; hoje está fixo em TODAS
     (`-ngl 99`, `cerebro/intelecto/maior.py`). Não muda com ele ligado: é preciso ligar de novo com outro número. **A velocidade com
     menos camadas não foi medida.** "O dono está usando o PC": hoje o PC só sabe (a) ele escreveu à casa nos últimos 30 min
     (`central/dono.py`) e (b) outro programa usa ≥ 60% da placa (`central/estuda.py`).
  Faltam duas medidas no PC (como pedido "estuda", sem ocupar o olho do Argus): a voz indo e voltando da RAM; o maior com menos camadas.
- **16/12 19:42–19:50 — AS DUAS MEDIDAS NO PC (dono 19:40: "sim"; pedidos "estuda" mede-placa-voz-1216-1 e mede-placa-maior-1216-1, commit c4b72e19d; só mediram):**
  - **A voz (chatterbox-mtl) consegue morar na RAM:** ir para a RAM 1,5 s · voltar à placa 0,9 s · depois da ida e volta ela falou igual
    (a mesma frase: 8,0 s antes, 6,2 s depois, o mesmo tamanho). Na placa ela ocupa ~3,1 GB parada e ~3,4–3,6 GB no pico de gerar; com
    ela na RAM a placa inteira fica em ~1,55 GB. O `cache.py` de hoje NÃO sabe movê-la (ela tem três redes dentro: t3, s3gen, ve).
  - **O maior com menos camadas na placa** (o livro da situação, 10.387 letras; a resposta inteira do formulário):
    | camadas na placa | ocupa | ligar | por frase |
    |---|---|---|---|
    | todas (99) | 3,47 GB | 7 s | ~1,4 s |
    | 24 | 2,09 GB | 7 s | ~4,7 s |
    | 12 | 1,86 GB | 7 s | ~12,5 s |
    | 0 (só memória e processador) | 0,75 GB | 7 s | ~17 s |
  - **A conta:** voz na RAM + maior inteiro = ~5,0 GB de 8,19 (cabe, sobra ~3 GB). Na hora em que a voz GRAVA uma fala com o maior inteiro
    na placa: ~1,55 + ~3,5 + 3,47 ≈ 8,5 GB — passa ~0,3 GB do total. **Os dois juntos nessa hora não foram medidos.**
  - `maior.ligado` ganhou `camadas` (quantas vão à placa ao ligar). Os dois programas de medida: `escola/mede_placa_voz.py` e `mede_placa_maior.py`.
- **16/12 19:50–19:56 — o dono: "o gerador de voz PODE usar RAM e processador, eu não ligo, até pq ele vai ficar gerando sem parar e é uma
  só vez". MEDIDO no PC (pedido "estuda" mede-voz-processador-1216-1, commit b2c1bc717; só mediu):** a voz de hoje gerando SÓ na RAM e no
  processador (16 processadores, 8 fios): carregar 11,6 s · uma fala de 3,8 s de som em 25,0 s · uma de 2,3 s em 16,2 s (na placa: 6 a 8 s
  a mesma frase) · a placa não foi usada (888 → 864 MiB). **Dá: ~3× mais lento por tomada, e a placa fica inteira para o maior.**
  NÃO lido ainda: o resto do estúdio da voz que usa a placa (o ouvido que confere cada tomada, a língua ouvida, o acabamento), o teto de
  180 s por fala no plantão (`FALA_PRAZO`) e o de 90 s no app (`BF_PRAZO`).
- **16/12 19:57–20:00 — FEITO (dono 19:55: "Sim"): A VOZ GERA NA RAM E NO PROCESSADOR.** `cerebro/voz/geracao/fala.py: _modelo` carrega a
  voz no processador (uma vez por motor, na RAM; não vai à placa). O teto de uma fala virou a conta pela frase, num lugar só —
  `central/ponte_stella.py: fala_teto` (ligar 30 s + cada tentativa: 1 s por letra + 30 s do ouvido) — usada pelo plantão (`faz_voz`) e
  pela ponte (`_grava_fala`, + 120 s da vez na caixa); `plantao.FALA_PRAZO` (180 s fixos) saiu. O ouvido que confere (`cerebro/ouvido/sons.py`)
  não mudou: continua indo à placa só enquanto confere. Backup: `backup-2026-12-16-antes-voz-no-processador`. Recados à ESBOCO e à OFICINA.
  Lido antes: o estúdio da voz (fala, cache, motor), o ouvido (onde usa a placa), `faz_voz` e `_grava_fala`, e o `bfUma` do app.
  `prova_plantao.py`: 138 de 139 — a que falha ("o toque mandado vai às MÃOS dele") já falhava antes da mudança (conferido).
  **PROVADO NO PC** (commit 7d9f82feb, pedido de voz de verdade pela caixa, fora do banco): "Entendido, señor. La placa queda libre para
  el intelecto." → FALA PRONTA na 1ª tomada, o ouvido ouviu a frase exata (nota 1,0), gerar 27,5 s, a tomada inteira 44,6 s, o pedido
  71 s com o motor recém-ligado (o teto dela: 288 s). **Não conferido:** a placa com a voz ligada (não consigo ler a placa daqui);
  no app, a fala que demora mais de 90 s (`BF_PRAZO`) aparece sem voz na primeira vez e toca do banco depois — o app não foi mudado.

### Parte 1b — FEITA (16/12 20:10, commit c19c373fc)
- `cerebro/intelecto/maior.py`: um lugar só para o maior — `liga()` (sobe o servidor) · `vivo()` · `usa()` (o anota) · `ligado()` (para um trabalho: usa o que está de pé; sem ele liga e desliga o seu).
- `central/plantao.py: maior_de_pe()`: a cada 15 s, se ninguém responde na porta 8137 e não há pausa nem estudo rodando, liga; caiu, liga de novo; cada novidade uma vez no registro.
- Visto no PC (indireto, pelo registro do servidor): subiu às 20:04:40 com o plantão no commit novo, carregou em 3,3 s, 4 lugares de fala ao mesmo tempo (n_slots = 4, 24.576 cada); a aula das 20:05 da escola (situação, 100 perguntas) rodou NELE (79% tudo certo, ~1,6 s por frase) e, quando ela acabou (20:09:50), o registro não recomeçou — o servidor não foi desligado pela aula.
- NÃO conferido: a porta respondendo depois da aula (daqui não alcanço a porta nem o nvidia-smi); a placa com ele parado; o "encolher quando outro programa do dono pega a placa" NÃO foi feito (fica com a parte 2, junto da regra de quem está usando o PC); a aula escrevendo escola/agora.

### Parte 2 — FEITA (16/12 20:20, commit b7ffdee0a; backup `backup-2026-12-16-antes-entender-pelo-maior`)
- A porta é a mesma (`intelecto.gaveta · ultima · hesitou`), agora em `maior.py`: a memória (`aprende._candidatas`) entrega até 6 fichas (de quem responde, para quem fala, na língua, com palavra em comum) e o maior escolhe com o livro e o formulário da aula `situacao` (`maior.aula`, que o `lado.py` também usa). Não bate / sem candidata / maior desligado / mais de 20 s → None: valem as palavras e a escada.
- Só a conversa do DONO (`quem == 'dono'`); o cliente do site como estava.
- O menor saiu da conversa: `LIGADO`, `gaveta`, `_le`, `hesitou`, `ultima` saíram de `modelo.py`; os dois "esquenta o intelecto" (vigia, ponte) saíram. Ficou em `modelo.py` o que a escola usa (`ligado` para comparar, `carrega`, `notas`, `cl`, `cresce`, `guarda`, formas e sentidos).
- O estado do maior vai ao `estado.json` (`maior`). Visto no PC 20:19:03: "o Intelecto maior está ligado (porta 8137) · a placa: 4347 MiB" — o plantão (Ubuntu) alcança o servidor (Windows).
- DIFERENTE da escola: as candidatas da conversa vêm das PALAVRAS da memória, não das vizinhas da base e5 (lado.py); frase sem nenhuma palavra em comum com a ficha certa não chega ao maior (sobe a escada). O texto vai como "cliente:" (o formato do livro), mesmo sendo o dono. `hesitou()` = None (o formulário não tem a segunda).
- Conferido: prova_aprende 163/163 (igual a antes); conferência rápida com servidor de mentira (leu, não bate, cliente fora, desligado, a mesma frase não pergunta duas vezes). NÃO testado: uma frase de verdade do dono lida pelo maior no PC; o tempo a mais por mensagem (~1,5–2 s pela aula); encolher com a placa ocupada (não feito).

### Parte 3 — FEITA (16/12 20:54, commit 4c822cc1c; backup `backup-2026-12-16-antes-montar-pelo-maior`)
- `maior.monta(frase, situação, respostas)` com o livro e o formulário da aula `montar-frase` (até 3 respostas como peças) → (a fala, o tipo) · False = SUBIR · None = sem o maior.
- `aprende.pronta`: quando o Intelecto leu a frase inteira (`lida`), no lugar do SORTEIO ele monta a fala com as respostas da ficha que são do robô; SUBIR = a memória não responde (a escada). Sem o maior: o sorteio de sempre. As colhidas "de todos" continuam pela ficha única (`_crua`, agora num lugar só).
- O registro (`ponte.log`) conta o que o Intelecto fez também quando a memória responde (vigia: "a memória respondeu … · o intelecto: …").
- No PC 20:53: o plantão religou com o código novo e achou o maior de pé. A memória do Argus tem 5.659 respostas colhidas dele + 4 provadas (onde o montar vale) e 65.440 "de todos" (ficha única).
- DIFERENTE da escola: as peças vão como estão na memória (com "senhor", sem tirar as frases que perguntam — o lado a lado tirava); nenhuma conferência de programa de "só palavras das peças" (na escola quem lê é o professor).
- Conferido: prova_aprende 163/163; conferência rápida com servidor de mentira (montou, subir, desligado; 2 pedidos ao maior por mensagem). NÃO testado: frase real do dono; o tempo (entender + montar: estimo 3–6 s por mensagem pela velocidade da aula); a qualidade da fala montada para o DONO (o livro foi escrito para cliente).

### A ORDEM CERTA — o Intelecto lê primeiro (16/12 21:2x; backup `backup-2026-12-16-antes-o-intelecto-le-primeiro`)
- Dono 21:10–21:16: "Não é pra ter supostamente conserto, deu muito trabalho contruir o intelecto" · "Sem remendo" · "Era para o intelecto pegar da memória" · "Eu solicitei esse programa?" · "Sim" (tirar o programa na frente dele e o remendo, e instalar na ordem: o Intelecto lê primeiro, depois a memória).
- SAIU: `aprende._candidatas` (o programa que separava 6 situações pelas palavras da frase ANTES de ele ler — decisão minha na parte 2, não pedida) e a regra do verbo de tocar posta por cima.
- ENTROU, com o que a escola já tem: 1 `intelecto.interpreta` (a aula `limites`: a interpretação em uma frase) · 2 `aprende._para_o_que_entendeu` (a memória procurada com as palavras do que ele entendeu e da frase que leu) · 3 `intelecto.gaveta` (a aula `situacao`) · 4 `intelecto.monta` (a aula `montar-frase`).
- O registro (ponte.log) passa a mostrar a linha inteira do que o Intelecto fez (o corte era de 160 letras e escondia o "montou").
- NÃO decidido / NÃO feito: o que fazer quando ele marca "pede o que não pode" (hoje só aparece no registro); a procura na memória continua por palavras em comum (agora com a interpretação dele); 3 leituras do maior por mensagem (interpretar, escolher, montar).
- Conferido: prova_aprende 163/163; conferência rápida com servidor de mentira (a ordem dos pedidos; "aperta o botão de peças" → tocar-um-botao sem regra de verbo). NÃO testado com frase real.
