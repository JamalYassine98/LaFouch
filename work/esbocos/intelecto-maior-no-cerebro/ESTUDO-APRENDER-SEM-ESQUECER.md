# Aprender sem esquecer (o LoRA do Gemma) — estudo (TRACO, 16/12/2026 22:5x) · RECOMENDAÇÃO ESPERANDO O DONO

**Palavras do dono (22:36–22:47):** "talvez essa ideia de aulas, recuperação e prova talvez não era boa ideia" · "tem uma coisa chamada
lora, que infelizmente esquece o aprendido, mas aprende de verdade. Eu quero encontrar o metodo para nunca esquecer e sempre aprender,
seria a solução perfeita" · "lora é alguma coisa do sistema gemma do gerador menor" · "Sim" (estudar a fundo e trazer recomendação).

## O que já existe no projeto (lido)
- `escola/intelecto/PASSAGEM-INTELECTO-MAIOR.md`: 1ª decisão do dono — "o LoRA não vale (a memória muda todo dia)"; 16/12 09:50 — LoRA só
  para a LÍNGUA REAL, trava "só liga se ajudar e não prejudicar". A língua real ficou em ~85–92 com livro (não chega a 95): "capacidade do
  modelo, não de livro".
- `escola/supergerar.py: gerar_real(parte=)`: a colheita dividida por situação — prova 10% (nunca vista no treino), treino 90%.
- PC (anotado de manhã): há torch/transformers/accelerate; faltavam peft, bitsandbytes, os pesos do Gemma no formato de treino e o
  conversor do LoRA para GGUF. NADA treinado. Não conferi se mudou depois.
- A escola de hoje (`treina.aula`) é livro + prova: nada entra "na cabeça".

## O que as fontes dizem
- Treinar uma coisa depois da outra faz desaprender a anterior; com LoRA também (arXiv 2504.13822, 2603.09684).
- REVISÃO (misturar exercícios antigos no estudo novo) é a defesa mais simples e forte; pouca revisão já segura muito
  (arXiv 2504.17780, 2512.18934, 2511.22367).
- Cada matéria num espaço próprio, com o LoRA antigo parado (O-LoRA, arXiv 2310.14152) — pesquisa, mais difícil de montar.
- O servidor que já roda o Gemma (llama-server) carrega LoRAs como arquivos à parte e liga/desliga por pedido, com força; pedidos com
  LoRAs diferentes não andam juntos no mesmo lote (simplified.guide / docs do llama.cpp). Não conferi a versão instalada no PC.

## O ponto que resolve
No LoRA o Gemma em si NUNCA é mexido: o LoRA é um arquivo ao lado. Só se esquece quando se continua treinando o MESMO arquivo com
matéria nova. Então: não continuar — REFAZER.

## Recomendação
1. **O caderno nunca esquece.** Todo exercício que ela já estudou (pergunta + resposta certa) fica guardado para sempre, por matéria.
   O caderno é a memória do que foi ensinado; o LoRA é só o resultado de estudá-lo.
2. **A cabeça é refeita, não emendada.** Chegou matéria nova ou erro novo → entra no caderno → o LoRA daquela matéria é feito DE NOVO, do
   zero, com o caderno inteiro (antigo + novo). Não há o que esquecer: o antigo foi estudado junto.
3. **Um LoRA por matéria**, em cima do Gemma que não muda (primeiro: língua real). Desligado = o Gemma de hoje, igual.
4. **A porta:** o LoRA novo só troca o antigo se for igual ou melhor na prova guardada de TODAS as matérias; senão o antigo fica.
   (a trava do dono: "só liga se ajudar e não prejudicar")
5. **Fato fica na memória** (preço, regra, resposta): muda todo dia e a memória não esquece. Na cabeça só o que não muda: entender.

**Os três jeitos do dono são este mesmo ciclo:** Aula = o erro corrigido entra no caderno · Prova = a porta · Recuperação = refazer o
LoRA com reforço onde ela erra.

## Não conferido / riscos
- Se a placa do PC consegue treinar o Gemma E4B (memória da placa, programas que faltavam) e quanto tempo leva.
- Se o LoRA ajuda de verdade na língua real (só a prova guardada diz).
- Refazer do zero custa tempo de placa a cada vez (com ~3 mil frases deve ser pouco — estimativa, não medido); enquanto treina, a placa
  não serve o Intelecto maior.

