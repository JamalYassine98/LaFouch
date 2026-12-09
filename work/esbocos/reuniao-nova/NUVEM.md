# Reunião nova (Fila 144) — PROPOSTA para a NUVEM (a ESBOCO não mexe em firestore.rules nem em tools/regras-teste.py)
1. A ordem nova `chama` NÃO precisa de campo novo: `{n, criada, faz:'chama', tela, nome}` = 5 campos; a regra de hoje
   (salas/{c}/ordens/{SESSÃO}-nnnn: `faz` texto ≤ 20, até 7 campos) já aceita. O app corta tela e nome em 40 letras.
   Proposta (opcional, a NUVEM decide): limitar na regra `tela` e `nome` a texto ≤ 80, como `texto` ≤ 500.
2. Saem do app (quando a APP implementar): a leitura de salas/{c}/aqui/{SESSÃO} (+ a foto aqui/{SESSÃO}.jpg no Storage) e o vídeo
   (videoPede/videoResp). Depois disso, a NUVEM pode tirar essas portas da regra do teste (com o backup da regra 8).
3. Nada muda na porta salaEntra nem nas mensagens.
4. (09/12, respostas B e D) NADA muda na nuvem: `foto` continua subindo em salas/{c}/fotos/{ordem}.jpg (JPEG < 400 KB, a regra de hoje);
   as ordens novas `ponto`, `desfaz`, `refaz` e o campo `aparelho` (foto {aparelho:true}) cabem na regra das ordens (faz ≤ 20, até 7
   campos); as respostas não ganham campo. O desfaz chega à nuvem de teste como uma sincronização comum (uma mudança nova).
5. (09/12, a ordem `diagnostico` — o gravador de bordo, partes 2 e 4) **PRECISA da NUVEM**: a resposta ganha UM campo, `diagnostico`
   (texto: o pacote do gravador em JSON, ≤ 30.000 letras — o mesmo texto do `registro` de relatorios/). Na regra de
   salas/{c}/respostas/{n} (firestore.teste.rules ~l. 370): `hasOnly([... 'ms', 'diagnostico'])` e
   `(!('diagnostico' in request.resource.data) || (request.resource.data.diagnostico is string && request.resource.data.diagnostico.size() <= 30000))`.
   Sem isso, a resposta da ordem é recusada pela regra (a sessão fica "sem resposta"). Leitura: a de hoje (cada sessão lê só as suas).
   A ordem em si cabe (`faz` ≤ 20, sem campo novo). Nada muda em relatorios/ (o erro grave já ia; agora vai LIMPO — mensagem e pilha
   sem dado de cliente, número, e-mail nem texto entre aspas; o endereço sem o nome do documento).
