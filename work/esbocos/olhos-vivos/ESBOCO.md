# OS OLHOS VIVOS — a parte do app (pacote "juntar o Argus + os olhos vivos", dono 15/12 01:37 "isso, faz um pacote inteiro")

O que o dono viu (print 15/12 01:34, a câmera ampliada do Retratos): uma FOTO parada; a caixa amarela fora do lugar; o aviso por cima.

O lado do PC (feito, work/stella): cada olho tem o aparelho dele, filmado, com o olho-cursor; a conferência acontece nele e o olho fica
parado no defeito; a zona vai medida em cada foto (`zona` = a da foto de agora, `zona_aprovado` = a do retrato). O PC conta em
stellaMaquinas/pc `olhos` quem está com o aparelho aberto ({OLHO: {faz}}, o formato da regra de sempre).

O que muda no app (mudanca.patch, sobre a v717 90fd48d20; só src/89a-sala-argus.js e src/89b-sala-argus-vivo.js):
1. saVsGarante: o olho em S.olhosPC também pede o vídeo (antes só quem conferia na rodada ou a câmera ampliada).
2. olhoCartao, estado "no PC": com o vídeo chegando, a câmera mostra o vídeo e tocar abre a câmera ampliada; sem ele, a frase de hoje.
3. renderArgCam: fora da rodada, o cabeçalho diz o que o olho faz no aparelho (não "livre" com o vídeo trabalhando).
4. renderArgFotos: cada foto com a SUA zona (agora × aprovado; no "comparar arrastando", a do retrato dentro da metade dele).
Nada de desenho novo: são os aprovados de 01/12 (a zona no lugar exato), 08/12 (o olho e o ponteiro) e 14/12 (as câmeras em vídeo).
Teste: na mesa, no celular do dono — "Argus, confere a tela de ajustes" → abrir a câmera do Retratos: vídeo, o olho parado na diferença.

## PARTE 2 (dono 15/12 02:25–02:35, "Gostei de todos" · "Sim") — mudanca-2.patch, sobre a v718 (e4d6c3810)
1. O DEDO DE VERDADE (tvDedo, teste-ao-vivo.js): o olho tocava só com o clique; o que abre ao SOLTAR o dedo (as dobras de Ajustes, que também
   se arrastam) não sabia que foi tocado ("toquei no botão de atualização e nada aconteceu"). Agora: encostar → soltar → clique, no mesmo
   ponto. Provado aqui com o aparelho de um olho na cópia montada: a dobra "Atualização" abre.
2. OS NOMES QUE SE VEEM (SA_NOMES, um lugar só): Traço (ESBOCO) · Obra (APP) · Vitrine (SITE) · Cofre (NUVEM) · Oficina (PC) · Retratos ·
   Arauto (o 7º, o olho que conversa) · Atalho (AJUDANTE). O cursor mostra só o nome (sai o "Claude ·"); a faixa diz "<NOME> TESTANDO";
   o chat chama pelos dois nomes; as cadeiras da reunião leem a mesma lista (saiu a lista repetida). O nome de dentro não muda.

## PARTE 3 (15/12 02:43, o print: "Retratos aperta ajustes e depois en atualização" ficou sem resposta) — mudanca-3.patch, sobre a v719
Com a mesa aberta (o Traço a abriu às 02:26 para ver a tela do dono), TODA mensagem com nome de sessão ia à mesa — e o Retratos não estava
nela: ninguém recebia. Agora (chat-unico.js chatEnvia): quem está na sala recebe ao vivo; quem não está recebe o pedido no PC, como com a
mesa fechada. Por dentro (work/stella, já no main): a resposta de uma sessão no chat leva só a parte "PARA O DONO" (vigia.para_o_dono).
