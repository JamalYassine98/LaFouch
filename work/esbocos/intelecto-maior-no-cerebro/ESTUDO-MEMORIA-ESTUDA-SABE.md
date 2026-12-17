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
