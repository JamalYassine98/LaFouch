# Argus de emergência na nuvem — Fase B (esboço, 02/12/2026 · ESPERANDO O DONO)

Pedido do dono (06:43–06:49): o Argus novo na NUVEM, com tudo (conferência, IAs pela API, vozes), pronto para quando o
PC desligar; a Fase B vem ANTES da C (a A termina quando o PC voltar). Casa fixa = Google Cloud (a nuvem do Claude não
fica ligada para sempre — dono 06:45). Nada pago sem o dono (regra 23); chaves só em segredos do servidor (regra 22).

## A ideia em uma frase
O mesmo Argus do PC, empacotado numa "caixa" (um contêiner), que o Google liga só quando há um pedido e o PC não
responde; ele confere, devolve o resultado no mesmo lugar e desliga. Sem máquina ligada parada = cabe no grátis.

## As partes (o dono aprova uma por uma)
**B1 · A caixa comum (sem ela nada continua de um lado no outro).** Pedidos, estado, resultados e as partes prontas de
cada rodada saem do `D:\Argus\caixa` e passam a morar na nuvem de testes (lafouch-teste), que o PC, a nuvem e a Sala
enxergam. O PC continua igual, só lendo/escrevendo lá. Depende da sessão NUVEM (regras do Firestore/Storage) — recado
já enviado. *Proposta:* pedidos/estado no Firestore de testes, fotos e relatórios no Storage de testes.

**B2 · Quem percebe que o PC sumiu.** O PC dá sinal ("vivo") a cada poucos segundos. Um vigia agendado no Google
(Cloud Scheduler, a cada 5 min) olha: há pedido esperando E o PC está sem sinal há mais de 10 min → liga o Argus da
nuvem. PC voltou no meio → a nuvem termina o item que está fazendo e devolve o resto ao PC (a fila já retoma de onde
parou). *Dono decide:* 10 min é bom?

**B3 · O Argus da nuvem (Cloud Run Job).** O mesmo código do Argus novo, com o navegador de teste dentro. Faz tudo o
que o PC faz MENOS o Android emulado: app em celular/tablet/PC, claro e escuro, letra 1×; site em todas as temáticas,
letras e línguas; toques, medidor, comparador, nuvem no emulador. Roda e desliga.
Grátis por mês (Google, Cloud Run, tier 1): 240.000 vCPU-segundos e 450.000 GiB-segundos. Uma rápida de ~30 min com
2 vCPU e 4 GiB usa 3.600 vCPU-s e 7.200 GiB-s → ~60 rápidas/mês de graça. Uma completa (~2 h, 4 vCPU, 8 GiB) usa
~28.800 vCPU-s e 57.600 GiB-s → ~7 completas/mês de graça. *Medir de verdade na 1ª rodada antes de prometer.*

**B4 · O Android com o PC fora (grátis).** Firebase Test Lab: aparelhos de verdade do Google — 30 min/dia em físicos e
60 min/dia em virtuais sem custo; acima disso US$ 5/h (físico) e US$ 1/h (virtual). O Argus manda as telas do app que
mais quebram primeiro (A4) e para em 25 min (regra 19); o que não couber espera o PC ou o dia seguinte, e avisa.
(O emulador Android numa máquina do Google também existe — c4-highcpu-4 em "spot" ≈ US$ 0,10/h — mas é PAGO: fica fora,
só se o dono quiser.)

**B5 · As IAs.** A escada na nuvem = Groq → Haiku → Sonnet → Opus (o Ollama mora no PC e é pulado). As chaves vão para
o Secret Manager do Google (segredo do servidor, nunca no projeto); o dono cola com um comando que eu passo; nunca no
chat. Mesmo livro de gastos e os mesmos avisos (80% do crédito, chave vencendo).

**B6 · As vozes de emergência (ligada à Fase C).** Frases prontas gravadas pelo PC com a voz bonita, guardadas no
Storage → tocam na hora. Frase nova → Kokoro dentro do Argus da nuvem (sem placa de vídeo, segundos). Ouvir o dono →
reconhecimento de fala do celular/navegador. Testar os tempos antes de aprovar.

**B7 · Devolver ao PC.** Tudo o que a nuvem fez fica na caixa comum; o PC, ao voltar, lê o estado e segue a fila do
ponto onde parou; o resultado diz "conferido na nuvem" e o que ficou faltando (o Android, se o Test Lab não coube).

## O que muda para o dono
Nada no dia a dia: o escudo e a Sala mostram de onde o Argus está trabalhando ("no PC" / "na nuvem — PC fora").

