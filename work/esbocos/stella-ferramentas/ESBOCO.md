# ESBOÇO — AS FERRAMENTAS DA STELLA NO PADRÃO (a reestruturação) · ESBOCO · 11/12/2026 17:4x · esperando o dono · nada mexido
O desenho de como fica: work/esbocos/sessoes-potenciadas/circuito.png (a faixa "O caminho de uma frase"). As palavras do dono:
work/esbocos/PROPOSTAS-DO-DONO-11-12.md, falas 205–226; os planos: work/stella/memoria/planos/argus.md.
- 16:59 (212): "a minha idéia é não ter TANTAS ferramentas, e sim poucas mas MUITO uteis… assim elas se reaproveitam".
- 17:05 (217): "todas essas ferramentas se resolvem com tres coisas simples: 1.ser devidamente estruturado em vez de ficar ponta solta
  2.testar o funcionamento da ferramenta para ver se cumpre com o seu proposito 3.escola".
- 17:23 (224): "faltam duas ferramentas a serem feitas, proponho estruturar para ja deixar organizado, depois integrar as melhorias, já no
  padrão organizado, assim não fica ponta solta, nem duplicadas."
- 17:24 (225): "leitor da frase E a melhoria da escada inteligente - a escola como ferramenta geral é parte da propia reestruturação".
## A ordem (aprovada na conversa)
ETAPA 1 · REESTRUTURAR o que existe (o ouvido, a memória, a escada; a escola sai de dentro do ouvido como método geral) — sem mudar
o que cada uma faz · ETAPA 2 · CONSTRUIR no padrão o leitor da frase e a melhoria da escada (escolher o motor antes) · ETAPA 3 ·
INTEGRAR as melhorias (a categoria na memória, a barreira de spam, a régua das frases; depois a voz).
## 0 · O que foi lido (11/12 17:3x) — os fatos
- O PADRÃO JÁ EXISTE na casa, em duas ferramentas: `ferramentas/voz/` e `ferramentas/gesto/` têm LEIA.md (o que é e como se usa) +
  porta.py (a porta única) + as peças + a régua + `verdade/` (como é o certo) + `provas/`. O cérebro NÃO segue: são 17 arquivos soltos
  em `cerebro/` (2.561 linhas) e mais 4 em `memoria/`.
- A MEMÓRIA mora em duas pastas: `cerebro/` (aprende.py 594 linhas: fichas, lições, casos, a resposta pronta · memoria.py: a conversa ·
  caderno.py · guarda.py: a porta da nuvem) e `memoria/` (indice.py · camadas.py · tira_licao.py · planos.py). E o que ela SABE mora
  em três lugares (os 11 livros de `conhecimentos/`, a base do Caderno, as lições).
- A ESCOLA mora em quatro lugares: `cerebro/estudo.py` (a lista e as travas) · `central/estuda.py` (roda o estudo no PC) ·
  `ferramentas/voz/regua/estudo.py` + `aprende.py` (o banco de erros da voz) · e 54 estudos do ouvido FORA da casa
  (`work/stella/escola/voz/estudos/ (e work/obsoletos/voz-estudos-13-12/)`, 2.998 linhas, cada um carregando os modelos por conta própria).
- O MESMO NOME DE ARQUIVO EM DOIS LUGARES (o risco: `import aprende` pega o que estiver primeiro no caminho): aprende.py (cérebro ×
  régua da voz) · estudo.py (cérebro × régua da voz) · confere.py (cérebro × régua da voz) · escolha.py · plantao.py · porta.py (4).
- A MESMA DIVISÃO COM QUATRO NOMES: `robo` (lições) · `oficio` (fichas, planos) · `area` (estudo) · escritório (a tela).
- QUEM LÊ A FRASE HOJE (o que o leitor vai absorver na etapa 2): o peso da escada (3 listas de palavras) · a cortesia (uma lista, só
  português) e a resposta pronta (aprende.py, 10 expressões) · a medida de "é a mesma coisa" (estudo.parecida) · quem foi chamado
  (central/quem.py; `so_chamou` não é usada por ninguém) · as ordens fixas do atendimento (central/vigia.py, 5 expressões).
- NO OUVIDO, peças repetidas entre a régua e a escola (lidas de manhã): o tom da voz medido de 4 jeitos · a sílaba forte de 4 · a
  melodia de 2 · o alinhamento de 2 · o "sh" de 2 · a língua pelo som de 2 · o fim da fala de 2 · a impressão da voz de 2.
- O TAMANHO DA MUDANÇA (quem importa cada arquivo, fora as provas + as provas): aprende 11 + 6 · escada 9 + 11 · estudo 8 + 4 ·
  guarda 6 + 12 · cotas 6 + 14 · ciclo 2 + 2 · memoria 1 + 1 · caderno 1 + 2 · placar 1 + 2.
