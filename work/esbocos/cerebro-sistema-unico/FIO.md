# O FIO DAS ESTRUTURAS — uma por vez (dono 15/12 11:24)

"Leia as estruturas do Argus, Stella, Memória, Cérebro, Escada. Para cada estrutura, você vai ler UMA estrutura, analisar com detalhes e juntar se puder. E depois vai para a próxima. Para cada estrutura analisada você tem que ver para onde o fio vai, ou seja, para onde a função está indo."

Como foi medido: um programa leu todos os `.py` de `work/stella` (fora provas e obsoletos) e contou arquivos, linhas, funções, quem importa quem e quem cita cada nome. Tamanho de hoje: ARGUS 62 arquivos · 5.845 linhas · 371 funções — STELLA (central + base + casa) 16 · 4.512 · 321 — CÉREBRO (sem a escada) 33 · 3.036 · 177 — ESCADA 1 · 744 · 61 — MEMÓRIA 9 · 2.123 · 136 — ESCOLA 28 · 2.921 · 116.

---

## 1. ARGUS (`work/stella/robos/argus`) — lido e analisado em 15/12

Debaixo do nome "Argus" moram TRÊS coisas diferentes:

### A. O CONFERENTE — o ofício dele de verdade (~5.100 linhas)
`motor/` (34 arquivos), `setor_app/`, `setor_site/`, `setor_nuvem/`, `retratos/lotes/`.
- **O fio:** o pedido "confere o app/site" entra pelo plantão (`central/plantao.faz` → `motor/montagem.roda_porta` → `setor_app/porta.py` ou `setor_site/porta.py` → o motor → `motor/selo.py`). E pela ferramenta `confere_tela` (`cerebro/fonte/ferramentas` → `maos/aparelho.confere` → `motor/compara`).
- Não passa pela conversa. É fechado em si. **Nada para juntar aqui.**

### B. O CORPO — as mãos e a câmera (643 linhas)
`maos/aparelho.py`, `maos/maos.py`, `maos/olho.py`.
- **O fio:** quem usa é a Stella (`central/vigia`, `central/ponte_stella`, `central/video`) e o Cérebro (`fonte/ferramentas._maos` e `_confere_tela`, `fonte/confere.fonte`).
- Já é um caminho só para todas as mãos (`aparelho.fila` e `aparelho.pede`).
- **Está na pasta errada:** é de todos os robôs, não do Argus (dívida já anotada no CADERNO em 10/12). Mudar de pasta é troca de endereço: só com backup, de uma vez.

### C. A CONVERSA — `motor/pede_stella.py` (371 linhas)
`conversa()` (140 linhas), `_ficha`, `_andamento`, `pela_memoria`, `_segue_a_memoria`, `sem_fonte`.
- **O fio:** `central/vigia.pensa_argus` → `pede_stella.conversa` → a Memória (`aprende.lida`, `resolve_de`, `para_o_cerebro`; `caderno.base`) → a Fonte (`ferramentas.consulta`) → a Escada (`escada.soma` / `escada.pensa`).
- Nada aqui é do ofício de conferir: é o **cérebro conversando**, guardado na pasta do Argus.
- **É aqui que nasce o 1º Claude.** O texto fixo dentro de `conversa()` diz: "o que não está lá, você não faz — diga isso numa frase" e "a sua sessão no PC é a ÚLTIMA ferramenta".
- No mesmo arquivo, sem relação: `olha`, `olha_foto`, `frase` (a Stella olha a foto da conferência). `olha()` não é chamada por ninguém.

### O que está repetido (o que tem de virar UM)
1. **"Quem o Argus é e o que pode"** está escrito em 5 lugares: `identidade/PERSONALIDADE-ARGUS.md` · `memoria/caderno/BASE.md` (seção argus) · o texto fixo de `pede_stella.conversa` · `central/trabalho.instrucao` e `_pedidos_txt` (o 2º Claude) · `.claude/agents/*.md`.
2. **"As ferramentas dele"** em 4: a linha "Ferramentas" do `BASE.md` · `ferramentas.FERRAMENTAS` · `ferramentas.OLHOS_FERRAMENTA` · o texto do pedido em `conversa()`.
3. **Os dois Claudes:** o da conversa (definido em C) e o do trabalho (definido em `central/trabalho.py`, estrutura Stella). O fio de C termina na Escada e em `trabalho.py`.

