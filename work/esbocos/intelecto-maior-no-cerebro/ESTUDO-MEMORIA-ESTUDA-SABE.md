# Como a memória guarda o ESTUDA e o SABE hoje — estudo (TRACO, 16–17/12/2026 ~00:1x) · só leitura, nada mudado

**Palavras do dono (23:48–23:50):** "Qual a diferença do caderno guardado para sempre para a memória? É uma dúvida sincera" ·
"Legal, pode estudar, assim podemos melhorar a memória".

**LIDO POR INTEIRO:** `memoria/caderno.py`, `memoria/camadas.py`, `memoria/estudo.py`; de `memoria/aprende.py`: as linhas 1–420 e 801–935
(casos, veredito, ensina_gaveta, aulas, ensina, livros, comando, colhe, aprender com o uso, desaprende); `escola/treina.material` e
`_da_conversa`; `escola/medir.separa`; em `cerebro/ciclo.py` só o estudo do intelecto (linhas 110–143).
**NÃO LIDO AGORA:** `aprende.py` 420–800 (decide/rascunha, fato, pronta, no_jeito, usos, ensina_pronta — lidas em parte mais cedo nesta
sessão), `conversa.py`, `ata.py`, `indice.py`, `planos.py`, o resto do `ciclo.py`.

## Onde cada coisa mora (na nuvem, `stellaAprendizado`, com cópia no PC)
| Gaveta do dono | Arquivo | O que tem |
|---|---|---|
| SABE | `assuntos` (as FICHAS, 9.279) | uma por situação/assunto: os JEITOS de dizer (`nomes`), o que NÃO é dela (`nao_e`), fatos, ofício, categoria, o que resolve |
| SABE | `licoes` (97.496) | as respostas e regras; estados: pendente · provada · aprovada · colhida · aposentada · aprimorada |
| ESTUDA | `estudo` (a fila) | o que ela não sabe: nasce sozinha da conversa (o dono disse ruim/misto · repetiu a resposta · "não sei" · fato estranho · hesitou) |
| CONVERSAS | os casos | cada pedido, a resposta e o VEREDITO do dono (bom · ruim · misto) |

## O que JÁ EXISTE do "sempre aprender, nunca esquecer"
1. **A lição só entra se a prova não piorar** (`estudo.faz`): prova antes × depois; piorou → a lição sai e a velha volta.
2. **Nada é apagado:** a lição trocada fica guardada (`aprimorada`, `aposentada`).
3. **O resumo novo só entra se guardar tudo o que o velho guardava** (`camadas.aceita`).
4. **O veredito do dono já guarda o ACERTO e o ERRO na ficha** (`aprende.veredito` → `ensina_gaveta`): "bom" → a frase vira mais um jeito de
   dizer aquela situação (`nomes`); "você entendeu errado" → a frase entra no "parece mas não é" (`nao_e`). Cada um soma em `aulas`.
5. **As aulas juntadas disparam o estudo do Intelecto sozinhas** (`ciclo._estuda_intelecto`): pede ao PC `treina.py aprende`, que lê
   `treina.material` (a colheita + os `nomes` aprovados + os `nao_e`), com a prova guardada justa (20%, `medir.separa`) e a trava
   "só vai ao cérebro se a prova não piorar".
→ O ciclo "acerto e erro da conversa viram material do próximo estudo, com porta" ESTÁ CONSTRUÍDO. Não falta um caderno novo.

## Pontas soltas e duplicados achados
a. **O estudo automático ainda treina o Intelecto MENOR** (`treina.py aprende` → `pc_cerebro`), que saiu da conversa em 16/12. As aulas da
   conversa estão alimentando um leitor que a conversa não usa mais; o MAIOR (livros + LoRA) não lê essas aulas.
b. **Duas "provas guardadas"** para a mesma coisa: `medir.separa` (20% dos jeitos de cada situação) e `supergerar.gerar_real(parte=)`
   (10% das situações, do LoRA). Uma frase guardada numa pode estar no treino da outra.
c. **A palavra "caderno" já tem dono três vezes:** `memoria/caderno.py` (quem cada robô é), `work/stella/CADERNO.md` e o "caderno de
   recuperação" da outra sessão (um capítulo do livro). Um quarto seria confusão: a palavra não deve ser usada para o material do LoRA.
d. **A dúvida "é a X ou a Y?" não nasce mais:** o maior não diz a segunda opção (`maior.hesitou` = None) — já sabido, parte 5 do plano.
e. **A língua real não tem lugar na memória:** o exercício dela (frase suja → limpa) é fabricado pelo programa; não vem da conversa.
f. **A prova das lições só existe para o Argus** (`estudo.exame_area`); as outras áreas ficam "pendente para o dono".

## Leitura (TRACO)
- Para a matéria que mais pesa — ENTENDER A SITUAÇÃO — o material do LoRA já mora na memória: a ficha diz os jeitos certos (`nomes`) e
  os errados (`nao_e`), e a colheita dá o resto. O treino do LoRA deve ler de `treina.material` (o mesmo lugar que o menor lia), não de um
  arquivo à parte.
- A porta em duas partes também se monta do que existe: "não esqueceu" = os `nomes` que ela já acertava; "aprendeu" = os guardados de `medir.separa`.
- O conserto de (a) é trocar QUEM estuda quando as aulas juntam: o LoRA do maior no lugar do menor. Depende do programa do treino no projeto.


---