## 1 · O padrão (o que cada ferramenta tem — o mesmo da voz e do gesto, para as cinco)
UMA PASTA por ferramenta, com: `LEIA.md` (o que é, PARA QUE SERVE — os usos — e quem a usa) · `porta.py` (a ÚNICA porta: as outras
chamam só ela) · as peças · `verdade/` (o gabarito: o que é o certo) · `provas/` · e a linha da ESCOLA no LEIA (o que ela estuda, a
nota de hoje, o que falta). As três regras dos fios valem para todas: só o leitor lê a frase · só a escada chama motor · só a memória guarda.
## 2 · Onde cada uma fica (segue o circuito: a Stella = a central + a memória + o cérebro)
| Ferramenta | Hoje | No padrão |
|---|---|---|
| 1 o ouvido | `ferramentas/voz/regua` + `verdade` (no padrão) · a escola dele fora da casa | fica em `ferramentas/voz/` (não muda de pasta); as peças repetidas viram uma |
| 2 o leitor da frase | não existe (pedaços em 5 arquivos) | `cerebro/leitor/` — ETAPA 2 |
| 3 a memória | `cerebro/` + `memoria/` | tudo em `work/stella/memoria/` (o endereço que as regras do projeto já usam) |
| 4 a escada | `cerebro/escada.py` + `cotas.py` | `cerebro/escada/` |
| 5 a escola | 4 lugares | `cerebro/escola/` (o método, a lista, as travas); cada ferramenta guarda o SEU gabarito em `verdade/` |
## 3 · A etapa 1 em partes (cada parte: backup → só os caminhos mudam → a prova de que nada sumiu e roda igual → o dono testa na mesa)
- 1a · OS NOMES: a lista dos ofícios escrita uma vez em casa.py (o estudo e os planos leem de lá); os arquivos de nome repetido
  ganham nome próprio (na memória: aprende → lições; na régua da voz: aprende → banco de erros; etc.). Não muda nenhum dado guardado.
- 1b · A MEMÓRIA NUMA PASTA SÓ: aprende, memoria (a conversa), caderno e guarda saem de `cerebro/` para `memoria/`, com LEIA e porta.
  Juntar os TRÊS LUGARES do que ela sabe NÃO é desta parte (muda o que ela responde): fica para a etapa 3, com prova própria.
- 1c · A ESCADA E A ESCOLA NO LUGAR: `cerebro/escada/` (escada, cotas) e `cerebro/escola/` (estudo, placar, o método escrito uma vez
  no LEIA: os nativos primeiro · a pista medida no lugar certo · o controle · a prova em quem ela nunca viu, com "dúvida" · o dono por último).
- 1d · O OUVIDO: juntar as peças repetidas entre a régua e a escola (uma medida de cada coisa, a mais nova, a da escola). ESTA MUDA O
  QUE A RÉGUA MEDE: precisa do teste de voz do dono; como a voz está pausada, proponho fazê-la por último.
## 4 · O que NÃO muda na etapa 1
O que cada ferramenta faz e responde · os dados guardados (lições, fichas, casos, conversas, planos, cotas) · a central, o plantão, a
ponte, os robôs · os comandos das regras do projeto (`work/stella/memoria/indice.py`, `tools/status.py`).
## 5 · Como se confere (o método da casa limpa, dono 05/12)
Antes e depois de cada parte: a contagem dos arquivos e das linhas (nada sumiu) · as provas rápidas dos arquivos mexidos, uma vez ·
e o teste que vale: o dono fala com o Argus na mesa e vê se continua igual. Backup em ramo antes de cada parte.
## 6 · O que ainda NÃO sei
- Se o PC (que puxa o main sozinho) aceita a troca de pastas sem religar o plantão — a conferir antes da 1b.
- Quais dos 54 estudos do ouvido já são a medida que vale e quais são tentativa: preciso ler um por um antes da 1d.
- A parte 1 da escada (a porta única, 11/12 14:15) ainda não foi testada na mesa: convém testar antes de mover a escada (1c).

## FEITO · 1a OS NOMES (11/12 17:4x, com o "concordo" do dono 17:29 e a autorização dele sobre a marcação da NUVEM no casa.py, 17:33)
- `casa.py`: OLHOS, TODOS e `oficios(olhos=False)` — a divisão escrita uma vez. Leem de lá: `estudo.AREAS`, `aprende.TODOS`,
  `planos.OFICIOS` e a ponte da mesa (saiu `ponte_stella.OLHOS_DA_MESA`). Nenhum dado guardado mudou; os campos continuam `robo`,
  `oficio` e `area`.
- Única diferença de comportamento: o estudo passa a aceitar também os olhos RETRATOS e IDEIAS como dono de uma lição (faltavam na lista dele).
- Os arquivos de nome repetido (aprende, estudo, confere) NÃO foram renomeados agora: trocam de nome JUNTO com a mudança de pasta
  (1b e 1c), para mexer uma vez só em cada um.
- Conferido: compila; prova_estudo 53/53, prova_ciclo 23/23 (uma vez). NÃO visto no PC nem na mesa. Backup: ramo
  `backup-2026-12-11-antes-nomes-num-lugar`.

