# Gerenciar grupo sem "›" (ESBOCO 29/11, ponto 2b) — esperando o dono
Esboço: `esboco.jpg` (Hoje v641 × Proposta, escuro e claro, celular 407 × 832). Mudança: `mudanca.patch` (motor do Argus, base em `base.txt`).
Aprovados incluídos: 86 v2 (linha), 83 + "sim, saem" de 24/11 02:28 (frase embaixo do título sai), regra 16, sinal × destino (25/11 10:07).
Comparador (Hoje × Proposta, os dois temas iguais): SAI "Inventário, estúdio e compras" e "Gerenciar grupo ›" · ENTRA "Gerenciar grupo". Nada mais muda. Tocar abre a mesma janela "Grupo" (testado).
Como fazer (regra 12): em `src/99c-navegacao-s435.js` o botão `.nvGer` escreve "Gerenciar grupo" sem a seta, e o título do índice do grupo sai sem `.crumb`; apagar o `var fr` que só servia à frase. A regra "janela não leva ›" já é conferida pelo Argus (sinal × destino); prova: nenhum botão que abre janela termina em "›".