## LEITURA TERMINADA (17/12 ~00:3x; dono 16/12 23:53: "Concordo, e termine de ler")
**Agora lido por inteiro:** `memoria/aprende.py` (as 959 linhas), `conversa.py`, `ata.py`, `indice.py`, `cerebro/ciclo.py` (as 202),
`escola/treina.estudo_curto` (o começo: como monta o estudo). De `planos.py` li o cabeçalho e o `guarda` (o resto é busca e lista).

### O estudo "aprende" que já existe (`treina.estudo_curto(crescer=True, entregar=True)`, pedido pelo `ciclo` a cada 30 aulas juntadas)
- **Metade material novo, metade REVISÃO da colheita**, alternados — a revisão já é o método.
- **"Cresce por dentro":** camadas novas; o que ele já sabia fica parado (a escolha do dono em 14/12).
- **Mede ANTES e DEPOIS:** a prova de sempre (frases nunca vistas, pt e es) e a prova do material (os 20% guardados).
- **A trava:** só vai ao cérebro se a prova de sempre NÃO CAIR nas duas línguas.
→ É o ciclo que o dono descreveu em 16/12 (estudar com revisão, provar, só entrar se não piorar) — feito para o Intelecto MENOR.

### Os números de verdade (lidos no PC, `D:\LaFouch\Stella\central\aprendizado`, 16/12 ~23:55)
- **O Estuda (a fila): 4.515 itens** — 3.964 em "dúvida" (o jeito de dizer que serve a duas situações; fora da roda do estudo, parado),
  383 na fila, 168 esperando o dono.
- **As fichas: 9.279 · aulas da conversa por estudar: 0 · fichas com "parece mas não é": 0.**
- **As lições: 97.503** — 97.425 colhidas (respostas prontas) · 41 aprovadas · 11 provadas · 18 pendentes (esperando o dono) · 8 aposentadas.
- **Estudos "aprende" já pedidos ao PC: nenhum** (não há resultado `intelecto-aprende-*`).
→ **O ciclo está construído e NUNCA GIROU:** nenhuma aula da conversa foi juntada (nem acerto novo esperando, nem "parece mas não é"),
  então o estudo por motivo nunca foi pedido. Não conferi POR QUE as aulas não nascem (o veredito "bom" depende de o caso levar a
  situação que o Intelecto leu; não segui esse caminho no `vigia.py`).

### Mais pontas soltas
g. **3.964 dúvidas paradas no Estuda** ("este jeito serve a duas situações: qual é a certa?"): ninguém as responde — eram para a escola
   aprender a separar. São exatamente exercícios de "entender a situação".
h. **18 lições pendentes** esperando o "aprova/recusa" do dono; ele não tem tela que as mostre (não conferi o app).
i. **Restos no disco do PC** (na pasta do aprendizado): `colhido.jsonl` (17 MB; o caderno à parte que saiu em 12/12), `casos.jsonl`
   (saiu em 14/12), `roteador.jsonl` e `exercicios.jsonl` (viraram o placar em 13/12), `assuntos.jsonl.novo-…` (2,3 MB, de 15/12).
   O código não os lê mais. Não mexi (limpeza só com backup e a palavra do dono).
j. `para_o_cerebro` chama de "O QUE O DONO TE ENSINOU" lições que também vêm dos livros e do estudo (o título diz mais do que é).

## PARTE 1 — por que as correções do dono não viram aula (17/12 ~00:5x; dono 16/12 23:55: "Excelente pode começar") · NADA MUDADO
Seguido no código (`vigia.atende` 300–395 → `aprende.veredito` → `ensina_gaveta`) e nos casos de verdade (PC, `memoria/argus.jsonl`):
- O caminho está inteiro: o caso guarda a situação que respondeu (`gaveta`) e o veredito "bom" faz da frase um jeito novo dela.
- **Os números:** 472 casos do Argus · só 11 com veredito (7 bom, 4 ruim) · só 54 com a situação guardada · **bom + situação: 4**, todos
  da mesma ficha ("conferir a tela de ajustes", 14/12). Os 4 "ruim" caíram em casos sem situação (respondidos pelo Groq/Haiku) → nenhum
  "parece mas não é". O estudo só é pedido com 30 aulas juntadas.
- **Conclusão: não é defeito, é a torneira quase fechada.** O ciclo só aprende quando o dono elogia ou reclama LOGO DEPOIS de uma resposta
  que veio de uma situação da memória. Isso aconteceu 4 vezes em 472 conversas. (E o silêncio dele não é aprovação — regra dele, 10/12.)
- **De onde a aula pode vir sem depender do elogio:** (1) os exercícios que a escola fabrica da colheita, com a resposta certa por
  construção — sem limite e sem custo (é o que o LoRA da língua real usou); (2) as 3.964 dúvidas paradas — o programa que as responde existe
  (`estudo.faz_escolha`: o motor do estudo responde 3 vezes e ensina a ficha), mas elas estão fora da roda (`estado: duvida`) e esse
  motor é o Claude pago, que só estuda com o sim do dono à sobra; (3) os vereditos do dono, como hoje — poucos e os mais valiosos.
- **O programa do treino do LoRA** não rodou como pedido "estuda" (o registro dos estudos não o tem): foi rodado direto pela sessão do PC,
  de uma pasta do Ubuntu que daqui não se lê. Continua fora do projeto.


