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
6. (09/12, Fila 145 — a OBRA, a câmera de quem implementa) **PRECISA da NUVEM e do PC**: o app lê o andamento em stellaMaquinas/pc →
   `olhos.<SESSÃO>` (o mapa que o escritório já lê para "no PC": `faz`) com 5 campos novos: `tela` (o id da tela do app, [a-z0-9] ≤ 20,
   ex. "ajustes"), `nome` (o título, ≤ 40), `passo` e `de` (inteiros 0–99) e `estado` ('construindo' | 'testando' | 'pronto').
   NUVEM: a regra de stellaMaquinas/pc aceitar esses campos dentro de cada olho (hoje a saúde tem ≤ 8 chaves; `olhos` precisa caber).
   PC (ESBOCO/PC, work/stella/central): o olho–PC anota o andamento no resultado do pedido (docs/status/pc/resultados/<id>.json:
   `andamento: {tela, nome, passo, de, estado}` — cada parte do esboço aprovado = um passo; publicou no Teste = 'testando'; o teste na
   mesa passou = 'pronto') e a ponte (ponte_stella.py, conta_maquina) o leva a `olhos.<SESSÃO>`; 'pronto' fica até o dono entrar (Ir ›)
   ou 10 min. Sem isso a câmera continua "APP · no PC" (o de hoje) — nada quebra.
   Limite conhecido: o app lê stellaMaquinas/pc só com o escritório do Argus aberto (a cada 30 s) — o "Senhor, venha ver" da obra
   chega quando ele abre; fora dali, a conversa do olho–PC já avisa que terminou.
