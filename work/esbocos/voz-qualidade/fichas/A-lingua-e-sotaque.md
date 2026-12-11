# MATÉRIA A · A LÍNGUA E O SOTAQUE (serve ao 1º ouvido para JULGAR a voz gerada e ao 2º para ENTENDER quem fala)
Leia antes `LEIA.md` (as regras). Estado: PASSO 1 por fazer.

## As palavras do dono (valem mais que este texto; os números são das falas em work/esbocos/PROPOSTAS-DO-DONO-07-a-10-12.md)
- 593: "a primeira frase em espanhol, com a conversa ainda em português, sai como português… Este limite não deve acontecer, lembre-se a
  laulinet e a lulinet vão ser expostas constantemente a pessoas que falam diferentes idiomas".
- 597: "eu quero que a Stella aprenda a entender diferentes sotaques, como espanhol da espanha, argentina, venezuela, português de
  nordestinos, paulistas e sulistas. Mas esse ouvido tem que treinar a forma que ela ENTENDE as pessoas, e não a voz".
- 443: "se um cliente com um microfone ruim falar com a Luna, ela vai entender perfeitamente".
- 11/12: "os sotaques em um ouvido, ele pega o sotaque para diferenciar entre um 'neutro' e um 'sotaque', um 'portugal' e um 'brasileiro',
  isso no primeiro ouvido. No segundo ouvido ele pegaria isso para ENTENDER o que a pessoa está falando."
- 10/12 15:07 (o que falta do 1º ouvido): o português "falta muito… muita dificuldade no R e no S".

## O que já existe (melhorar isto, não fazer outro)
- `../medir/ouvido_gente.py` — o Whisper small SEM ninguém dizer a língua. Medido: língua certa 120/120 nas vozes dos professores (10/12);
  27/27 nas falas geradas do Argus (11/12, args ["falas"]); 0,21 s por frase na placa (0,58 GB), 6,5 s na CPU de 2 fios. LIMITE: só vozes
  de estúdio e a voz do Argus — nenhuma pessoa de verdade, nenhum microfone ruim, nenhum sotaque de fora.
- `../medir/sotaque_frase.py` — o sotaque da frase inteira (XLS-R): 1º exame 82,7%; faltava acervo de Portugal, do rio da Prata e da Espanha.
- O estudo do "sh" do rio da Prata (sheísmo) e as marcas do sotaque neutro do português na régua.
- Os dados estão no PC do dono: `D:\Stella\escola-voz` (o livro do Common Voice — pessoas reais, microfones reais — e os professores).

## PASSO 1 (o próximo) — a língua desde a 1ª frase, em GENTE DE VERDADE
Pergunta: a mesma peça (ouvido_gente.py, sem dizer a língua) acerta português × espanhol em frases CURTAS de pessoas reais do acervo que
já está no PC (Common Voice), que ela nunca ouviu? Medir: (a) a língua certa por língua, em pelo menos 300 frases de cada, de pessoas
diferentes; (b) a "folga" entre as duas línguas nos acertos e nos erros — para achar o ponto abaixo do qual a resposta certa é "DÚVIDA";
(c) os erros listados (a frase, o que ela ouviu) para ver se são de sotaque, de ruído ou de frase muito curta. Trava T1: só vale com
≥ 99% (contando "dúvida" como não-resposta, e dizendo quantas vezes ela disse "dúvida").
Como: acrescentar ao `ouvido_gente.py` a fonte "o livro do Common Voice" (como já foi feito com "falas"), sem criar outro script.

## MEDIDAS (cada sessão acrescenta aqui, com a data, o id do estudo e o número; nada se apaga)
- 10/12 · estudo-ouvido-gente-1 · professores: língua 120/120.
- 11/12 · estudo-ouvido-falas-1 · falas geradas do Argus: 27/27 (13 es, 14 pt); o espanhol lido como português SOA português (folga 9–11).
- 11/12 · estudo-ouvido-livro-1 · PASSO 1 NA FILA (ainda sem resultado): `ouvido_gente.py livro 300` (commit 54ca343, 300 frases curtas por língua do Common Voice, ≤ 2 por pessoa). Confira `resultados/estudo-ouvido-livro-1.log` na caixa do plantão e escreva aqui o número por língua, as dúvidas e os erros.

## Depois do passo 1 (não começar sem o passo 1 medido)
2. o sotaque de quem fala, com o que o 1º ouvido já sabe · 3. o microfone ruim (ruído por cima das mesmas frases) · 4. o português do 1º
ouvido (o S e o R).