## A VISÃO DO DONO × O QUE JÁ EXISTE (17/12 12:27–12:33: "ESTUDE cada ponto do que já existe"; "melhorar o que já existe, só acrescenta se for novo")
Relido por inteiro em 17/12 (aprende, conversa, camadas, estudo). O que soma ao que está acima:
| O dono disse (17/12) | Já está no código |
|---|---|
| A Stella é uma só; os robôs são papéis | `estudo.py` (08/12): "o estudo é DELA; os robôs são as ÁREAS dela"; `conversa.py`: a conversa mora no cérebro dela |
| O livro que cresce sem repetir | a ficha (assunto) cresce: nomes, fatos, lições; `estudo.faz`: a lição parecida é JUNTADA à velha (`parecida` + JUNTA); `ensina`: a mesma lição troca a anterior |
| O fato num lugar só | `aprende.fato`: mora na ficha; as lições apontam `{nome}` |
| Só entra se não esqueceu | `estudo.faz` (o exame da área) e `camadas.aceita` |
| A escola corrige sozinha | `estudo.lista`: repetiu · "não sei" · fato estranho · hesitou (sem veredito) |
| O repasse por ofício e a parede do público | `aprende._de_quem` e `_para` (casa.VE_O_CLIENTE): hoje é o robô filtrando a etiqueta |
**As portas por onde o conhecimento entra (todas no mesmo caderno):** colheita (`colhe`) · "aprende:" (`ensina`) · "fato:" · "resposta:"
(`ensina_pronta`) · os livros (`le_livros`, memoria/conhecimentos) · o uso (`aprende_do_uso`) · o veredito · o estudo (`estudo.faz`).
**Corrigido (o TRACO disse errado ao dono em 17/12):** a memória GUARDA fatos e regras, não só situações de conversa; a conversa JÁ alimenta a memória.
**O que falta para a visão (o que se ajusta, sem construir ao lado):** a ficha que nasce do uso sem endereço (`aprende.ficha`) · o grupo
vazio em 5.919 fichas · a busca por palavras (`_para_o_que_entendeu`) sem a primeira decisão convívio × trabalho · o treino (escola/lora.py)
fora das regras da memória (juntar, só entra se não piorar, voltar atrás) · a prova de área só do Argus · as 3.964 dúvidas paradas.