## Ordem proposta
B1 (espera a NUVEM) → B3 → B2 → B5 → B4 → B7 → B6 (com a Fase C). Cada parte: esboço aprovado → feita → provada →
mostrada.

## O dono precisa decidir
1. Os 10 min sem sinal para ligar a nuvem.
2. Usar a conta PRINCIPAL (dona do Firebase lafouch-teste) para o Cloud Run, o vigia e os segredos.
3. Confirmar: só o grátis (Android no Test Lab); máquina com Android emulado na nuvem fica de fora.
4. Um teto de gasto no Google com alarme (ex.: US$ 1/mês) para nada passar do grátis sem ele saber.

## Respostas do dono (02/12 07:03) e o que muda
- B1: sim — a caixa (pedidos, estado, resultados, partes prontas) mora na nuvem; o PC guarda cópia (backup físico).
- B2: AO VIVO (não a cada 5 min), e o mesmo "estar presente" vale para TODOS os robôs. Proposta: presença do Realtime
  Database do Firebase (o PC fica conectado; caiu a conexão → o "ao desconectar" marca na hora) + o pedido novo acorda o
  Argus da nuvem na hora (gatilho na escrita do pedido). Gatilho = functions/ → é da sessão NUVEM (regra 1b).
- B3/Extra: Android emulado na nuvem de graça NÃO há (o Cloud Run não tem a virtualização que o emulador precisa; sem
  ela fica lento demais para conferir); só máquina paga → fora (dono: só o grátis).
- B4: sim, tempo por dia (30 min físico + 60 min virtual).
- B5: SIM (Secret Manager, conta PRINCIPAL).
- B6: NUVEM em primeiro, PC de reserva física (e vice-versa). Proposta: a caixa, o vigia, a escada e a Sala na nuvem
  (sempre); a conferência pesada vai para quem estiver de pé — o PC quando ligado (rápido, sem limite, com Android e as
  vozes bonitas), a nuvem quando o PC some; se a nuvem falhar, o PC segue sozinho com a cópia da caixa.
- 3: só o grátis. 4: o alarme de gasto já existe (conferir qual é).
- Extra (07:09): Android sempre ligado de graça (Oracle + redroid) — dono: 'muito empenho, não compensa'. Fica: Android = PC + Test Lab.
- B9 · o Argus dentro do app — APROVADO 07:16 (ver lista viva).
- 08:38 (dono): a casa na nuvem é de TODA a colmeia S.T.E.L.L.A, não só do Argus — um repositório de imagens "stella" e um trabalho
  "stella-<robô>" para cada um (o Argus é o primeiro); a presença ao vivo (B2) já vale para todos; o cérebro dos outros robôs
  (Titan, Semp…) fica com a NUVEM (functions/), como já estava.

## 02/12 11:29 — a caixa do Argus É a entrada da Stella (dono: "antes disso não devíamos atualizar a central Stella para a recepção do Argus?")
A caixa comum (B1) e a central Stella (aprovada como representação 11:20; proposta de central real 11:22–11:27) são UMA coisa só:
- `stella/entrada` (nuvem): onde TODO robô entrega o que tem a dizer — o Argus entrega cada resultado de conferência (feita, sem selo,
  falha, atenção) como um aviso {robo:'argus', tipo: normal|atencao|urgente, texto, quando, de onde: pc|nuvem, link do relatório}.
- `stella/pedidos`: as ordens do dono e das sessões para cada robô (ex.: "Argus, confere o app") — o PC e a nuvem leem daqui.
- `stella/presenca`: quem está de pé, ao vivo (B2) — vale para os seis.
- A Stella (programa na nuvem, NUVEM): junta repetidos, ordena por urgência e entrega ao dono (Mesa, Sala, celular), guardando o histórico.
- A Mesa de comando desenha exatamente esse caminho: o ponto que sai do robô = a entrega na entrada; a mesa central = a entrada;
  o feixe e a absorção = a Stella processando; o orbe = o aviso guardado.
O plantão do PC deixa a caixa `D:\Argus\caixa` como cópia local (reserva física); a de verdade é a da Stella.
A STELLA COMPLETA desde o começo (dono 08:38 e 11:29: "não apenas o Argus, e sim a Stella completa"): a entrada, os pedidos, a
presença e a Stella nascem para os SEIS (Semp, Titan, Elia, Lulinet, Laulinet, Argus), com o mesmo formato para todos. No 1º dia já
entregam: o Argus (resultados das conferências), o Titan (os avisos que o app já calcula: caixa, preços, margem) e os outros pelas
pendências do app que já são deles (o campo robo da Mesa 112a). Quando cada um virar IA, só passa a falar mais — a estrutura não muda.

