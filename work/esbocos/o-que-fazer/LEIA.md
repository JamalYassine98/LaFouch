# O que fazer com a fala, dito na 1ª leitura (em todos os robôs)

Dono, 26/12, 00:37: "muito melhor esse ajuste que você propos, MAS, vocÊ PRECISA se certificar de que vai tirar o codigo que vai ficar "morto"… TRABALHE com o que já existe, e não crie funções repetidas ou
duplicadas, e atualize o circuito da stella. / Quero que TODOS os robôs tenham essa idéia não apenas a Elia". O desenho está no circuito (quadros INTELECTO, FONTE e MEMÓRIA) e em `work/stella/memoria/LEIA.md` §9.47;
aqui ficam as medidas.

## O defeito
O Intelecto entendia certo, e a ação se perdia depois: "Pode fazer, aprovado" → "Combinado, vou em frente", e nada era feito; "ou seja, é assim?" → "Correto, senhor", sem ninguém ter visto. As duas são a mesma coisa:
uma frase pronta no lugar do que ele pediu.

## O conserto
1. **A leitura diz o que fazer** (`situacao/06`): uma ferramenta de quem responde · conversar · outra coisa (sobe). Ela copia as palavras da lista antes de dizer o nome (`a_linha`).
2. **Um lugar cumpre** (`aprende.resolve_de`), e a ferramenta roda antes de qualquer fala. O que ele disse tem consequência (`ferramentas.conclui`): só quer saber = nada é apertado; mandou guardar = procurar não basta.
3. **A montagem só fala, e só confirma o que está na mesa** (`montar-frase/12`). O que a receita ou a ferramenta trouxe não responde à pergunta: sobe.

## As medidas (o Intelecto de verdade, no PC, 26/12 02:57–03:50; as mesmas perguntas para o de antes e o novo)
| | antes | agora |
|---|---|---|
| Qual é a situação (80 falas da biblioteca, 14 fichas na mesa) | 37 | 36 |
| Só confirma o que está na mesa (15 + 14 perguntas novas) | 8 + 9 | 12 + 9 |
| Escolher a ferramenta, as da casa (143) | 126 | 124 |
| Escolher a ferramenta, as da Elia (138) | não havia prova | 113 |
| Montar a resposta (40 conversas sorteadas) | 36 | 33 |

- **Montar, 36 → 33:** nas três que mudaram, o de antes prometia ("vou verificar como cancelar") ou não respondia ("sem preocupação, vamos com calma"), e a prova antiga contava como certo. Agora sobe.
- **Ferramentas, 126 → 124:** a primeira prova deu 121; três linhas da lista diziam a mesma coisa com palavras parecidas (o que MUDOU, o que está RODANDO, o que deu certo das OUTRAS VEZES) e ficaram mais claras.
- **Ferramenta errada não vira fala errada:** o que ela traz ainda passa pela montagem; se não responde, sobe.
- **Um segundo a mais na leitura** (1,7 → 2,5 s), e uma leitura a menos: quem fazia a ação era uma segunda pergunta ao Intelecto.
- **Tentado e recusado:** trocar "não" por "falta" em `serve` (melhor nas perguntas da aula, pior nas sorteadas: "falta" virava "falta perguntar").

## Como se mede
`prova.py` roda, no PC, os programas da escola e a conferência da conversa com o código e as aulas de uma pasta `novo/` só dentro daquele processo: a conversa de verdade e a memória não mudam. Pedido na caixa do PC
(`acao: estuda`), e o resultado em `Stella/central/resultados`. A pasta `novo/` só existe enquanto há o que comparar.
