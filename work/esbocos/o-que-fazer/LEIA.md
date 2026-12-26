# O que fazer com a fala, dito na 1ª leitura (em todos os robôs)

Dono, 26/12, 00:37: "muito melhor esse ajuste que você propos, MAS, vocÊ PRECISA se certificar de que vai tirar o codigo que vai ficar "morto"… TRABALHE com o que já existe, e não crie funções repetidas ou
duplicadas, e atualize o circuito da stella. / Quero que TODOS os robôs tenham essa idéia não apenas a Elia". O desenho está no circuito (quadros INTELECTO, FONTE e MEMÓRIA) e em `work/stella/memoria/LEIA.md` §9.47;
aqui ficam as medidas.

## O defeito
O Intelecto entendia certo, e a ação se perdia depois: "Pode fazer, aprovado" → "Combinado, vou em frente", e nada era feito; "ou seja, é assim?" → "Correto, senhor", sem ninguém ter visto. As duas são a mesma coisa:
uma frase pronta no lugar do que ele pediu.

## O conserto
1. **A leitura diz o que fazer** (`situacao/06`): uma ferramenta de quem responde · conversar · outra coisa (sobe). Ela copia as palavras da lista antes de dizer o nome (`a_linha`).
2. **Um lugar cumpre** (`aprende.resolve_de`), e a ferramenta roda antes de qualquer fala.
3. **A montagem só fala, e só confirma o que está na mesa** (`montar-frase/12`). O que a receita ou a ferramenta trouxe não responde à pergunta: sobe.

## Como se mede
`prova.py` roda, no PC, os programas da escola e a conferência da conversa com o código e as aulas de `novo/` só dentro daquele processo: a conversa de verdade e a memória não mudam. Pedido na caixa do PC
(`acao: estuda`), e o resultado em `Stella/central/resultados`.
