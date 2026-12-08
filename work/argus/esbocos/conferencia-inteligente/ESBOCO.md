# CONFERÊNCIA INTELIGENTE DO ARGUS (ESBOCO 06/12 20:2x — dono 20:12–20:16: "assim não precisa dar conferência completa toda vez")
Hoje: todo selo exige a COMPLETA (a da v655 levou 246 min). O A4 aprovado em 02/12 já previa isto e ficou faltando
(motor/escolha.py: "Falta: as telas cujo CÓDIGO o commit mexeu, pela cobertura de cada tela").

## Prova de conceito (feita, mapa_poc.py sobre a v655 do ramo da APP, mapa_poc_v655.json)
O Chrome diz, LINHA por linha, o código que rodou em cada tela (e as regras de CSS usadas). Em 5 telas (Início, Peças, Ajustes,
Câmbio, Clientes): ~8.100 linhas de código rodam; ~4.200 rodam em TODAS (o núcleo) e cada tela tem as suas (Início 513 linhas só
dela, Ajustes 347, Câmbio 266, Clientes 189, Peças 30). Mexeu no núcleo = todas as telas; mexeu numa tela = só ela. Funciona.

## Como fica (em 4 partes; cada uma com prova e o ok do dono)
1. O MAPA: na completa, o Argus grava por tela as linhas de src/ que rodaram e as regras do style.css usadas (dados/mapa_telas_app.json,
   com o commit). Só grava; não muda selo nenhum.
2. **[FEITA 08/12 — motor/escolha.py pelo_pedido; porta.py rapida --pedido <item> | --telas "A, B"; prova_escolha_pedido 13/13. O item da Fila diz as telas na linha "Telas: A, B".]** A ESCOLHA (ajuste do dono 20:21: "ele já não tem a minha solicitação de onde mexer?"): as telas vêm do PEDIDO — o item da Fila
   que a implementadora está fazendo diz as telas do esboço aprovado (a linha do mapa, o mudanca.patch, as fotos do esboço). O MAPA só
   CONFERE o pedido: as linhas que o commit mexeu precisam cair nas telas pedidas; caiu linha fora delas (código que outras telas
   usam) = essas telas entram também e o Argus avisa "mexeu além do pedido: <telas>". Sempre junto: abertura, Início e navegação.
   Volta COMPLETA sozinha quando: não há selo completo antes · o item não diz as telas · arquivo novo ou fora do mapa ·
   build.js/index.html/sw.js de verdade (não só o número da versão) · as telas somam quase todas.
3. **[FEITA 08/12 — porta.py inteligente --pedido <item>; selo.py: o selo "inteligente" só sobre o ÚLTIMO SELO COMPLETO (selos/app-completo.json), o publicar diz qual; a inteligente não grava o mapa nem roda o passeio e o Android (do app inteiro); prova_selo_inteligente 13/13 com o mapa REAL de 3 telas. Falta a prova de ponta a ponta no PC: uma completa (o chão) e depois uma inteligente com um defeito plantado.]** O SELO INTELIGENTE: a rodada escolhida passa em TUDO que a completa faz nessas telas (autoprova, versão, tests/run.py, comparador,
   toques, medidor) → selo "inteligente sobre <commit do selo completo>". O selo.py aceita; publicar segue igual (regras 20/21).
   PROVA antes: defeito plantado numa tela → a inteligente escolhe essa tela e TRAVA; defeito no núcleo → escolhe todas; CSS de uma
   tela só → só ela.
4. (SAIU — dono 20:21: rodar sozinho à noite atrapalha os outros robôs da Stella no PC.) A completa roda só quando a escolha manda
   (item 2) ou quando o dono pedir (ex.: antes do teste único).
Ganho esperado: mudança de uma tela = minutos, não horas.
