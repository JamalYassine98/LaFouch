# Sala do Argus no celular · PARTE 2, AO VIVO (montável)

Aprovado: Sala do Argus 03/12 14:17 + câmera/aviso (vídeos `salas-celular/argus_camera_tocando.mp4` e `argus_camera_aviso.mp4`) + caminho da NUVEM (recado 03/12 15:10, ramo `nuvem/argus-vivo`). Base: `base.txt` = o commit da APP com a parte 1 (cf42fa2c5).

## O que entra (jeito natural, regra 12)
1. **Família "ao vivo" num arquivo só**: `src/89b-sala-argus-vivo.js`. Com a sala, a câmera ou as fotos abertas (AO_ABRIR/AO_SAIR das três telas), o app lê **a cada 2 s** `stellaArgus/{app|site|cam}` pelo MESMO caminho da nuvem do app (`nvApi`/`nvToken` do 97-nuvem, com o login do dono) e mostra a frente que está rodando (ou a última). As fotos vêm do Storage do teste (`stellaArgus/{que}/{n}-agora.jpg` e `-aprovado.jpg`), uma vez por versão da rodada. Só no LaFouch Teste (`CANAL_NUVEM_TESTE`).
2. **A sala usa os dados de verdade** (`S.argusRodada`): números, fila, AO VIVO, a foto da tela de cada olho, amarelo = atenção. Sem rodada, ela diz a verdade (`saSemRodada`): só no Teste · entre na nuvem · sem notícia da nuvem · nenhuma conferência agora.
3. **Câmera ampliada**: a foto do olho, a zona tracejada do aviso no lugar exato, "parado · Compras" e o aviso com as fotos Agora · Aprovado.
4. **Fotos do aviso** = tela própria (`argfotos`, "Fotos do aviso", volta para o olho): escolha de dois lados **Uma de cada vez** (tocar troca Agora ↔ Aprovado) | **Comparar arrastando** (a linha que o dedo arrasta). Entra nas mesmas regras da Stella (sem topo e barra, azul).
5. **Conserto dos 9 px** que a APP achou (Roboto do Android: 841 de 832): o quadro do Argus 168 → 156 px. Agora 813 de 832 com a letra do Android.

## Conferido aqui (simulador com a letra do Android, escuro, 1×, 407×832)
Pelo código de verdade, com a nuvem simulada no navegador (mesmo formato REST do Firestore e do Storage): a sala com 8/24 telas, 13 toques, 1 aviso, as fotos nos olhos · a câmera do olho 6 parada com a zona e o aviso · Fotos do aviso uma de cada vez e comparar. Sem erro. Fotos: `foto_a.png` … `foto_d.png`. NÃO testado: o lafouch-teste de verdade (a NUVEM ainda não publicou o `nuvem/argus-vivo`), nem aparelho real.

## Quem escreve a rodada (fora deste montável)
A porta do Argus (PC: plantão com o crachá `stellaPasse`) grava `stellaArgus/{que}` no máximo 1 vez a cada 2 s e sobe `{n}-agora.jpg` de cada olho — é a sessão do Argus (PC). Formato: o do recado da NUVEM de 15:10.

## Fica para depois
O "‹ OLHO 6" com o número (hoje "‹ OLHO": o nome da tela é fixo na lista) · pedir conferência pela Sala (os botões da fila) · conversa e voz.