## CONFERIDO NO PC (16/12 ~22:55, só leitura de D:\LaFouch\Stella\escola\intelecto\lora\lingua-real) — corrige o "NADA treinado" acima
- A placa (8188 MiB) JÁ TREINOU o LoRA da língua real hoje à tarde (outra sessão): pico ~4,3 GB, ~9,6 s por passo, rodadas de ~5 min,
  parou sozinho pela prova no passo 325 (melhor no 250). Há o arquivo pronto para o servidor: `passo5/lora-lingua-passo250-f16.gguf` (18 MB).
- Língua real, sem × com LoRA (placar do passo 10, três provas): 90 × 94 · 83 × 90 · 44 × 53 (de 60). AJUDA.
- Outras matérias com o LoRA LIGADO (passo 6, 100 perguntas, uma rodada): limites 97 × 97 (igual) · língua certa 99 × 95 (PIOROU 4).
- Leitura: ligado em tudo, ele atrapalha matéria que não é a dele. É o item 3 da recomendação: o LoRA de uma matéria só liga no pedido
  daquela matéria (o servidor escolhe por pedido); nas outras, o Gemma puro. Não li os passos 8–12 nem o que a outra sessão concluiu deles.

## O QUE A OUTRA SESSÃO JÁ FEZ (lido no PC 16/12 ~23:05; dono 22:55: "Sim pare, e continue com suas propostas")
- Experimento 6 (traco-1216-222824-617) PARADO às 22:56:29 a mando do dono.
- LIDO: a lista de todos os passos (3–12), os placares dos passos 5, 6, 10 e 12 e o começo de `passo12/recupera.py` (175 de ~400 linhas).
  NÃO LIDO: o resto do recupera.py, os passos 8, 9 e 11 por dentro, e a mudança do treina.py nos ramos pc/traco (184 linhas: caderno, pistas, flex).
