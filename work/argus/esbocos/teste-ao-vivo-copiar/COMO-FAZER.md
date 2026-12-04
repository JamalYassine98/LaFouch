# Teste ao vivo · conserto do "abre e fecha" + "Copiar para o Claude" (ESBOCO 03/12 21:45, pedido do dono 21:43–21:45)
Base: 6d6dcff29 (a v645 da APP). Montável: mudanca.patch (3 arquivos). Esboço: esboco_copiar_para_o_claude.jpg.

## 1. Conserto POR DENTRO (não muda tela; regra 6b): a janela abria e fechava no mesmo toque
- CAUSA: as linhas de Ajustes abrem no `pointerup` (por causa do arrastar para reordenar); depois do pointerup o celular manda o
  "clique" de compatibilidade NO MESMO LUGAR, já em cima do fundo da janela recém-aberta; o fundo tinha `bk.onclick = api.fecha`.
- JEITO NATURAL, num lugar só (src/97-janela.js, toda janela): "tocar fora" = um toque que COMEÇA no fundo (pointerdown no fundo) e
  termina nele. O clique que nasceu de um toque que começou na linha não fecha mais.
- Prova no Argus (a fazer pela APP): tocar (toque de verdade, não ACT) na linha "Testar com o Claude" → a janela continua aberta
  depois de 1 s e 3 s; tocar no fundo depois → fecha. Conferido no simulador: aberta em 0,3 · 1,2 · 3 s (antes: fechava antes de 1,2 s).

## 2. Botão novo (TELA — precisa do "aprovado"): "Copiar para o Claude"
- Na janela do código (estado "esperando"): botão principal "Copiar para o Claude" e, logo abaixo (8 px), "Novo código".
- Copia a MENSAGEM pronta: "Claude, entra no Teste ao vivo do LaFouch Teste (v644) com o código 347324 — vale até 22:41."
- Aviso: "Copiado: cole na conversa com o Claude e envie" (verde). Sem a área de transferência nova (WebView antigo) usa o jeito
  antigo (textarea + copy); se nem isso der: "Não deu para copiar: anote o número" (vermelho).
