# O ARGUS NA RECEPÇÃO DA MESA (ESBOCO 06/12 22:3x — dono 22:16–22:33: gastar menos tokens; "o trabalho devia ser do Argus")
Problema: cada vez que uma sessão do Claude acorda, ela "relembra" a conversa inteira dela — muitas mensagens pequenas custam caro.
Ideia: o ARGUS (fixo na mesa, já lê tudo, pensa com o cérebro da Stella — grátis) atende primeiro; as sessões só acordam para TRABALHAR.

## O que o Argus passa a fazer na mesa (nenhuma tela nova)
1. RESPONDE O SIMPLES, consultando em vez de inventar (B3): "o que a APP está fazendo?", "em que pé está o vídeo?", "até quando vale a
   mesa?" → ele lê docs/STATUS.md (a Fila, o "fazendo agora" de cada sessão), os recados e a sala. Sem saber: "Não sei, senhor —
   chamo a <SESSÃO>?".
2. A ATA POR SESSÃO: guarda, para cada sessão, o que o dono pediu a ela e o que ficou combinado (curto). Quando a sessão acorda, lê a
   ATA dela em vez de reler a conversa — acorda leve (tools/mesa.py escuta passa a mostrar a ata + o que é novo).
3. A CAMPAINHA: o dono chama "APP, …" e a APP não responde em 45 s → o Argus escreve na mesa "Chamando a APP: <o pedido>"; a sessão
   acordada (com o monitor) toca o Cofre da APP com esse recado (o PC não toca o Cofre sozinho: é a sessão que pode — tools/mesa.py
   dormindo já diz quem). O dono não copia nem cola nada.
4. Ele nunca assume trabalho de sessão (código, esboço, nuvem): só informa, organiza e chama — o jeito do fiscal.

## Em partes (cada uma com prova e teste na mesa)
R1 respostas de status pelo STATUS.md e recados (ferramenta "consulta" do B3) · R2 a ata por sessão (sala: salas/{c}/ata/{SESSÃO},
NUVEM a regra; ou no PC, se o dono preferir) · R3 a campainha pelo Argus + a sessão de plantão que toca o Cofre.
