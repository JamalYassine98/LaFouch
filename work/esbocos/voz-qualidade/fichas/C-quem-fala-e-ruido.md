# MATÉRIA C · QUEM ESTÁ FALANDO (o mesmo ouvido, dois usos — julgar: a identidade da voz do robô · entender: reconhecer a PESSOA) — leia antes `LEIA.md`.
# Estado: NÃO iniciada — espera a matéria A provar o método das sessões curtas.

## As palavras do dono
- 07/12: a identidade = QUEM está falando (uma voz nova → "Muito prazer! Com quem tenho a honra de falar?", e depois lembra dela — sem
  guardar gravação); "sem gravações, elas só precisam aprender da forma correta, e atender corretamente".
- 07/12: "por mais que a ferramenta é da Stella, cada robô tem o seu ouvido e a sua voz, como se estivéssemos falando com diferentes
  pessoas" — as pessoas que cada robô conheceu são DELE.
- 11/12: as vozes para estudar "estão no meu computador, mas também você pode usar na sua nuvem, e tem também o elevenlabs" (ElevenLabs só
  com o teto dito por ele na hora).

## O que já existe
A impressão da voz: `../medir/identidade_passo1.py` (ECAPA: a mesma pessoa 0,62 × pessoas diferentes 0,08) e o VoiceEncoder na régua
(`regua/confere.py`, mínimo 0,85 contra a voz aprovada do robô). Nunca foi usado para reconhecer o dono. Não existe "visita" por voz.

## PASSO 1 (quando for iniciada)
Com o acervo que já está no PC: dada a impressão de UMA pessoa (poucos segundos), em frases CURTAS ela é reconhecida entre outras que o
ouvido nunca ouviu? Medir o limite de segundos de fala para acertar e o ponto da "dúvida". Só números; nenhum áudio guardado.

## MEDIDAS
- 11/12 · PASSO 1 NA FILA (ainda sem número): `identidade_passo1.py` melhorado (v2: gente do livro do Common Voice, 300 pessoas por língua,
  cadastro de 1·2·3·5·8·15 s, prova = frase curta inteira e cortada em 2 s, cortes na metade A e prova na B, 1º lugar entre 20 e 100 outras).
  Pedido `estuda-identidade-c1-1211` (commit dc268bef9) na caixa do plantão; ao conferir, o resultado ainda não existia
  (`resultados/estuda-identidade-c1-1211.log`). Quando sair: copiar aqui o menor T com erro ≤ 1% e o ponto da dúvida.