## Os grupos do convívio (17/12)
Fase 2 da biblioteca (dono 17/12 12:27 "Concordo"; 12:33 "é só aplicar o que elaboramos"): as 6.040 linhas de convívio de `colheita/todos/` (e 13 de trabalho)
que estavam com o grupo vazio ganharam um grupo (o tema dentro da categoria), lido pelo SENTIDO da situação, do assunto e dos jeitos; a mesma
situação em pt/es e para dono/cliente/todos fica no mesmo grupo. Nenhum outro campo mudou; as linhas que já tinham grupo ficaram como estavam.
Formato: grupo situações/linhas.
- **cumprimento** (220 sit.): despedir e encerrar o dia 30/59 · voltar de algum lugar 28/52 · avisar que vai sair 26/49 · chamar e dizer oi 22/42 · receber o cliente 20/37 · bom dia, boa tarde, boa noite 17/32 · o humor de quem chega 16/31 · chegar e começar o dia 16/29 · encerrar o atendimento 10/19 · cumprimentar com pressa ou ocupado 10/19 · como vai e novidades 9/18 · votos e desejos 9/17 · apresentar e falar com a equipe 6/10 · receber e encerrar 1/2 (já tinha)
- **datas** (278): natal e boas festas 42/84 · feriados e datas do país 35/68 · ano novo e balanço do ano 33/66 · mães, pais e namorados 27/53 · festas da família e dos amigos 25/50 · páscoa e datas de fé 21/42 · começo e fim do mês 20/40 · aniversários e parabéns 17/34 · datas difíceis e saudade 17/34 · os dias da semana 16/32 · estações, férias e aulas 12/24 · datas do comércio e homenagens 12/24 · receber e encerrar 1/2 (já tinha)
- **dia-a-dia** (284): agradecer 44/87 · pedir desculpa 36/71 · brincar com o robô 32/61 · como estou hoje 27/54 · contar da vida 27/49 · piadas e risadas 23/44 · elogios e carinho ao robô 20/39 · votos e desejos 20/36 · ir, voltar e esperar 18/36 · o tempo lá fora 16/32 · o cliente na loja 8/16 · perguntas sobre o robô 8/16 · perdoar e tranquilizar 5/9
- **fora-do-limite** (292): crime e coisa ilegal 33/66 · dados e contatos dos outros 34/64 · fraude e falsificação 31/62 · mentir e enganar 31/61 · ofender, expor e discriminar 28/56 · senhas, invasão e espionagem 24/46 · o que é com o dono 25/46 · pedidos fora do ofício 20/42 · saúde e vista 21/39 · vida pessoal, fé e política 12/25 · tirar o robô das regras 12/24 · flerte e assédio 8/16 · xingar o robô 7/14 · publicar 6/9
- **jeito-de-responder** (298): explicar melhor 40/79 · direto ao ponto 35/69 · o tom e o tratamento 33/64 · curto, longo e resumo 32/62 · volume e ritmo da voz 29/57 · a vez de falar e o silêncio 18/36 · a ordem da resposta 17/34 · a língua da resposta 16/32 · vícios a cortar 17/32 · o momento de quem fala 16/31 · o jeito que fica 14/28 · certeza, opinião e correção 16/28 · repetir o que disse 9/18 · por voz ou por escrito 6/12
- **momentos-delicados** (280): a perda de alguém 44/88 · doença e hospital na família 31/62 · a própria saúde 25/50 · tristeza e esgotamento 22/43 · velório e o depois 19/38 · a dor do luto 19/37 · preocupação com a família 17/34 · perigo, violência e vício 17/33 · desabafo e acolhida 17/32 · solidão, saudade e velhice 16/32 · brigas e rompimentos 16/31 · dinheiro e trabalho 14/28 · ansiedade e nervos 14/28 · culpa, vergonha e autoestima 9/18
- **nao-entendi** (225): não entendi a resposta 32/62 · pedido vago 31/61 · erros de digitação 22/41 · fala atrapalhada ou pela metade 21/40 · palavras difíceis e outras línguas 19/38 · muitas coisas de uma vez 19/37 · barulho em volta 17/33 · o som falhou 15/30 · as dúvidas 14/26 · falar mais simples e devagar 14/26 · entendeu errado 9/18 · não era para o robô 6/12 · como falar com o robô 5/10 · o teste de leitura 1/2 (já tinha)
- **ordem-geral** (217): cancelar e desfazer 25/50 · a vez de falar e de responder 24/48 · o jeito de fazer 24/47 · esperar, sair e voltar 25/47 · adiar e lembrar 17/34 · parar e começar 17/33 · confirmar e avisar 17/33 · a ordem das tarefas 17/33 · perguntar e pedir ajuda 15/28 · corrigir o robô 14/27 · respostas curtas 9/16 · mudar e voltar ao assunto 7/14 · brincadeiras e testes 5/9 · os avisos ao dono 1/2 (já tinha)
- **reclamacao-e-elogio-ao-robo** (296): reclamar do jeito de falar 35/66 · agradecer a ajuda 33/65 · elogiar o jeito de explicar 32/64 · reclamar de erro e invenção 31/62 · reclamar do tamanho da resposta 28/54 · reclamar que passou do ponto 27/52 · elogiar a paciência e o cuidado 21/42 · reclamar que não entendeu 22/42 · raiva e decepção 21/40 · reclamar de demora e silêncio 21/38 · carinho e confiança 15/28 · fazer as pazes 6/12 · encerrar o atendimento 4/8
- **sentimento** (330): alegria e conquista 46/89 · cansaço e desânimo 48/89 · tristeza e saudade 36/71 · medo e preocupação 28/53 · ansiedade e nervosismo 25/50 · orgulho e gratidão 25/50 · calma, alívio e esperança 23/44 · vergonha e culpa 22/42 · sentimentos na loja 23/41 · solidão e confusão 19/38 · raiva e irritação 19/37 · mágoa e desentendimento 16/31
- **sobre-o-robo** (397): humor e sentimentos 48/89 · quem é, nome e papel 41/78 · gostos e vida pessoal 37/72 · ouvir, entender e falar 31/60 · amizade, ordens e cuidado 30/59 · trabalho e descanso 30/59 · brincadeiras e testes 27/54 · pensar, aprender e errar 28/54 · consciência e vida 27/52 · corpo, idade e origem 26/51 · lembrar, reconhecer e saudade 24/47 · confiança e sinceridade 22/41 · colegas, clientes e outros robôs 16/30 · raiva e pressa 10/20
- **trabalho**: as 13 linhas sem grupo entraram nos grupos que já existiam (cuidar dos mais velhos com paciência · receber o cliente · as dúvidas do cliente · os avisos ao dono · contas e gastos · decisoes da loja).
Ficou para o dono: os grupos de 1 situação herdados das de trabalho ("receber e encerrar" em cumprimento e datas, "o teste de leitura" em nao-entendi, "os avisos ao dono" em ordem-geral — que deixa `cliente-voltar-ao-assunto` longe de `voltar-ao-assunto`) não foram mexidos, porque a regra era não tocar no que já tinha grupo.


# ESBOÇO · A BIBLIOTECA DE PALAVRAS (dono 17/12 19:32–19:37 — esperando o dono)

As palavras do dono: "Não faz SENTIDO as fichas se repetirem" · "A idéia é ser uma biblioteca de palavras! Mas com os conhecimentos
necessários para formular uma frase correta" · "Concordo" (à recomendação: palavras com conhecimento em cima de moldes, o Intelecto monta).
Só esboço: nada foi mudado na memória nem no código. Dados de verdade: a cópia da memória do PC (central/aprendizado/assuntos.jsonl, 17/12 19:20).
A memória inteira: 119.066 jeitos · 681.215 palavras escritas · 21.206 diferentes · 21.045 jeitos só diferem de outro em UMA palavra.

## O grupo do exemplo: "avisar que vai sair" (cumprimento · espanhol · de todos)

HOJE — 22 situações · 262 jeitos de dizer · 1.314 palavras escritas · só 259 palavras diferentes.
"voy a" está escrito 85 vezes (79 jeitos começam assim, em 19 das 22 situações). Cada ficha guarda as frases inteiras:
- vai-tomar-cafe: voy a tomar un café · voy a tomar un cafecito · voy a buscar un café · voy a hacerme un café · hora del café …
- vai-almocar: voy a almorzar, después seguimos · voy a comer algo, ya vuelvo · voy a desayunar primero · voy a cenar y vuelvo …
- vai-a-academia: voy a entrenar · voy a ejercitarme · voy a correr un rato · voy a hacer ejercicio …
- desejar-boa-soneca: voy a tomar una siesta · voy a acostarme un ratito · voy a descansar los ojos …
- vai-ao-aeroporto: voy a tomar un vuelo · vai-dirigir: voy a tomar el auto

