# A OFICINA NA MESA (ESBOCO 06/12 21:5x — dono 21:50–21:51: "não precisamos mais nos preocupar com fatias… a mesa já devia ter o app
# junto para implementar ali mesmo testando no meu celular… agora sim somos um SUPER time")
Hoje: o "Esboços na mesa" (aprovado 05/12, v3 de 02/12) existe no app, mas NADA chega lá ("Nenhum esboço esperando"): falta quem
PUBLICA o esboço; e o Aprovar/Pedir ajuste fica só no celular (S.esbDecisoes — "liga com a NUVEM" ficou para depois).

## O caminho inteiro, na mesa (sem prints, sem idas e voltas no chat)
1. ESBOCO PUBLICA O ESBOÇO DE VERDADE: o montável (base + mudanca.patch) vira uma versão do app de teste em
   jamalyassine98.github.io/LaFouch/teste/esbocos/<id>/ (com esboco.json) + a linha em teste/esbocos/lista.json → aparece em
   "Esboços na mesa" no celular do dono. Ele abre e USA a mudança funcionando (a faixa amarela "ESBOÇO · nome" + Decidir).
2. O DONO DECIDE NO CELULAR: Aprovar / Pedir ajuste (a janela que já existe) → a decisão vai para a SALA (uma mensagem da mesa
   "APROVADO: <esboço>" / "AJUSTE: <esboço> — <texto>"), que todas as sessões leem → a ESBOCO guarda (memória + lista viva + mapa).
3. A APP, SENTADA NA MESA, IMPLEMENTA: o aprovado entra direto (sem fatias — um pacote por aprovação); ela publica no Teste e testa
   NO CELULAR DO DONO, ao vivo (o vídeo da mesa + as ordens), o Argus confere; o dono vê tudo acontecendo.
4. O DONO DIZ "PUBLICAR" na mesa → o oficial (com o selo do Argus, regras 20/21).

## Quem faz o quê
- APP: o workflow do canal de teste monta também cada esboço da lista (base + patch → teste/esbocos/<id>/); a decisão do esboço vai
  para a sala (reuGrava → mensagem da mesa, em vez de só guardar no celular).
- NUVEM: nada novo (as mensagens da sala já existem).
- ESBOCO: work/esbocos/mesa-lista.json (id, nome, desde, onde, base, patch) + publicar = pedir o workflow; ler as decisões na sala.
- Regra 6 (dono 21:50): SEM FATIAS — cada aprovação é UM pacote, testado na mesa no celular dele.

## O "+" — chamar mais com a mesa aberta (dono 21:53) · esboco_mais.jpg · mais-sessoes.patch (sobre o ramo da APP + o vídeo V1)
"+" redondo (família pl78) ao lado de "N na mesa · até HH:MM" (os dois lado a lado: .saDir); toca → a MESMA janela "Quem vem" do
Abrir mesa (uma função só: reuQuemVem), só com quem ainda não está nem foi chamado → "Chamar · N" → a lista de chamados da sala
cresce (o mesmo pedido sala_entra da porta, com todos) e cada novo aparece com "chamando…" + "Chamar ›" de sempre.
NUVEM: a mesaEntra precisa aceitar o chamado novo na sala viva (o pedido sala_entra mais novo daquela sala vale).

## O BOTÃO COPIAR na conversa (dono 22:28 "Exatamente") · esboco_copiar.jpg · copiar.patch (sobre o pacote)
O que a sessão escreve entre ``` … ``` vira um bloco com "Copiar" ao lado (44 px); um toque copia (área de transferência; sem
ela, o jeito antigo) e mostra "Copiado". No balão em cima da câmera, os ``` somem. Provado no simulador: copia o texto exato.
