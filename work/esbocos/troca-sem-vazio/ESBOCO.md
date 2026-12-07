# Troca de tela sem o "meio vazio" (ESBOCO 06/12 23:44 — dono 23:41 "olha a tela preta", 23:43 "elaborem a solução, podem fazer")
Hoje (v662/v663): toda tela nova entra com um efeito que começa INVISÍVEL (opacity 0 → 1, slideInL/slideInR 0,36 s e lfEntra 0,2 s)
enquanto a tela velha já sumiu — medido quadro a quadro: em toda troca de aba há um quadro com o meio 100% vazio, e a tela nova
aparece a partir do preto (no vídeo da mesa isso vira o "piscar" preto).
Proposta: o MESMO movimento (desliza 30 px / sobe 6 px, a mesma curva e o mesmo tempo), mas a tela nova já entra VISÍVEL — nunca
há quadro vazio. Um lugar só (as 3 keyframes em www/style.css), vale para todas as telas.
Provado numa cópia do app (tools: /tmp/rep/flash.py): trocando Ajustes, Peças e Início, nenhum quadro vazio (antes: 1 vazio por troca).
Fica para conferir: o Início ainda acende os cartões um a um (animInicio) — não fica vazio, mas escurece um instante.
Como fazer (regra 12): tirar `opacity` das keyframes slideInL, slideInR e lfEntra (mudanca.patch); nada mais muda.
