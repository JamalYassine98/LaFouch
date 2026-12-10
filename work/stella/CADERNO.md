# Caderno da Stella

Um documento só, sempre a última versão (regra 7). Reorganizado em 05/12 17:4x e atualizado em 07/12 noite (os de antes estão nos ramos
backup-2026-12-05-antes-caderno e backup-2026-12-07-antes-caderno); o histórico de cada decisão está na MEMORIA-PROJETO. **O DESENHO DE REFERÊNCIA (dono 08/12: "é um desenho que pode ser útil para nós"): O CIRCUITO DA STELLA** —
work/esbocos/sessoes-potenciadas/circuito.png (a fonte: circuito_gera.py, com as fontes de cada ligação). Mudou o sistema → muda o
circuito no mesmo passo (um lugar só). O desenho antigo "Colmeia Stella" (https://claude.ai/artifact/Ci3ZTSFxDEPFdkYpcig2v1) fica superado por ele.

**Onde estamos (07/12 noite):** quase tudo o que este caderno propunha em 05/12 JÁ ESTÁ IMPLEMENTADO no LaFouch Teste (dono 07/12:
"bugado, mas está implementado") — a Mesa inteira, uma Stella só morando na nuvem, o cérebro com prova. Agora: **A ORDEM GRANDE** (§5):
a régua da voz (a escola) → o gerador → a voz e os ouvidos do Argus → o cérebro → os outros robôs → a super limpeza.

## 1. Quem é quem
- **A Stella é o sistema** (dono 05/12 06:41: "é da Stella que nasce o Argus"). Tudo o que é comum mora nela: a central, a memória
  e o índice, as provas, as ferramentas, o cérebro com a escada, este caderno e o estudo diário.
- **Os robôs nascem dela**, na ordem S.T.E.L.L.A: Semp, Titan, Elia, Lulinet, Laulinet, Argus. Cada um é a Stella com uma área e um
  ajuste próprio. Hoje só o **Argus** está implementado (telas, testes e consertos); os outros têm a pasta e o fio esperando.
- **Um cérebro só** (dono 05/12 14:31–14:33): a Stella é a IA; os seis robôs pedem a ela, cada um com o seu ofício e a sua identidade.
  Uma fila (cliente primeiro), um gasto, um caderno. **A IA ensina e a lição vira REGRA**: cada acerto dela confirmado pelo dono pode
  virar regra fixa do robô — assim ele erra menos e depende cada vez menos da IA. A IA nunca dá o selo. (07/12: a lição que a Stella
  ESTUDA sozinha e passa nas travas entra valendo, sem o sim do dono; a lição nova APRIMORA a velha — junta o certo, tira só o errado
  provado.)
- **"A ferramenta sabe fazer, o robô sabe quem é"** (dono 05/12 08:30): a voz e o gesto são ferramentas da Stella; a voz e os gestos
  de cada robô moram na pasta dele.
- **O time** (dono 05/12 15:27–15:48): o dono, as sessões do Claude e o Argus trabalham JUNTOS no mesmo LaFouch Teste, cada um no seu
  aparelho e no seu papel (Argus mede e mostra · APP acha no código · ESBOCO monta o esboço · NUVEM confere os dados) — ninguém mexe
  no que é do outro.

## 2. Por quê (palavras do dono)
- "Tirar esse gargalo, com novas melhorias ao sistema ao vivo, é o primeiro passo antes de tudo" (o carro híbrido).
- "Todas as IAs precisam aprender, a colmeia Stella é o sistema." · "Quanto antes terminarmos, antes ela começa a aprender de nós."
- O gargalo medido em 04–05/12: na sala, o Claude só vê o app quando roda uma checagem (20 s a 1 min); entre duas respostas,
  ninguém escuta o dono; o chat aberto tampa a tela e ninguém navega.

## 3. Princípios (valem em todos os passos)
1. **Cuidado especial** (dono 06:51: "não pode ter erros"): a prova escrita ANTES do código (o que é certo e o que nunca pode
   acontecer) · um passo por vez, com o ok do dono · backup antes de tocar dados (regra 8) · parar sempre num ponto seguro.
2. **O Claude testa SEMPRE, pessoalmente** (dono 08:22: "a Stella é especial pra mim"). Nada é "pronto" sem os 5 sinais: (1) a prova
   escrita antes passa aqui; (2) o envio conferido no GitHub (tools/envia.py); (3) a prova roda NO PC pelo plantão e dá PROVAS OK;
   (4) o Claude OLHA o resultado de verdade (a foto, o arquivo, o registro), não só o "ok"; (5) a resposta diz o que foi e o que
   NÃO foi testado.
3. **Teste primeiro, nada de achismo** (dono 05/12): antes de afirmar uma causa, provar — o "plantão preso por falta de internet"
   de 05/12 era, na verdade, um envio que falhou calado (por isso nasceu o envia.py).
4. **Nós testamos, não o Argus lento** (dono 05/12 09:46): até as mãos novas (§5, Mesa parte 3), a Stella é testada pelas provas
   dela, pelo emulador e pelo PC. "Se a gente não pegar o Argus o quanto antes, todos os outros consertos vão demorar demais" (12:22).
5. **Mundo de teste é seguro**: o emulador, a nuvem de mentira e o APARELHO PRÓPRIO do Argus (o LaFouch Teste no PC, mesmos dados do
   time) — ali ele testa à vontade. O celular do dono e o app oficial: só depois do vazamento fechado. Todo dado do oficial é teste
   (dono 15:55), mas a porta da loja real continua trancada.
6. **A escada** (era "PC potenciador, nuvem reserva", 03/12 e 05/12; MELHORADA 07/12): a Stella MORA na nuvem e fica mais forte com o
   PC (PC desligado = mais fraca, nunca parada). Os degraus: grátis (PC + Groq) → o PLANO DO MÊS do Claude (sem plano · Pro · Max · Ultra
   — o mesmo da conta do dono; as sessões e o Argus PROGRAMANDO) → os créditos de API do mês (os robôs RESPONDENDO) → a RESERVA (comprada,
   só emergência, com teto e aviso). A ESCADA QUE SOMA: quem sobe leva os degraus de baixo junto (eles juntam os fatos e o rascunho; o
   de cima decide e confere; a concordância vira certeza). Clientes sempre pela API. O cérebro, o plano e as chaves são da Stella.
7. **Uma central só** (dono 05/12 09:31): a Central Stella do app; o escudinho do PC não tem tela própria, é atalho.
8. **Uma ordem só para os seis** (dono 05/12 10:36): o relógio de seis — 1 Semp embaixo à esquerda · 2 Titan em cima à esquerda ·
   3 Elia no alto · 4 Lulinet em cima à direita · 5 Laulinet embaixo à direita · 6 Argus na base. Vale no Início e no escudinho;
   a Mesa já segue a mesma ordem no sentido do relógio (o ponto de partida dela se elabora depois).
9. **Ensinamentos sem hierarquia** (dono 05:45): o dono, o Claude e o Opus da Stella ensinam juntos. Meta: capaz de consertar os
   erros futuros, não igual ao Claude.
10. **Orçamento** (era "por conserto", 05/12 07:19; MELHORADO 07/12): o teto é o plano do mês + os créditos do mês; a reserva tem teto
    mensal e avisa o dono na 1ª vez que é tocada (regra 23); as cotas avisam em 80% e fecham o degrau em 100% (work/esbocos/cotas).
11. **Nada publica sem as travas de hoje**: selo do Argus, OK ESBOCO, regras 20 e 21.
12. **Antes de propor, ler o que já existe**: o índice da memória (regra 2), ESTE CADERNO e o app de teste. Lições de 05/12: a Central
    já estava no LaFouch Teste desde a v649; o "Esboços no celular" já estava aprovado desde 02/12; os braços do Argus já eram o
    passo 5 deste caderno — o dono teve que lembrar as três vezes.
13. **Uma peça, um lugar** (regra 12c): o mesmo chat, a mesma câmera, o mesmo ponteiro e a mesma porta para todos — o dono, as
    sessões e o Argus; o que muda é só o tamanho e quem está.

## 4. A casa da Stella (aprovada 05/12 08:30 · FEITA 05/12)
```
work/stella/
  CADERNO.md        este caderno
  casa.py           o endereço de tudo (ninguém conta pastas até a raiz)
  central/          o plantão, a ponte, o vigia, o escudinho (stella.pyw) e o sinal de vida (saude.py)
  cerebro/          a escada (escada.py) e o caderno de lições (caderno.py)
  memoria/          o índice da memória
  provas/           as provas da Stella (o PC roda todas no pedido "stella")
  ferramentas/      voz, gesto
  robos/            argus, semp, titan, elia, lulinet, laulinet
work/esbocos/  work/kit/  work/obsoletos/
```
- Mudança feita só de caminhos (98197f05e6 + 7bd7e2ecc8): a prova da casa confere que só o caminho mudou, que nada sumiu, que ninguém
  monta caminho em pedaços e que o histórico só cresce. O PC foi alinhado às 10:20.
- Os robôs: a ficha comum em robos/COMO-SAO-OS-ROBOS.md e a identidade de cada um em robos/<robô>/identidade/ (cad9eca832).
- **O PC (D:\Stella, dono 13:29: "a Stella tem que estar pronta antes do Argus"):** o endereço do PC só existe no casa.py (pc_central,
  pc_ferramenta, pc_aprendizado_voz, pc_robo); ninguém escreve D:\Argus à mão (a prova da casa barra). D:\Stella\central = a caixa ·
  ferramentas\voz (qwen-tts, dados\vozes-paraguai, aprendizado = o banco de erros) · ferramentas\gesto\LivePortrait ·
  robos\<robô>\vozes e gestos · _para_apagar\ (o dono apaga). O escudinho (%LOCALAPPDATA%\Stella) leva a casa junto.

## 5. O caminho
**A ORDEM GRANDE (dono 07/12 noite):** (1) a RÉGUA da voz — a escola, as 7 matérias nas duas línguas → (2) o GERADOR aperfeiçoado (plano D,
as 5 travas) → (3) a VOZ e os OUVIDOS do Argus (a régua vira o ouvido real: quem fala e o que quer) → (4) o CÉREBRO (as melhorias
aprovadas; "não ser mente fechada") → (5) TODOS os outros robôs e os papéis deles (o dono já planejou) → (6) a SUPER LIMPEZA (§10) —
"é certeza que eles vão vir bugados". O vazamento (passo 4) continua para quando o laboratório for ao oficial.
**A ORDEM DE AGORA (APROVADA pelo dono 08/12 noite, no chat da ESBOCO; substitui a "ordem nova" da madrugada — "com o Argus completo
e a mesa terminada, fica super fácil resolver os bugs, implementar as coisas e testar tudo"):**
(1) DESTRAVAR O TESTE — a NUVEM põe o lafouch-teste.web.app no ar (sem isso nada se prova no celular do dono) →
(2) TERMINAR O CÉREBRO — a prova de raciocínio 18/18 (errou → conserta → só então roda de novo; nunca repetir a rodada sem conserto),
depois ligar o B2 (vários passos) e o estudo, provados na mesa →
(3) TERMINAR A MESA — o chat único e a reunião única no Teste, provados no celular do dono →
(4) O DESENHO — o cartão do Argus (as 8 câmeras) e a sala de reunião (desenho antes, regras 10–11) →
(5) O ARGUS PROPÕE O RENASCER (a bateria dos olhos; sem "Fênix diária" — dono 08/12) →
(6) OS APROVADOS QUE ESPERAM — revistos e ordenados por prioridade com o dono.
Depois: os ROBÔS → as VOZES (a régua segue EM PARALELO) → as ANIMAÇÕES → a SUPER LIMPEZA no fim.

### Feito (05–07/12) — implementado, bugado em partes (os defeitos vão para os passos da ordem)
- **Os passos 1–3** de 05/12: o índice da memória · o sinal de vida do PC e o escudinho · os olhos e ouvidos do Argus na sala.
- **A MESA, as 5 partes:** a Reunião (v655 em diante, OK ESBOCO) · a porta das sessões (crachá = o código da sala; MESA SEM PRAZO — o
  crachá se renova sozinho) · o aparelho e as MÃOS do Argus no PC, com o ponteiro, e a MESA EM VÍDEO V1 (v666–v667: um ponteiro só
  com vídeo ao vivo; o ponteiro anda até a aba) · o esboço abre dentro do app e "‹ Início" na Reunião (v665) · a visita. A escuta das
  sessões só acorda quem o dono chama pelo nome (regra 1d) · a FÊNIX (a sessão pesada renasce sozinha, regra 1e).
- **UMA STELLA SÓ** (dono 07/12 04:47: "a Stella é a colmeia, MORA na nuvem e fica mais forte com o PC"): o cérebro na nuvem de teste
  (stellaAprendizado, stellaMemoria; cerebro/guarda.py — uma cópia em cada máquina, nada se perde sem internet, nunca falha calado) ·
  as chaves do Groq e do Claude no cofre do teste · o corpo da nuvem (B8) e a presença do PC · um atendimento só (vigia.atende) e uma
  regra só de "para quem é" (central/quem.py) · prova_uma_stella 13/13.
- **O cérebro com prova:** a PROVA DE RACIOCÍNIO (12 casos do Argus nascidos dos erros reais; 12/12 no PC) · a trava das mãos que não
  apaga a resposta certa · a ATA da reunião (o cérebro escreve; falta a tela da APP).
- **Cada robô tem a sua voz** (robos/<robô>/voz; a régua é da Stella e só lê).

### Agora (ordem nova de 08/12): o CÉREBRO — e, EM PARALELO, a RÉGUA DA VOZ, a ESCOLA (work/esbocos/voz-qualidade/ESBOCO.md)
A régua da Stella é UMA escola: cada problema da voz é uma MATÉRIA (identidade · som limpo e soar humano · pronúncia · entonação ·
ritmo · sotaque regional · personalidade), com a metodologia que acertou o sotaque — estudar nativos, sem regra · a pista no lugar certo
· o controle · a prova em quem ela nunca ouviu, com "dúvida" · o ouvido do dono por último. DUAS aulas, português e espanhol, cada uma
com o SEU professor (o contraste entre as línguas também é aula). O GABARITO é dado e se ajusta (gabarito_entonacao.json): "não precisa
corrigir, é só ajustar o gabarito". BOLETIM (07/12 noite): sotaque ✓ · identidade ✓ · som limpo: corte, estouro, metal ✓ (falta chiado e
estalo com os livros limpos) · entonação estudando (a mesma frase de 2–3 jeitos 80% es / 86% pt; cada pedaço sozinho ~70%) · pronúncia,
ritmo, sotaque regional e personalidade a começar. Depois: montar no lugar dela (ferramentas/voz/regua), a correção ligada ao gerador
("não é díax, é días"), a dúvida vira pergunta ao dono, a Stella pede certo (receitas), o boletim.

### Esperando a vez (aprovados)
- **O cérebro (4)** — é o "Passo 7 · o cérebro que aprende" de 05/12, MELHORADO: conhecimento desde o dia 1 (o índice, os erros e as
  lições, os manuais, o histórico) · o ESTUDO DIÁRIO de 05/12 (de dia trabalha e anota; a placa livre pratica; de madrugada treina; de
  manhã a prova — só troca se melhorar; o pedido do dono pausa na hora; a placa 4060 Ti 8 GB + 64 GB, voz e cérebro revezam) virou o
  ESTUDO AUTOMÁTICO (07/12: o PC em passos pequenos que se conferem + a sobra do Groq e, sob o pedido do dono, a sobra do Claude) ·
  pensar e conferir = EXERCÍCIO (o estudo quieto) · as 7 ideias (lição nova APRIMORA a velha, sem apagar o certo) ·
  o estudo automático e A STELLA ESTUDA SOZINHA (os 6, cada um na sua área; Elia: a Bíblia em português) · a ESCADA QUE SOMA (três
  cérebros) · a ESCADA QUE SEGUE O PLANO DO MÊS (sem plano/Pro/Max/Ultra; os créditos do mês; a reserva com teto) · a SOBRA DO CLAUDE
  ESTUDA sob o pedido do dono · NÃO SER MENTE FECHADA (o print da mãe: a regra "não inventar" vale para fatos, não para a gentileza).
  O cérebro é da Stella; o Argus programa como as sessões, pedindo a ela.
  **O BOLETIM DO CÉREBRO (08/12):** FEITO — a escada que SEGUE O PLANO DO MÊS (cotas: bolsos, Titan) · os DEGRAUS por pergunta (a certeza)
  · a ESCADA QUE SOMA (Groq e PC juntos; o Claude decide com os fatos e os rascunhos) · NÃO SER MENTE FECHADA (pessoas × fatos; repensar;
  2 casos na prova) · a STELLA ESTUDA SOZINHA (4 faixas, a lista dos casos, o estudo com fonte e exame, o ciclo) · a sobra que estuda · a
  conta exata e a conferência do Titan · B1 (o cérebro) · B5 (o aprendizado: casos, aprende/esquece, lições). FEITO 08/12 — o ponto 2 refeito (a conferência como EXERCÍCIO, juntada à escada nova; o estranho vira estudo quieto). FALTA — B2 (o ciclo
  olha → planeja → toca → CONFERE, vários passos) · B3 (as ferramentas NA CONVERSA: a memória, o mapa, o que mudou hoje) · B4 (os 10
  conhecimentos) · B6 (o PLACAR por habilidade) · B7 (o treino do modelo do PC, depois) · a CONFERÊNCIA INTELIGENTE do Argus (o selo,
  3 partes) · o Argus lê as páginas de cobrança · a memória só (uma porta) · ligar tudo (NUVEM e PC).
  (d) ATUALIZADA 08/12 (dono): não é mais "escolher UM degrau" — é o ROTEADOR QUE APRENDE em cima da escada que soma: por TIPO de
  pergunta (conta, tela, pessoas, regra, toque…) ela guarda como o par grátis (Groq + PC) se sai (a prova, a auditoria, os vereditos do
  dono) e decide a cada pergunta, conforme o que está DISPONÍVEL agora: só o par · o par + o Claude conferindo · o Claude direto.
  (f) ATUALIZADA 08/12 (dono: "o resumo precisa ser MUITO bem elaborado — vocês farão parte da memória e as Fênix precisam dos detalhes"):
  a MEMÓRIA EM CAMADAS que nunca perde — (1) o bruto fica INTEIRO para sempre (a lista viva, as atas, os casos, os commits); (2) os resumos
  em camadas (o dia → o assunto → "onde estamos"), cada linha com o LINK para o bruto de onde veio; (3) a PROVA DA MEMÓRIA: um banco de
  perguntas sobre as decisões do dono ("qual a ordem?", "o que é a planta?", "quem escreve o plano?") — o resumo novo só entra se responder
  TODAS (como a lição que não pode piorar a prova); (4) a Fênix lê o "onde estamos" e BUSCA o detalhe no bruto pelo índice quando precisa.
  (h) AS SESSÕES SÃO PARTE DO CÉREBRO (dono 08/12: "acrescentar justamente isso na melhoria do cérebro — vocês vão ser parte da memória
  e parte do Argus"): cada sessão (os 8 OLHOS do Argus, .claude/agents/) lê e ESCREVE na MESMA memória da Stella — uma porta só (a busca do
  índice) para ler; o que o dono decide vai na hora para o bruto; o que a sessão aprende (um conserto, uma causa, uma receita) vira lição do
  cérebro como as dos robôs (com fonte e prova); a sessão nasce do "onde estamos" + busca, trabalha curto e o que fica mora na memória — as
  Fênix renascem dela, sem esquecer. O mesmo cérebro para os robôs e para as sessões.
  (i) AS REGIÕES DA MEMÓRIA (dono 08/12: "o cérebro tem várias regiões da memória"): UMA memória (uma porta só), com regiões, e a Stella
  USA o que aprende a cada pergunta: · os FATOS e as decisões (o que o dono decidiu, o mapa, os documentos — o índice) · os EPISÓDIOS (cada
  conversa e o que deu certo ou errado — os casos, as atas) · as HABILIDADES (o como fazer — as lições, as receitas; o 100% repetido vira
  programa) · a de TRABALHO (a conversa de agora, o "onde estamos" — curta) · o CORPO (o estado dela: o plano, as cotas, a saúde dos
  degraus, a placa) · cada ROBÔ usa a região da área dele, mas o cérebro é um só — e as sessões leem e escrevem nas mesmas regiões (h).
  SEM MISTURAR (dono 08/12: "como tratar bem um cliente não deve interferir em como resolver um bug no código de um botão"): toda lição
  nasce com a ÁREA dela (atendimento, finanças, conferência, código do app…) e só entra na hora de pensar quando a pergunta é daquela área;
  outra área só a usa se a lição disser que a TOCA (ex.: um preço errado na tela = conferência E finanças); e ela só entra valendo se a
  prova de CADA área que ela toca não piorar.
  AS 7 IDEIAS (07/12, aprovadas): (a) os vereditos na nuvem — FEITO (aprende pela guarda) · (b) a SAÚDE DOS DEGRAUS na nuvem — FEITO 08/12 · (c) a lição nova APRIMORA a velha — FEITO 08/12 (+ as áreas não se misturam) · (d) o ROTEADOR QUE APRENDE
  (por tipo, com a auditoria por amostra) — FEITO 08/12 · (e) a ATA vira memória — em parte (ata.py) · (f) a MEMÓRIA EM CAMADAS com a prova da memória — FEITO 08/12 ·
  (g) a certeza — FEITO; "sem certeza, diz ao dono e vira estudo" — FEITO 08/12. E a RECEPÇÃO da mesa pela Lulinet e a ATA pela
  Laulinet (06/12 22:27, para gastar menos) — com a mesa. NOVO 08/12 (o dono: "e se o PC e o Groq concordam mas estão errados?"): a
  AUDITORIA POR AMOSTRA — uma parte das respostas em que os dois concordaram vai ao Claude (com a sobra) para conferir; o tipo de pergunta
  em que os dois erram JUNTOS passa a subir sempre · o que o código confere (conta, botão que existe) é conferido pelo código.
  **+ 08/12 (dono), os DEGRAUS e o MÊS:** cada pergunta no degrau certo (o simples no Groq/PC ou no Haiku do plano; o Opus só no pesado;
  na dúvida, sobe; quem responde ao dono é o robô que faz o trabalho — o degrau fica por baixo) · o MÊS RUIM (sem dinheiro para o plano):
  não param os avisos da loja, o Argus vigiando e o atendimento aos clientes (PC + Groq); a programação pesada espera numa fila à vista;
  a reserva só em emergência · o AVISO ANTECIPADO ("o plano vence dia X; neste ritmo acaba dia Y") é do TITAN (finanças) · o que o Opus
  resolve vira RECEITA na memória (uma melhoria da memória que já existe: ela fica mais inteligente com o tempo e depende menos do Claude
  nos meses ruins) · a SOBRA QUE ESTUDA: ela consulta o dono; se ele esquecer, faz a conta (ex.: 50% numa quinta, renova no sábado, as
  pendências acabaram) e estuda; o último pedaço (ex.: 10%) o dono decide; o mesmo para os créditos grátis do plano; o pedido do dono
  para o estudo na hora.
  · **O ARGUS LÊ AS PÁGINAS DE COBRANÇA (dono 08/12: "eu AMEI"):** uma vez por dia, no navegador do PC (logado, protegido), só LENDO —
  o saldo da Anthropic, os créditos do Google (até 31/01/2027), o uso do plano Claude, o domínio do site — e conta ao TITAN, que compara
  com a conta da Stella (a conferência semanal vira automática) e só chama o dono se não bater. A conta da Stella (escada.custo, com a
  memória rápida) e a conferência do Titan (cotas.semanal/confere_real) já estão feitas.
- **A MESA NOVA (dono 08/12; vem depois da voz e do cérebro, junto dos robôs)** — o dono passa a ficar o tempo todo no app LaFouch
  (o app do Claude vira a "sala de máquinas"):
  · **O CHAT ÚNICO — APROVADO 08/12** (mapa §1 chat-único; work/esbocos/chat-todo-lugar/; Fila 130): uma conversa com todos, a barra
    presa embaixo em todas as telas, o robô fala de onde está (topo como o WhatsApp · a câmera · o ponteiro), vários de uma vez,
    a notificação em segundo plano.
  · **UMA MESA SÓ:** a Reunião vira o ESCRITÓRIO do Argus (a mesa de trabalho dele, com os olhos); as sessões são os OLHOS do Argus
    (a Fênix = o olho renascendo); a réplica no PC (sem PC, sem réplica; a réplica do laboratório quando o dono pedir); os ponteiros
    presos ao lugar, só com o nome; os robôs na tela do dono e a câmera para ver o trabalho de fora; o Semp no giro, como um time.
  · **O ARGUS GERENTE:** sempre de pé, acorda a sessão certa quando algo fica pronto (o dono deixa de ser o despertador) e garante que
    TODA mensagem do dono tem resposta ("está no meio de um trabalho, recebe ao terminar"); a STELLA = a SUPER ROBÔ, a fusão Claude + Groq + PC com a
    super memória (dono 08/12: "é Stella super robô") — o que uma sessão aplica, a Stella aplicou; o Argus é o gerente.
  · **OS DEGRAUS NA CONVERSA:** a mensagem chega primeiro ao degrau barato (Groq; o Haiku pelo plano Max) — "falta muito?" ele responde
    lendo o andamento anotado ("etapa 67 de 274"); o Opus só no trabalho pesado; na dúvida, sobe.
  · **O LABORATÓRIO COMPLETO (o círculo fechado):** app E site (o painel do site no app + o canal de teste do site; a nuvem é da sessão
    NUVEM); 8 telas = os 8 olhos (o dono pede ao Argus o que quer ver, sem botões) — base das conferências inteligentes.
    O FLUXO DO BUG: o trabalho normal vai direto ao oficial; o que BUGOU → quem publicou reverte (ex.: o Semp) → o dono fala com o Argus
    (ou o robô avisa) → o Argus prepara o laboratório e o backup → o LaFouch Teste pega a cópia → a cirurgia testada junto com o dono →
    o patch corrige SOMENTE o bug (dado: só a mudança, nunca a cópia inteira) → o desfazer do Argus volta o código e só o que o patch mexeu.
    Os dois testes: TOCAR e ver no oficial (seguro) × a CIRURGIA só no Teste. Pedido do dono (ex.: excluir um produto) o robô faz direto —
    o desfazer e os backups de emergência seguram.
  · **A PLANTA E O SELO:** o esboço NÃO é um app inteiro — é o RETRATO × a PROPOSTA, tela por tela, + vídeos curtos onde há movimento
    ("como o engenheiro civil e o arquiteto com os planos"); o Argus e os olhos constroem por ela; o Argus gerente confere com as regras
    rígidas dele contra a MESMA planta (a conferência inteligente) e só dá o SELO se cumpriram — a planta aprovada = o gabarito do selo.
    Os 3 bugs do "Esboços na mesa" (v667: reinicia o app, não dá para sair, não era o planejado) nascem de carregar um app inteiro.
  · **O ESBOÇO CHEGA COMO NO WHATSAPP (dono 08/12, quando a sessão for olho do Argus):** o olho manda a planta pelo CHAT ÚNICO — a
    mensagem traz as fotos Retrato × Proposta e o vídeo curto ali mesmo (com o app fechado, a notificação); o dono abre, olha e RESPONDE
    àquela mensagem (como o "responder" do WhatsApp: a resposta leva junto qual esboço era e vai direto para o olho que mandou) —
    "Aprovado" / "ajusta X"; um toque e a sessão está chamada, sem copiar nada nem trocar de app.
  · Tudo isso condiz com a SUPER LIMPEZA (§10) — "mais uma vez tudo planejado".
- **O ouvido real dos robôs:** o microfone (o da Reunião precisa de conserto) · sem gravações, só o aprendizado · a identidade diz
  QUEM fala, a entonação o que a pessoa QUER.
- **A Central Stella** (§6) · **as melhorias do Argus que sobrarem** (diagnóstico em work/esbocos/argus-melhorias/DIAGNOSTICO.md) ·
  **o vazamento** (passo 4: o oficial zerado na 5.17.0 — reproduzir no mundo de teste antes de ir ao oficial).

## 6. A Central Stella
- Existe no LaFouch Teste desde a v649: Pendências | Máquinas; Máquinas = Ferramentas da Stella (Vozes) · os seis · o robô escolhido
  (o que faz, Pausar) · Últimos estudos — o desenho que vale é work/esbocos/super-patch/esboco_voz_central.jpg.
- Dados primeiro, a tela depois (dono 10:55): o PC já conta o estado; a aba Máquinas ainda não lê a nuvem ("sem notícia") — entra
  com a interface da Central (dono 11:09), junto com o Religar e o estado honesto ("conferências pausadas", não só "pausado").
- O app La Fouch do Windows (para o clique do escudinho abrir a Central) vem depois da interface (dono 11:09).

## 7. Os primeiros exercícios do Argus (dono 07:19: "são os exercícios perfeitos")
Do retrato da v653 × aprovado: (1) "Titan · 3 urgentes" com 1 bolinha vermelha e 3 amarelas · (2) "Margem da loja em 2,0%" com a 2ª
linha cortada (L4) · (3) "Conferir o caixa" e "Caixa de hoje não bate" com a mesma frase · (4) "Natal" sem › · (5) linha da pendência
em 2 linhas sem hora (aprovado: 1 linha + hora) · (6) Sala do Argus com "entre na nuvem em Ajustes…" no lugar dos números ·
(7) o globo da Mesa maior e mais alto · (8) Vozes: o resultado some ao voltar · (12 × 11) o sino que não bate — conserto aprovado
02/12 (work/esbocos/notif-lida-ao-abrir), ainda não implementado.
Vistos ao vivo em 05/12 11:24–11:43 (v653): (10) dentro da Stella não há como sair — **Mesa parte 5** · (11) a tela Vozes fica em
"procurando o PC…" com o dono logado (a causa está para confirmar) · (9, 12) as mãos não navegam nem chegam à Central — **Mesa parte 3**.

## 8. Limites honestos
- O cérebro local (7–8B em 8 GB) fica bom no repetitivo e conhecido; o inédito sobe na escada.
- Conhecimento não é habilidade: consertar sozinho vem dos casos, da prática e do treino.
- O Opus da Stella não tem a conversa do Claude: trabalha com o pacote, este caderno e os documentos. Por isso o caderno é a peça central.

## 9. Em aberto (perguntas ao dono)
- ~~A caixa "Fale com a Stella…": vem junto da Mesa ou depois?~~ Respondida pelo CHAT ÚNICO (08/12): uma conversa só em todo lugar.
- Passo 0 do laboratório: manter o mesmo pacote byte a byte (opção A)? uma porta só do laboratório no Início?
- A Mesa da Stella: o ponto de partida dos seis lugares — elaborar depois.

## 10. A super limpeza (projeto próprio, depois da Mesa)
- **QUANDO (dono 07/12 noite):** só DEPOIS de a régua → o gerador → a voz e os ouvidos do Argus → o cérebro → TODOS os outros robôs e os
  papéis deles ("decidi fazer isso tudo antes da super limpeza, porque é certeza que eles vão vir bugados"). Antes era "o Argus 100%
  antes dela, como molde" (05/12 14:43); agora são os seis.
- O que o dono quer: "Toma MUITO cuidado para não excluir semanas de progresso" · "uma pasta limpa somente com o que está aprovado,
  e esse aprovado é substituído" (regra 7) · "assim TUDO funciona direitinho, e todo o lixo vai embora" (11:12).
- Por que a limpeza costuma tirar o importante: decide-se pelo sinal errado ("alguém aponta?", "é velho?"); o importante (estudos,
  ferramentas, o porquê) costuma não ser citado; quem limpa não abre o conteúdo; nada nasce marcado.
- O jeito: (1) marcar sem mover — cada pasta que o mapa aponta ganha a etiqueta "aprovado em …; o arquivo que vale é …"; (2) item por
  item, juntos: abrir, ler, mostrar ao dono com o motivo, só então mover para work/obsoletos, com backup; (3) trava no Argus: quem
  substitui um aprovado move o velho no mesmo passo; (4) o que nasce, nasce marcado (aprovado / estudo / rascunho).
- **A casa limpa também para o APP, o SITE e a NUVEM** (dono 11:11), com o método da casa da Stella: desenho primeiro · só caminhos ·
  prova antes e depois · histórico só cresce · cada área pela sua sessão · backup e selo · uma área por vez, a de menor risco primeiro.
  O laboratório nasce limpo (passo 0) e a limpeza do app verdadeiro fica muito mais fácil (dono 15:54).
- Achados guardados: o mapa aponta 21 pastas de esboço · argus-sinal-destino.jpg É citado e argus-aro-banco é estudo de base — ficam ·
  39 arquivos com o endereço por extenso (/home/claude/lafouch) → casa.raiz() · separar os 103 resultados por robô (7 do Argus,
  1 do Semp, 49 sem robô certo) · a limpeza inteira vira caso do caderno.

- 08/12 · DUAS CONTAS ANTHROPIC (dono): o PLANO fica na conta pessoal (Max agora, Ultra depois; créditos US$ 100 ligados à "Jamal's Individual Org" pessoal; chave stella-plano, vence 15/12/2027) = ANTHROPIC_API_KEY / cofre stella-anthropic. A RESERVA (US$ 10, emergência) fica na conta da loja = ANTHROPIC_RESERVA_API_KEY / cofre stella-anthropic-reserva (vence 03/12/2027). A chave segue o bolso (escada.chave_do_bolso); sem saldo fecha só a conta que recusou. Prova: provas/prova_duas_contas.py 7/7.
- 08/12 · IDEIA DO DONO (via ESBOCO): A CASA DA STELLA = um projeto Google só dela, com duas portas (oficial pela barra + digital; laboratório livre). Esboço pedido à NUVEM; a mudança junto com a ponte oficial→Stella. Por que: o teste volta a ser só laboratório; o oficial sem robô em obra; as chaves ficam onde ela mora.
- 08/12 · CORRIGIDO (dono, depois de entender): NÃO sai do GitHub inteiro. O proibido (GitHub Pages limits, conferido 15/11) é só a HOSPEDAGEM comercial no GitHub Pages. Saem só DUAS coisas: (1) o site — já entregue pelo Cloudflare; falta desligar o GitHub Pages do catalogo; (2) as atualizações do app (version.json no GitHub Pages) e o APK (releases) → Firebase Hosting (plano aprovado 30/11). O CÓDIGO fica no GitHub (privado; permitido): as sessões da nuvem, o backup e o ponto de encontro continuam. Ordem: a casa da Stella primeiro.
- 08/12 · CASA DA STELLA: passo 1 feito (lafouch-stella criado, Firebase, cobrança). Ordem: hospedagem do app → casa (passos 0, 2…).
- 08/12 · CHAVES (dono): 6 chaves, cada lado a sua — Groq PC + Groq nuvem; Claude reserva PC (ANTHROPIC_RESERVA_API_KEY) + reserva nuvem (stella-anthropic-reserva), conta da loja; Claude plano: stella-plano-pc no PC (ANTHROPIC_API_KEY) + stella-plano na nuvem (stella-anthropic), conta pessoal (org ca9c54e9…), as duas vencem 15/12/2027. Cópias da nuvem: cofre do teste (até a mudança) e da casa lafouch-stella (copiadas 08/12). Antigas no oficial (GROQ_KEY, ANTHROPIC_KEY) saem no fim da mudança.
- 08/12 · ESCOLA NO PC (dono: "MUITO boa ideia"): estudo longo (extrair o livro, treinar, provas grandes) vai para a PLACA DO PC pelo pedido "estuda" (central/estuda.py, um de cada vez, voz primeiro), não mais no contêiner da nuvem — o contêiner reinicia sozinho e o estudo caía (08/12 05:55 o espanhol parou em 6464/11000; retomado). O contêiner fica só para conta curta. O que precisa do PC: o /tmp/cv22 (livro, cache) passa a morar em D:\Stella (o PC copia na 1ª vez).
- 08/12 · A TRAVA (o dono corrigiu minha leitura): é por PAPEL — a mesma sessão não trabalha no PC e na nuvem ao mesmo tempo (conflito); o PC tem preferência; papéis diferentes trabalham em PARALELO (senão o PC vira uma fila gigante). Quem pega marca no status.
- 08/12 · ESBOÇO "as sessões potenciadas pelo PC" (work/esbocos/sessoes-potenciadas/ESBOCO.md) — a mesma lógica dos robôs: a sessão mora na nuvem (o chat que o dono vê), o PC é o músculo por pedido (claude -p numa pasta por papel, ramo próprio; a sessão confere e junta); PC desligado = mais fraca mas continua. Substitui os 8 olhos colados à mão e a trava. Esperando o dono.
- 08/12 · APROVADO: as sessões potenciadas pelo PC (o "ESBOÇO" acima). Parte 1 (PC) na Fila.
- 08/12 · DONO (correção do aprovado): os 8 OLHOS são parte do ARGUS, que é parte da STELLA (olho – nuvem e olho – PC = o mesmo olho do Argus).
- 08/12 · O CIRCUITO DA STELLA (work/esbocos/sessoes-potenciadas/circuito.png; a fonte é circuito_gera.py, que escreve o circuito.html e o png — com as fontes de cada ligação no cabeçalho): o desenho de referência para o futuro — a Stella (núcleo e memória), o Argus e os 8 olhos (– nuvem/– PC), os 5 robôs + o Argus (o 6º), o dono, a loja (mudar só com a digital), o código (GitHub privado), o PC (plantão, olho – PC, pasta, placa), a marcha automática e o ciclo. Atualizar AQUI quando algo mudar (um lugar só).
- 08/12/2026 · DONO: O TETO DA RESERVA AUTOMÁTICO = REGRA A ("se eu estou disponibilizando esses créditos é porque pode usar; eu falo no momento quanto é para usar, como no ElevenLabs"): teto_reserva = o SALDO da conta da loja (o Console), lido pelo Argus nas páginas de cobrança; a cada recarga o Titan aplica sozinho; o dono pode dizer na hora "usa só X" (vale por cima). O plano e o dia também passam a ser lidos pelo Argus no claude.ai (a troca para o Ultra sem o dono mexer). Precisa: NUVEM liberar a escrita do stellaCotas/plano ao crachá do Argus PC com fonte "pagina" + lido_em; PC: a leitura das páginas (argus-le-paginas, parte 3). Hoje o dono gravou à mão: max · dia 12 · teto 10.
- 08/12/2026 · DONO (a sobra, afinada): o dia da renovação é o prazo ABSOLUTAMENTE final (os créditos e o limite da semana não passam: hoje o Max está em 79% da semana). A Stella só usa a sobra para estudar quando o dono NÃO está trabalhando em nenhum projeto — o ARGUS percebe e avisa na Central ("sobra X · renova em <dia e HORA> · posso estudar?"); normalmente o dono manda usar. "Até a última gota": ex. sexta à noite com a renovação sábado às 4h → aproveitar até o fim; por isso a hora EXATA da renovação (lida pelo Argus na página) conta, não só o dia. Vale para os créditos de API e para o limite da semana do plano.
- 08/12 · A QUEDA DA PROVA DE RACIOCÍNIO (12/12 → 10 e 7 de 14 no PC): CAUSA — sem o plano gravado, o Claude nunca decidia; quando o Groq e o PC discordavam, a escada que soma ficava com a "certeza" que cada um dizia de si, e o PC pequeno se dava 0,95 e respondia por cima do Groq (o "Conferido.", o português no lugar do espanhol, o "Abrindo Câmbio"). CONSERTO: sem o Claude, vale o mais forte na ordem da escada (o que serve primeiro) — prova_soma_sem_claude 4/4 (o código velho dá 3/4). E o ciclo quebrava (KeyError area): as notas dos exercícios do Argus e a fila do estudo usavam o mesmo arquivo (estudo.jsonl); agora o exercício tem o placar dele (exercicios.jsonl) e a fila devolve o que caiu errado — prova_estudo 45/45.
- 08/12/2026 · DONO: (1) CONFERÊNCIA INTELIGENTE — liberada a PARTE 2 (a escolha pelo PEDIDO: as telas vêm do item da Fila/esboço aprovado; o mapa só confere "mexeu além do pedido"); (2) a ORDEM DOS ROBÔS no cérebro novo: Titan → Lulinet → Semp → Laulinet → Elia (work/esbocos/robos/PLANO.md); (3) a ELIA usa AS DUAS traduções — português (Almeida) e espanhol (Reina-Valera), conforme a língua da conversa (edições de domínio público, texto exato).
- 08/12 · CONFERÊNCIA INTELIGENTE PARTE 2 FEITA (ESBOCO): motor/escolha.py (pelo_pedido + mexidas + telas_do_pedido), porta.py rapida --pedido <item da Fila> | --telas; o item da Fila diz as telas na linha "Telas: A, B"; prova_escolha_pedido 13/13. Falta a parte 3 (o selo inteligente), com o ok do dono.
- 08/12 · CONFERÊNCIA INTELIGENTE PARTE 3 FEITA (ESBOCO): porta.py inteligente --pedido <item> = a completa só nas telas do pedido (+ o que o mapa acusar + o Início) → o selo INTELIGENTE, que só vale sobre o último selo COMPLETO; vira a completa sozinha quando a escolha manda; o passeio, o Android e o mapa só na completa de verdade. prova_selo_inteligente 13/13 (o mapa real de Início, Câmbio e Ajustes). Falta: a prova de ponta a ponta no PC.
- 08/12 · DONO: as portas da casa (passo 4) só vão ao OFICIAL junto com a tela do "sim" com a digital (passo 5, APP) — até lá ficam provadas no emulador, sem nada no oficial.
- 08/12/2026 · DONO: "vamos começar" — APROVADO o esboço work/esbocos/cerebro-final (o cérebro até o fim, ANTES dos robôs): B3 → B2 → B4 → a memória com uma porta → ligar tudo; o B7 (treino do modelo do PC) fica por ÚLTIMO e opcional. B3 FEITO (ESBOCO): cerebro/ferramentas.py (memoria · casos · mudou_hoje · tela · botao, só leitura, no máximo 2 por mensagem, "não achei" = diz que não sabe); a conversa do Argus consulta em vez de levar tudo enfiado (o caderno curto, o time saiu); 4 casos novos na prova de raciocínio (18). Provas aqui: prova_ferramentas 14/14 e as do cérebro sem queda; falta o cérebro de verdade no PC.
- 08/12 · CÉREBRO (cerebro-final): B3 feito · B2 preparado (não ligado) · B4 feito (os 10 conhecimentos, work/stella/conhecimentos) · a memória com uma porta feita (a busca lê a casa na nuvem e os resumos do dia). Falta: a nota da prova de raciocínio no PC (18 casos) → ligar o B2 e o estudo sozinho; o B7 por último.
- 08/12 · PROVA NO PC (18 casos): com o Claude 14/18 (antigos 11/12), sem 13/18 (antigos 10/12). CAUSAS (consertadas, ESBOCO): (1) a resposta do Claude em JSON passava de 400 pedaços e chegava cortada ("não deu para ler", o Haiku doente) → teto 1500; (2) o Groq pausado pelo limite do MINUTO deixava o PC sozinho valer → com o Claude, ele confere o rascunho (o Groq fora pelo DIA continua: o PC é a reserva); (3) a prova não ligava o caderno das cotas como o plantão → liga. prova_soma_sem_claude 7/7. Falta: a NUVEM liberar placar/roteador/saude na casa (403) e o PC rodar de novo.
- 08/12 · A REGRA DO DONO (lembrada por ele): "usa PC + Groq + Claude; se o Groq cair, continua normalmente usando PC + Claude, e vice-versa" → na escada que soma, caiu um dos dois de baixo (por QUALQUER motivo), o que sobrou + o Claude seguem (o Claude confere o rascunho); só sem créditos o que sobrou vale sozinho. prova_soma_sem_claude 8/8, prova_cerebro 46/46.
- 08/12 A ESCADA INTELIGENTE (dono: "ele decide exatamente o que precisa"; "o menor gasto para os mesmos resultados"): a ROTA conta os pedaços antes e começa no degrau do Claude de menor gasto esperado (preço × chance de resolver, aprendida por tipo); a consulta pedida pelo Groq/PC não vai ao Claude; quem sobe recebe o rascunho do de baixo e confere; cada resposta traz a conta (US$, pedaços). escada.py; prova_escada_inteligente 15/15. Falta a prova de raciocínio no PC.
- 08/12 O HAIKU TAMBÉM ERRA (dono: "se até o Haiku errar fica difícil"): uma amostra do que um degrau pago resolve vai ao de cima conferir em segundo plano (30% até 10 conferências no tipo, depois 10%); a chance do degrau = aceitar × estar certo quando aceitou — o tipo em que o Haiku erra com certeza passa a começar no Sonnet sozinho. prova_escada_inteligente 17/17.
- 08/12 SESSÕES POTENCIADAS partes 1+2 escritas (central/trabalho.py + status.py pede-pc/pc/para-pc): a sessão pede, o plantão roda o olho–PC (claude -p, login do plano, nunca a API), o resultado volta no ramo pc/<papel>/<id>, a sessão confere e junta. prova_trabalho 19/19. Falta o PC: Claude Code no Ubuntu + religar o plantão + o 1º pedido.
- 10/12 · A MEMÓRIA SEM TETO (dono 10/12: "investir pesado" no estudo; ESBOCO): o `cerebro/guarda.py` cortava cada caderno nas últimas 1.500 linhas ao mandar à nuvem — o estudo grande cairia. Agora o caderno segue em PÁGINAS (`<documento>`, `<documento>-p2`…; a página fecha em 400 mil bytes; só a página que mudou é mandada; a página 1 é o documento de sempre, nada migra). Prova: `prova_cerebro_nuvem.py` 19/19 (5.000 lições, dois corpos, encolher, sem internet). As regras da casa aceitam as páginas `-pN` (10/12 07:22, autorizado pelo dono; origem no `firestore.rules`, `caderno()`; casa_vivo 58/58 no emulador; publicado SÓ no lafouch-stella — anterior: ruleset 33fe0d86). E os dois corpos (PC e nuvem) precisam do código novo antes de um caderno passar de uma página.
- 10/12 · O ASSUNTO MUDOU (dono 10/12: "se mudar esse estudo, ela reaprende somente esse assunto"; o "descubra seu formato" virou o provador virtual; ESBOCO): o item do estudo ganha `assunto` (o nome curto da coisa, nas palavras do dono; `estudo.poe(..., assunto=)`), a lição herda. `estudo.mudou(assunto, nota)`: as lições desse assunto que a Stella estudou viram `aposentada` (guardadas, fora de uso, como a `aprimorada`) e os itens dele voltam à fila com a nota do que mudou (a pergunta do reestudo leva a nota); a lição do DONO não cai sozinha. O dono diz na conversa: "Argus, mudou: <frase>" (`aprende.comando`; com dois-pontos, para "o que mudou hoje?" continuar conversa) — cai todo assunto cujo nome está inteiro na frase, de todos os robôs, e a resposta diz o que caiu. Prova: `prova_estudo.py` 53/53 (8 casos novos). NÃO FEITO: perceber sozinha que uma tela mudou numa versão nova; as 13 lições antigas não têm assunto (para elas vale o "esquece:"). ACHADO para a lista de estudo: `estudo.faz` só aprende do que já está escrito DENTRO (o índice da memória do projeto e o cérebro) — "sem fonte de dentro, não vira lição"; conhecimento de fora (óculos, lentes, Bíblia) precisa de uma fonte que o dono aceite antes do estudo pesado.
- 10/12 · O CONHECIMENTO ORGANIZADO, parte 1 (aprovado pelo dono 10/12 08:07; Fila `stella-conhecimento-organizado`, com os NOMES aprovados): OFÍCIO → ASSUNTO (com FICHA) → LIÇÃO. `aprende.ficha(nome, oficio, nomes, muda, fonte)` guarda a ficha em `assuntos.jsonl` (os outros nomes que o cliente usa: frete = entrega = envio); `aprende.do_assunto(pergunta)` acha o assunto pelo nome ou por outro nome, sem IA; `aprende.licoes` traz primeiro as lições do assunto achado (mesmo sem palavra igual) e deixa de fora as dos outros assuntos; ofício `todos` = saber comum, serve a qualquer robô. Sem assunto achado, tudo como antes. Prova: `prova_aprende.py` 28/28 (7 casos novos). FALTA: as regras da casa aceitarem o caderno `assuntos` (hoje a nuvem recusa: a ficha fica só na cópia da máquina, "por mandar"); ela ainda relê o caderno das lições inteiro a cada pergunta; partes 2 (fatos da loja + resposta pronta) e 3 (contador de uso).
- 10/12 · O CONHECIMENTO ORGANIZADO, parte 2 (dono 10/12 08:10): OS FATOS DA LOJA moram na FICHA do assunto (`fatos: {nome: {valor, em}}`; `aprende.fato`, `aprende.fatos`); o dono diz "Argus, fato: prazo de entrega = 3 dias úteis" (ou "= ainda não sei": valor None — ninguém inventa; vai à IA como "ainda não sei, diga que vai confirmar e passe ao WhatsApp do dono", em `para_o_cerebro`). A RESPOSTA PRONTA: a lição pode ter `perguntas` (as que ela responde) e `resposta` (já escrita, apontando para o fato com `{nome do fato}`); `aprende.pronta(robo, pergunta)` responde da memória, sem IA, só quando a pergunta é mesmo uma das dela (≥ 60% das palavras, do assunto achado) e todos os fatos apontados são sabidos — senão volta o que falta. Mudou o fato: troca-se num lugar, nada se reestuda. `ficha()` agora completa sem desfazer o que já estava. Prova: `prova_aprende.py` 38/38 (10 casos novos). FALTA: a CONVERSA ainda não chama `pronta()` (entra com a reforma da escada: a memória responde primeiro); o estudo ainda não escreve `perguntas`/`resposta`; parte 3 (contador de uso).
- 10/12 · O CONHECIMENTO ORGANIZADO, parte 3 (dono 10/12 08:10–08:24): O CONTADOR DE USO — cada lição ganha `usos` e `usada_em`. Conta quando a lição vai para uma resposta (`para_o_cerebro`, só as que têm a ver com a pergunta; `pronta` dada); o estudo lendo as fontes não conta (`conta=False`). OS TRÊS CUIDADOS: (1) grava juntando — as contagens ficam na máquina e vão ao caderno de uma vez (20 usos ou 10 min; `guarda_usos`); o corpo que cai antes perde só esses minutos de contagem; (2) mostra uso, não qualidade; (3) nunca apaga nem tira de uso: `paradas(60)` só lista as que a Stella estudou e ninguém usou em 60 dias (a do dono nunca entra) e o dono pergunta "Argus, lições paradas". Prova: `prova_aprende.py` 44/44 (6 casos novos). `prova_pensa_confere` já estava quebrada antes (KeyError gasto) — não é daqui.
- 10/12 · UM ARGUS SÓ (aprovado pelo dono 10/12 08:51; Fila `stella-um-argus-so`): o MESMO pacote, na MESMA versão, nascendo do MESMO jeito no PC e na nuvem; PC ligado = mais forte, desligado = continua normal. O defeito das 08:33: o PC ligado cala a nuvem (functions stellaMesa: pcOn) e o corpo do PC troca o código com o motor ligado (ponte_stella.recarrega; o plantão e a ponte ficam de fora). PARTE 1 feita: O CORPO DIZ QUEM É — "Argus, onde você está?" / "qual a sua versão?" (`vigia.quem_sou`, sem cérebro): lugar, versão (na nuvem a imagem traz `work/stella/VERSAO`, escrita pelo sobe.sh), desde quando está de pé e que partes em uso são mais velhas que o arquivo do disco. E a conversa do chat agora grava o motivo de "não consegui pensar" no ponte.log (a ponte não passava o registro). Prova: `prova_aprende.py` 48/48. FALTA: partes 2 (o mesmo nascimento), 3 (quem atende = quem consegue responder) e 4 (nada na cabeça).
- 10/12 · A CAUSA DO "NÃO CONSEGUI PENSAR" DO PC (achada no registro do PC, 08:57: `JSONDecodeError … char 0`): as cópias `licoes.jsonl` e `roteador.jsonl` da central do PC eram SÓ ZEROS (mesmo tamanho do conteúdo; data 09/12 01:57 — uma queda da máquina no meio da gravação) e `guarda._copia` lia a cópia sem proteção, antes de olhar a nuvem: todo pensar do Argus do PC estourava, com a nuvem inteira e certa. E com o PC ligado a nuvem é calada — por isso "o PC atrapalha". CONSERTO (lógica): cópia que não se lê não é cópia (`_copia` devolve None e escreve no registro) — a nuvem manda e `le()` refaz a cópia; e `_guarda_copia` põe no disco (fsync) antes de trocar o arquivo, para a queda não deixar zeros. Prova: `prova_cerebro_nuvem.py` 23/23 (4 casos novos). "Argus, onde você ta/tá?" também vale. RISCO QUE FICA (anotado para a parte 4 do "um Argus só"): máquina sem cópia E sem internet lê vazio; se gravar por cima, ao voltar a internet manda o pouco que tem e a nuvem perde o resto.
- 10/12 · ENTENDER O CLIENTE, passo 1 (aprovado pelo dono 10/12 09:05; Fila `stella-entender-o-cliente` — o "tá" dele quebrou a ordem "onde você está": "exemplo PERFEITO de como o atendimento da Lulinet pode facilmente ser quebrado"): a lista de palavras é ATALHO, nunca porta. `aprende.palavras` põe por extenso as abreviações (`_ABREV`: vc, q, pq, tá, qnto, hj, pra, zap…); `aprende._entende(pergunta)` perdoa o erro de digitação — a palavra de 5+ letras a UMA letra (ou duas vizinhas invertidas) de um nome das fichas vale como ele (`_perto`); `do_assunto` e `pronta` usam o `_entende`. Prova: `prova_aprende.py` 53/53 (5 casos novos). LIMITE conhecido: palavra certa parecida com um nome (frente × frete) pode levar ao assunto errado — a resposta pronta ainda exige a pergunta bater; ajustar com as frases reais que o dono vai mandar. FALTA: passos 2 (a IA devolve o assunto que entendeu), 3 (aprender os nomes com o atendimento), 4 (medir) e as três línguas.
- 10/12 · UM ARGUS SÓ, parte 3 (começo; dono 10/12 09:24: "vamos pelo melhor" — simular o PC desligado): "Argus, vai para a nuvem [por N min]" (`vigia.vai_para_a_nuvem`, sem cérebro) → o PC sai da conversa pelo prazo (15 min; `ponte_stella.sai_da_conversa`/`fora`, `<caixa>/fora.json`): marca-se AUSENTE (o "sai" do presenca.mjs), não pega pedido de conversa e volta sozinho; o trabalho pesado continua. A ESPERA DA FILA (medida no PC: ~13 s antes de pegar cada mensagem): a ponte se carrega de novo a cada volta e o `CONVERSANDO` voltava a zero — a espera era sempre 15 s, nunca os 3 s de quem está conversando; agora o estado dura entre as voltas. E a ponte recarregada não é mais denunciada como velha no "onde você está" (`_MT[__name__]`). Prova: `prova_aprende.py` 59/59. FALTA: ver no PC de verdade; avisar o PC na hora em vez de perguntar (a 1ª mensagem ainda espera até 15 s); parar de fora um pedido que o Argus abre pelo chat; o Argus não chamar um olho para dizer a própria versão.
- 10/12 · UM ARGUS SÓ, parte 2 (dono 10/12 09:28: "por que precisamos esperar 5 minutos?" → "vamos fazer a parte 2"): O MESMO NASCIMENTO. NUVEM: o corpo NASCE DO MAIN — `central/nuvem/mesa.py nasce()` baixa do projeto (público) só a parte da Stella (a lista do sobe.sh; ~4 s medidos), escreve `work/stella/VERSAO` e recomeça com ela; sem internet/git nasce com o código da imagem e diz por quê (testado de verdade daqui: o caminho bom e o da falha). A imagem só precisa ser montada de novo quando mudar o que é da MÁQUINA (Dockerfile: agora com o git). PC: `plantao.ha_codigo_novo()` — a cada 30 s uma pergunta leve (`git ls-remote`); mudou o main, atualiza já (antes: até 5 min). ACHADO: a conta do GitHub (github-publica@lafouch-teste) NÃO tem acesso à casa lafouch-stella — o `subir-mesa` do stella-argus.yml não funciona desde a mudança de 08/12; com o nascimento do main ele quase não é mais preciso. FALTA (parte 2c, só com o dono perto do PC): o PC nascer INTEIRO quando o código muda, em vez de trocar as partes com o motor ligado (sai o `ponte_stella.recarrega`).
- 10/12 · A MEMÓRIA RESPONDE PRIMEIRO (dono 10/12 09:59: "precisamos consertar isso primeiro"; a reforma da escada, passo "memória antes de pensar"). MEDIDO no teste dele: no PC todo bom-dia ia ao Groq + modelo do PC (grátis, ~10–30 s); na nuvem (sem o modelo do PC) a regra "só um grátis respondeu → o Claude confere" mandou as 3 mensagens ao Haiku (pago, 20–36 s de pensar). Agora `vigia.atende` pergunta à memória (`aprende.pronta`) antes de QUALQUER cérebro: achou a resposta pronta → responde sem IA (degrau "Memória"). O dono ensina: "Argus, resposta: bom dia = Bom dia, senhor." (`aprende.ensina_pronta`; outra pergunta para a mesma resposta soma). `pronta` passou a exigir a pergunta bater nos DOIS sentidos ("bom dia, onde você tá?" não é só um bom-dia: vai pensar). Prova: `prova_aprende.py` 64/64. FALTA: a memória de verdade ainda não tem nenhuma resposta pronta (o dono ensina, ou o estudo propõe); a regra da escada que paga o Claude para conferir quando só um grátis respondeu; aprender sozinha as frases repetidas.
- 10/12 · A MEMÓRIA RESPONDE POR PEDAÇOS (dono 10/12 10:03, com onze frases: "Bom dia" · "Bom dia, tudo bem?" · "Hola, que tal?" · "Oi, cade você?" · "Salve, kd vc?" · "Kd tu?" · "Onde tu ta?" — "tudo isso são interações que um ser humano faz"; e 10:04: "está considerando toda a organização prévia?" — sim: cada PEDAÇO é um ASSUNTO, os jeitos de dizer são os outros nomes da FICHA, a resposta é da LIÇÃO, o contador e o "mudou:" seguem por assunto). `aprende.pronta` desmonta a frase nos assuntos que reconhece (`_achados`, na ordem em que foram ditos), cada um responde com a lição dele e as respostas saem juntas; só responde se entendeu a frase toda (sobrou mais que uma palavra solta → vai pensar). Saiu a regra "duas partes, vai pensar" (substituída). A RESPOSTA VIVA: `{nome}` na resposta = fato da loja OU consulta na hora (`aprende.VIVAS`; o vigia registra "onde estou" = `quem_sou`) — o mesmo lugar onde entrará o prazo/frete das transportadoras. `ensina_pronta`: a mesma resposta ensinada com outra pergunta = o mesmo assunto, e o jeito de dizer vira nome da ficha. Abreviações: kd, cd, tu, aonde, oie, ola; "oi" e "ok" valem (2 letras). Prova: `prova_aprende.py` 78/78 — as onze frases saem da memória, sem cérebro. FALTA: tirar o atalho antigo `ONDE_ORDEM` do vigia depois de provado no celular (o método do dono: o velho só sai depois do novo provado); o dono ensinar os pedaços na memória de verdade; o pedaço desconhecido ir SOZINHO à IA (hoje vai a frase inteira).
- 10/12 · LIMPEZA DO CONHECIMENTO (dono 10/12 10:08: "antigamente as sessões criavam novas organizações do que era proposto, e a forma antiga gerava conflito ou era lixo"; Fila `stella-limpeza-conhecimento`, com o levantamento inteiro). PASSO 1: do `caderno.py` saiu só o morto de verdade (`_escolhe`; a 1ª `_palavras`/`_PARADA`, apagada pela 2ª definição no mesmo arquivo) — 130→121 linhas, a base respondeu igual antes e depois; backup `backup-2026-12-10-antes-limpar-caderno`. O LIVRO DOS VEREDITOS (C2, aprovado 05/12) FICA — dono 10:18: "vai ser útil pro futuro, vai ser nossa ferramenta para construirmos o app" (regra 12d: função preparada ainda não ligada). PASSO 2 (começo): UMA função de limpar a frase — o `caderno._palavras` agora é o `aprende.palavras` (a 2ª cópia, posta depois por outra sessão, contava palavras vazias e o próprio nome "Argus"); no `estudo.py` saiu a `_norma` (igual à `_normal`). MEDIDO nos 57 pedidos reais do dono (o diário): o caderno mudou a escolha em 47 — as lições coladas por pergunta caíram de 3,2 para 1,3 (quase toda mensagem com "Argus" trazia "Onde fica: Stella, Central Stella, escritórios dos robôs"; "você/que/não" traziam "você não fez o que pedi"); o tamanho total não caiu (o teto de 1.500 enche com o resto). Provas: cerebro 46/46, vigia_entra 13/13, ferramentas 21/21, plantão 132/132. NÃO RODEI a prova de raciocínio (18 casos, no PC): gasta o Groq — só com o dono. FALTA no passo 2: ferramentas._palavras, vigia._palavras, pede_stella._palavras, confere.palavras, indice.palavras, caminhos._n (uma a uma, com prova).
- 10/12 · LIMPEZA, PASSO 3: UM mecanismo de consulta viva. Saiu o `aprende.VIVAS` (criado hoje, ao lado do que já existia); a resposta pronta com `{nome}` agora chama `ferramentas.viva(nome)` — as MESMAS consultas do cérebro (`FERRAMENTAS`). "onde_estou" virou consulta (`vigia.quem_sou`): a memória a usa na resposta pronta E o cérebro pode consultá-la em vez de responder de cabeça (10/12 10:09: no PC, o cérebro disse seis vezes "estou na nuvem… Conferido" — leu a conversa e chutou). Provas: aprende 78/78 (as onze frases do dono continuam saindo da memória), ferramentas 22/22, plantão 132/132, cerebro 46/46.
- 10/12 · O PLANO DOS SEIS ROBÔS, aprovado pelo dono 10/12 11:05 (o texto inteiro na lista viva, docs/FALTA-APROVAR-15-11.md, e na Fila `stella-seis-robos`): o que é da Stella (memória, entender, escada, consultas, MÃOS e CÂMERA, cotas) × a ficha de cada robô; nove decisões (o nome do robô é um dado · dono no app ensina, cliente no site nunca muda a memória · conversa de cliente separada · dois corpos · mãos e câmera da Stella · teto por robô e por visitante · A PASSAGEM por escrito e à vista do dono · assunto que muda com prazo e fonte, número com origem e data, internet = "a verificar" · todo robô pode PERGUNTAR); o time (Semp → Titan → dono; Luna → Semp/Titan; Lana → Luna). DÍVIDA DE LIMPEZA que nasce daqui: as mãos e a câmera moram na pasta do Argus (robos/argus/maos, motor) e são da Stella; o "argus" preso no caminho da conversa e nas ordens.
- 10/12 · O ARGUS NÃO INVENTA ONDE ESTÁ NEM DIZ "CONFERIDO" À TOA (teste do dono 10/12 11:07–11:10, no PC: o atalho disse "Estou no PC" e, logo depois, "cade você?", "kd tu?" e "vc ta no pc ou na nuvem?" saíram do cérebro como "estou na nuvem. Conferido."). (1) O CORPO É UM FATO DE TODA PERGUNTA: `pede_stella._ficha` põe "ONDE VOCÊ ESTÁ AGORA (fato deste instante — vale mais que a conversa)" com a consulta `onde_estou`. (2) A FICHA DIZ, O CÓDIGO CUMPRE: a PERSONALIDADE-ARGUS (aprovada 02/12) já dizia "Nunca diz Conferi sem uma conferência que rodou agora"; o cérebro pequeno colava as expressões dela em tudo — `vigia.sem_conferencia` tira da fala da CONVERSA as frases que são só "Conferido." / "Selo dado." / "Sem selo." / "Confiro de novo." / "Encontrei isto: …" (a ficha não foi mexida). Prova: `prova_aprende.py` 82/82. ACHADO: a conversa recente (com as respostas falsas "na nuvem") é relida pelo cérebro e ele repete — o fato do instante agora vem dito como mais forte.
- 10/12 · O CÉREBRO RECEBE A FRASE POR EXTENSO (teste do dono 11:14, já com o código novo: "Bom dia Argus" → "Bom dia, senhor." sem o "Conferido" ✓; "Kd você?" → "Bem, senhor. De vigia, como sempre. Em que posso ajudar?" — não mentiu mais sobre a nuvem, mas leu "kd" como um "como vai"): `aprende.por_extenso` troca só as abreviações ("Kd vc hj?" → "cade voce hoje?") e é assim que a frase vai ao cérebro (`vigia.atende`); o diário e a memória guardam o original. Prova: `prova_aprende.py` 84/84.
- 10/12 · POR QUE ELA NÃO APRENDIA (dono 10/12 11:37: "verificar por que ele não está aprendendo e usando a própria memória"; lido no PC): (1) O CICLO DO CÉREBRO MORRIA NO 1º PASSO desde 08/12 15:08 — `estudo.lista` tinha um "%%" a mais na linha do fato estranho (`... %% 997` aplicado ao texto) e estourava em todo caso com `estudar` (25 casos no diário); com isso não rodava a lista do que ela não sabe, nem o estudo, nem o resumo do dia, nem a conferência semanal do Titan (`ciclo.json`: "TypeError: not all arguments converted"; a fila do estudo: 0 itens). CONSERTADO (e o número do sinal agora é estável — crc32 — para o mesmo fato não entrar de novo a cada religada); prova_estudo 54/54. (2) NENHUM VEREDITO: 81 casos no diário, 0 com "bom" ou "ruim" — a Experiência só vale com o veredito do dono e ele nunca foi reconhecido. (3) 12 das 13 lições estão PENDENTES (escritas pelas sessões em 08/12, à espera do "aprova") — só a aprovada/provada é usada; em uso há UMA lição. (4) Nada transforma a resposta repetida e certa em resposta da memória (o passo "aprender com o atendimento", ainda não feito): hoje "bom dia argus" foi respondido igual 3 vezes, sempre pela IA.
- 10/12 11:55 · ESBOCO · APRENDER COM O USO (dono: "verificar por que ele não está aprendendo e usando a própria memória"): aprende.aprende_do_uso — a pergunta que o cérebro pensou e respondeu igual 3 vezes vira resposta da memória (de=uso, com a prova), pelo mesmo caminho do "resposta: … = …". Sozinha só guarda CORTESIA (nada além do que a pergunta disse) e RESPOSTA VIVA ({onde estou}); fato sem consulta não entra, por mais que se repita (o silêncio do dono não é aprovação — o "estou na nuvem" de 10/12). A reclamação logo depois aposenta a lição (desaprende). O caso guarda o degrau. "Argus, o que você aprendeu?" lista. Ciclo do cérebro confirmado no PC às 11:41 (57 itens na fila do estudo, sem erro). prova_aprende 99/99.
- 10/12 12:05 · ESBOCO · APRENDER COM O USO, parte 2 (dono: "Sim"): o FATO sem consulta respondido igual 3 vezes não é guardado sozinho — o Argus PERGUNTA uma vez ("Guardo essa resposta na memória? sim ou não"), pela lição pendente + aprova/recusa que já existiam (aprende.decide). "Sim"/"não" curtos valem só logo depois da pergunta (o último caso é o da pergunta); depois, "Argus, aprova/recusa". Recusada fica anotada (não pergunta de novo). Número parado nem pergunta. prova_aprende 103/103.
- 10/12 12:10 · ESBOCO · O PROFESSOR (dono 11:58: "seus conhecimentos de IA… como uma espécie de professor para ele"; amostra de 4 lições aprovada 12:00): aprende.ensina — o caminho único de quem ensina (o "aprende:" do dono passou a usá-lo; o professor entra com de=professor e a fonte). ACHADO: daqui (sessão na nuvem) nada grava na memória de verdade — só o cérebro (PC ou corpo da nuvem) fala com a casa; falta o caminho da aula até ele (proposto ao dono: a aula como arquivo do projeto, aplicada uma vez pelo ciclo). As 4 lições ainda NÃO estão na memória. Fila do estudo lida: 57 = 18 já resolvidos hoje · 18 poderes dele (ficha desatualizada) · 16 conversa (aula) · 5 falta de consulta.
- 10/12 12:20 · ESBOCO · A BUSCA DO ESTUDO (dono "Sim"; achado ao preparar o professor: os livros JÁ existem — os 10 conhecimentos — e o estudo já os lia, mas a regra certa vinha em 6º de 6). Três causas, as três consertadas: (1) o estudo procurava pelo MOLDE da pergunta ("a casa, o cérebro, os dados da área") e achava o próprio desenho do estudo → estudo.do_que_fala: procura pela FRASE do caso (o item nasce com `busca`; os antigos, o que está entre aspas); (2) nos conhecimentos, 5 regras dividiam um trecho e a certa se diluía → indice.trechos: nas páginas de SABER (conhecimentos, lições que valem) cada linha é um trecho, com o título; busca(onde=saber|historia) e o estudo garante até 3 lugares ao saber; a mesma linha em dois arquivos conta uma vez; (3) o trecho ia cortado em 600 letras (o estudo precisa copiá-lo palavra por palavra) → vai inteiro. Medido: "Quero lhe apresentar a minha mãe" → 1º "Com PESSOAS: educado e caloroso"; "quantas telas aprovadas tem o mapa" → 1º "59 telas aprovadas". prova_estudo 58/58, indice 7/7. FALTA (ordem combinada): o currículo entrar na fila; depois o 1º livro do professor (fonte de fora, amostra ao dono).
- 10/12 12:35 · ESBOCO · OS LIVROS PASSAM PARA A MEMÓRIA (dono 12:13–12:15: "as páginas de conhecimento não é lixo praticamente então?" → "Isso": o conteúdo vale, a gaveta não; as regras escritas moram na memória). aprende.le_livros: a página de conhecimento que diz o OFÍCIO (gera.py OFICIO: 01 jeito de pensar, 06 loja e 09 vocabulário = todos; 03 botões, 04 telas, 05 design e 07 quem conserta = argus) é um LIVRO — o cérebro lê uma vez (ciclo.passo, a cada 30 min) e guarda cada linha como lição do ofício (de=livro, com a fonte, no assunto da página; a ficha anota as linhas lidas: o que o dono esquecer não volta; linha mudada = lição nova e a velha aposentada). 02 caminhos, 08 defeitos e 10 casos resolvidos ficam CONSULTA (saem do código ou são história). aprende._escolhe: lição sem relação com a pergunta só entra se for do DONO (41 lições de livro não pesam o bom-dia). Simulado com as páginas de verdade: 7 livros → 41 lições; "apresentar a minha mãe" leva a regra certa; "quantas telas" leva "59". As PÁGINAS NÃO FORAM CORTADAS (método do dono: provar no cérebro de verdade primeiro; depois o "sai" dele, com backup). É também o caminho do PROFESSOR: livro novo = página com ofício. prova_aprende 114/114.
- 10/12 12:50 · ESBOCO · O CÉREBRO REAGE POR MOTIVO, NÃO POR TEMPO — 1ª parte (dono 12:20: "por que por tempo e não por lógica?" → "Sim" à tabela: cada coisa roda quando o motivo dela acontece, uma linha de cada vez). ciclo.motivos(): o plantão chama a cada batida (3 s) e ela só age se o ESTADO mudou — os LIVROS quando um livro muda no disco (e uma vez quando o corpo nasce); a LISTA do que ela não sabe e os exercícios quando há CASO novo. Falhou (sem internet): avisa e tenta de novo em 60 s, sem martelar. Saíram do passo() de 30 min (um lugar só). O intervalo não protegia cota: quem protege são as cotas. FALTAM as outras linhas da tabela: o resumo (o dia virou), o Titan (a semana virou) e o estudo (há item + o dono parou + a placa livre). Limite conhecido: o caso escrito pelo corpo da NUVEM só é listado quando o PC nasce ou guarda um caso dele. prova_ciclo 19/19, prova_plantao 132/132; a batida de verdade daqui leu 7 livros → 41 lições e a 2ª não fez nada.
