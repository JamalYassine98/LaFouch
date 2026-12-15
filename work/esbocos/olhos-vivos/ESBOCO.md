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
