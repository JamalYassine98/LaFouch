# MATÉRIA A · A LÍNGUA E O SOTAQUE (o mesmo ouvido, dois usos: JULGAR a voz gerada e ENTENDER quem fala)
Leia antes `LEIA.md` (as regras). Estado: PASSO 1 MEDIDO em 11/12 (ver MEDIDAS); o passo 2 é o próximo.

## As palavras do dono (valem mais que este texto; os números são das falas em work/esbocos/PROPOSTAS-DO-DONO-07-a-10-12.md)
- 593: "a primeira frase em espanhol, com a conversa ainda em português, sai como português… Este limite não deve acontecer, lembre-se a
  laulinet e a lulinet vão ser expostas constantemente a pessoas que falam diferentes idiomas".
- 597: "eu quero que a Stella aprenda a entender diferentes sotaques, como espanhol da espanha, argentina, venezuela, português de
  nordestinos, paulistas e sulistas. Mas esse ouvido tem que treinar a forma que ela ENTENDE as pessoas, e não a voz".
- 443: "se um cliente com um microfone ruim falar com a Luna, ela vai entender perfeitamente".
- 11/12: "os sotaques em um ouvido, ele pega o sotaque para diferenciar entre um 'neutro' e um 'sotaque', um 'portugal' e um 'brasileiro',
  isso no primeiro ouvido. No segundo ouvido ele pegaria isso para ENTENDER o que a pessoa está falando."
- 11/12 (noite): UM ouvido só, o original melhorado; o que falta para entender gente: "imagina um argentino: 'Sho creo va shover' = 'Yo creo
  que va llover' (ele tem que entender), e também o sentimento da pessoa, é só isso". O alvo neutro (verdade/) nunca é tocado por ouvir gente.
- 10/12 15:07 (o que falta ao julgar a voz gerada): o português "falta muito… muita dificuldade no R e no S".

## O que já existe (melhorar isto, não fazer outro)
- `../medir/ouvido_gente.py` — o Whisper small SEM ninguém dizer a língua. Medido: língua certa 120/120 nas vozes dos professores (10/12);
  27/27 nas falas geradas do Argus (11/12, args ["falas"]); 0,21 s por frase na placa (0,58 GB), 6,5 s na CPU de 2 fios. LIMITE: só vozes
  de estúdio e a voz do Argus — nenhuma pessoa de verdade, nenhum microfone ruim, nenhum sotaque de fora.
- `../medir/sotaque_frase.py` — o sotaque da frase inteira (XLS-R): 1º exame 82,7%; faltava acervo de Portugal, do rio da Prata e da Espanha.
- O estudo do "sh" do rio da Prata (sheísmo) e as marcas do sotaque neutro do português na régua.
- Os dados estão no PC do dono: `D:\Stella\escola\voz` (até 13/12: escola-voz) (o livro do Common Voice — pessoas reais, microfones reais — e os professores).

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
- 11/12 · estudo-ouvido-livro-1 · PASSO 1 MEDIDO (commit 54ca343; 46 s na placa): 600 PESSOAS de verdade do Common Voice (300 pt + 300 es,
  frases de 2 a 8 palavras, uma por pessoa), sem ninguém dizer a língua. Língua certa: pt 299/300 (99,7%) · es 292/300 (97,3%) · as duas
  591/600 (98,5%). Com a "DÚVIDA" (folga entre as duas línguas abaixo de T = não responde): T=0,5 → 99,2% das respondidas, 1,2% de dúvidas ·
  T=1 → 99,5%, 2,8% · T=1,5 → 99,65%, 4,3% · T=3 → 100%, 9,2%. OS ERROS do espanhol: 6 dos 8 são frases em INGLÊS dentro do acervo
  espanhol ("Why Me?", "My Soul!!", "Hey Now!", "Where is the love?", "Is Justified True Belief Knowledge?", "You are in the jungle…") — o
  gabarito é que está errado nelas; erros de verdade: "capítulo veintiséis." e "lo significas todo." (es) e "Ela nunca confiou em mim!"
  (pt). Entre 7 línguas, o que ela mais confunde é com o inglês (títulos e nomes em inglês dentro da frase). A PASSAR AO DONO: tirar do
  gabarito as frases em inglês? (o gabarito só muda com a palavra dele). Sotaque: quase todo o acervo veio sem o sotaque marcado ("?").

## Depois do passo 1 (não começar sem o passo 1 medido)
2. o sotaque de quem fala, com o que a régua já sabe · 3. o microfone ruim (ruído por cima das mesmas frases) · 4. o português da voz
gerada (o S e o R).
- 11/12 · PASSO 2 (começo) · INVENTÁRIO do acervo (D:\Stella\escola-voz\entonacao, o campo de sotaque é texto livre do Common Voice; pt 7.339 frases, es 11.443): 
  PORTUGUÊS — sem sotaque marcado 6.272 frases (1.385 pessoas) · com sotaque marcado só ~1.067 frases: "Portuguese (Brasil)" 401 frases/105 pessoas · "Portuguese (Portugal)" 65/15
  + Lisboa/Porto/Douro/Alentejo/Minho (~60 frases, ~10 pessoas) · paulista (~190, ~25 pessoas) · nordestino (~90, ~12) · sul/gaúcho/catarinense (~110, ~12) · carioca (~45, ~10) ·
  mineiro (~25, ~8). Portugal inteiro é pouco: ~125 frases, ~25 pessoas.
  ESPANHOL — sem sotaque marcado 4.621 frases (1.092 pessoas) · marcado 6.822: México 2.283/274 pessoas · Andino (Colômbia, Peru, Equador, Venezuela andina) 861/152 · Espanha norte 677/123 ·
  Espanha centro-sul (Madrid) 623/103 · Rio da Prata (Argentina, Uruguai, Paraguai, leste da Bolívia) 581/113 · Caribe (Cuba, Venezuela, P. Rico, Rep. Dominicana, Panamá) 481/87 ·
  Chile 295/53 · Espanha sul (Andaluzia) 285/47 · Canárias 279/65 · América central 276/53 · restos (Catalunha, Valência, Filipinas, EUA…) ~120. Espanha inteira ≈ 1.900 frases/340 pessoas.
  ATENÇÃO: Venezuela e Paraguai NÃO têm marca própria — vêm dentro do "Caribe" e do "Rio da Prata"; Argentina só dentro do Rio da Prata. Marcas misturadas (2+ sotaques) ficam de fora.
- 11/12 · estudo-ouvido-sotaque-1 · NA FILA DO PLANTÃO (não tinha terminado na 1ª conferência): commit 0e3926d, script ouvido_gente.py, args ["sotaque","150"] (até 150 frases por sotaque,
  ≤ 3 por pessoa; imprime o inventário exato, o acerto pt×es por sotaque e os erros). Resultado em D:\Stella\central\resultados\estudo-ouvido-sotaque-1.log — preencher aqui os números quando sair.