### Pontas soltas (citadas só em documentos; pela regra 12d eu NÃO apago — o dono diz "sai" ou "fica")
`setor_app/defeitos_conhecidos.py` · `setor_app/itens.py` · `retratos/lotes/lote1.py` · `retratos/lotes/regrava.py` · `retratos/lotes/explica/faz.py` · `retratos/lotes/mapa_app.py` · `pede_stella.olha`. (`nuvem/entrada.py` é usado pelo Dockerfile do Argus antigo da nuvem; `setor_nuvem/login_anonimo.py` pelos robôs do GitHub.)

### Juntar — o que deu e o que não deu
- **Dentro do Argus, sozinho: nada a juntar.** A e B já são um caminho cada.
- **A junção de verdade é C com o `trabalho.py`** (um Argus, um texto de quem ele é, uma lista de ferramentas). O fio de C sai do Argus e vai para a Stella e a Escada: só dá para juntar depois de ler as duas.
- **Nenhum código foi mexido.** Motivo: o `main` entra sozinho no PC quando ele liga, e hoje o PC está desligado — não há como provar no celular do dono.

---

## 2. STELLA (`work/stella/central`, `work/stella/base`, `casa.py`) — lida e analisada em 15/12

16 arquivos · 4.512 linhas. Lidos por inteiro: casa, vigia, ponte_stella, trabalho, plantao, lugar, casa_nuvem, nuvem/mesa, sala, quem, estuda, dono, saude, video, cotas, guarda. Não lidos (não são o cérebro): `presenca.mjs`, `stella.pyw` (o escudinho) e os instaladores.

### O que cada arquivo é e para onde o fio vai
- **`casa.py`** — os endereços e as listas únicas (robôs, olhos, nomes). Todos usam. Fim de fio. Certo.
- **`base/guarda.py`** — a porta única de guardar na nuvem (com a cópia na máquina). Usam: a Memória, a Escada (saúde), o mapa vivo. Fim de fio. Certo.
- **`base/cotas.py`** — o caderno único dos gastos. Usam: a Escada, o estudo, o trabalho, o corpo da nuvem. Fim de fio. Certo.
- **`plantao.py`** — o laço do PC (a cada 3 s): atualiza o código pelo main, faz os pedidos da caixa (conferência, voz, gesto, provas, estuda), chama `trabalho.olha` (a cada minuto), o ciclo do cérebro e liga a ponte. O fio vai para o Argus-conferente, a voz, `trabalho`, `ciclo`, `ponte_stella`.
- **`ponte_stella.py`** — pega os pedidos do app (`stellaPedidos`) e responde. O fio da CONVERSA: `ciclo` → `atende_pedido` → `conversa` → `_conversa` → `vigia.atende`. Também: o estado do PC para a Central, a presença, o banco de falas (a voz de cada resposta), a foto do chat, a tela do dono, as conversas pendentes.
- **`vigia.py`** — tem o nome de "vigia da sala", mas guarda o ATENDIMENTO ÚNICO de toda mensagem (`atende`): comandos fixos → veredito → resposta pronta da memória → `pela_escada` → `pede_stella.conversa` (Argus, parte C) → as mãos → guardar o caso.
- **`trabalho.py`** — a sessão do Claude com as mãos (o "2º Claude"): a lista do que pode e do que nunca, a instrução, o plano primeiro e depois os créditos, a conversa que continua, a conferência obrigatória das partes.
- **`lugar.py` + `nuvem/mesa.py`** — o corpo da nuvem (a máquina stella-mesa): nasce do main e chama o MESMO `ponte_stella.conversa` e o MESMO `vigia.vigia`.
- **`casa_nuvem.py`** — OUTRO corpo de nuvem: uma máquina do GitHub que roda o `trabalho.py` quando o PC não pegou um pedido do main.
- **`sala.py` + `quem.py`** — a porta da mesa para as sessões (chave, entra, escuta, diz) e a regra de "para quem é a mensagem".
- **`estuda.py`** — o pedido "estuda" na placa. **`dono.py`** — o dono está trabalhando? **`saude.py`** — o sinal de vida. **`video.py`** — a câmera ao vivo dos aparelhos.

