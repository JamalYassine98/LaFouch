# UM CHAT SÓ, EM TODO LUGAR (dono 08/12) — esboço desenhado (esboco_chat.jpg)
Pedido: "me faz um esboço de como ficaria tudo isso? e como fazer o chat não atrapalhar os outros botões?"
Os 2 problemas (dono): existem dois chats (Stella e Reunião) · fora da Reunião e da Stella não dá para escrever a nenhum robô.

HOJE (v667, base 0236a38f9): Peças/Vender sem conversa · Reunião "Fale com o Claude" · Stella "Fale com a Stella…" (outro chat).
PROPOSTA (desenho por cima do app real, com as classes reais da conversa — .cvz/.tvPainel):
1. Telas de trabalho: o ROSTO do último robô que falou mora NO TOPO, no lado oposto ao sino, mesmo tamanho (44 px).
   O topo é espaço reservado: não cobre nenhum botão. Sai o botão redondo de baixo (tvBola), que cobria a lista.
   Resposta nova: bolinha verde no rosto + aviso que desce do topo (como notificação) e some sozinho; tocar abre.
2. Tocar no rosto: a janela de baixo "Conversas" — UMA conversa com todos (robôs e sessões); fichas Todos · Stella · Argus ·
   Semp · Titan · Elia · Lulinet · Laulinet · Sessões. Ficha de um robô = o escritório particular dele (a mesma conversa, filtrada).
   A caixa: "Chame pelo nome…" (quem é chamado responde; a regra de 07/12 00:53 da mesa).
3. Segurar o rosto: fala por voz, diz o nome, solta para enviar — sem tocar em nada da tela.
   AJUSTE do dono 08/12: o que ele fala aparece EMBAIXO, no lugar da caixa do chat ("Ouvindo…" → "Você · enviado");
   EM CIMA, descendo do topo, só o que o robô responde — um lugar para cada um, para não confundir.
5–6. Reunião e Stella: a caixa presa continua (já reserva o lugar dela embaixo), mas é a MESMA conversa; o rosto do topo não repete.
Montável (mudanca.patch) quando chegar a vez da mesa nova na Fila (ordem grande: depois da voz e do cérebro).
Fotos: fotos_hoje.py (serve a base na 8891) e fotos_prop.py.

## VÍDEO (dono 08/12: "me dá um vídeo… tecnicamente deveria ser um ÚNICO chat, mesmas cores, mesmo tudo, sem chat duplicado")
esboco_chat.mp4 (47 s, legendado) — video_chat.py + chat_unico.js/.css, por cima do app real (base 0236a38f9).
- UM componente e UMA conversa (#pxChat) para o app inteiro: as mesmas mensagens atravessam Peças → Vender → Reunião → Stella.
- Saem as três de hoje: tvConversa ("Fale com o Claude"), msConversa ("Fale com a Stella…"), saConversa ("Fale com o Argus…").
- Mesmas cores: sai o azul próprio da Stella (style.css: html[data-view=mesa] #msConversa{--accent-fg:#5cc8ff}); o rosa de ação em tudo.
- Fechada: o rosto no topo (telas de trabalho) · presa embaixo (Reunião, Stella) — o MESMO chat, só o lugar de descanso muda.
- Você embaixo (escrevendo ou falando: a própria caixa do chat, o microfone aceso); o robô em cima (o aviso desce e some).