## 05/12 23:5x — B8 · A MESA NO ARGUS DA NUVEM (APROVADO PELO DONO 05/12 23:54 · escada oficial aprovada 23:43)
Hoje: o dono chama o Argus na mesa → o pedido `sala_entra` vai para a nuvem → SÓ a ponte do PC o pega (vigia.py). PC desligado = o
Argus nunca chega. O que muda (mesmo código, nada novo de tela):
- **Quem pega o pedido — lógica, não tempo:** a presença ao vivo da B2 (aprovada 02/12 07:03; Realtime Database: o PC conectado,
  caiu → o "ao desconectar" marca na hora). Pedido `sala_entra` novo + PC presente → PC (como hoje). PC ausente → a função da NUVEM
  liga o trabalho `stella-argus-mesa` com o código e o prazo da sala. Um vigia só por sala (a batida que já existe).
- **O Argus da nuvem na mesa:** a mesma imagem do stella-argus, entrada nova `entrada.py mesa <código> <prazo>` que roda o MESMO
  vigia.py (conversa + mãos + câmera ≤1/s pelo navegador da imagem). O cérebro sobe a escada da nuvem: Groq (grátis); Claude só com
  o sim do dono. Sem PC: sem o Ollama e sem o Android emulado.
- **Trabalho próprio, pequeno:** 1 vCPU / 2 GiB (conversa não precisa dos 4 vCPU da rodada). Uma mesa de 60 min = 3.600 vCPU-s +
  7.200 GiB-s (1,5% do grátis do mês). Chega em ~1 min (o Google liga a máquina). Para encurtar (dono 23:50): ligar a máquina JÁ quando o laboratório abre com o
  PC ausente (não quando o dono chama) + imagem própria da mesa, só com o que ela usa. Medir; não prometer o número antes.
  Enquanto chega (dono 23:52: "como uma pessoa escrevendo no WhatsApp"): o Argus aparece "pensando…" na conversa — o MESMO estado
  que a caixa padrão já tem (conversa.js, m.pensando); a função que liga a máquina escreve esse "pensando…" e o vigia o troca pela
  1ª fala. Nenhum elemento novo.
- **PC volta no meio — vai ao PC sozinho (dono 23:48: "ir pro pc automaticamente"; sem PC só quando esqueço de ligar ou cai a
  luz):** troca por lógica, sem relógio e sem os dois falarem juntos: UM ARGUS SÓ (dono 23:50: "soa como diferentes Argus"): PC e nuvem são só onde ele trabalha, nunca dois Argus; ele fala de si
  no jeito da ficha. (a) ao entrar sem o PC: "Senhor, o PC está desligado. Sigo assim, um pouco mais lento." (o aviso que
  interessa: esqueceu de ligar ou caiu a luz); (b) a presença do PC volta → a ponte marca na sala "PC quer a mesa"; (c) a nuvem
  termina a resposta em curso, marca "nuvem saiu" e sai SEM falar; (d) o PC entra com a mesma conversa e a numeração seguindo
  (S.inicio), também sem "entrei" — no máximo uma linha: "O PC voltou."; a máquina da nuvem desliga e para de gastar.
- **Trava das cotas (escada 23:43):** cada rodada e cada mesa somam no livro de gastos do Google; 80% → aviso ao dono; 100% → o
  trabalho não liga e a sala recebe "Argus fora: PC desligado e a cota do mês acabou".