### As portas por onde a fala do dono entra (todas chegam em `vigia.atende`)
1. O chat do app → `ponte_stella` → `vigia.atende`.
2. A mesa do laboratório → `vigia.vigia` (o laço da sala) → `vigia.atende`.
3. Com o PC desligado → `nuvem/mesa.py` → `lugar` → os mesmos dois de cima.
O atendimento é um só. **Isto está certo.**

### O que está repetido dentro da Stella (o que tem de virar UM)
1. **Os textos que mandam numa sessão do Claude — são 6:** `trabalho.instrucao` + `_pedidos_txt` (o Argus com os olhos) · `ponte_stella.MESA_RESPOSTA` (o olho na mesa: um `claude` novo por mensagem) · o texto do "APP, …" no chat (`ponte_stella._conversa`) · o texto do recado · `vigia.ORDEM_TAREFA` · `vigia.OLHO_TAREFA` ("ache um fato, não mude nada, 2 frases"). Cada um dá poderes diferentes ao mesmo Claude.
2. **"Chamar a sessão e trazer a resposta" — 2 jeitos:** `vigia.chama_olho` (na mesa: uma linha que espera e pergunta de 20 em 20 s) e `ponte_stella._pendente` + `fecha_pendentes` (no chat). Os dois terminam em `vigia.fala_do_olho`.
3. **A sessão na nuvem — 3 jeitos:** `lugar.volta` (o corpo stella-mesa roda o `trabalho.py`) · `casa_nuvem.py` (a máquina do GitHub roda o mesmo `trabalho.py`) · `robos/argus/nuvem/entrada.py` (o Argus antigo da nuvem, da conferência). O próprio código diz que falta juntar ("até a parte 2 de juntar a casa nuvem").
4. **As caixas de pedidos — 4:** a caixa do PC (`central/pedidos`) · os pedidos das sessões (no main e em `~/.stella/sessoes/pedidos`) · `stellaPedidos` na nuvem · a pasta dos gestos (`~/.stella/olhos`). O circuito já marca "a caixa única: a analisar".
5. **O atalho antigo ao lado do novo:** `vigia.ONDE_ORDEM` ("onde você está?") continua ao lado da ferramenta `onde_estou`. O CADERNO de 10/12 já dizia: "falta tirar o atalho antigo depois de provado".
6. **Só o Argus existe de verdade:** `vigia.QUEM = 'ARGUS'`, as ordens fixas começam com "argus", e a ponte recusa outro robô ("só o Argus conversa por enquanto"). A Stella é dita "para os seis", mas o atendimento está escrito para um.

### A mesa: o código e as regras não dizem a mesma coisa
- Comentários no código: "a mesa velha saiu em 14/12", "a Reunião não existe mais".
- Mas continuam vivos: o laço da sala (`vigia.vigia`), `sala.py`, o ouvido da mesa (`ponte_stella.ouvido`), `retoma`.
- O dono disse (11/12): "a mesa não sai agora; primeiro o Argus completamente funcional". Então a mesa FICA; o que está errado são os comentários e as regras que a dão por morta.

### Juntar — o que deu e o que não deu
- **Certo e já único:** os endereços, a guarda, as cotas, o atendimento (`vigia.atende`), a hierarquia do plano.
- **Para juntar (nesta ordem, de uma vez, com backup):** os 6 textos de sessão em um; os 2 jeitos de chamar a sessão em um; os 3 corpos de sessão na nuvem em um; o atalho `ONDE_ORDEM`.
- **Nenhum código foi mexido.** O mesmo motivo do Argus: o `main` entra sozinho no PC e o PC está desligado.

---

## 3. MEMÓRIA (`work/stella/memoria`) — lida e analisada em 15/12

9 arquivos de código · 2.123 linhas, mais os textos (o caderno BASE, os 10 conhecimentos, os planos). Lidos por inteiro: aprende, conversa, caderno + BASE.md, estudo, indice, planos, camadas, ata, conhecimentos/gera.

