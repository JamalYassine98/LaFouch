# O INTELECTO DA FRASE (cerebro/intelecto) — o sistema de comunicação: a ENTRADA (ler) e a SAÍDA (a junção)

**O que é:** a ferramenta que lê a frase de quem fala (escrita; a do microfone chega pelo ouvido já como texto) e diz o que ela é.
Não guarda nada — os nomes das fichas, os jeitos de dizer e as respostas moram na MEMÓRIA (`work/stella/memoria`).
**As três regras do circuito:** só o intelecto lê a frase · só a escada chama motor · só a memória guarda.

**Para que serve hoje (12/12):** a ENTRADA (porta.py) — as palavras da frase (`lista`, `palavras`, `chave`), a frase por extenso para
o cérebro (`por_extenso`), o erro de uma letra (`perto`), "dizem a mesma coisa" (`semelhanca`, `mesma_coisa`) e a língua da frase
(`lingua`, `lingua_marcas`; antes na ponte). A SAÍDA (juncao.py) — `junta`: monta a resposta de vários pedaços (um tratamento, um
cumprimento, a mesma língua, frases inteiras; tira as frases de conferência) — antes em memoria/aprende.py (dono 12/12, fala 344: "atualmente
não é uma única ferramenta?" — o sistema de comunicação é um só, fala 326).
**Quem usa:** a memória (`memoria/aprende.py`: achar a ficha, a resposta pronta, a junção dos pedaços), o caderno, a escola
(`memoria/estudo.py`: "as 3 dizem a mesma coisa"), o vigia (a frase por extenso; a junção da fala do motor), a ponte (a língua da fala).

**O que muda o sentido não é cortado:** não/nunca/nem, "para", "você", o "no" do espanhol. Saem só as ligações vazias, as ordens de tela
de antes e os nomes de chamar os robôs (a lista do `central/quem.py`).

**A fazer (o plano, item 10 família 8):** absorver as outras cópias de "ler as palavras" (confere, indice, ferramentas, vigia, pede_stella,
caminhos) — cada uma com o estudo antes, porque cada uma tem um uso diferente — e as palavras soltas da escada; a ficha
(categoria, situação, para quem, sentimento); aprender a separar com o gabarito da colheita (a escola).

**A escola dele:** `work/stella/escola/medir.py` (na escola desde 13/12) — o gabarito é a colheita (cada situação com os seus jeitos); 20% dos jeitos ficam guardados e o intelecto é
medido neles: certo · errado · não respondeu.

**O plano decidido (dono 12/12, falas 343–344):** o intelecto APRENDE na escola — o dicionário e a colheita são o MATERIAL ESCOLAR, como os
áudios treinaram o ouvido: as formas e as gírias, os sentidos, o sentido de cada palavra na frase (o contexto), as expressões, o spam, o
erro de digitação; e então a ficha. Primeiro ENTENDER (medível já com a colheita); depois FORMULAR (a junção, com o vocabulário que ele
aprendeu). Material: a colheita, as conversas reais, listas abertas (com a licença conferida) e, só com a autorização e o teto do dono,
colher exemplos com o Claude.

**A matéria 1 — as formas e os sentidos (modelo.py, 12/12):** `unidades` (a forma base de cada palavra + os sentidos dela, os mesmos em pt
e es) e `Perfis` (o perfil de cada situação aprendido dos jeitos dela; a nota de uma frase nova; "dúvida" quando a melhor não ganha da
segunda). Os dicionários ficam fora do projeto: `pip install simplemma wn` e o Wordnet em ~/.stella/wn (ou STELLA_WN); sem eles, só as formas.
**A medida de 12/12 (medir.py, os mesmos 20% guardados):** palavras iguais (a parte 1): certo 22,6% · errado 9,8% · não respondeu 67,6%.
O perfil, sempre respondendo a melhor: certo 30,3% · errado 68,8%; com a régua da dúvida (errar ≤ 5%): certo 8,6% · errado 3,4% · dúvida 88%.
Numa amostra de 3.000: a situação exata 31,8% · a CATEGORIA certa 59,9% · a certa entre as 5 primeiras 48,2% — o gabarito tem a mesma
situação repetida por ofício, língua e para quem (ex.: "cumprimentar de manhã" de todos para o dono e para o cliente, e "dono diz bom dia" do Argus).
**Depois de juntar as repetidas (12/12 noite, escola/intelecto/colheita/juntar.py repetidas):** medir.py — perfil 29,0% · memória 16,8% (baixou: o
gabarito velho tinha 19,7% das frases guardadas já vistas no treino, acerto de graça; agora 4,7%). Só nas frases nunca vistas (amostra 3.000):
a situação exata 33,3% → 36,4% · a categoria 57,3% → 59,6%.
**A PROVA JUSTA (dono 12/12 "Sim"): o medir.py só conta as frases guardadas NUNCA vistas no treino.** Nela, o gabarito velho × o juntado:
o perfil 28,3% → 29,8% · a memória 17,3% → 17,6%. Esta é a medida de referência daqui em diante.
**A matéria 2 — as EXPRESSÕES (modelo.py, Perfis.aprende_expressoes, 12/12 noite):** as duas formas vizinhas que andam juntas nos jeitos
(5 vezes ou mais, ~7× mais que o acaso) viram uma unidade a mais ("direto ponto", "boa tarde", "abaixar voz"): 8.277 aprendidas da colheita.
Na prova justa: o perfil 29,8% → 30,2% · com a régua da dúvida, certo 7,8% → 8,7% (errado 3,5% → 3,9%). Ganho pequeno.
**O GABARITO DAS GAVETAS CERTAS (dono 12/12 noite: "ele teria que pegar todas as corretas; o erro seria pegar uma incorreta"):**
escola/intelecto/colheita/_gabarito-1.jsonl — as 3.493 situações em português com gaveta parecida, cada uma com as certas e as erradas lidas uma a uma
(critério do dono: certa = as respostas dela servem para aquelas frases; na dúvida, errada): 1.448 têm outra certa, 2.487 certas, 250 dúvidas.
Medida (português, 13.005 frases nunca vistas, amostra fora do medir.py): uma certa só 36,6% → qualquer certa 40,9%; pegando tantas quantas
são as certas, pegou 35% delas e 12.826 erradas. O espanhol ainda não tem gabarito; o medir.py ainda não usa o gabarito.
**A BASE TREINADA (a metodologia do ouvido, 13/12; na escola: work/stella/escola/treina.py):** a base aberta
multilingual-e5-base treinada com as aulas da colheita (frase · o contexto · o que parece mas não é) — português, 4.000 frases nunca vistas:
a base sozinha 52,9% → treinada 66,2% (o intelecto de hoje: ~41%). Ainda NÃO está ligada no intelecto.
Espanhol (13/12, o treino continuou o do português — um intelecto só): o treinado só em pt já acertava 62,7% em es → treinado em es 65,7%;
e o português, depois do espanhol, 67,3% (não esqueceu). O modelo final: a pasta de rascunho da nuvem (treino-es-20261213-1957).
**O PESO DO INTELECTO TREINADO (14/12, medido na nuvem, 2 processadores, sem placa):** só o modelo (sem pontos de treino nem otimizador):
CHEIO 1,1 GB (1.112.197.096 bytes) · MEIA PRECISÃO 547 MB (556.109.672 bytes), a MESMA nota (2.000 frases nunca vistas: 66,8% × 66,8%).
Para rodar (meia): ~0,9 GB de memória com o torch · carregar ~2 s (+ ~4 s para importar) · 1ª frase ~1 s · cada frase depois ~0,02–0,07 s.
As gavetas lidas uma vez e guardadas (o centro das frases + o contexto de cada uma): 14 MB por língua em meia — ninguém relê as gavetas
ao ligar. Sem a régua da dúvida medida ainda. O dos 30,5% "nunca julgados" (14/12): lidos 1.200 de 1.774 pares, ~1 em 5 estava certa —
a nota de verdade é ~73%, não "bem mais".
**AS GAVETAS NA ENTREGA (14/12, a parte C1):** a conta das gavetas (o centro das frases + o contexto, 0,7 × 0,3) mora num lugar só,
`escola/treina.py: gavetas` — o exame mede com ela e a `entrega` grava no cérebro, junto com a meia, `gavetas-<língua>.npz` de TODAS as
línguas (nomes · oficio · centro · contexto, em meia), lidas pelo intelecto novo ANTES de virar meia. Conferido: o exame dá a mesma nota antes × depois.
**A RÉGUA DA DÚVIDA MEDIDA (14/12 04:03, no PC do dono, `treina.py duvida`: a meia + as gavetas do cérebro, frases nunca vistas, a régua
escolhida numa metade e medida na outra, alvo errar ≤ 5%):** pt — nota mínima 0,731, margem 0,05 → CERTO 38,3% · ERRADO 4,8% · DÚVIDA 56,9%
(sem a régua: 67,0% × 33,0%) · es — mínimo 0,726, margem 0,05 → CERTO 37,5% · ERRADO 4,5% · DÚVIDA 58,0% (sem a régua: 65,7% × 34,3%).
O "errado" conta pelo gabarito estrito (a nota real é ~73%: parte dos errados está certa). As palavras iguais de hoje (a memória): ~17% certo.
**PARA QUEM NAS GAVETAS (14/12):** cada gaveta leva o `para` (dono · cliente · todos; sem = dono) e `treina.notas(V, q, robo, quem)` filtra pelos
dois — DE QUEM responde (o ofício e o de todos) e PARA QUEM fala (`casa.ve`, a mesma regra da memória, `aprende._para`): o
cliente nunca vê uma gaveta do dono — nem o dono uma do cliente (18/12: quem fala só recebe o que foi escrito para ele ou para todos). `treina.py gavetas` refaz as gavetas do cérebro sem treinar (colheita nova; as de 14/12 nasceram sem `para`).
**O INTELECTO NA CONVERSA — DESDE 16/12 É O MAIOR** (dono 16/12 19:15: "instalar o intelecto maior no lugar do intelecto menor"; plano
`work/esbocos/intelecto-maior-no-cerebro/PLANO.md`). A ORDEM (dono 16/12 21:16 — a regra A: ele lê primeiro; a memória não fica na frente dele),
em `memoria/aprende._do_intelecto`, dentro de `_achados`:
1. (saiu: `intelecto.interpreta`, a leitura da aula `limites` — fora da conversa desde 17/12, e do código em 26/12: a leitura já diz o que a frase quer e o que fazer com ela);
2. `intelecto.proximas(frase, robô, quem)` — O CATÁLOGO DA MEMÓRIA (17/12; `modelo.py`): o menor compara a frase pelo sentido com todas as fichas
   de uma vez, sem leitura, e põe as mais próximas na mesa. O catálogo é feito da memória e refeito quando ela muda (`escola/treina.refaz_gavetas`,
   pelo motivo "catálogo" do `cerebro/ciclo.py`); trabalho segue o caminho de antes;
3. `intelecto.gaveta(frase, as fichas que o catálogo trouxe, faz=as saídas de quem responde)` — ele lê UMA vez e diz qual é a situação da frase (a aula `situacao`) ou nenhuma, e, na MESMA leitura, O QUE
   FAZER com ela (dono 26/12, em todos os robôs; o capítulo 4 da aula 06): uma ferramenta de quem responde · conversar · outra coisa. `intelecto.decidiu(frase)` diz a quem perguntar; quem junta com a marca da ficha é
   `aprende.resolve_de`, e o caminho inteiro está em memoria/LEIA.md §9.47;
4. `intelecto.monta(frase, situação, respostas, o que a ferramenta trouxe)` — em `aprende.pronta`, ele escreve a fala com as respostas da situação e com o que a ferramenta trouxe (a aula `montar-frase`, desde a 12 só a
   fala: "que ferramenta falta?" foi para a leitura) ou manda subir.
   A FALA CUMPRE O QUE ELE ENTENDEU (dono 21/12 08:43, `work/esbocos/fala-acao`, parte 1): o que ele escreveu na leitura (`gaveta` → `interpretacao`) vai à mesa da montagem ("O QUE VOCÊ ENTENDEU DA ÚLTIMA FALA"); a aula 07 pede que a fala cumpra isso, use o que a ferramenta trouxe e diga em `promete` o que ela promete fazer — prometeu algo (nada roda na montagem) = SOBE, em vez de sair um "verifico" que ninguém faz.
`intelecto.ultima()` conta no registro o que ele fez. Só a conversa do DONO por enquanto. O menor (`modelo.py`) ficou só para a escola comparar.

*(o texto abaixo é o histórico do menor na conversa, 14–15/12)*

**O INTELECTO NA CONVERSA (14/12, a parte C2 aprovada pelo dono 04:11):** `intelecto.gaveta(frase, robo, quem)` — o intelecto treinado do cérebro
(a meia + gavetas + `regua.json`) lê a frase inteira, no PROCESSADOR, dentro da conversa (liga uma vez; liga de novo quando o cérebro muda;
fica vivo quando a ponte recarrega o código), e diz a gaveta só com certeza (a régua). A memória pergunta primeiro a ele
(`memoria/aprende._do_intelecto`, dentro de `_achados`): a gaveta vira a ficha da colheita de mesmo nome (`_nome_colhido`); dúvida, sem o intelecto
(a nuvem, o PC sem o torch) ou sem `regua.json` = a reserva, as palavras. `notas`, `cl` e `carrega` moram aqui (a escola usa os mesmos).
A régua vai com o intelecto: `treina.py duvida` grava `regua.json`. Os Perfis (o entender antigo, só da medida) saíram: work/obsoletos/intelecto-perfis-ate-14-12.py.
Conferido aqui com um intelecto de mentira: o caminho inteiro roda (entrega → régua → a memória); a medida da escola (medir.py) passa a medir a
memória COM o intelecto quando ele está ligado. prova_aprende 137/137.
**O INTELECTO MAIOR, A FERRAMENTA (16/12, `maior.py`; dono 19:15–19:20: "instalar o intelecto maior no lugar do intelecto menor… instala todo ele";
plano: work/esbocos/intelecto-maior-no-cerebro/PLANO.md):** o ligar e o usar do maior (o Gemma 4 E4B no llama-server, porta 8137) moram no
cérebro, uma vez — `maior.ligado(log)` entrega `anota(sistema, frase, formulário, teto)`: usa o servidor que já está ligado na porta e não o
desliga; sem ele, liga um e desliga ao sair (a aula sozinha, como era o `_gerador_ligado` da escola até 16/12). A escola (`treina.py`,
`micro.py`, `lado.py`) chama o mesmo. Ainda NÃO: o plantão manter o maior ligado; a conversa perguntar a ele (a porta `gaveta` segue com
`LIGADO = False`); o montar.

## OS LoRAs DO MAIOR (dono 16/12 23:08)
Um LoRA é o que ela aprendeu de UMA matéria, num arquivo ao lado do modelo (o modelo não é mexido). O que vale mora no cérebro do PC:
`D:\LaFouch\Stella\cerebro\intelecto\lora\<matéria>.gguf` (`maior.loras`). O maior nasce com todos carregados e desligados; cada pedido
liga só o da matéria dele (`anota(..., lora='<matéria>')`); o plantão troca o servidor que está de pé sem um deles (`plantao.maior_de_pe`).
Hoje: `lingua-real` (o do passo 5 da escola). NA CONVERSA ele ainda não é usado: depende da medida `escola/mede_lora_conversa.py`
(a frase limpa sai igual? limpar antes melhora o entender?). Estudo: `work/esbocos/intelecto-maior-no-cerebro/ESTUDO-APRENDER-SEM-ESQUECER.md`.
O TREINO de um LoRA mora na escola: `escola/lora.py` (a matéria como parâmetro; o resultado fica em `D:\LaFouch\Stella\escola\intelecto\lora\<matéria>`
e só vem para cá, como .gguf, depois de o dono ver as notas). A prova guardada (10% das situações) é uma regra só: `supergerar._da_parte`.
ONDE ELE RODA (dono 17/12 07:25): com o treino de um LoRA rodando e a conversa calada, o plantão o tira da placa (roda no processador:
a mesma resposta, mais devagar; o prazo de cada leitura passa de 20 a 30 s — `maior.PRAZO`); a conversa o usou ou o treino parou → volta inteiro.

## O dicionário de gírias e abreviações (dono 17/12 18:53–18:55, aprovado)
UM dicionário, DADO e não programa: `escola/intelecto/palavras.jsonl` — uma linha por escrita do cliente: `{escrita, tipo (abreviação · gíria ·
escrita), pt, es}`, só as línguas em que a escrita existe. `escola/lingua_vocab.py` o leva ao cérebro em `lingua.json` (junto com as palavras de
cada língua: desde 26/12 o PESO de cada uma, contado nas frases da memória — `lingua(frase, fio)`) e a porta lê: `inteira(w, lg)` (a palavra inteira, na língua da frase) · `por_extenso(frase)` (A LÍNGUA PRIMEIRO, a troca depois:
"Bn y tb" → "bien y también") · `lista` (as chaves, sem língua). Palavra nova: uma linha no arquivo e rodar `lingua_vocab.py`.
Saíram as duas listas escritas no programa (`porta._ABREV`, só português, e `ABREV_PT/ES` do lingua_vocab).
FALTA (parte 4, com o ciclo de aprender sozinha): a palavra que o dicionário não tem e ela nunca viu acender a luz e ser perguntada uma vez.
QUEM LÊ por extenso hoje: a escada (central/vigia) e as chaves da memória. O catálogo (o menor) e o maior ainda leem a frase como o cliente
escreveu — passar a ler por extenso muda a leitura da conversa e pede medida antes.

**A DÚVIDA É DO INTELECTO — UM SÓ (19/12 à noite; o dono: "o juiz e o intelecto são um só… A certeza, dúvida e julgamento provêm do intelecto" ·
"as capacidades do juiz têm que estar no intelecto mesmo, não trate ele como duas entidades, é apenas intelecto"):** de 18/12 a 19/12 uma nota
treinada à parte (o "juiz": uma camada ensinada pela escola em cima do estado de dentro dele) dava a palavra final sobre a ficha escolhida. Saiu
(está guardada em `work/obsoletos/juiz-a-parte-ate-19-12`). Quem julga é ele, na própria leitura (`maior.gaveta`): confere o pedido contra a
ficha e diz "bate: sim / não"; e a certeza com que escreveu o número é dele — abaixo de `maior.DUVIDA` (0,5: ele pesou mais outra saída) é
DÚVIDA: a frase sobe e as fichas da dúvida vão ao Estuda (`hesitou`). O estado de dentro continua a ser lido e fica guardado em cada leitura
(`maior.lembra` → `leituras.jsonl` no cérebro do PC), como material das aulas do uso; nenhuma nota de fora desfaz o que ele leu. Ele melhora
a dúvida do jeito que melhora tudo: pela escola (a folha → as aulas).
