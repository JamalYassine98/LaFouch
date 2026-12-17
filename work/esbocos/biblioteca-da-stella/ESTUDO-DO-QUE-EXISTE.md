# A BIBLIOTECA DA STELLA — ESTUDO DO QUE JÁ EXISTE (TRACO, 17/12, a pedido do dono 12:27: "ESTUDE cada ponto do que já existe")
Só leitura: nada foi mexido. Cada parte diz o que foi LIDO POR DENTRO e o que não foi. A visão do dono está nos planos
(ofício todos, assunto "o cérebro da Stella como um cérebro (a biblioteca única e o repasse por ofício)").

## 1. memoria/aprende.py — LIDO INTEIRO (959 linhas)
**A memória já tem TRÊS ANDARES (aprovado pelo dono 10/12 08:07): OFÍCIO → ASSUNTO (a ficha) → LIÇÃO.**
- **A ficha (assuntos)**: assunto · oficio · nomes (os jeitos de dizer) · muda · fonte · **fatos** {nome: {valor, em}} · em; da colheita vêm
  mais: lingua · para · categoria · grupo · situacao · **veredito** (a ficha de elogio/reclamação diz bom/ruim/misto) · **erro** ('entendeu') ·
  **continua** · **da_voz** · **resolve** (a ferramenta que resolve) · nao_e (o "parece mas não é") · aulas (contador) · lidas (linhas de livro já lidas).
- **A lição**: robo (o ofício) · texto · de (dono · professor · livro · colheita · uso · ficha · o próprio robô) · estado (aprovada · provada ·
  colhida · pendente · aposentada · recusada) · assunto · perguntas · resposta · usos/usada_em · fonte.
- **De quem é / para quem, num lugar só**: `_de_quem` (do ofício do robô, o que o TOCA, ou de todos) e `_para` (o dono vê tudo; o cliente só o
  que é para cliente ou para todos — casa.VE_O_CLIENTE).
**Como o conhecimento ENTRA hoje (7 portas, todas no mesmo caderno):**
1. **A colheita** (`colhe`): a situação vira ficha, cada resposta uma lição 'colhida'. O jeito que está em DUAS situações que o mesmo robô vê
   NÃO vira nome de nenhuma: volta como DÚVIDA para o Estuda (já existe um cuidado contra o repetido/confuso).
2. **"Argus, aprende: …"** (`ensina`): lição do dono, já aprovada. A mesma lição ensinada de novo TROCA a anterior (não repete).
3. **"Argus, fato: nome = valor"** (`fato`): o fato mora na ficha do assunto e **as lições APONTAM para ele ({nome}) em vez de copiar** —
   "mudou o fato, troca-se num lugar e nada se reestuda". Valor None = "ainda não sei": ninguém inventa.
