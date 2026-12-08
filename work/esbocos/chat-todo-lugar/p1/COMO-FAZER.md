# CHAT ÚNICO · PARTE 1 — o montável (ESBOCO 08/12) · base: app/atualiza-ao-vivo (base.txt) · `git apply mudanca.patch`
Aprovados que entram: o chat único (08/12, itens 1–4 do ESBOCO.md) + as sessões no chat (08/12, "sim"), só a regra do nome.
Fica para as próximas partes: P2 a resposta de onde o robô está (o topo/o escritório/o ponteiro) · P3 vários chamados + a
notificação do celular · P4 a sessão fora da mesa = pedido ao olho–PC.

## O que muda (jeito natural, um lugar só — regra 12)
- NOVO src/nucleo/chat-unico.js (a família "a conversa"): UMA conversa (#chatUnico) criada no render de todas as telas; com quem se
  fala pelo NOME no começo (chatPara): robô → o pedido de conversa da Stella (chatRobo/chatPede, o caminho de sempre, movido do 89c);
  sessão → a sala, com a mesa aberta (o envio que era do tvConversa); a mesa fechada → o Argus diz que a sessão só ouve com a mesa aberta
  (até a P4); sem nome → quem estava falando (CLAUDE.md 1d); ninguém → o Argus. As mensagens: S.chat (robôs, no aparelho) + TV_MSG
  (a sala) pela hora. A conversa velha (S.saConv + S.msConv) vira S.chat uma vez e as duas chaves saem.
- src/nucleo/conversa.js: sempre presa embaixo — saem o botão redondo, a bolinha e a "doca" ("na janela de conversas eu já falo").
- SAEM as três: saConversa/saEnvia/rbFala/saPede e msConversa (89c — fica só o BALÃO da Mesa, que a P2 usa); tvConversa/TV_CV/
  tvAbreConversa/tvLista (teste-ao-vivo.js); a doca do reuPip (97); os paddings próprios de #v-reuniao/#v-argus; o azul #saConversa
  e html[data-view=mesa] #msConversa (as mesmas cores em todo lugar).
- style.css: aberta = a janela vai até o pé com a caixa DENTRO dela (uma peça só — some a faixa da tela de trás entre as duas).
- conversa.js desenha só o que mudou (a lista e a última fala): a tela parada não muda (a prova "tela parada" do run.py pegou).
- 8 arquivos, sai mais do que entra (ver o --stat do patch).

## Testado (simulador, 390×844, escuro, letra 1×) — fotos-simulador.png
- #chatUnico existe UMA vez e está à vista em Início, Vender, Peças, Sala do Argus, Mesa da Stella, Reunião e Ajustes; a tela reserva
  o lugar (padding 158 px); a barra fica acima da barra de baixo; nenhum erro de JS.
- "APP, olha a tela" com a mesa fechada → o Argus responde que a APP só ouve com a mesa aberta. "Argus, bom dia" sem nuvem → a fala de
  erro de sempre. A janela aberta: as duas conversas na lista, a caixa dentro da janela.
- tests/run.py: 404 ok, 1 FALHA — "Modo loja se atualiza sozinho" (Failed to fetch: a cópia do site vem da internet, bloqueada
  no ambiente da ESBOCO; nada a ver com a conversa) — rodar no PC para confirmar.
## NÃO testado
- No celular do dono (regra 18b — vai na mesa). A sala de verdade (sessões respondendo) e a ponte do PC respondendo o Argus.
## Conhecido (vai na P2, aprovado item 5)
- Fechada, a resposta aparece logo acima da caixa (como hoje no escritório e na Mesa) e pode cobrir o fim da tela por alguns
  segundos; a P2 leva a resposta para o topo (como a notificação do WhatsApp) quando o robô não está na tela.
