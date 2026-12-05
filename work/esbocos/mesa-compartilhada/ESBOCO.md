# Mesa compartilhada — as sessões entram no MESMO LaFouch Teste do dono (ESBOCO 05/12/2026)

Pedido do dono (16:42): "o mais importante é a nossa mesa de reunião para compartilharmos o app, é a chave para tudo".
Liga com os aprovados de 05/12 15:44–15:54 (Mesa = Esboços no celular + laboratório compartilhado + conversa; passo 0 = família 'laboratorio').

## O cano (já existe, provado aqui — sem tocar a nuvem real)
A sincronização por movimentos (src/05-sync.js + 97-sync.js) é o cano certo: cada aparelho manda o que mudou e recebe o dos outros.
Teste 1 (05/12 16:5x): o pacote v654 do Teste abre no aparelho da sessão (faixa "TESTE · v654", sem erro).
Teste 2: dois aparelhos com o v654 de verdade numa nuvem DE MENTIRA (emulador do Firestore, regras do Teste; todo endereço de fora barrado):
- A cria a base → B pede para entrar → o dono (A) aprova → B baixa (127 peças, totais iguais).
- A cria "Cliente da Mesa A" → aparece no B. B cria "Cliente da Mesa B" → aparece no A. Zero erro. (foto_dois_aparelhos.png)
- Com um crachá de sessão no lugar do login do dono: a nuvem recusa TUDO (regra de hoje = só o dono).

## O que falta (3 peças, nesta ordem)
**1. NUVEM — o crachá da equipe (só o projeto de teste; não muda tela; regra 6b)** → `regras-teste.patch` (sobre origin/nuvem/f126)
- O crachá NÃO é novo: é o login da SALA do teste ao vivo (código de 6 números do dono, 1 h, uma geração por sessão — salaEntra, já no ar).
  A mesa abre quando o dono abre o código; fecha quando a sala vence ou ele para.
- Com esse crachá a sessão pode: ler e criar movimentos (`mov`), ler as cópias (`backups`), e só PEDIR para entrar (`zap-AP…` = 'pend'),
  cancelar o próprio pedido, ou dizer "estou aqui" sem mudar nada.
- NUNCA pode: se aprovar, desfazer um "desconectado" do dono, trocar a base, escrever a cópia do dia, nem ler o resto (atacado, clientes do site…).
- Provado no emulador (teste_mesa.py): fluxo completo dono + sessão ✔ · 6 travas recusadas (403): se aprovar · trocar a base · cópia do dia ·
  crachá vencido · geração velha · outra sala · coleção fora da mesa ✔ · e o dono sozinho continua igual ✔.
- O oficial (firestore.rules) não muda nada.

**2. APP — a porta da sessão no aparelho dela (muda tela → espera o "implementar"; vai na família 'laboratorio' do passo 0)**
Hoje o app só entra na nuvem com e-mail e senha. A sessão entra com o código da sala:
- no LaFouch Teste, na porta do laboratório: "Entrar como sessão" → código + nome da sessão → o app chama salaEntra, troca o token
  (signInWithCustomToken), guarda só a chave curta (nunca senha) e mostra "Sessão ESBOCO · mesa até 17:40".
- depois, o mesmo "Entrar na sincronização" de hoje (o pedido chega no celular do dono com o código; ele aprova).
- na conta da sessão o app não tenta gravar a cópia do dia nem o resto do que é só do dono (hoje ele tenta e a nuvem recusa calada).
- vencida a sala, o aparelho fica parado e aprovado; com o novo código do dono, volta sozinho de onde parou.
Montável: a ESBOCO faz quando o dono der o ok na direção (em partes, regra 3).

**3. Dono — aprovar cada aparelho** (já existe: Aprovar / Recusar no celular dele; nada novo).

## Perguntas ao dono
1. Usar o código da sala (o mesmo do "Testar com o Claude") como crachá da mesa? (recomendado: já existe, vence sozinho, o dono abre e fecha)
2. A porta da sessão fica na porta única do laboratório (passo 0)?

## Não testado
Nuvem real do Teste · celular do dono · salaEntra de verdade (crachá de mentira com as mesmas marcas) · o caminho pela tela (chamei as funções direto).
