# Stella · passo 3 — o Argus na sala (esboço ESBOCO 05/12/2026 · esperando o dono)

O fim do gargalo (caderno, passo 3): o dono liga o laboratório e o ARGUS, que mora no PC e nunca dorme, entra sozinho, ouve tudo na
hora e responde "recebido"; as sessões do Claude chegam quando acordam. Na frente da Fila da APP (dono 05/12 11:46).

## O que o dono vê (Hoje × Proposta)
- HOJE: liga o laboratório → ninguém entra até ele colar o código numa sessão; fala no chat → ninguém responde enquanto a sessão
  dorme (o caso de 05/12: "foi mal, eu estava ocupado" / a sessão não viu o chat).
- PROPOSTA: liga o laboratório → em segundos aparece no chat um balão com **ARGUS** em cima (pequeno, como "ESBOCO" hoje):
  "Entrei. Estou olhando a tela." · fala no chat → em ~1 s o Argus responde "Recebido — <o que ele vê na tela agora>. O Claude
  responde quando chegar." · a sala vence ou é desligada → o Argus sai sozinho.
- **A única mudança visível** (dono 05/12 12:00): a linha de Ajustes que liga a sala passa de "Testar com o Claude" para
  **"Ligar laboratório"** — agora quem entra é o Argus e as sessões, e "laboratório" é o nome que já usamos (o mesmo toque de hoje;
  src/96-ajustes.js, linha tv).
- **Nenhuma tela nova e nenhum botão novo**: o chat já mostra o nome de quem fala (src/nucleo/teste-ao-vivo.js, tvQuem). As caixas
  "Fale com a Stella…" (Mesa) e "Fale com o Argus…" (sala), aprovadas em 03/12, entram depois, com a interface da Central.

## Provado ao vivo (05/12 ~12:00, sala 398614, v653)
- Escrever no chat com o nome de outro é RECUSADO pela nuvem (403): o nome vem do crachá — ninguém finge ser o Argus. ✔ (trava boa)
- Entrar na sala com o nome "ARGUS" é RECUSADO pela porta da sala: "sessão fora da lista" → a NUVEM precisa pôr o Argus na lista.

## O montável (para a APP) — mudanca.patch sobre a v653 (base.txt = 97d0906daf, ramo app/atualiza-ao-vivo)
- src/96-ajustes.js: a linha "Testar com o Claude" → "Ligar laboratório" · src/nucleo/teste-ao-vivo.js: o título da janela igual
  ("Ligar laboratório", família inteira) e tvAvisaArgus(cod, vence) chamado quando a sala nasce: o pedido sala_entra para o Argus
  pelo mesmo caminho da tela Vozes; sem o login da nuvem do app, nada muda (o laboratório segue; só o Argus não entra sozinho).
- Foto Hoje × Proposta: esboco_ajustes_ligar_laboratorio.png (só o nome muda; o resto idêntico). A janela não foi fotografada:
  abri-la desligada cria uma sala de verdade (o mundo fixo barra) — o título é o mesmo texto da linha.
- ATENÇÃO (dono, 05/12): o pedido ao Argus precisa do login da nuvem do app (Ajustes › Cópias e nuvem) no LaFouch Teste; no celular
  do dono ele parece desligado (tela Vozes em "procurando o PC…") — entrar nele uma vez, quando sair da Stella.

## Quem faz o quê (um jeito só: o mesmo caminho da voz — opção B do dono 05/12 06:50)
1. **NUVEM**
   - a porta da sala (salaEntra) aceita "ARGUS" na lista das sessões;
   - em stellaPedidos, a ação `sala_entra` (para: argus; dados: {codigo: 6 números, vence: hora}; não mexe na loja) e a ação
     `religar` (já pedida, 05/12 11:00) na lista fechada, nas regras e no teste-stella.js;
   - o código só mora no pedido (lido pelo crachá do Argus e pelo dono) e na sala — nunca no projeto.
2. **APP**: o texto "Ligar laboratório" em Ajustes e, por dentro, ao ligar o laboratório cria o pedido `sala_entra` para o Argus com o código e a hora
   em que vence (o mesmo jeito que a tela Vozes cria `voz_gera`). Esboço montável antes (ESBOCO), OK ESBOCO e só no LaFouch Teste.
3. **ESBOCO** (o PC, work/stella/central):
   - a ponte atende `sala_entra` e liga o VIGIA: entra como ARGUS, lê as mensagens do dono de 1 em 1 s, responde na hora com um
     texto curto (≤ 500) e a tela em uma linha (o título e o que está aberto, pela "coleta retrato"), e guarda o PACOTE na caixa do PC
     (a mensagem + a tela em texto + os erros + o log do PC) para as sessões;
   - um vigia por sala; sai quando a sala vence ou é desligada; o PC desligado → o pedido espera (o app segue como hoje);
   - as provas antes (prova_plantao): entra, responde em ≤ 2 s, nunca escreve com o nome de outro, sai no fim, um vigia só.
4. **As sessões do Claude**: em toda resposta leem o chat (regra 1c); quando o dono avisa "vou testar", ficam de plantão.

## Depois (já combinado)
- O CONECTAR SEM CÓDIGO para as sessões (dono 11:49): o código entregue sozinho por uma caixinha privada do GitHub; reaproveita
  a entrega automática ao Argus.
- As mãos do Argus na sala (passo 5) só depois do vazamento fechado (passo 4): até lá ele só olha e fala.

## O que NÃO entra aqui
- Nada que mexa na loja; nada de chave no projeto (regra 22); nada de gasto (o vigia é só o PC e a nuvem grátis).
