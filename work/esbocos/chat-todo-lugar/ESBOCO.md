# UM CHAT SÓ, EM TODO LUGAR (dono 08/12) — esboço em vídeo: esboco_chat.mp4 (58 s, legendado)
Pedido: "me faz um esboço de como ficaria tudo isso? e como fazer o chat não atrapalhar os outros botões?"
Os 2 problemas (dono): existem dois chats (Stella e Reunião) · fora da Reunião e da Stella não dá para escrever a nenhum robô.
HOJE (v667, base 0236a38f9): fotos em esboco_chat.jpg (fotos_hoje.py) — a primeira proposta (rosto no topo) foi superada pela conversa abaixo.

## O que o dono decidiu na conversa de 08/12 (o vídeo mostra isto)
1. UM chat só — o componente que já existe (conversa.js), as mesmas cores em todo lugar (sai o azul próprio da Stella:
   style.css html[data-view=mesa] #msConversa{--accent-fg:#5cc8ff}); saem as três instâncias (tvConversa, msConversa, saConversa).
2. Fechado: a BARRA presa embaixo em TODAS as telas; a tela reserva o lugar dela (nunca cobre um botão). Sai o botão redondo e a cara no topo
   ("na janela de conversas eu já falo com o robô").
3. Aberto: a janela "Conversas" com a caixa DENTRO dela (uma peça só) — conserta o fundo que aparecia entre a janela e a caixa (defeito de hoje).
4. Você embaixo: escrevendo ou falando (segurar o microfone: o que diz aparece na própria barra).
5. O robô fala DE ONDE ELE ESTÁ (uma regra só): fora da tela → no topo, como a notificação do WhatsApp (com a foto e o nome);
   na tela (a câmera dele no escritório) → do lugar dele; com o ponteiro trabalhando → do ponteiro. Janela aberta → entra direto na conversa.
6. Chamou vários ("Titan e Semp, …") → cada um responde a sua parte. Discordaram → consultam o dono.
7. O ponteiro do robô: só o nome escrito ("Argus"); você vê ele ir e tocar antes de ele dizer "conferido".
8. App em segundo plano → a notificação do celular; tocar abre a conversa.
9. Uma mesa só: a Reunião vira o ESCRITÓRIO do Argus (a mesa de trabalho dele, com os olhos) — no vídeo, a tela Reunião faz esse papel.
Arquivos: video_chat.py + chat_unico.js/.css (desenho por cima do app real). Montável (mudanca.patch) na vez da mesa nova na Fila.

## APROVADO 08/12 ("sim") — AS SESSÕES NO CHAT ÚNICO ( junta o chat único com as sessões potenciadas)
Dono 08/12: "vocês serem parte do Argus e eu simplesmente controlo tudo no app". Hoje uma sessão só ouve o app com a MESA aberta
(mesa.py escuta). Proposta — uma regra só, pelo nome no começo da mensagem:
- "Titan, …" (um robô) → o robô, como hoje (stellaPedidos → a ponte do PC).
- "APP, …" / "Esboço, …" (uma sessão) → o olho daquela sessão: (a) a sessão está na mesa → ela responde AO VIVO (como hoje);
  (b) não está → o Argus vira a mensagem num PEDIDO ao olho–PC daquela sessão (status.py pede-pc, o Claude Code do plano no PC) e o
  resumo volta NO CHAT ("APP · pronto: …"). O que ele mexer em código fica no ramo pc/<papel>/<id> — só entra no projeto quando a
  sessão (na nuvem) confere e junta, como manda a regra 1b; o chat mostra "esperando a APP conferir".
- Sem nome → o Argus (ele responde ou pergunta "é para quem?").
- PC desligado → o chat diz "o PC está desligado: a mensagem fica com a APP" e ela lê quando você a chamar.
As partes do montável (mudanca.patch, cada uma com as fotos no celular do dono na mesa — regra 18b): P1 o chat único (uma conversa
para todas as telas, presa embaixo com o lugar reservado; saem as três e o azul) + a regra do nome · P2 a resposta de onde o robô
está (topo · escritório · ponteiro) · P3 vários chamados + a notificação do celular · P4 a sessão fora da mesa = pedido ao PC.

## O MONTÁVEL (ESBOCO 08/12) — mudanca.patch (as 4 partes juntas, base-montavel.txt = app/atualiza-ao-vivo) · p1/ … p4/ (cada parte e o seu patch)
Na mesa: work/esbocos/mesa-lista.json "chat-unico" (o esbocos_mesa.py monta o app de hoje + o patch: conferido, entra).
- P1 (p1/COMO-FAZER.md): uma conversa (#chatUnico, src/nucleo/chat-unico.js) presa embaixo em todas as telas; a regra do nome; saem as três
  conversas, o botão redondo e o azul; a janela aberta com a caixa dentro. + a medida do pé (88: chaoMede) não se engana com a abertura do app.
- P2: a resposta de onde quem fala está — a Mesa (o balão do robô) · a Reunião (a câmera da sessão) · o ponteiro (#cvPerto ao lado dele) ·
  fora da tela = o aviso do topo do app (lfAvisoTopo, agora com a foto e empilhando); janela aberta = direto na conversa.
- P3: vários chamados ("Titan e Semp, …", "APP, Esboço, …": a sua mensagem uma vez, cada um responde); app no fundo = o aviso do sistema
  (avisoSistema, um lugar só com o dos pedidos do site — navegador e PC). NO CELULAR (APK) com o app fechado: o push da nuvem (recado à NUVEM).
- P4: a sessão fora da mesa — a mensagem vai ao Argus (o mesmo pedido de conversa: nenhuma regra nova) e a ponte do PC abre o olho–PC de
  cada sessão (central/ponte_stella.conversa → trabalho.pede_local; fecha_pendentes responde quando todas terminam). No chat: "pensando…" →
  "Recebi pelo PC, senhor: estou trabalhando nisso" → o resumo de cada uma (+ "mudou N arquivos — esperando a APP conferir"). PC desligado =
  diz e segue esperando (até 75 min); fechar o app não perde (a fala guarda o pedido e volta a olhar). prova_chat_pc 18/18.
Simulador (filtro): as 4 partes testadas no Chromium (390×844, escuro); tests/run.py no fim. A PROVA DE VERDADE é no celular do dono, na mesa (18b).
