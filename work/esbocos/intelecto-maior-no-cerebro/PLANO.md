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