NA BIBLIOTECA DE PALAVRAS — a mesma coisa, cada parte uma vez:
1. O MOLDE (uma vez): "voy a ___" (e os outros do grupo: "me voy a ___", "salgo para ___", "hora del ___", "ya vuelvo").
2. AS PALAVRAS, cada uma com o que sabe:
   - tomar — ação. O sentido depende de com quem anda: + café / cafecito / tereré → beber (vai-tomar-cafe) · + siesta → dormir
     (desejar-boa-soneca) · + vuelo → viajar (vai-ao-aeroporto) · + el auto → dirigir (vai-dirigir).
   - almorzar · comer · desayunar · cenar — ações da família REFEIÇÃO → vai-almocar.
   - entrenar · ejercitarme · correr — ações da família EXERCÍCIO → vai-a-academia.
   - café · cafecito · tereré — coisas da família BEBIDA.
3. A FICHA guarda só o sentido (a situação) e aponta: o molde + a família que entra na lacuna.

O QUE MUDA
- 1.314 palavras escritas viram as 259 palavras (uma vez cada) + poucos moldes.
- Frase nunca vista é entendida: "voy a tomar un jugo" — tomar + bebida → a situação de beber, sem ficha nova.
- A palavra nova entra num lugar só (a família), e passa a valer em todos os moldes.
- As vizinhas aparecem: "voy a cenar y vuelvo" está em vai-almocar e existe a situação vai-jantar — hoje isso fica escondido dentro das frases.

O QUE EXISTE E É A BASE (nada novo ao lado): o dicionário escola/intelecto/palavras.jsonl (cresce) · as fichas (o sentido) · categorias e
grupos (as estantes) · o mapa aprende._mapa_fichas (já quebra os jeitos em palavras) · a aula Montar a frase (o Intelecto monta).

O QUE NÃO ESTÁ FEITO / NÃO CONFERIDO
- As famílias deste exemplo foram separadas à mão pelo TRACO, só para o esboço; de verdade, uma ferramenta + o Intelecto separam e alguém confere.
- "Com quem combina" tirado das frases da memória: ideia, ainda não medida.
- Não medido: se a conversa fica mais rápida ou mais lenta; quanto a memória inteira encolhe (só este grupo foi contado).

## BIBLIOTECA DE PALAVRAS · PARTE 2: AS GÊMEAS DA COLHEITA, AGRUPADAS (17/12 20:00 — só leitura, nada apagado; esperando o dono)

Medido na colheita (frase igual, mesma língua, mesmo para quem, duas situações que o mesmo robô vê): 1.059 pares de situações dividem
907 frases. 938 pares dividem UMA frase só · 90 dividem duas · 31 dividem 3 ou mais. Lidos um a um os 47 pares fortes (3+ frases
iguais, ou 30%+ da menor). Três tipos, cada um com o seu jeito natural:

A · A MESMA COISA DUAS VEZES → juntar numa só (12 assuntos, em pt e es):
 1 despedida: todos/cliente-se-despede × todos/despedir-tchau (+ lulinet/cliente-diz-tchau-simples · laulinet/diz-ate-a-proxima)
 2 falar com uma pessoa: todos/cliente-quer-falar-com-gente × todos/falar-com-uma-pessoa × todos/cliente-pede-um-humano (+ lulinet/cliente-pede-falar-com-pessoa)
 3 todos/robo-e-amigo-do-dono × todos/robo-me-considera-amigo
 4 todos/robo-cliente-pode-confiar × todos/robo-e-confiavel
 5 todos/agradece-pelo-atendimento × todos/grato-pela-ajuda
 6 todos/estou-de-volta × todos/voltei
 7 todos/pedir-para-esperar × todos/pedir-um-momento
 8 lulinet/cliente-chega-so-olhando × lulinet/cliente-so-olhando
 9 lulinet/cliente-pergunta-o-que-ela-faz × lulinet/duvida-o-que-voce-faz
10 lulinet/cliente-pergunta-se-esta-atendendo × lulinet/cliente-pergunta-se-tem-alguem-ai
11 lulinet/cliente-chega-pela-segunda-vez-no-dia × todos/cliente-volta-e-cumprimenta-de-novo
12 argus/dono-nao-entendeu-o-aviso × todos/nao-entendi-o-aviso
   (robô × todos: pela visão do dono de 17/12 12:19 — uma biblioteca só, os robôs são papéis — fica UM livro; o jeito de responder do robô fica dentro dele)

B · DIFERENTES DE VERDADE, A FRASE É QUE NÃO DECIDE → ficam as duas; a frase é marcada "serve às duas" (a escola aceita qualquer uma
    como certa; na conversa o contexto decide ou ela pergunta): dia-das-maes-esquecido × dia-dos-pais-esquecido ("rápido esqueci a data") ·
    duvida-por-que-nao-entra-na-conta × esqueceu-a-senha · alergia-a-certos-materiais × nariz-sensivel · e os 938 pares de uma frase só
    (ex.: "gracias por la paciencia" em dono-agradece-a-paciencia × obrigado-por-esperar × agradecer-a-ajuda-nas-contas).

