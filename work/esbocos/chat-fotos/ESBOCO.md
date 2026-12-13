# MANDAR FOTOS NO CHAT — esboço (ESBOCO, 13/12/2026 01:4x) — esperando o dono
Pedido: dono 13/12 00:52 ("Os dois, e aproveitando para poder enviar imagens"); 01:36 "Sim" (fazer o esboço).
Base: app/atualiza-ao-vivo a623f3379 (v701). Montável: `mudanca.patch` (conversa.js, chat-unico.js, 10-estoque-detalhe.js, style.css).
Quadro: `1-foto-no-chat.jpg` (Hoje · ícone · foto esperando · enviada · grande). Aprovados incluídos: o chat novo (12/12), o responder arrastando (v701).

## O que muda (e por quê)
1. Ícone de FOTO dentro da caixa, à direita — o lugar do clipe/câmera no WhatsApp (o modelo que o dono escolheu para o chat). Mesmo traço e
   tamanho do ícone de Conversas à esquerda (regra 17: um conjunto de ícones); alvo 44 px (regra 14: linha ≥ 44).
2. Toque → a escolha do PRÓPRIO aparelho (câmera ou galeria). Sem tela nova: o Android já oferece as duas.
3. A foto espera na MESMA faixa da citação, em cima da caixa (miniatura 48 px + "Foto · 412 × 828 · 48 KB" + × para desistir) — um lugar
   só para "o que vai junto" (regra 12c); o texto escrito vira a legenda; com foto, o redondo já é o Enviar.
4. A foto é reduzida no celular (até 1600 px, JPEG 0,82): o print de tela fica com ~50 KB — sobe rápido e cabe na nuvem grátis.
5. No balão: a foto na largura do balão (248 px), com o canto dele; a legenda embaixo e a hora no lugar de sempre.
6. Tocar na foto = a foto grande, o MESMO visor das fotos do estoque (zoomFoto — um visor só no app; agora fica acima de tudo).
7. Junto com responder: dá para arrastar a fala de alguém e mandar a foto para ele (as duas faixas empilhadas).

## O que precisa por trás (não muda tela)
- NUVEM: a regra do Storage para `stellaFotos/<pedido>.jpg` (só o dono cria, só JPEG, ≤ 1,5 MB) e o campo `dados.foto` no stellaPedidos;
  na sala (sessões), `foto` nas mensagens do dono (`salas/<c>/fotos/dono-…jpg`, o mesmo caminho das fotos da sala).
- PC (a ponte): baixar a foto do pedido e entregá-la ao Claude junto com o texto (o Claude lê imagem); o Argus/a sessão respondem vendo-a.
- No aparelho fica só a miniatura (até 480 px), para a conversa guardada não pesar.
Não testado no celular; o seletor de fotos dentro do app Android depende do WebView (Capacitor já o liga) — conferir na mesa.