### O que cada peça é e para onde o fio vai
- **`aprende.py` (919 linhas) — o coração.** Guarda e acha: as fichas (os assuntos), as lições, a resposta pronta, os fatos da loja, o veredito do dono, a colheita, o aprender com o uso, o contador. O fio de ENTRADA: `vigia.atende`, `pede_stella`, as ferramentas, o estudo, o ciclo, a escola. O fio de SAÍDA: a guarda (a nuvem), o Intelecto (para ler a frase), a Fonte (a resposta viva), a Escada (o veredito ensina o motor).
- **`conversa.py`** — a gaveta Conversas: cada fala e o caso dela. Entrada: o vigia e o aprende. Saída: a guarda.
- **`estudo.py`** — a gaveta Estuda: a fila do que ela não sabe e como estuda um item. Saída: a Escada (uso "estudo"), as cotas, o índice.
- **`indice.py`** — a busca nos documentos do projeto e nas lições. Entrada: a ferramenta "memoria", o estudo, os planos.
- **`planos.py` + `planos/*.md`** — o que o dono planejou e decidiu, com as palavras dele. Mora no git.
- **`camadas.py`** — o resumo de cada dia. **`ata.py`** — a ata da mesa.
- **`caderno.py` + `caderno/BASE.md`** — "o que a Stella passa ao robô": um texto escrito à mão (o geral e a seção do Argus). Entrada: só `pede_stella._ficha`.
- **`conhecimentos/gera.py` + as 10 páginas** — as regras escritas DENTRO do código (`FIXAS`), que viram páginas e depois lições (`aprende.le_livros`).

### ACHADO PRINCIPAL — de onde vêm os "conceitos antigos" que o Argus repete
Eles estão escritos na própria Memória, e ela os entrega em toda conversa:
- **`conhecimentos/07-quem-conserta.md`** (gerado de `gera.py`): "O robô só olha e conta o defeito; quem conserta é a sessão do papel (o Argus: 'o conserto é da APP')". E ainda fala em "PLANTAS" (o nome antigo de Retratos) e "cada olho mora na nuvem e o PC o potencia".
- **`conhecimentos/01-jeito-de-pensar.md`**: "nunca promete mudar o app".
- **`conhecimentos/09-vocabulario.md`**: "os OLHOS = as sessões do Argus".
- **`caderno/BASE.md`**: "As SESSÕES do Claude: ESBOÇO, APP, SITE, NUVEM, PC. Entram com a própria chave"; "Você CHAMA as sessões"; "Ainda NÃO faz… diga 'isso não é comigo, senhor'".
- Como chega nele: as páginas 01, 03, 04, 05, 06, 07 e 09 são "livros" — cada linha vira LIÇÃO (do ofício `argus` ou `todos`) e vai sozinha na pergunta. O BASE.md vai em toda mensagem.
- **Por isso corrigir na conversa não adianta:** a cada resposta ele relê o texto antigo.

### O que está repetido dentro da Memória (o que tem de virar UM)
1. **"Onde fica cada tela" em 3 lugares:** os blocos "Onde fica: …" do `BASE.md` (à mão) · a página `02-caminhos.md` (gerada) · o código `cerebro/fonte/caminhos.py` (o mapa vivo e os retratos — a verdade).
2. **O saber fixo do robô em 2 casas:** o `BASE.md` (texto à mão) e o `gera.py` (texto dentro do código). Os dois dizem "como responder", "quem conserta o quê".
3. **Cortar a frase em palavras, 3 funções diferentes:** `indice.palavras` (corta em 6 letras) · `intelecto.palavras` (a do aprende e do caderno) · `fonte/confere.palavras`. O CADERNO de 10/12 já marcava: "falta juntar".
4. **Ordens reconhecidas por lista fixa, todas com "argus" escrito:** aprende, esquece, mudou, fato, resposta, aprova, recusa, lições paradas, o que você aprendeu. É a porta por palavra que o dono chamou de remendo; ficam até o Intelecto ler essas frases.

### O fio que está ao contrário
- A ideia confirmada pelo dono (linha A dos planos): "o Intelecto lê toda frase, sempre, em primeiro lugar; a memória nunca fica na frente dele".
- No código: o atendimento chama a MEMÓRIA, e é a memória que chama o Intelecto por dentro (`aprende.lida`, `_do_intelecto`). Numa mensagem só, a frase é lida até 4 vezes por caminhos diferentes (o veredito, o julga, a resposta pronta, "o que a frase pede").

### "O que resolve cada situação"
- Só 592 das 9.640 situações têm a marca, todas do Argus: 75 ferramenta · 261 sessão · 256 conversa. As outras 9.048 não dizem o que as resolve.