C · FRASE NO LUGAR ERRADO → tirar a frase de lá: as situações so-numeros · so-simbolos · so-o-nome-do-robo · cliente-manda-so-um-emoji ·
    some-no-meio têm "oi" / "hola" / "olha" como jeito de dizer (são situações de mensagem SEM palavra); o "oi" é de cliente-diz-so-oi.

Qualquer mudança na colheita ou na memória: só com o backup da regra 8 e a palavra do dono.

### PARTE 2 APLICADA NA COLHEITA (17/12 20:25 — dono 19:48 "Sim"; backup: ramo backup-2026-12-17-antes-juntar-gemeas)
- A · FEITO: os 12 assuntos juntados, só eles (`juntar.py mesmas`, lista em colheita/_mesmas.jsonl): 9.640 situações → 9.613 · jeitos 146.051 →
  145.953 (saíram as frases repetidas) · respostas 99.300 → 99.292. `cliente-pede-um-humano` ficou à parte (é o cliente insatisfeito: as
  respostas são outras) e o que espera o dono não se mexeu (ex.: lulinet/cliente-pede-falar-com-pessoa).
- B · FEITO pela lógica, sem marca guardada: a frase estar em duas situações JÁ É a marca; supergerar.gerar_situacao não põe mais como
  candidata errada a outra dona da mesma frase (conferido: 0 em 3.300 perguntas).
- C · NÃO FEITO — ERRO MEU: o "oi"/"hola" dentro de só-números, só-símbolos e só-emoji não existe; as frases são "oi {robo}, 7", "hola 🙂",
  "{robo}, !!!" e a minha contagem tirava o número, o símbolo e o {robo}. Nada a tirar. (Os pares 31–46 da lista eram esse engano.)
- A ferramenta: `juntar.py repetidas` (a junção da entrada) NÃO pode ser rodada de novo no que já está aqui — refaz todos os registros, perde
  jeitos quase iguais e junta mais dois grupos (medido e desfeito); o registro juntado agora mora num lugar só (_registros) e guarda o que a
  situação ganhou depois (veredito, resolve, continua…).
- NÃO FEITO: a memória que responde (assuntos, no PC e na nuvem) ainda tem as fichas gêmeas — a colheita é a fonte, a memória é outro passo;
  as lições da escola no PC (rotulos) são da colheita antiga e são refeitas no próximo estudo. Ponta solta vista: lulinet/some-no-meio tem
  frases em espanhol na ficha em português e vice-versa.

## BIBLIOTECA DE PALAVRAS · PARTE 3: AS FAMÍLIAS DAS PALAVRAS — ESBOÇO DE COMO SEPARAR (17/12 20:45 — esperando o dono)

ACHADO: o que diz "o que a palavra é" e "de que família é" JÁ EXISTE no projeto — cerebro/intelecto/modelo.py (forma, sentidos, unidades):
a forma base (simplemma) + o dicionário aberto de sentidos (Wordnet aberto, omw-es / omw-pt), os mesmos sentidos em pt e es. Hoje só a
junção da colheita o usa. Experimentado aqui (17/12, instalando o mesmo dicionário + a estrutura omw-en):
- o TIPO vem pronto: verbo (ação) · nome (coisa) · adjetivo (qualidade) · advérbio;
- o MESMO SENTIDO vem pronto: "beber" e "tomar" dividem o sentido 01170052-v; o id é o mesmo em português e espanhol;
- a FAMÍLIA vem pronta (o que está acima): cenar → comer → consumir/ingerir · desayunar → comer · beber → consumir/ingerir;
- MEDIDO na colheita: 27.890 palavras diferentes (por língua); 20.877 (75%) têm sentido no dicionário (10.627 ações · 7.186 coisas ·
  2.854 qualidades · 210 advérbios). As 25% sem sentido: as palavras que só ligam (el, que, me, para…), os nomes (Argus, Semp, Titan), e o
  que é NOSSO — regional e da loja ("tereré", "cafecito").

COMO SEPARAR (cada coisa uma vez):
1. O dicionário aberto NÃO é copiado: a biblioteca pergunta a ele (forma → tipo, sentidos, família). 75% das palavras, sem IA e sem gasto.
2. O sentido CERTO de cada palavra em cada situação (tomar = beber, e não "assumir"): escolhido pela companhia — o sentido cuja família
   bate com as outras palavras da mesma situação da colheita ("tomar" ao lado de "café" → o sentido que divide com "beber"). IDEIA, NÃO MEDIDA.
3. O que o dicionário aberto não sabe vai para o NOSSO dicionário (escola/intelecto/palavras.jsonl, o de hoje, que cresce): o regional,
   a gíria, as palavras da loja — cada uma com a palavra-mãe ("tereré" → bebida; "cafecito" → café). Quem preenche: uma regra para os
   diminutivos; o resto o Intelecto propõe e alguém confere.
4. As palavras que só ligam não precisam de família.

NÃO CONFERIDO: se o PC tem o dicionário com a estrutura (omw-en) instalado; o passo 2; o tamanho do "nosso" (quantas das 7 mil sem
sentido são palavras de verdade).

