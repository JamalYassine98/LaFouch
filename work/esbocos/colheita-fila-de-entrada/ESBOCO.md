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