### Juntar — o que deu e o que não deu
- **Certo e já único:** a guarda (uma porta), a conversa com o caso dentro (um caderno), os planos, a ficha → lição.
- **Para juntar:** os 3 "onde fica" em um (o código); o saber fixo num lugar só; as 3 funções de palavras; e o Intelecto na frente da memória (o fio certo).
- **Tirar os conceitos antigos das páginas muda o que a memória ensina** (as lições de livro saem e entram sozinhas quando a página muda). É mexer na memória viva: só com o "sim" do dono, de uma vez e com backup.
- **Nenhum código foi mexido.**

---

## 4. CÉREBRO (`work/stella/cerebro`, sem a escada) — lido e analisado em 15/12

33 arquivos · 3.036 linhas. Lidos por inteiro: `intelecto/` (porta, modelo, juncao, regua, o LEIA), `fonte/` (ferramentas, confere, caminhos), `ciclo.py`, `visao.py`. **Só os cabeçalhos** (o dono pausou a voz em 15/12): `voz/`, `ouvido/`, `intelecto/voz/` — cerca de 1.860 linhas que eu NÃO li por dentro.

### O que cada peça é e para onde o fio vai
- **`intelecto/porta.py`** — corta a frase em palavras, por extenso, a língua. Usam: a Memória (aprende, caderno, estudo), o vigia, a ponte.
- **`intelecto/modelo.py`** — o Intelecto PEQUENO treinado (`gaveta`): diz de que situação é a frase, ou fica em dúvida. Usam: `aprende._do_intelecto` e `hesitou`, a escola.
- **`intelecto/regua.py`** — LISTAS DE PALAVRAS que decidem: o peso da frase (simples · normal · pesado · muito), se "mexe no código", se o dono "mandou mexer", se a fala "anuncia um gesto", se é para olhar a tela dele. Usam: a Escada (o motor), o vigia (as mãos), a ponte (a tela do dono).
- **`intelecto/juncao.py`** — monta a fala (um tratamento, um cumprimento, tira o "Conferido" à toa). Usam: `aprende.pronta` e o vigia.
- **`fonte/ferramentas.py`** — as 8 ferramentas da conversa (onde_estou, memoria, casos, mudou_hoje, tela, botao, maos, confere_tela) e, à parte, a lista `OLHOS_FERRAMENTA` (os comandos para a sessão). O fio vai para a Memória (índice, aprende), o corpo (aparelho) e — para cima — `central/vigia.quem_sou`.
- **`fonte/confere.py`** — "o que se afirma tem de estar na fonte" (a conversa, a ata) e a conferência da parte de cada olho (grava o resultado e ensina a Escada).
- **`fonte/caminhos.py`** — o caminho até cada tela: o mapa vivo (na guarda) e, de reserva, os retratos.
- **`ciclo.py`** — o que roda por motivo: os livros, a colheita, o resumo do dia, o Titan, o mapa vivo (pede um trabalho ao Argus no PC) e o estudo.
- **`visao.py`** — acha, sem IA, onde a tela piscou, travou ou apagou num vídeo. Usa: o aparelho.

### O que está repetido dentro do Cérebro (o que tem de virar UM)
1. **Quem lê a frase — são 3 leitores decidindo ao mesmo tempo, e um 4º fora:**
   - o treinado (`modelo.gaveta`): diz a situação;
   - as listas do peso (`regua.peso`, `ficha`): dizem a força do motor;
   - as listas dos gestos (`regua.TOQUE`, `ANUNCIA`, `VE_DONO`, `VIDEO_DONO`) e as da língua (`porta.lingua`): dizem se as mãos podem agir e em que língua falar;
   - o Intelecto MAIOR (o gerador, na escola): ainda não ligado a nada.
   A linha C dos planos (confirmada pelo dono): "o peso e o tipo têm de vir da leitura do Intelecto". Hoje vêm de lista de palavras.