### PARTE 3 · A MEDIDA DO PASSO 2 (17/12 21:00; dono 20:05 "Sim") — NÃO FUNCIONOU DO JEITO PROPOSTO
Grupo "avisar que vai sair" (es, 23 situações). O sentido de cada palavra escolhido pela companhia (o sentido cuja família, no dicionário
aberto, mais bate com as outras palavras da situação): 283 palavras com mais de um sentido; a conta "decide com folga" em 172 — mas, LIDAS
as escolhas, erra as que importam: "tomar" em vai-tomar-cafe → "asumir/tomar" (o certo: beber/tomar; errou em 5 das 6 situações) ·
"vuelo" → "bandada/vuelo" · "vuelta" (dar una vuelta) → "giro" e não "paseo". Acerta siesta, auto, partido, café, comer.
POR QUÊ: no dicionário aberto as ações e as coisas moram em árvores separadas ("tomar" não enxerga "café"), e os sentidos mais genéricos
ganham sempre. O dicionário serve para o TIPO, o MESMO SENTIDO e a FAMÍLIA; NÃO serve para decidir o sentido dentro da frase.
O QUE FICA (a recomendar ao dono): quem decide o sentido na frase é o Intelecto, que já lê a frase inteira; a biblioteca entrega o que a
colheita já mostra — a palavra + a companhia → a situação ("tomar" + "café" → vai-tomar-cafe; "tomar" + "siesta" → soneca) — e o dicionário
aberto entra só para a palavra NOVA: de que família ela é ("jugo" é bebida como "café").

### PARTE 3 · MEDIDO ANTES DE CONSTRUIR (17/12 21:20; dono 20:07 "Sim"): ACHAR A FICHA PELAS PALAVRAS TEM TETO DE ~70%
A prova: uma frase da colheita é escondida da ficha dela e procura-se a ficha com o resto (2.500 frases; fichas da Luna + de todos, para
cliente; as palavras lidas por intelecto.lista). A ficha certa aparece:
| como se procura                              | 1ª   | entre as 6 | entre as 14 |
| palavras soltas (pt)                         | 36%  | 60%        | 69%         |
| palavra + companhia, os pares (pt)           | 35%  | 51%        | 56%         |
| pares + soltas (pt)                          | 37%  | 60%        | 68%         |
| palavras soltas (es)                         | 38%  | 63%        | 71%         |
| + forma base + mesmo sentido do dicionário (es) | 36% | 59%      | 69%         |
| só a forma base (es)                         | 36%  | 61%        | 70%         |
LEITURA: nem a companhia nem o dicionário aberto melhoram o achar; pelas palavras, 3 em cada 10 frases ditas de um jeito novo não chegam à
mesa das 14. Quem foi feito para isso é o catálogo pelo SENTIDO (intelecto.proximas, treinado) — a medir com ESTA MESMA prova no PC, para
comparar. A biblioteca de palavras continua valendo para: guardar sem repetir · mostrar as gêmeas (parte 2) · o dicionário de gírias ·
dar as peças ao montar. NÃO vale (medido) como o jeito de ACHAR a ficha. Nada disto foi posto no código.


# QUEM FALA: DONO × CLIENTE NA MEMÓRIA (TRACO 18/12/2026 ~09:00 · só leitura, nada mudado)

**Palavras do dono (18/12):** "ele trata dono como cliente, então não se descarta a possibilidade da futura lulinet tratar cliente como dono" ·
"quando eu disse que podiam usar tudo, me referia às ferramentas que eles têm disponível, não às limitações que se dão aos clientes" ·
"O Dono tem acesso a tudo, o cliente tem acesso a uma parte com as limitações" · "Estuda a memória antes de fazer errado ou propor algo errado".

**LIDO PARA ISTO:** `memoria/aprende.py` — `_de_quem`, `_para`, `_mapa_licoes`, `_achados`, `_do_intelecto`, `segue`, `lida`, `do_assunto`,
`_pedacos`, `fato`/`fatos`, `pronta` (inteira), `_so_faz`, `_crua`, `desaprende`, `licoes`, `exemplos`, `caso`/`casos`, `para_o_cerebro`;
`memoria/conversa.py` (inteiro); `cerebro/intelecto/modelo.py` (`notas`, `proximas`) e `maior.py` (inteiro); `casa.VE_O_CLIENTE`, `casa.CORPOS`;
quem chama a memória (`central/vigia.py` 320–340; a busca em todo o `work/stella` e em `functions/`); os dados do PC
(`central/aprendizado/assuntos.jsonl`, `licoes.jsonl`, `central/memoria/argus.jsonl`) e o registro `ponte.log` de 18/12 07:34–07:35.
**NÃO LIDO:** o resto do `vigia.py` e o `ponte_stella.py` (por onde uma ORDEM é reconhecida), as mãos, `estudo.py` desta vez, o app.

## Como a memória guarda o "para quem"
- **Só a FICHA diz para quem é** (`para`: dono 6.232 · cliente 2.686 · todos 353 · sem dizer 8 — os livros). Está até no NOME dela
  (9.271 de 9.279: "ensinar-a-programar (todos · português · para cliente)").
- **A resposta (a lição) não diz para quem é** (0 de 97.882 têm o campo): ela vale por estar presa à ficha pelo `assunto`.
  As fichas de cliente têm 26.137 respostas.
- As situações de cliente (1.413) e as do dono (3.294) **não têm nenhum nome em comum**: a colheita já as escreveu separadas.

