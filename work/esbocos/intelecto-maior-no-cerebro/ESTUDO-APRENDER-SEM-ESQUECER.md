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
