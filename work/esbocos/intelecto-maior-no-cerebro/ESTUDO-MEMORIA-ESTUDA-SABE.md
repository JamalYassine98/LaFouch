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