## A JUNÇÃO (dono 12/12 06:19–06:27, falas 324–327 — proposta, a fazer; já no circuito)
Entre a memória (ou os motores) e a resposta: monta a resposta de vários pedaços PELA FICHA do leitor — um tratamento só ("senhor" uma vez), a
mesma língua e o tom da ficha (o sentimento que o ouvido ou a escrita deram), cada pedaço do pedido respondido na ordem, nada sobrando, e a
ligação natural entre as partes. Aprende com junções colhidas e com o veredito do dono (a escola). O sistema de comunicação é UM só: a escrita
entra pelo leitor, o microfone pelo ouvido; dali o caminho é o mesmo (fala 326).

## A ESCOLA HOJE, PEÇA POR PEÇA (13/12, sessão ESBOCO, a pedido do dono: "a outra sessão não sabe de todos os detalhes")
A definição do dono (13/12, confirmada): a ESCOLA forma as FERRAMENTAS (ouvido, leitor) — aprendizado lento, com prova antes e depois; a
MEMÓRIA guarda o que a Stella sabe (fichas, lições, respostas) e aprende com o uso e com o que a escola manda. ATENÇÃO AO NOME: o que hoje se
chama "escola" no código (`escola/estudo.py`) é, pela definição dele, estudo da MEMÓRIA — duas coisas com o mesmo nome.
1. O ESTUDO DA MEMÓRIA — `work/stella/escola/estudo.py` (415 linhas; prova `provas/prova_estudo.py`): a fila de estudo por área (robô), as
   travas (orçamento da sobra do Claude, o dono chamou = para, a lição só entra se o exame da área não piorar), `junta_colheita()` /
   `junta_colhido()` (a colheita entra na memória pela entrada única `memoria/aprende.colhe`). A fila mora em `D:\Stella\central\aprendizado`.
2. O RODAR NO PC — `central/estuda.py`: o pedido "estuda" (roda um estudo longo na placa com ESTUDO_DADOS = `casa.pc_escola()`).
3. A ESCOLA DO OUVIDO (formar a voz): `ferramentas/voz/regua/` (`estudo.py` e `aprende.py` = o banco de erros da voz, `sons.py`,
   `ritmo.py`, `ouvido.py`…) + `ferramentas/voz/verdade/` (o gabarito) + 56 estudos FORA da casa em `work/stella/escola/voz/estudos/ (e work/obsoletos/voz-estudos-13-12/)`
   (cada um carrega os modelos por conta própria). Dados no PC: `casa.pc_escola()` = `D:\Stella\escola\voz` (até 13/12 `escola-voz`;
   a pasta AINDA NÃO FOI MOVIDA no PC: o olho não tinha acesso ao disco — pedido pc-1213-161252-637). Modelos abertos: `D:\huggingface`
   (`casa.PC_MODELOS`; a voz lê em `ferramentas/voz/porta.py`).
4. A ESCOLA DO LEITOR DA FRASE (formar o leitor; 12–13/12):
   - o leitor: `cerebro/leitor/` (porta.py a entrada · juncao.py a saída · entende.py matéria 1 formas e sentidos + matéria 2 expressões ·
     medir.py a prova oficial, só frases nunca vistas) — LEIA.md tem as medidas;
   - o MATERIAL: a colheita `work/esbocos/stella-estudo/colheita/juntado/<ofício>/<categoria>.jsonl` (`juntar.py`; `juntar.py repetidas`
     junta as repetidas) + o GABARITO das gavetas certas `_gabarito-1.jsonl` (cada situação: certas, erradas e o porquê; pt lido um a um,
     es espelhado do pt + as só-es lidas). A colheita NÃO entrou na memória da nuvem (espera o dono);
   - o TREINO (a metodologia do ouvido: uma base já treinada + as nossas aulas): `work/stella/escola/treina.py`
     (ainda ESBOÇO, fora de `cerebro/`); base aberta intfloat/multilingual-e5-base (MIT). Medidas: leitor de hoje ~41% · base 53% · treinado
     em pt 66,2% · o treinado em pt já acerta 62,7% em es; o treino do es rodando 13/12;
   - onde moram os modelos treinados: na nuvem, a pasta de rascunho da sessão (some em até 30 dias); no PC: `casa.pc_escola(materia='leitor')`
     = `D:\Stella\escola\leitor` (ainda não criada). O modelo treinado ainda NÃO está ligado no leitor (muda o leitor: espera o dono).
O QUE A REESTRUTURAÇÃO PRECISA DECIDIR (só o dono): (a) o nome — "escola" (formar ferramentas) × "estudo da memória"; (b) `cerebro/escola/`
reunir o MÉTODO comum (base treinada → aulas com contexto → gabarito → prova em quem nunca viu → travas do ouvido → o dono por último) e
cada ferramenta guardar o SEU material e gabarito em `verdade/`; (c) o `treina.py` do leitor sair do esboço para dentro da escola;
(d) os 56 estudos do ouvido fora da casa.
