# Sala do teste ao vivo (Fila 123) — estudo da NUVEM · 30/11/2026

Pedido do dono 30/11 18:09: só estudar e anotar como faria. NADA implementado nem publicado. A sala só começa depois que o dono
aprovar o esboço da ESBOCO (regra 5). Conceito: work/s429/teste-ao-vivo/CONCEITO.md.

## Onde
Só no **lafouch-teste**. A loja real nunca tem a sala: o bloco entra no `tools/regras-teste.py`, junto do bloco dos relatórios,
e não no firestore.rules da loja. O `teste-regras-teste.js` continua garantindo que as regras do teste = as da loja + o que é só do teste.

## Quem é quem (sem senha nem chave guardada — regra 22)
- **App (LaFouch Teste):** o mesmo login anônimo do relatório de erro (`lf_rel_conta`). Ele cria a sala e é o "aparelho" dela.
- **Sessão (Claude):** faz o próprio login anônimo no lafouch-teste, pela chave pública que já está no app de teste, e entra com o código.
- **O código de 6 números é a chave:** é o nome do documento. Ninguém lista as salas, só abre uma sabendo o código.

## Formato
- `sala/<código>`: {app: uid do app, sessao: uid da sessão (vazio até alguém entrar), exp: hora do fim, criado}.
- `sala/<código>/ordens/<n>`: o roteiro que a sessão manda (até 30 passos: toca, rola, digita, confere). Só a sessão cria; só o app lê.
- `sala/<código>/respostas/<n>`: o resumo do que deu certo e do que deu diferente, que o app manda. Só o app cria; só a sessão lê.
- Fotos (só do que deu diferente): Storage `sala/<código>/<n>.jpg`, até 400 KB, só JPEG, só o app cria e só a sessão lê.

## Regras (o prazo de 1 h fica nas regras, não na limpeza)
1. **Criar a sala:** só com login anônimo, `app == quem cria`, `sessao` vazia, e `exp` no máximo 1 hora depois da hora do servidor.
2. **Entrar:** a sessão grava o próprio uid em `sessao` UMA vez (só se estiver vazia, e só esse campo).
   Depois disso, qualquer outro login é recusado, mesmo sabendo o código. O app mostra "Claude entrou"; se não foi você, toque em Encerrar.
3. **Tudo dentro da sala** (ler, mandar ordem, mandar resposta) confere `exp > hora do servidor`. Passou de 1 h, a sala fecha na hora,
   mesmo antes de ser apagada.
4. **Encerrar:** o app pode pôr `exp` = agora (fecha na hora). Ninguém estende o prazo: o `exp` só pode diminuir.
5. **Limites:** a ordem tem no máximo 30 passos e cada passo tem tamanho máximo; a resposta tem tamanho máximo. Os nomes
   `<n>` vão de 0 a 199 por sala, o que dá no máximo 200 ordens e 200 respostas por hora.

## Apagar depois (sem robô novo)
- **Política de prazo (TTL) do Firestore** no campo `exp` de `sala`, `ordens` e `respostas`: o Firestore apaga sozinho.
  - O TTL apaga só **até 24 h depois** do vencimento, e os documentos vencidos continuam aparecendo nas leituras até lá. Por isso o prazo de
    verdade é a regra 3. [1]
  - O TTL não apaga as subcoleções, então cada ordem e cada resposta leva o próprio `exp`. [2]
  - Cada apagamento conta como uma exclusão comum do Firestore. [3]
- Fotos: uma regra de vida do Storage apaga `sala/` com mais de 1 dia (feita uma vez no console).
- Por que não um agendamento novo: o Cloud Scheduler dá **3 tarefas grátis por conta de cobrança, contadas na conta e não no projeto**;
  cada tarefa a mais custa US$ 0,10 por mês. [4] A loja já usa 2 (`limpeza` e `presentes`) e o teste recebeu as mesmas 2 na publicação de
  30/11. Achado: se as duas contas usam a mesma cobrança, talvez já haja 1 tarefa paga. Proposta: o teste não precisa do `presentes`
  (é diário e não sai e-mail no teste). Ver na proposta do GitHub.

## Custo (estimativa; medir na 1ª rodada)
- **Ao vivo sem SDK:** o app e a sessão leem por consulta curta (a cada 1–2 s, só enquanto a sala está aberta), igual ao relatório.
  Isso dá até ~1.800–3.600 leituras por hora por lado, o que bate com o "algumas milhares por hora" do conceito e cabe na cota grátis diária.
- O lafouch-teste já tem o alerta de US$ 1. Gravações: poucas dezenas por rodada. Fotos: só do que deu diferente.

## Provas (quando implementar)
- **Na função `teste-regras-teste.js`:** o bloco da sala só existe no teste, nunca na loja.
- **No emulador** (Argus, setor nuvem, com o retrato de teste):
  - outro login não entra depois de a sessão entrar;
  - ninguém lê sala vencida;
  - ninguém estende o `exp`;
  - nenhuma sala tem mais de 1 h;
  - ninguém lista as salas;
  - nenhuma ordem passa de 30 passos;
  - o app não lê as respostas e a sessão não cria resposta.

## Riscos e a resposta
- **Adivinhar o código** (1 milhão de combinações): ninguém lista; quem entra primeiro fica sozinho na sala; ela vence em 1 h; o app mostra
  quem entrou; e é só o app de teste com dados de teste. Se quiser mais, o app pode exigir que o dono toque em "Deixar entrar".
  Isso muda tela: fica para o esboço da ESBOCO.
- **A sessão parar no meio:** a sala só vence. Nada fica preso no aparelho.

## Fontes
[1] [2] [3] Firebase — Manage data retention with TTL policies: https://firebase.google.com/docs/firestore/ttl
[4] Google Cloud — Cloud Scheduler pricing: https://cloud.google.com/scheduler/pricing
