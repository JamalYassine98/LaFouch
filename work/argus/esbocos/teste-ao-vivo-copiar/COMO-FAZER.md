# Teste ao vivo · conserto do "abre e fecha" + "Copiar para o Claude" (ESBOCO 03/12 21:45, pedido do dono 21:43–21:45)
Base: 6d6dcff29 (a v645 da APP). Montável: mudanca.patch (3 arquivos). Esboço: esboco_copiar_para_o_claude.jpg.

## 1. Conserto POR DENTRO (não muda tela; regra 6b): a janela abria e fechava no mesmo toque
- CAUSA: as linhas de Ajustes abrem no `pointerup` (por causa do arrastar para reordenar); depois do pointerup o celular manda o
  "clique" de compatibilidade NO MESMO LUGAR, já em cima do fundo da janela recém-aberta; o fundo tinha `bk.onclick = api.fecha`.
- JEITO NATURAL, num lugar só (src/97-janela.js, toda janela): "tocar fora" = um toque que COMEÇA no fundo (pointerdown no fundo) e
  termina nele. O clique que nasceu de um toque que começou na linha não fecha mais.
- Prova no Argus (a fazer pela APP): tocar (toque de verdade, não ACT) na linha "Testar com o Claude" → a janela continua aberta
  depois de 1 s e 3 s; tocar no fundo depois → fecha. Conferido no simulador: aberta em 0,3 · 1,2 · 3 s (antes: fechava antes de 1,2 s).

## 2. Ícone de COPIAR (TELA — precisa do "aprovado"; dono 03/12 21:46 "proponho um ícone de copiar")
- Na janela do código (estado "esperando"), AO LADO do número — o NÚMERO fica no eixo da janela (L1: grade 1fr·auto·1fr, o ícone na 3ª coluna, não empurra o número; conferido 407/360/320: centros iguais) e centro com centro com o ícone (L2; 8 px): botão redondo de 44 px com o ícone de
  copiar (dois quadrados, traço 1,6, a família dos ícones), cor de ação; aria-label "Copiar para o Claude". O "Novo código" fica embaixo.
- Copia a MENSAGEM pronta: "Claude, entra no Teste ao vivo do LaFouch Teste (v644) com o código 872152 — vale até 22:42."
- Aviso: "Copiado: cole para o Claude" (verde; o "Novo código" ganha 16 px a mais em cima — 32 px até ele, L3 — para o aviso não encostar no "Vale por": folga 13 px, dono 03/12 21:58; o aviso curto padrão, no lugar aprovado no esboço 38; cabe numa linha em 407/360/320 — L4). Sem a área de transferência nova (WebView antigo) usa o jeito
  antigo (textarea + copy); se nem isso der: "Não deu para copiar: anote o número" (vermelho).