2. **Cortar a frase em palavras — 5 funções:** `intelecto.porta.palavras` · `fonte/confere.palavras` · `fonte/ferramentas._palavras` · `fonte/caminhos._n` · `memoria/indice.palavras`. O LEIA do Intelecto já marca: "a fazer: absorver as outras cópias".
3. **As ferramentas do Argus — 2 listas para 2 Claudes:** `FERRAMENTAS` (o Claude da conversa: 8, quase todas só de ler) e `OLHOS_FERRAMENTA` (a sessão: 9 linhas de comando). O que um tem, o outro não tem.
4. **Ferramentas que não existem em nenhuma das duas listas:** entregar um arquivo ou um desenho no chat do dono; ligar ou mostrar uma câmera. Por isso "me passe o circuito" e "ligue a câmera" não têm como ser feitos por ninguém.
5. **Nomes iguais para coisas diferentes:** `confere.py` (a fonte × a voz), `aprende.py` (a memória × a voz), `estudo.py` (a memória × a voz), `porta.py` (5 arquivos).

### Os fios que sobem (o cérebro chamando quem devia chamá-lo)
- `fonte/ferramentas._onde_estou` → `central/vigia.quem_sou`.
- `ciclo._mapa_vivo` → `central/trabalho.pede_local` (abre uma sessão no PC).
- `intelecto/porta._nomes` → `central/quem`.
- A Memória chama o Intelecto por dentro (ver a estrutura 3).

### Juntar — o que deu e o que não deu
- **Certo e já único:** a junção (uma), os caminhos (o mapa vivo), a conferência "tem fonte", a Visão.
- **Para juntar:** os leitores da frase num Intelecto só (o que hoje é lista passa a ser leitura); as 5 funções de palavras; as 2 listas de ferramentas em uma, para um Argus só — com as que faltam (entregar no chat, a câmera).
- **Nenhum código foi mexido.**

---

## 5. ESCADA (`work/stella/cerebro/escada.py`) — lida e analisada em 15/12

1 arquivo · 744 linhas · 61 funções. Lido por inteiro.

### O que há dentro e para onde o fio vai
- **Os degraus e os preços** (`PADRAO`, `custo`): Groq, Haiku, Sonnet, Opus.
- **O bolso** (`bolso`, `plano_livre`, `plano_cheio`, `anota_plano`): o plano da semana → os créditos do mês → a reserva só em emergência. Usa as cotas. **Certo e único** (o `trabalho.py` pergunta aqui).
- **O 1º Claude mora AQUI:** `_sessao`, `_abre`, `_manda`, `_pelo_plano`. Abre o Claude Code na pasta vazia `~/.stella/pensa`, só com a ferramenta de ler, 6 voltas, e apaga a conversa depois de cada pergunta.
- **Falar com um degrau** (`_pergunta_degrau`): o Groq, o Claude pela chave, ou o Claude pelo plano.
- **A saúde dos degraus** (`doente`, `falhou`, `acertou`): 3 falhas = 10 min fora, guardado na nuvem.
- **A porta dos usos** (`USO`, `pensa`): conversa = Groq · dentro = Haiku e depois Groq · estudo = Haiku, Sonnet, Opus.
- **A conversa** (`decide`, `soma`, `rota`, `sobe`): o Groq responde; sem certeza, sobe ao Claude no degrau de menor gasto esperado; quem sobe recebe o rascunho de baixo.
- **O motor da sessão** (`modelo_sessao`): simples = Haiku · normal e pesado = Sonnet · mexe em código = Opus. Usa: `trabalho.py`, a ponte (o olho na mesa).
- **O que ela aprende** (`placar`, `chance`, `anota_olho`, `anota_dono`, `anota_pc`, as amostras): guarda no placar da escola.
- O fio de ENTRADA: `pede_stella.conversa`, o vigia, o trabalho, o estudo, a ata, o ciclo, a conferência das partes. O fio de SAÍDA: as cotas, a guarda, o placar da escola, a régua do Intelecto.

### Onde ela foge do conceito do dono
O conceito (15/12 11:00–11:03): "Se a ferramenta é suficiente, usa a ferramenta. Se é algo que o Groq dá conta, usa Groq. Se não tem Groq, usa Haiku. Se for mais difícil, Sonnet → Opus." E: "Não é que não resolve" — é escolher certo de primeira.

