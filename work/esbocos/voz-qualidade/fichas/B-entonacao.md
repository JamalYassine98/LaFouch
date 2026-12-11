# MATÉRIA B · A ENTONAÇÃO (1º ouvido: julgar pergunta/exclamação e o jeito de falar do robô · 2º: o que a pessoa quer, o SENTIMENTO, e
# CHAMADO × CITAÇÃO). Leia antes `LEIA.md`. Estado: NÃO iniciada — espera a matéria A provar o método das sessões curtas.

## As palavras do dono
- 07/12: "a entonação = O QUE a pessoa quer (pergunta, exclamação, ânimo)".
- 11/12: "esse segundo ouvido precisa de mais detalhes na entonação, assim o sistema consegue identificar o 'sentimento' da pessoa, isso vai
  ser importante para os atendimentos ao público". Lista que ele aprovou ("Muito boa"): com pressa · irritada · insegura/confusa ·
  contente · calma — sempre com certeza ou "dúvida".
- 11/12: "eu quero poder interagir de forma livre… o Argus saber quando realmente estou chamando ele? E quando estou citando o nome dele
  mas falando com outra pessoa?"; "eu chamo um robô e fico falando com ele, se eu chamar outro robô, aí ele troca… se eu chamar vários
  robôs ao mesmo tempo, eles me escutam… similar ao 'acordar' de vocês".

## O que já existe
A MEDIDA da melodia na régua em uso: `work/stella/ferramentas/voz/verdade/espelho_fala.py` `melodia()` (sobe no fim, cai, tamanho, em semitons)
e o desenho da pergunta e da afirmação em cada espelho (`verdade/espelho_es*.json`); `regua/confere.py` cobra a pergunta da voz gerada;
`regua/estudo.py` dá o tom de cada palavra. Desde 11/12 a função de entender gente (`ouvido/entende.py`) devolve essa mesma medida
(`entonacao`); o julgamento (`pergunta`, `sentimento`) sai "ainda não aprendeu". Aviso dos números: nos paraguaios reais a pergunta e a
afirmação quase se igualam (sobem 1,6 × 2,0 semitons) — a melodia do fim, sozinha, não separa pergunta em gente.
A escola da entonação em `../ESBOCO.md` (o gabarito por pedaço em `../gabarito_entonacao.json`, com o campo do ouvido do dono; os estudos
`estuda_gabarito.py`, `estudo_ouvidos_base.py`, `estudo_dois_ouvidos.py`): julgar um pedaço SOZINHO ~58–80%; COMPARAR versões 80–86%;
a exclamação só 11%. A matéria 7 (o jeito de falar: velocidade, energia, tamanho da melodia, pausas, calor/firmeza).
Aviso que o 1º ouvido deixa: o "chamado × citação" não pode nascer apoiado só no tom — começa pela forma da frase, pelo fio da conversa e
por quem fala; o tom entra quando passar na trava T1.

## PASSO 1 (quando for iniciada) — o gabarito de CHAMADO × CITAÇÃO em texto
Frases em português e espanhol com o nome de um robô, marcadas "chamado" / "citação" / "dúvida", em situações de loja e de casa — o
gabarito nasce de exemplos (pedir ao dono 10 frases dele de cada tipo para ancorar), não de regra escrita.

## MEDIDAS
(nenhuma desta frente ainda)