- **Onde aparece:** o escudo já aprovado ("no PC" / "na nuvem — PC fora") — nenhum botão novo.
Quem faz: NUVEM (presença B2 + função que liga o trabalho + regras), ESBOCO (entrada.py mesa + provas), dono (subir a imagem no
Cloud Shell com o sobe.sh, como em 02/12). Depende: teste da v655 com o dono primeiro (dono 23:43).
Dono decidiu (1) 23:48: volta ao PC sozinho; (2) 23:52: tempo ok, chegada como "pensando…"; (3) 23:52: ordem B2 → B8 → B1 (B2 em discussão: hoje o PC dá sinal a cada 2 min). Antigas: (2) 1 vCPU / 2 GiB (cerca de 1 min para chegar)? (3) ordem: B2 presença →
B8 mesa → B1 caixa comum?
B8 · parte ESBOCO FEITA (05/12 ~00:2x, sem publicar; prova_mesa_nuvem 11/11, prova_plantao 105/105, parte123 10/10, prova_mesa_argus 6/6):
vigia.vigia(abertura, desde, troca, ao_sair) + vigia.SEM_PC; ao_vivo.SalaNuvem.chegou(); nuvem/entrada.py `mesa <código> <vence>`.
O COMBINADO (um lugar só para NUVEM e PC): Firestore salas/<cód>/mensagens/ARGUS-chegando {de:'claude', sessao:'ARGUS', texto:'',
pensando:true, em} escrito pela função que liga o trabalho (o Argus o troca com PATCH: texto, pensando=false, em) · Realtime Database
(env ARGUS_RTDB no trabalho): presenca/pc (o PC, com onDisconnect) e mesa/<cód> = {saiu:'nuvem', desde:<em da última respondida>}
(a nuvem grava ao sair; o PC entra com vigia(..., abertura=None, desde=...)). O Argus lê/grava com o login da sala (?auth=<idToken>).
B8 · chegada mais curta (06/12 00:1x, sem subir): imagem LEVE da mesa (nuvem/Dockerfile.mesa + sobe_mesa.sh → trabalho stella-argus-mesa,
1 vCPU/2 GiB, 70 min): Python enxuto + só o Chromium sem janela (a imagem do Playwright traz três navegadores) e sem retratos/projetos/
provas (os arquivos do Argus: 121 MB em vez de 380 MB). Conferido aqui: o contexto montado como no Google roda a prova 11/11 e importa
tudo o que a mesa usa. O "ligar já ao abrir o laboratório" já vem de graça: o app manda o sala_entra quando o laboratório abre
(tvNovaSala → tvAvisaArgus), não quando o dono chama — a função da NUVEM só precisa ligar o trabalho nesse pedido. Tempo real: medir.
Achado: o sobe.sh (imagem grande) estava quebrado desde a mudança para work/stella (caminho fixo ../../.. = work/stella) → agora acha a
raiz pelo git, como o sobe_mesa.sh.
B8 · ALINHADO COM A B2 DA NUVEM (06/12 00:3x; prova_mesa_nuvem 12/12): a presença é presenca/<robô>/<onde> = {on, desde}. O Argus da
nuvem marca presenca/argus/nuvem on ao entrar e off ao sair (também se cair: finally) e troca quando presenca/argus/pc.on. SAI o caminho
mesa/<cód> do combinado anterior: o PC sabe até onde o Argus respondeu lendo a própria conversa da sala (vigia.respondido_ate) e entra
quando presenca/argus/nuvem apagar. Falta da NUVEM: com que crachá o Argus da nuvem lê/grava a presença (o da sala ou um stellaPasse).
B8 · A IMAGEM DA MESA NO AR (06/12 00:48, pela automação "Stella - Argus na nuvem", ação subir-mesa, sem o dono): Cloud Build 2 min 51 s,
trabalho stella-argus-mesa (1 vCPU/2 GiB, 70 min, ARGUS_RTDB) implantado com a imagem argus-mesa:16d2678. O tempo de chegada se mede
no teste (falta a função da NUVEM que o liga).
B8 · 06/12 11:2x: o dono deu à github-publica o "usar a conta" SÓ na stella-nuvem (Cloud Shell); a imagem da mesa subiu de novo COM a
conta stella-nuvem (o crachá do Argus na nuvem: presença e cotas). Falta só o teste de verdade (o teste único).
O MOLDE DA STELLA (06/12 11:28–11:4x; dono: "isso é a Stella, não o Argus" — o B8 tinha sido desenhado com o nome do Argus, erro da ESBOCO):
work/stella/central/lugar.py = PC primeiro, nuvem de reserva para QUALQUER robô (presenca/<robô>/pc|nuvem, crachá stellaPasse {robo} pela
conta stella-nuvem, a troca por respondido_ate(S, quem), as cotas); o CORPO é de cada robô (CORPOS: argus → vigia; quem ainda não tem
corpo responde "Ainda não converso por aqui, senhor."). A máquina vira stella-mesa (work/stella/central/nuvem/: Dockerfile, sobe.sh,
mesa.py <robô> <código> <vence>); o que era do Argus na entrada.py saiu. Prova prova_mesa_nuvem 18/18 (Argus + 2º robô no mesmo molde +
robô sem corpo); plantão 118/118. Falta NUVEM: a função passa a valer para qualquer robô chamado (stellaMesa), roda stella-mesa com
[robô, código, vence], escreve salas/<c>/mensagens/<ROBÔ>-chegando; depois sai o trabalho velho stella-argus-mesa.