1. **A escada não conhece as ferramentas.** Quem decide "ferramenta, conversa ou sessão" é `pede_stella._segue_a_memoria` (estrutura Argus), pela marca da Memória. A decisão está partida em 4 lugares: a marca na ficha (`aprende.resolve_de`) · `_segue_a_memoria` · `escada.decide`/`soma` · e o próprio motor amarrado, que pode escrever "chama a sessão".
2. **Ela foi feita para tentar e subir**, não para escolher certo: o motor diz a própria "certeza" (mínimo 0,7); sem certeza, sobe; uma em cada 10 frases experimenta o degrau de baixo; 10% do que o Groq resolve e 10 a 30% do que um degrau pago resolve vão ao degrau de cima conferir, por trás. Isso gasta sem o dono ter pedido.
3. **Há 2 escolhedores de motor** com lógicas diferentes: `rota` (a conversa: pelo menor gasto esperado) e `modelo_sessao` (a sessão: por uma tabela que só sobe). O comentário diz "UMA ESCADA SÓ".
4. **O peso da frase vem de lista de palavras** (`regua.peso`): "código", "por que", "explica", "compara"…
5. **O cabeçalho está velho:** ainda diz "pagos, conta da LOJA"; hoje o plano é da conta pessoal e a loja é a reserva.

### O que está repetido (o que tem de virar UM)
- **Os dois jeitos de abrir o Claude:** `escada._pelo_plano` (o amarrado) e `trabalho._lanca` (o inteiro). É um Argus só: um jeito de abrir, que nasce leve e consulta a memória.
- **Os dois escolhedores** (`rota` e `modelo_sessao`) → um.
- **A decisão do que resolve** (4 lugares) → um lugar, na Escada, com a ordem do dono: ferramenta → Groq → Haiku → Sonnet → Opus.

### Juntar — o que deu e o que não deu
- **Certo e já único:** o bolso (plano → créditos → reserva), a saúde dos degraus, o placar.
- **Nenhum código foi mexido.**

---

## O QUE AS CINCO ANÁLISES MOSTRAM JUNTAS

**Onde nasce cada reclamação do dono (com o endereço):**
| O que ele vê | Onde está escrito |
|---|---|
| "Isso não é comigo, senhor" | `memoria/caderno/BASE.md` (seção argus) e o texto de `pede_stella.conversa` |
| "Não está nas minhas ferramentas" | `pede_stella.conversa`: "o que não está lá, você não faz" |
| "Pergunte de novo que eu chamo" | `pede_stella.conversa`, a frase fixa posta quando ele promete e não chama |
| "A ESBOCO conferiu, senhor" (o nome antigo) | `central/vigia.fala_do_olho` + as páginas 07 e 09 de `memoria/conhecimentos` |
| Chama a sessão e não entrega nada | `central/vigia.OLHO_TAREFA`: "ache um fato, não mude nada, 2 frases" |
| Não manda o desenho, não liga a câmera | não existe ferramenta para isso em lugar nenhum |
| Dois Claudes | `escada._pelo_plano` (o amarrado) e `central/trabalho._lanca` (o inteiro) |
| Demora e gasta | o inteiro nasce com "LEIA UMA VEZ, para tudo" (`trabalho.instrucao`) e a conferência obrigatória |

**O que já é um só e está certo (não mexer):** a casa (os endereços e as listas) · a guarda · as cotas · o bolso do plano · o atendimento (`vigia.atende`) · a conversa com o caso dentro · os planos · o corpo (`aparelho.fila`/`pede`) · o conferente do Argus · a junção.

**O que tem de virar um (a lista inteira, sem ordem decidida — a ordem é do dono):**
1. Os 2 Claudes → um Argus, que nasce leve e consulta a memória.
2. Os 6 textos que mandam numa sessão + o texto da conversa → um.
3. "Quem o Argus é e o que pode" (5 lugares) → um.
4. As 2 listas de ferramentas → uma, com as que faltam.
5. A decisão do que resolve (4 lugares) e os 2 escolhedores de motor → a Escada.
6. Os leitores da frase (o treinado, as listas, o maior) → o Intelecto, na frente da Memória.
7. Os conceitos antigos nas páginas da Memória (BASE.md, 01, 07, 09) → saem.
8. "Onde fica cada tela" (3) · cortar em palavras (5) · chamar a sessão (2) · a sessão na nuvem (3) · as caixas de pedidos (4).

**O que eu NÃO li por dentro:** a voz e o ouvido (~1.860 linhas), o motor do conferente (li os nomes e os fios, não cada função), `presenca.mjs`, o escudinho e a maior parte do `treina.py`.
**Nada foi mexido no código, nada foi testado.** A memória não foi tocada.
