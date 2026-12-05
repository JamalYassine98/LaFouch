# Super patch · parte 1: o MOUSE do Claude + FALE COM O CLAUDE (ESBOCO 04/12 00:2x; dono 04/12 00:07–00:08)
Base: app/atualiza-ao-vivo 02612ec89 (v648). Montável: mudanca-mouse-conversa.patch (src/nucleo/teste-ao-vivo.js + www/style.css).
Esboço: esboco_mouse_e_conversa.jpg (escuro, 407 px). Só no LaFouch Teste, só com a sala do Teste ao vivo ligada.

1. MOUSE (só app): `toca` → o círculo (28 px, cor de ação, etiqueta "Claude"; a etiqueta vai para a esquerda perto da borda) desliza
   até o centro do botão (.46 s, a curva --lux-in), faz a onda e SÓ ENTÃO clica; `rola` → arrasto no meio da tela e rolagem suave.
   "reduzir movimento": sem deslizar nem onda. Some quando a sala termina (tvMuda).
2. FALE COM O CLAUDE: com a sala ligada, a caixa de conversa (campo "Fale com o Claude" + enviar redondo, 44 px) fica sobre a barra
   de baixo (--chao), com os 3 últimos balões acima (dono à direita, Claude à esquerda) e um degradê do fundo para ler sobre a tela.
   Envio → POST salas/{código}/mensagens {de:'dono', texto ≤500, em ISO}; a cada ronda (2 s) o app lê as de:'claude' novas.
   NUVEM (regras do lafouch-teste): salas/{c}/mensagens — criar: o aparelho dono da sala (de:'dono') OU o login da sessão que entrou
   pelo salaEntra (de:'claude'); ler: os dois; texto string ≤ 500; em string; sem update/delete; só com a sala ligada.
   Sessão: work/stella/robos/argus/setor_app/ao_vivo.py ganha `fala(texto)` e `ouve()` (mesmo login curto da sala).
Testado no simulador: toque de verdade pelo condutor (TV_FAZ.toca) com o mouse; balões e caixa; nenhum erro de página.
Não testado: celular real, a regra da NUVEM (ainda não existe), a leitura das mensagens pela nuvem.

# Parte 2 · VOZES — ferramenta da STELLA para todos os robôs, dentro da Central › Máquinas APROVADA (dono 04/12 00:12–00:18)
Montável: o MESMO mudanca.patch. Famílias novas: src/familias/maquinas.js (a Máquinas aprovada em 03/12: retratos com a bolinha, painel
com saúde e pausar, AGORA, ÚLTIMOS ESTUDOS — os dados da FATIA2-MAQUINAS.md) e src/familias/voz.js (a tela Vozes). Esboço:
esboco_voz_central.jpg (com estudos de verdade desta noite).
- Máquinas: "FERRAMENTAS DA STELLA" · Vozes › (ondas) · ROBÔS (os seis, bolinha verde/amarela/cinza) · painel do escolhido · Agora · Últimos estudos.
- Vozes (lugar, "‹ CENTRAL STELLA"): a mesma fila dos seis para escolher o robô · quem ainda não tem voz escolhida mostra o vazio
  ("A voz de X ainda não foi escolhida") · o Argus: PC ligado/desligado · Gerar · Resultado (▶, naturalidade, semelhança, a régua) ·
  Ensinar (Boa | Robótica; palavras; o que ouviu).
- Pedidos de longe pelo caminho aprovado (FATIA2 §5): stella/pedidos com duas ações a mais na lista fechada — voz_gera {robo, frase}
  e voz_ensina {estudo, fala, palavras[], motivo}; o plantão faz e escreve o resultado + um stella/estudos (etiqueta PC).
  NUVEM: as ações novas nas regras + a stellaPasse do PC (já no plano). ESBOCO: o plantão lê os pedidos e escreve estudos. APP: as telas.
Testado no simulador: as duas telas no escuro, sem erro. Não testado: celular real, a central da Stella (os dados ainda não chegam).

# Conserto da conversa (dono 04/12 00:56–01:08: "o chat buga todas as telas", "não consigo retrair", "deixa igual o que planejamos pros robôs")
Montável: mudanca-conversa-conserto.patch sobre a v650 (7a87eece1): src/nucleo/teste-ao-vivo.js + www/style.css (43 linhas).
Esboço: esboco_conversa_conserto.jpg (aberta × recolhida).
- A caixa aprovada dos robôs (03/12 08:40–09:09): ícone de Conversas no começo (janela de baixo com a conversa toda) · a mensagem do
  dono fica acima da caixa até a resposta · a resposta em até 2 linhas com "…" (tocar abre a conversa toda) · enviar redondo ao lado.
- ⌄ recolhe tudo num botão redondo no canto (a bolinha verde avisa resposta nova); a tela abre espaço embaixo enquanto a conversa está aberta.
- O mouse some 1,5 s depois de cada toque.
- Falta do aprovado: o microfone dentro do campo (o WebView do Android não tem ditado próprio; fica para a caixa única dos robôs).

# O CHAT REFEITO do zero (dono 04/12 02:01–02:02: "refazer esse chat, tá muito bugado" · "vamos fazer agora") — SUBSTITUI o conserto anterior
Montável: mudanca-chat-refeito.patch sobre a v652 (d9c1e49d3): src/nucleo/teste-ao-vivo.js + www/style.css. Esboço: esboco_chat_refeito.jpg.
Um componente, dois estados. FECHADA: só o botão redondo (56 px, canto, bolinha verde = resposta nova); a tela livre (sem padding, sem
balões, navegação normal). ABERTA: painel de baixo com a conversa TODA (a lista vem da nuvem a cada ronda = uma fonte só), sempre rolada
na última, a caixa dentro do painel, o painel sobe com o teclado (visualViewport), fecha pelo ⌄, tocar fora ou Esc; é sempre o mesmo
painel (não abre outro). A janela "Testar com o Claude" fecha sozinha quando a sala liga. O mouse fica na tela com a sala ligada (50% parado).
Sai: tvBaloes, tvConversas (janela lfJanela), convFechada, tvConversando, os balões flutuantes e o "some 1,5 s".
Corrige os defeitos 1–8 de 04/12 pela causa: havia DUAS conversas (balões + janela) e uma cópia local das mensagens.
