# AS FICHAS DAS MATÉRIAS DO OUVIDO — UM OUVIDO SÓ, o original melhorado (decisão do dono 11/12, noite; o "segundo ouvido" foi excluído)
Uma ficha por MATÉRIA: o ensinamento é um só e serve aos dois usos do mesmo ouvido — julgar a voz gerada e entender gente (dono 11/12:
"por 'ouvido' eu me refiro ao que ele faz"). O alvo neutro (`ferramentas/voz/verdade`) nunca é tocado por ouvir gente. O desenho inteiro está em
`../ESBOCO.md`, seção "MELHORIA DO OUVIDO REAL (10–11/12)". Cada sessão curta lê SÓ a ficha da matéria dela, faz UM passo, escreve o
resultado na própria ficha (seção MEDIDAS) e termina.

## As regras de toda sessão que pegar uma ficha
1. MELHORAR O QUE EXISTE, nunca fazer novo ao lado (dono 11/12: "sempre tem que melhorar o que já existe e nunca fazer novo, a menos que seja
   algo realmente novo"). Os estudos que já existem estão em `../medir/`; procure lá antes de escrever qualquer coisa.
2. Só o ouvido. Não mexer no app, na régua em uso (`work/stella/ferramentas/voz/regua`), no banco de falas, na escada nem na conversa.
3. O ESTUDO RODA NA PLACA DO PC pelo pedido "estuda": um arquivo `D:\Stella\central\pedidos\<id>.json` (no Ubuntu: /mnt/d/Stella/central/pedidos)
   com `{"id": "...", "acao": "estuda", "dados": {"commit": "<commit do main>", "script": "work/stella/escola/voz/estudos/ (e work/obsoletos/voz-estudos-13-12/)<x>.py",
   "args": [...], "quem": "ESBOCO", "porque": "..."}}`. A saída fica em `resultados/<id>.log` e `<id>.json`. Um estudo por vez na placa: deixe
   o pedido na fila e NÃO fique esperando em laço — confira uma vez; se não terminou, escreva na ficha o id que está na fila e termine.
4. TESTES: não rodar o conjunto de provas da Stella (8 minutos, e é só simulação). Conferência rápida = o arquivo compila.
5. NUNCA guardar o áudio de uma pessoa (dono 07/12: "sem gravações"); de gente fica só o aprendido (números). Sem gasto: nada de ElevenLabs
   nem de serviço pago sem o dono dizer o teto (regra 23).
6. O MÉTODO DA ESCOLA, igual para toda matéria: (1) nativos, sem regra escrita → (2) uma pista medida no lugar certo → (3) um controle que
   prova que o ouvido não inventa → (4) prova em quem ele NUNCA ouviu, com "dúvida" quando não tem certeza → (5) o ouvido do dono por
   último. Travas: só vale com ≥ 99% em quem nunca ouviu (T1); o de hoje nunca é apagado (T4); o juiz final é o dono (T5).
7. Ao terminar: commit + push no main SÓ da ficha e do estudo mexido; resposta curta, em português simples: o que mediu, o número, o que
   falta. Dizer o que foi medido de verdade e o que não foi.
