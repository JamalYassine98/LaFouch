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

## 2. STELLA — a fazer
## 3. MEMÓRIA — a fazer
## 4. CÉREBRO — a fazer
## 5. ESCADA — a fazer