- **Experimento 5 (passo 12) — o caderno DENTRO DO LIVRO, sem mexer na cabeça** (dono na outra sessão, 21:34–21:36: "toda vez que ela
  erra ela tem que repetir o exercício" · "podemos fazer um exercício de recuperação"). As MESMAS 100 frases novas, sem × com o caderno no livro:
  limites 95 × 93 · língua certa 93 × 95 · língua real 85 × 86 certas · situação 89 × 88 · montar 100 × 99 · português/espanhol ±1 ou 2.
  LEITURA: o caderno no livro NÃO muda a nota (tudo dentro do sobe-e-desce de uma rodada). Com o LoRA a língua real subiu 4, 7 e 9 pontos.
  → o caderno tem de alimentar o LoRA (a cabeça), não o livro.
- **O programa do treino do LoRA NÃO está no projeto** (nenhum ramo) nem na pasta D:\LaFouch\Stella: os scripts dos passos chamam
  `/home/jamal/.stella/sessoes/argus/…` (a casa do Argus no Ubuntu do PC, que daqui não se lê). Em D:\ só há os resultados, o LoRA pronto
  (`passo5/lora-lingua-passo250-f16.gguf`), os dados (`dados.pt`, `exemplos.pt`) e os scripts dos passos 8–12.
  → a parte 1 (trazer o treino e a porta para o projeto) depende de a sessão da escola guardar esse programa no projeto. Não vou reescrever.

## PARTE 2 — estudo antes de mexer (16/12 23:2x; dono 23:04 "sim") · NADA MUDADO NO CÓDIGO
Lido por inteiro: `cerebro/intelecto/maior.py`, `memoria/aprende._do_intelecto`, `central/plantao.maior_de_pe`, `escola/lingua_vocab.py`,
`escola/supergerar.gerar_real/_real_ruido`, o livro `base/lingua-real/01`, `casa.pc_escola/pc_cerebro`, os registros do servidor no passo 5.
- O servidor do PC (llama.cpp build 13304) carrega o LoRA (visto no registro do passo 5). Ligar por pedido: pela documentação; NÃO provado neste PC.
- O lugar do LoRA que ela USA, pela casa: `casa.pc_cerebro('intelecto', …)` (a escola guarda o material; o cérebro, o que vale).
- O plantão hoje não troca um servidor já ligado: para o maior nascer com o LoRA, o `maior_de_pe` precisa trocar o servidor quando estiver livre.
- **ERRO MEU:** eu disse "a lista de palavras já existe". Não existe. `lingua.json` só tem palavras exclusivas de cada língua; e a
  colheita tem os jeitos REAIS do cliente — "kero", "pecas", "hj", "inventario" estão nela (≥2 vezes). Medido: só "estoqe"/"armacoes"
  (letra comida) saem como desconhecidas. Não há lista de palavras BEM escritas → o gatilho "só quando há palavra desconhecida" não existe.
- **NÃO MEDIDO (e decide a parte 2):** (a) o LoRA deixa IGUAL uma frase que já está limpa? (todas as provas foram com frase suja) ·
  (b) limpar a frase antes melhora a leitura da SITUAÇÃO? (o LoRA melhora a nota da aula de limpar; ninguém mediu se isso ajuda o passo seguinte).
  Sem (a) e (b), pôr a limpeza na conversa é apostar — contra a trava do dono ("só liga se ajudar e não prejudicar").
- Proposta: medir (a) e (b) no PC com o que existe (o gerador da prova, a parte 'prova' de 10%, o LoRA do passo 5) — roda no Gemma, na placa,
  sem gastar o plano — e no MESMO passo deixar o maior carregando o LoRA aprovado (o mecanismo, que serve a qualquer resultado).

## FEITO 16/12 23:3x (dono 23:08: "vamos por sua recomendação") — o mecanismo e a medida
- `cerebro/intelecto/maior.py`: `loras` · `carregados` · `falta`; `liga` nasce com os LoRAs que valem (carregados e desligados); `anota(..., lora=)`.
- `central/plantao.maior_de_pe`: troca uma vez o servidor que está de pé sem o LoRA que vale, com o plantão livre.
- No PC: `cerebro\intelecto\lora\lingua-real.gguf` = cópia conferida (igual) do `passo5/lora-lingua-passo250-f16.gguf`.
- `escola/mede_lora_conversa.py` (só mede; pedido "estuda"): A · a frase limpa sai igual? · B · limpar antes melhora a situação?
- Duvida do dono (23:08): "ela não limpa a frase antes de analisar automaticamente?" — conferido: o Intelecto lê a frase COMO VEIO
  (`aprende.pronta(texto)`); a busca por palavras ignora acento, plural, abreviação da tabela e uma letra trocada (`porta.lista/perto`);
  só quando sobe ao cérebro a frase vai com as abreviações por extenso (`vigia.py:341`, `por_extenso`). A aula de limpar (língua real) só roda na escola.

## MEDIDO NO PC 16/12 23:13–23:26 (registros: D:\LaFouch\Stella\central\resultados\mede-lora-conversa-1216-1.log e mede-lora-confere-1216-1.log)
- **O mecanismo:** 23:12:53 o plantão desligou o maior que estava sem o LoRA; 23:13:26 "ligado com o LoRA de lingua-real", a placa 4375 → 4412 MiB.
- **0 · o LoRA liga só no pedido?** 20 falas sujas: pedido = servidor inteiro em 20/20; pedido ≠ puro em 10/20. LIGA.
- **A · a frase limpa sai igual?** 100 frases limpas: iguais 93 no modelo puro e 93 com o LoRA — as MESMAS 7 mudaram nos dois: 2 acentos
  postos certo (día, perdón) e 5 erros (sea→ser · equivocan→equivocán · 3 em frase de língua misturada ou rótulo errado da colheita).
  O LoRA não estraga mais que o modelo puro; limpar, com ou sem ele, mexe errado em ~3–5 de 100 frases que já estavam boas. Limpar: 0,38 s.
- **B · limpar antes melhora a situação?** as mesmas 100 perguntas (leitura da conversa, sem conferente): como veio 81 · suja 78 · suja limpa
  pelo LoRA 83. A sujeira tira pouco (3) e a limpeza devolve (5), tudo dentro do sobe-e-desce de uma rodada de 100: o Gemma já lê bem a frase suja.
- **Leitura (TRACO):** ajuda pouco e arrisca pouco. Pela trava do dono, não entra na conversa com este número. O que seguraria a conversa é
  um LoRA da matéria em que ela mais erra AO ENTENDER — a situação (81–89) —, não o de limpar. Depende do programa do treino (recado à escola).

## O PROGRAMA DO TREINO DO LoRA — ACHADO (17/12 00:1x; dono 16/12 23:58 "Claro que pode")
- Pedido ao Argus no PC `traco-1216-235845-920` (haiku): o programa estava no HISTÓRICO do git (ramos pc/traco de 16/12), não numa pasta
  perdida: `work/stella/escola/lora_lingua.py` — commit `3a3fa86dd` (a versão que treinou o passo 5, o LoRA que vale) e `726fca410` (a mais
  nova, com as medidas dos passos 6–7). Cópias no ramo `pc/traco/traco-1216-235845-920`, em `work/stella/escola/lora/` + `DE-ONDE-VEIO.md`.
- O treino em si (`dados` · `carregar` · `perda` · `treina` · `vigia` · `Teto`/`Amplia`/modo leve: adapta-se ao dono usar a placa) só depende
  de `supergerar.gerar_real` e do torch/peft. As MEDIDAS dele (`respostas`, `aula_lora`) chamam `treina._gerador_ligado(extra=('--lora', …))`
  e `treina.livro_da_materia`, que não existem mais no main (o ligar mora em `cerebro/intelecto/maior.py` desde 16/12, e o LoRA liga por pedido).
- Não achado: a linha de comando da conversão para GGUF (a ferramenta é `ferramentas\intelecto\llama-cpp\convert_lora_to_gguf.py`).
- PRÓXIMO (não feito): ler o `lora_lingua.py` inteiro e trazê-lo ao main UMA vez, no lugar dele, com as medidas pelo maior (sem a cópia
  do treina.py e do supergerar.py que veio junto), e a matéria como parâmetro (hoje só língua real).

## O PROGRAMA DO TREINO, LIDO (17/12 00:2x; dono 00:03 "Ok") — `lora_lingua.py` (a versão 726fca410, 639 linhas) e `carga.py` (no PC)
LIDO POR INTEIRO: o cabeçalho, `Teto`, `Amplia`, `dados`, `tamanhos`, `Modo`/leve/normal, `carregar`, `perda`, `treina`, `respostas`, `ocupa`,
`prova`, `vigia`, o `main`; e `D:\…\candidatos\lora-passo2\carga.py`. LIDO EM PARTE: `frases_prova`, `aula_lora`, `real_fora_do_lora` (470–535).
- **O que treina:** system = só o PEDIDO da aula (não o livro) · user = a frase · resposta = o gabarito em JSON; a perda conta só na resposta.
  LoRA r=16 nas atenções (q/k/v/o), Gemma em 4 bits, 2 épocas, lote 64, LR 2e-4. Exemplo com mais de 700 pedaços é descartado.
- **A prova guardada é a porta do próprio treino:** a cada 25 passos mede a perda em 400 frases da parte 'prova'; guarda o MELHOR; para com
  3 medidas sem melhora. Retoma sozinho se cair (`vigia`, estado salvo a cada 5 min).
- **Respeita o dono usando a placa:** prioridade baixa, teto pela conta do nvidia-smi, micro-lote que sobe e desce, modo leve (parte na RAM).
- **Preso à língua real:** os caminhos (`D:\…\lora\lingua-real`), o pedido e o gerador (`gerar_real`) estão escritos no arquivo.
- **Depende de fora do projeto:** `carga.py` (carregar o Gemma em 4 bits só com o texto na placa) mora em `D:\…\candidatos\lora-passo2`;
  o conversor para GGUF é o do llama.cpp (`ferramentas\intelecto\llama-cpp\convert_lora_to_gguf.py`), linha de comando não guardada.
- **As medidas dele não servem mais:** `respostas` e `aula` ligam um servidor próprio com `--lora` pelo `treina._gerador_ligado`, que saiu do
  main em 16/12 (o ligar mora em `maior.py` e o LoRA liga por pedido).

### O que trazer ao main exige (NÃO FEITO)
1. Um arquivo só na escola, com a MATÉRIA como parâmetro (pasta, pedido, gerador e resposta saem da matéria), o `carga` dentro, os
   caminhos pela casa, sem as medidas velhas.
2. Durante o treino o Intelecto maior tem de sair da placa (4,4 GB dele + 4,3 GB do treino não cabem nos 8 GB): o estudo o desliga e o
   plantão o religa no fim (o `maior_de_pe` já não liga com estudo rodando).
3. A conversão para GGUF e a entrega ao cérebro (`cerebro\intelecto\lora\<matéria>.gguf`) só depois da porta em duas partes.
4. Para a SITUAÇÃO: o gerador não tem parte treino/prova (só a língua real tem); juntar com a separação de `medir.separa` (uma prova
   guardada só); e a resposta do treino precisa do formulário inteiro da aula (o gabarito só tem o número).
5. Prova no PC antes de valer: `--so-mede` (carrega e mede, sem treinar) e um treino curto.

## MEDIDO: UM GEMMA SÓ PARA ATENDER E ESTUDAR (17/12 00:15–00:32; dono 00:11 "da para usar sim o mesmo intelecto…" · 00:13 "Sim")
Registro: `D:\LaFouch\Stella\central\resultados\mede-um-intelecto-1217-1.log`. Parei a medida (minha) às 00:31:53: já tinha respondido, e
o Intelecto ficava fora da placa enquanto ela rodava. Às 00:32:11 o plantão o religou ("ligado com o LoRA de lingua-real").
- **L · o Intelecto de hoje** (100 perguntas da situação): 77 certas · 1,47 s por pergunta (a pior 2,07 s).
- **H · o Gemma carregado como o treino carrega** (carga.py: 4 bits, a tabela por camada no processador): carregou em 20 s, 3,34 GB na placa
  (a placa foi de 885 a 4.453 MiB). Só 6 perguntas em 13 minutos: **~20 s por resposta** (cada uma feita duas vezes: relendo o livro e com
  o livro guardado) — umas 15 vezes mais lento que o de hoje. Não medi qual das duas vezes pesa mais (o resumo não chegou a sair).
- **Sem a trava do formulário:** as 6 saíram em JSON, mas embrulhadas em ```json, com `mais_proxima` como número (5) em vez de texto ("5")
  e com 0, que o formulário não aceita. Sem a trava, o formato não é seguido.
- **A nota:** 6 perguntas não dizem nada.
- **Leitura:** a ideia do dono é certa em princípio (pesquisa: FlexLLM, Symbiosis), mas por ESTE programa não serve para atender: lento
  demais e sem a trava. Fica como caminho a estudar com outro programa; por agora vale o jeito flexível (o estudo cede a placa a quem atende).

---

## O ESTUDO DA NOITE DE 17/12 (antes de implementar — regra do dono 17/12 00:50)

**Lido por inteiro, linha a linha:** `escola/treina.py` (682) · `escola/supergerar.py` (599) · `escola/medir.py` (67) · `central/estuda.py` (211) ·
`central/plantao.py` (566) · `cerebro/intelecto/maior.py` (216) · o programa do treino do LoRA (versão 726fca410, 639 linhas) · a RECEITA-DE-AULA.
**Material da escola:** os livros e pedidos de situação, limites, língua real, língua certa lidos inteiros; montar-frase e contexto (3 aulas) lidos
no começo do livro (regras e exemplos) + o pedido inteiro; as 9 aulas de gramática (pt 7, es 2): só o começo de cada livro e o pedido.
NÃO lidas: as perguntas das provas uma a uma (só contadas).

### 1. O que o código de hoje diz (o que muda o plano)
- **O programa do treino JÁ se encolhe sozinho.** Ele mede a placa antes de cada pedacinho (classe Teto: o que os OUTROS programas usam, pelo
  nvidia-smi) e escolhe o tamanho do pedacinho (Amplia: 4, 8 ou 16 exemplos); apertou, cai para o modo leve (3,9 GB). Então o plantão só precisa
  trocar o tamanho do INTELECTO: o treino percebe e se ajusta. Não é preciso recado entre os dois.
- **O treino de hoje fala com coisas que não existem mais no main**: `treina._gerador_ligado` e `treina.livro_da_materia` (hoje é
  `intelecto.maior.ligado` e o livro é montado dentro de `treina.aula`). São só as MEDIDAS velhas (respostas, aula_lora, real_fora_do_lora,
  frases_prova) — as que o plano já mandava não trazer. O treino em si (dados, carregar, perda, treina, vigia) não depende delas.
- **Caminhos escritos à mão** no treino (D:\LaFouch\Stella\…, o carga.py numa pasta do PC fora do projeto): passam para a casa.
- **A separação treino × prova existe em DOIS jeitos**: `medir.separa` (20% dos JEITOS de cada situação, para o menor) e
  `supergerar.gerar_real(parte=)` (10% das SITUAÇÕES inteiras, para o LoRA). `gerar_situacao`, `gerar_limites`, `gerar_lingua` não têm separação
  nenhuma: treinar com eles e provar com eles seria prova com cola. → a regra dos 10% por situação vira UMA função e todos os geradores a usam.
- **Um estudo por vez** (`estuda.comeca`), e ele não começa com a placa a ≥60% de uso. Com um estudo rodando, o plantão não liga nem troca o
  Intelecto (ele fica como estava). O plantão que religa MATA o estudo em curso (`estuda.arruma`) — o treino retoma do último ponto salvo, mas só
  se alguém o pedir de novo.
- **A aula da escola usa o MESMO Intelecto ligado**: trocar o tamanho dele no meio de uma aula derruba a aula. A troca só pode acontecer com o
  treino do LoRA rodando, nunca com outro estudo.
- **A conversa faz 3 leituras por mensagem** (entender → qual situação → montar). Inteiro: ~4 s. Compacto (24 camadas): ~14 s. Cada leitura tem
  prazo de 20 s: cabe, mas é lento.
- `plantao.estudo_sozinho` faz `import cotas, dono` e `cerebro/dono.py` não existe neste lugar (conferir onde mora antes de mexer ali).

### 2. O material da escola: há matéria repetida?
Matéria inteira repetida: **não**. Mas o MESMO assunto é ensinado em mais de um lugar:
- **"Em que língua está a fala"**: é a matéria língua-certa inteira E aparece de novo dentro do livro da língua-real ("a língua se decide pelas
  palavras inteiras", "trocar de língua") — e esse mesmo livro manda "CONFIE na linha Língua". Um diz confie, o outro manda decidir.
- **A lista de abreviações** (vc, pq, kiero…): em 3 lugares — livro da língua-certa, livro da língua-real e `supergerar._REAL_PT/_REAL_ES`.
- **"O que cada pedido precisa"** (trocar → número do pedido…): no livro contexto/03 e em `supergerar.PRECISA`.
- **"Esta situação serve?"**: a matéria situação decide ("bate"), o montar-frase decide de novo ("serve") e há um 3º juiz, o "conferente", cujo
  texto mora dentro do `treina.aula` (código), não no material.
- **"Interpretar a frase"** é pedido em 3 matérias (limites, situação, montar-frase): na conversa ela escreve a interpretação 3 vezes por mensagem.
- **Nomes iguais para coisas diferentes**: `base/contexto/` (aulas do maior) × `contexto.jsonl` e `interpretacao.jsonl` (material do menor).
- Espanhol tem 2 aulas de gramática; português tem 7 (falta, não repetição). Contexto 02 e 03 dizem as duas "aula 2".
- Situação, limites, língua-real e língua-certa têm prova escrita vazia: a nota delas vem só do super teste.
Nada disto foi mexido: vai ao dono como lista para decidir (parte B do plano).

### 3. Como fica (o que será feito, sem emenda)
- **A2** — `escola/lora.py`: o treino do LoRA, um arquivo, a MATÉRIA como parâmetro; a carga do modelo dentro; os caminhos pela casa; sem as
  medidas velhas. A regra da prova guardada (10% das situações) num lugar só, usada por todos os geradores.
- **A1** — `plantao.maior_de_pe`: com o treino do LoRA rodando e ninguém conversando, o Intelecto fica compacto (24 camadas); conversa → inteiro
  (a troca acontece DEPOIS da resposta em curso, nunca no meio); o tamanho que está de pé é lido do próprio servidor, não de memória.