4. **"Argus, resposta: pergunta = resposta"** (`ensina_pronta`): resposta pronta; a mesma resposta com outra pergunta SOMA a pergunta.
5. **Os livros** (`le_livros`): as páginas de memoria/conhecimentos/*.md que dizem o `_Ofício:` — cada linha vira lição daquele ofício (de='livro');
   linha já lida não volta; linha que saiu do livro é aposentada.
6. **Aprender com o uso** (`aprende_do_uso`): a pergunta que o cérebro PENSOU e respondeu IGUAL 3 vezes vira resposta da memória — sozinha só
   se for cortesia ou resposta viva ({onde estou}); se afirma um fato, PERGUNTA ao dono uma vez ("guardo?").
7. **O veredito do dono** (`veredito`): bom → a frase vira mais um JEITO da ficha que o intelecto leu (`ensina_gaveta`, F1); ruim "entendeu
   errado" → a frase entra no nao_e da ficha (F2); a ferramenta que resolveu fica na ficha (resolve); o mesmo veredito ensina a escada;
   ruim numa resposta da memória → `desaprende` (a lição aprendida sozinha ou colhida sai de uso).
   + "Argus, mudou: X" (`_mudou`): aposenta as lições estudadas daquele assunto e manda de volta ao estudo; "esquece: X"; "aprova/recusa".
**Como ela RESPONDE** (`pronta`): os pedaços da frase que a memória reconhece → as lições que servem → sorteio sem repetir a última; quando o
intelecto leu a frase inteira, ele MONTA a fala; a resposta colhida crua passa UMA vez pelo jeito do robô e vira lição dele (`no_jeito`, a ficha
única); pedido de TRABALHO não se responde com texto pronto (`_so_faz`). `para_o_cerebro`: o que sobe ao motor — as lições, os fatos, os casos parecidos.
**A busca** (`_achados`, `_para_o_que_entendeu`, `_do_intelecto`): filtra ofício · para quem · língua; ordena por PALAVRAS em comum; as fichas de
trabalho ficam fora do intelecto até a "aula das ordens"; só a conversa do DONO passa pelo intelecto (o cliente continua nas palavras).
**O que o estudo mostra contra o que o TRACO disse ao dono em 17/12:**
- ERRADO: "a memória não guarda fatos". GUARDA: os fatos da loja moram na ficha e as lições apontam para eles; há lições de livro, do dono,
  do professor e do uso. São POUCAS (41 aprovadas + 11 provadas contra 97.425 colhidas), mas o lugar e as portas existem.
- ERRADO: "a ficha que nasce do uso entra sem endereço e ninguém a organiza" — é verdade só em parte: `ficha()` cria com ofício 'todos' (ou o
  do robô, em `ensina_pronta`) e sem categoria/grupo/língua/para quem; mas a colheita tem a dúvida do jeito repetido e o veredito já põe jeitos.
- CERTO: a busca é por palavras; o grupo falta em 5.919 fichas; só o Claude dá categoria e grupo.
**Perto da visão do dono (a biblioteca que cresce sem repetir):** o assunto com a ficha É um "livro" que cresce (nomes, fatos, lições); a
mesma lição não entra duas vezes; o fato fica num lugar e é apontado. **Longe:** quase tudo o que está lá é situação de conversa da colheita;
o repasse é o robô filtrando pela etiqueta (não a Stella entregando); não há a "primeira decisão" convívio × trabalho pelo sentido.

## 2. memoria/conversa.py (93) e memoria/camadas.py (74) — LIDOS INTEIROS
- **conversa.py — a gaveta CONVERSAS**: cada conversa do dono com um robô fica no cérebro da STELLA (stellaMemoria/<robô>), não no robô
  ("o cérebro é dela, o Argus é só um pedaço", dono 07/12): uma linha por fala {em, robo, lugar, de, texto}; a fala do robô leva O CASO
  (tela, ação, resultado, degrau, gaveta, veredito, porque…). O que foi dito num lugar (Reunião, escritório, Mesa) o robô sabe nos outros.
- **camadas.py — a memória em camadas que nunca perde** (das sessões/projeto, não da conversa): o BRUTO fica inteiro; os resumos têm link
  para a linha do bruto; **um resumo novo só entra se guardar TODOS os fatos que o anterior guardava** (`aceita`: a "prova da memória").
  → a regra "só entra se não esqueceu" JÁ EXISTE no projeto, para os resumos.

## 3. memoria/estudo.py — LIDO INTEIRO (454 linhas): O ESTUDO DA MEMÓRIA
O cabeçalho já diz a visão do dono (08/12): "o estudo é DELA; os robôs são as ÁREAS dela… a STELLA é o cérebro".
- **A fila do que ela NÃO sabe nasce SOZINHA das conversas** (`lista`): o dono disse que foi ruim ou misto · ela respondeu a mesma coisa duas
  vezes · disse "não sei" · a conferência estranhou um fato · o intelecto hesitou entre duas fichas. Cada caso entra uma vez. (A ESCOLA SE
  ENCARREGAR, sem o veredito do dono, já tem aqui 4 dos 5 sinais.)
- **Um item por vez**, o de maior prioridade; rodízio das áreas; o dono chamou → para na hora; a escada escolhe o motor; os pagos só com o sim dele.
- **Como estuda uma REGRA** (`faz`): junta as FONTES de dentro (o índice da memória: saber e história; as lições e os casos) → o motor responde
  3 VEZES; só vale se as 3 disserem a mesma coisa E o trecho citado existir nas fontes (sem fonte = invenção, cai) → vira lição.
  · **A LIÇÃO NOVA APRIMORA A VELHA** (dono 07/12: "aprimorar o conhecimento, e remover informações incorretas"): a parecida da mesma área é
    JUNTADA numa só (o que a velha tinha de certo + o novo); a velha sai de uso mas fica guardada ('aprimorada'). A do DONO nunca é trocada.
  · **O EXAME — A LIÇÃO SÓ ENTRA SE A PROVA DA ÁREA NÃO PIORAR**: a nota da prova da área antes × depois (e das áreas que ela TOCA); piorou →
    a lição SAI e a velha VOLTA; 3 quedas → fica para o dono. Área sem prova → a lição fica PENDENTE para o dono.
  · **"Mudou"**: só aquele assunto é reaprendido; o resto da memória não é tocado.
- **Como estuda uma FRASE** (`faz_frase`): jeitos + respostas, com a trava do fato; entra pela porta única (`aprende.colhe`).
- **A dúvida do intelecto** (`faz_escolha`): "é a X ou a Y?" respondida 3 vezes; volta ao intelecto como aula (`ensina_gaveta`: É desta, NÃO É daquela).
- **Só existe a prova de raciocínio do Argus** (`exame_area`): as outras áreas não têm prova → tudo delas fica pendente.

## 4. O QUE O ESTUDO MUDA NA CONVERSA COM O DONO (17/12)
**Para o CONHECIMENTO, a visão dele já está desenhada e em parte construída na memória:** uma Stella só com áreas (ofícios); o assunto (a
ficha) que cresce; a lição nova que se JUNTA à velha em vez de repetir; o fato num lugar só, apontado; a entrada com exame (não entra se
piorar; volta atrás sozinha); a lista do que ela não sabe nascendo das conversas; o reaprender só do assunto que mudou; a lição do dono manda.
**O que NÃO está funcionando / não existe:**
1. Quase não roda: 41 lições aprovadas + 11 provadas contra 97.425 colhidas; 3.964 dúvidas paradas na fila; só o Argus tem prova de área.
2. A colheita (situações de conversa) entrou em massa por FORA desse cuidado: vale só como resposta pronta, sem exame.
3. A ESCOLA (o treino, o LoRA) não segue as regras que a memória já tem (juntar em vez de repetir; só entra se não piorar; voltar atrás).
4. A busca é por palavras; não há a primeira decisão convívio × trabalho; categoria e grupo só o Claude dá.
5. O repasse é o robô filtrando a etiqueta; a "parede" para quem atende o público é esse filtro (`_de_quem`, `_para`).

## 5. Ainda NÃO lido nesta leitura (a ler, na ordem)
guarda.py (a porta da nuvem) · cerebro/intelecto/maior.py (as três
leituras) · central/vigia.py (atende) · central/ponte_stella.py (quem fala) · cerebro/ciclo.py · escola/treina.py (a aula) · memoria/conhecimentos/*.md
(os livros que existem) · a tela da Stella no app · as decisões do dono de 11–14/12 sobre a divisão da memória.
