# O GRAVADOR DE BORDO (debugger) + o ARGUS — esboço ESBOCO 06/12/2026 · APROVADO PELO DONO 06/12 00:32
Pedido do dono (00:16–00:20): "uma ferramenta COMPLETA de diagnóstico para vocês… identificar qualquer erro, travada, bug, tipo um debugger".
Decidido 00:20: (1) TAMBÉM no app oficial ("como o diagnóstico de uma doença: quanto antes achar a causa, antes o tratamento");
(2) o erro grave vai SOZINHO — e quem recebe e cuida é o ARGUS.
De onde vem: o medidor do site de 16/11 (quadros/s e travadas; achou o selo girando 60×/s e a Mochi travando) e o RELATÓRIO DE ERRO do
Teste (28/11, src/nucleo/relatorio.js → relatorios/ na nuvem de teste, `tools/relatorios.py`), que hoje diz "o app oficial nunca liga
isto (nada sai do celular do dono)" — a decisão de 00:20 MUDA isso (o dono foi avisado).

## A IDEIA DO DONO (00:23): DOIS diagnósticos diferentes (a imagem do médico foi só para transmitir a visão — dono 00:24: nada de
## nomes de médico no produto nem nas explicações)
- a RADIOGRAFIA = o exame: o que aconteceu, cru e completo, sem opinião (o gravador + a entrega: partes 1 e 2);
- o DIAGNÓSTICO DO DOUTOR = a leitura do exame: o "doutor Argus" (plantão, primeira leitura, sempre) e o "doutor Claude" (as sessões,
  o especialista: a causa a fundo e o tratamento = o conserto, com esboço e aprovação) (partes 3 e 4).

## Parte 1 · O GRAVADOR (um lugar só: cresce o relatorio.js — nada paralelo, regra 7)
Grava SEMPRE os últimos minutos, só na memória do aparelho (um anel: o mais velho sai), sem pesar no app:
- **erros**: toda falha do código (error, promessa rejeitada, console.error) com a pilha e o arquivo/linha;
- **travadas**: quadros por segundo e cada congelamento acima de 50 ms (o próprio navegador avisa: Long Tasks / quadros longos), com o que
  estava rodando;
- **rede**: cada pedido à nuvem — endereço SEM chaves/tokens, tempo, resposta (ok/recusa/sem internet); nunca o conteúdo;
- **sincronização**: o que subiu, desceu ou ficou preso (os movimentos do 05-sync/97-sync), só contagens e códigos;
- **o caminho**: as últimas telas e toques (QUAL botão, nunca o que foi digitado);
- **o aparelho**: versão, canal, memória, internet, bateria baixa.
PRIVACIDADE (sempre, nos dois canais): nada de clientes, valores, textos digitados, fotos, senhas, chaves ou tokens — só o técnico.
Peso: o Argus mede o app com e sem o gravador; passou de 1% de lentidão, não publica.

## Parte 2 · A ENTREGA
- **Erro grave** (o app quebrou, travada > 2 s, sincronização presa) → o pacote vai SOZINHO, nos dois canais, para UM lugar: a nuvem de
  teste (a casa da Stella, onde o Argus já mora) — o oficial também manda para lá, com a mesma conta anônima técnica do relatório de hoje,
  e não toca a nuvem da loja. Limites que já existem: no máximo 20 por hora por aparelho; o mesmo erro repetido só soma (não reenvia).
- **Pedido** → na mesa, qualquer sessão (ou o Argus) pede "diagnóstico" e recebe o pacote dos últimos minutos na hora (Teste).

## Parte 3 · O ARGUS CUIDA (o que já foi pedido em 01/12 10:47: "regras fixas acham e montam o diagnóstico → IA acha a causa")
Recebe → junta os repetidos (mesma pilha = um caso, com a contagem) → decide a gravidade → monta o diagnóstico (regras fixas + a escada:
o grátis primeiro; pago só com o sim do dono) → entrega como PENDÊNCIA na Central Stella, no jeito dele: "Erro em Vendas › Salvar.
14 vezes desde 09:10. Causa provável: …" — e as sessões leem o pacote inteiro com `tools/relatorios.py`.

## Parte 4 · As sessões usam
`tools/relatorios.py` passa a mostrar o pacote completo (erros, travadas, rede, caminho) de um caso; na mesa, a ordem "diagnóstico".

## O dono decide (em partes)
Parte 1 · Parte 2 · Parte 3 · Parte 4 — cada uma com "aprovado". Depois: o esboço montável (código na cópia) e as provas.

## O que o dono VÊ (montável, 06/12 00:3x — base 41dbf070e = a v655 do Teste; mudanca.patch + fotos.py; esboco_caso_argus.jpg)
- Central Stella › Pendências › ARGUS: cada CASO é uma linha (urgente = ponto vermelho e conta nos urgentes; atenção = amarelo):
  "Venda não salvou · 14 vezes desde 09:10" (texto curto: o longo encolhia a letra do grupo inteiro — L4).
- Tocar → a tela do caso (lugar ›, "‹ Central Stella"): três linhas de ler ⌄ (Quando · Onde · Causa provável, família da dobra
  dbS/dbV/dobraSeta) e "Quem conserta": Chamar a <SESSÃO> › (o MESMO Chamar da Reunião, aprovado 21:47).
- Caso resolvido (o erro parou) → o Argus tira da lista; a tela vazia diz "Caso resolvido".
Fotos sem erro de página (Hoje × Proposta). NÃO testado: aparelho real. O registro e a leitura das sessões não são tela do dono.
- Dono 00:31: "é exatamente o que precisamos" + PEDIR PELO CHAT: na conversa compartilhada o dono pode pedir o diagnóstico ("Argus,
  o que houve com a venda?") e o Argus responde ali com a leitura do caso (curta, no jeito dele); o registro completo segue só com as sessões.
- FEITO (ESBOCO 06/12 ~01:1x, prova_casos 14/14): a LEITURA do Argus — work/stella/robos/argus/motor/casos.py: agrupa (mesma mensagem,
  números trocados por #, no mesmo arquivo:linha = um caso; Teste e oficial juntos), urgente = oficial desde a 1ª ou 3 vezes; a Stella
  (grátis) dá título ≤ 28 letras, causa ≤ 40 e o porquê — sem certeza fica "Erro em <tela>" / "sem causa provável ainda"; entrega em
  stellaPendencias/caso-<assinatura> (o mesmo documento, a contagem sobe); só relê o caso que mudou. Falta: ligar no plantão (PC) e no
  Argus da nuvem, lendo relatorios/ (NUVEM: a regra de leitura para o crachá do Argus).