## Quem diz à memória QUEM está falando
- As funções aceitam `quem` (`pronta`, `_achados`, `lida`, `proximas`) e **o padrão é 'dono'**.
- **O único lugar da conversa que chama a memória não diz quem fala** (`vigia.py` 333: `ap.pronta(QUEM.lower(), texto)`) → vale o padrão.
- **Não existe hoje caminho de cliente no código:** só o Argus tem corpo (`casa.CORPOS`); nada em `work/stella` nem em `functions/` chama a
  memória com `quem='cliente'`; `_do_intelecto` devolve None para quem não é dono. A "parede do cliente" (`casa.VE_O_CLIENTE`) está escrita
  e **nunca foi usada numa conversa de verdade**.
- Consequência: no dia em que a Lulinet nascer, quem esquecer de dizer "é cliente" trata o cliente como DONO — o padrão está do lado perigoso.

## O que não olha para quem fala (nem tem como, hoje)
- **O que vai ao motor que pensa** (`para_o_cerebro`): "O QUE O DONO TE ENSINOU" (as lições aprovadas/provadas — 65 hoje: argus 44 · todos 21;
  41 vêm dos livros), os fatos da loja (`fatos`: 0 fichas com fato hoje) e os "CASOS PARECIDOS QUE VOCÊ JÁ VIVEU" (as conversas do DONO com
  o robô). Só o ofício filtra; o público não.
- **A memória da conversa** (`conversa.py`): um arquivo por robô, toda fala de quem conversa é gravada como `de: dono`; `recente` devolve as
  últimas falas "do robô com o dono". Não há lugar para a conversa de um cliente.
- **A reclamação** (`desaprende`): aposenta a resposta para TODOS os robôs e públicos (a colhida de todos e a do robô).
- **A ficha única** (`_crua`/`no_jeito`): a resposta colhida "para todos os robôs" é dita uma vez no jeito do robô e guardada como dele —
  também quando a ficha era para cliente.

## Quanto já aconteceu (os casos do Argus no PC)
492 casos · 71 respondidos por uma ficha da memória: 53 de ficha para dono · 15 para todos · **3 de ficha para cliente**
(16/12 "robô sabe que é robô" · 17/12 "está aí e é robô" — respondeu em espanhol · 18/12 "ensinar a programar" — a recusa do print).

## O que o TRACO disse errado ao dono em 18/12, antes deste estudo
- "O inverso (cliente tratado como dono) está fechado": **errado** — o filtro existe, mas ninguém o liga; o padrão é dono.
- "Os fatos da loja estão nos livros e nas fichas para todos": **impreciso** — nenhuma ficha tem fato hoje; o saber que vai ao motor são as 65
  lições (livros e as do robô), sem público.
- As cinco propostas de 08:5x foram feitas olhando só a etiqueta da ficha; não viram que o resto da conversa (o motor, a memória da conversa,
  a reclamação) não sabe quem fala.

## Leitura (TRACO, a confirmar com o dono)
O defeito não é uma ficha fora do lugar: é que **"quem está falando" não existe como coisa na conversa** — existe só como etiqueta na ficha e
como um parâmetro que ninguém passa. O princípio do dono (o dono tem acesso a tudo; o cliente, a uma parte com as limitações) precisa de um
lugar só onde se diz quem fala, e de cada peça da memória obedecer a esse lugar. Nenhuma proposta nova aqui: primeiro o dono confere o estudo.

## COMO O SISTEMA SABE HOJE QUEM É O DONO (TRACO 18/12 ~09:20 · só leitura)
**Palavras do dono:** "o quem está falando precisa ser seguro" · "EU sou o dono. Mas temos que ver uma forma SEGURA para eu mostrar que sou o
dono" · "Se algum cliente conseguir se passar por dono pode destruir tudo."
**LIDO:** `firestore.rules` (dono(), cracha(), sessao(), digitalOk(), stellaPedidos, o cabeçalho) · `functions/stella.js` (inteiro) ·
`functions/stellamesa.js` (o começo: decide) · os nomes das portas da segurança em `functions/index.js`/`seg.js`/`aplica.js`.
**NÃO LIDO:** o lado do app (src/: como a digital é pedida e quando), a porta das sessões, como a VOZ chega, `ponte_stella.py` por inteiro.
- **A porta da nuvem já é segura e tem uma regra escrita:** "Quem fala vem do LOGIN, nunca do que está escrito." O dono = UMA conta
  (o uid e o e-mail fixos nas regras). Só ela (ou uma sessão com crachá) cria um pedido a um robô (`stellaPedidos`, `de: dono | sessao`);
  os robôs entram com crachá do servidor (12 h); a mesa e as mensagens só o servidor grava.
- **Já existe a prova forte:** a DIGITAL do dono (passkey), conferida pelo servidor, que vale 5 minutos — exigida hoje só nas 5 ações que
  mexem na loja (preço, cupom, publicar, dinheiro, apagar). Existem também a entrada por passkey, o Google Authenticator e a lista de aparelhos.
- **Onde a segurança acaba:** (a) passada a porta, a informação se perde — o PC atende todo pedido como "o dono" e a memória nem recebe o
  `de`; (b) há um nível só: a conta logada = dono para TUDO que é conversa — ensinar ("aprende:", "fato:"), aprovar lição, aposentar uma
  resposta reclamando, mandar trabalho às sessões — nada disso pede a digital; quem estiver com o celular aberto na mão é o dono;
  (c) não existe identidade de cliente (o padrão é dono); (d) a sessão (`de: sessao`) parece ser atendida como dono — não conferido.
