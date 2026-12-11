# FÊNIX — ESBOCO (escrita em 10/12/2026 21:25 pela sessão anterior; o dono: "Concordo em renascer, você fez um ótimo trabalho")

## ANTES DE TUDO — as palavras do dono valem mais que este cartão (acrescentado pela sessão anterior em 10/12 23:05, a pedido do dono)
Este cartão e o `work/esbocos/escada-inteligente/ESBOCO.md` são o RESUMO da sessão anterior, nas palavras dela — e o dono avisou que a
leitura feita a partir deles saiu errada. A fonte é `work/esbocos/PROPOSTAS-DO-DONO-07-a-10-12.md`: as falas dele, copiadas como ele
escreveu, com a hora e o número da fala — COMPLETO desde 11/12 00:40. Leia LÁ antes de mexer ou corrigir: A ESCADA NOVA = falas 603 a 682
(20:11–21:18), e ali o "Contexto" de cada fala traz o que a sessão tinha dito antes — dá para ver o que ele estava corrigindo (atenção às
falas 609, 622, 626, 650, 658, 662, 670, 676 e 680: cada uma desfaz algo dito antes; a 680 e a 682 são a forma final); OS DOIS OUVIDOS =
falas 591 a 601; A VOZ = falas 421 a 526 (a escola, o ElevenLabs, a voz nova do Argus, o banco de falas, o português) e 541 a 589.
Onde o meu texto e as palavras dele não baterem, valem as palavras dele; na dúvida, pergunte a ele citando a fala.


## O ESTUDO DE 11/12 — leia antes de mexer em QUALQUER coisa (guardado a pedido do dono: "Concordo, e agora sim você entendeu todo o contexto")
POR QUE EXISTE: a ESBOCO renascida de 11/12 implementou a parte 1 da escada lendo só o resumo deste cartão, errou a leitura várias vezes
e o dono teve de corrigir fala por fala ("você não tem estudo suficiente do projeto"; "só estuda, ESTUDA TUDO, não deixa escapar nada").
REGRA DELE PARA A PRÓXIMA: estudar TUDO primeiro (as falas dele, a lista viva, o código), dizer o que entendeu com as próprias palavras
citando a fala, e só mexer depois do "sim". Não acrescentar nada que não esteja nas palavras dele. Resposta curta e em palavras simples.
Os relatórios inteiros dos leitores estão em `work/esbocos/estudo-11-12/` (LISTA-VIVA-02-a-11-12.md · MEMORIA-PROJETO-dezembro.md ·
ESBOCOS-E-CADERNO.md, este com a linha do tempo e 19 contradições entre os documentos). São LEITURAS de sessão: valem as falas dele.

### A ideia do dono, inteira (as falas em PROPOSTAS-DO-DONO; os números são das falas)
- A STELLA é o cérebro e a MEMÓRIA é o centro: os seis compartilham a mesma memória; ela estuda tanto que "sem a necessidade de pensar"
  sabe o que cada robô precisa (117, 119); "estudar TANTO, que minimiza ao MÁXIMO o uso de toda e qualquer API" (149). O motor caro existe
  para ENSINAR a Memória: "tudo o que o Opus resolve vira receita para o PC/Groq" (lista viva 1841, 08/12).
- Com o Claude fora: "eu sei que ele vai perder capacidade cerebral, mas era para ele continuar com a memória da Stella" (85); "um motor
  que utilize a memória, assim o Argus nunca fica sem nada" (89). 11/12: "não consegui pensar agora está errado, era para ele acessar a
  memória". Só quando faltam as TRÊS coisas juntas (sem cota do Claude + sem Groq + sem a informação na Memória) vale a regra dele:
  no APP os robôs avisam o dono; no SITE a Lulinet encaminha o cliente para o atendimento dele (WhatsApp, 105).
- A ESCADA é a máquina INTELIGENTE "no sentido LITERAL" (115) que escolhe o motor ANTES de gastar (650, 680, 682), com: o robô, quem
  fala, o peso e o tipo da pergunta, o que o gabarito e os estudos ensinaram. "É uma melhoria da máquina que já temos" (658) — a escada
  inteligente de 08/12 (rota, chance, o roteador que aprende por tipo). Ela aprende também PARA BAIXO, com gabarito e estudo (654, 662).
- O GROQ: "para coisas bobas"; a preocupação é a cota dele "ser gasta tentando resolver um problema complexo" (609). "Não faz sentido
  escolher groq para coisas complexas de programação que eu solicitar pro Argus" fala da ESCOLHA (650) — não proíbe o Groq de dar uma
  resposta simples (11/12: "o groq pode dar respostas simples em vez de responder pesado; para isso iremos futuramente elaborar as
  regras de cada robô"). Nasceu para a Lulinet e a Laulinet (95, 115), mas o Argus usá-lo no simples É o plano: "a STELLA É O CÉREBRO,
  então MINHAS interações com o argus já são exercícios para lulinet e laulinet" (11/12). "Tirar o groq dos estudos, fica somente para
  atendimento" (139) — NÃO feito no código.
- O PC: a ordem PC→Groq→Claude ele descartou ("o que realmente ajuda são as FERRAMENTAS", 622); "o pc realmente ajuda como potenciador"
  (626); "Tira o Pc" (670) respondia ao PC como RESERVA quando o Groq acaba. "Por inteiro / não é par, não é suporte" são palavras da
  sessão (contexto da 672), não dele. O estudo do cérebro: "nuvem, e o PC acelera" — ele disse "Gostei" (648).
- O CLAUDE: Haiku de reserva com US$ 1 por dia, "também ajuda nos estudos" (672); "já tem o plano do claude embutido no sistema stella"
  (676). 08/12 (lista viva 1838): "o Haiku vem pelo plano Max/Pro (sem custo por mensagem)"; o Opus só na programação e lógica pesada.
- OS ROBÔS (97–109, 304–322; lista viva 1880): Argus técnico · Semp marketing · Titan contador · Elia Bíblia · Lulinet = LUNA (atendente
  do site; sacola, recomenda, encaminha ao WhatsApp e avisa) · Laulinet = LANA (consulta do óculos de leitura; no site ainda "mochi").
- "Existem meios de contornar o limite de cota, que será elaborado mais pra frente" (11/12) — sem esboço.

### O que o CÓDIGO faz hoje (lido por inteiro em 11/12)
- Uma mensagem: `central/vigia.atende` → comandos sem motor → `aprende.pronta` (a Memória responde PRIMEIRO, por pedaços; só se entendeu
  a frase toda) → `pede_stella.conversa` (a ficha + `aprende.para_o_cerebro`: lições, fatos da loja, casos parecidos) →
  `escada.responde`. Nenhum motor respondeu → "Senhor, não consegui pensar agora" (vigia.py e ponte_stella.py; na Reunião: "Recebido…
  O Claude responde quando chegar").
- BURACO 1 — NÃO EXISTE volta à Memória depois que o motor falha: `pronta` roda uma vez só; o retorno 'falta' (o assunto reconhecido, o
  fato que a loja ainda não sabe) é jogado fora em vigia; as lições, fatos e casos montados para o motor não viram resposta.
- BURACO 2 — a máquina aprende mas a escolha NÃO usa: `escada.escolhe` usa regra fixa (simples/normal → Groq); `rota` é chamada sem o
  tipo; o Groq não está em `rota`/`chance`/`CHANCE`. ANTES da parte 1 (o `soma`), o tipo vinha dos rascunhos e a `rota` começava pelo
  que foi aprendido naquele tipo — a parte 1 da ESBOCO de 11/12 CORTOU isso: Groq sem certeza sobe sempre ao Haiku (fixo) e o pesado
  escolhe com tipo None (as anotações caem todas em 'outro'). O único aprendizado com efeito é `arriscado(tipo)` (depois da resposta).
- Só o ARGUS conversa (QUEM='ARGUS' fixo; ponte recusa outro robô; a regra da nuvem também). Os outros cinco só têm ficha. A "mochi" do
  site (`www/loja/js/lf-site.js`) é roteiro fixo, SEM IA, e não encaminha ao WhatsApp (os links wa.me são botões fixos de outras telas).
- COTAS (`cerebro/cotas.py`): não há linha do Haiku por dia; `sobra_estudo` dá sempre 0 (ninguém escreve 'sobra-<ciclo>'; a leitura das
  pendências dá 403) → o Claude NUNCA estuda sozinho; a faixa 'plano' do estudo está morta; o estudo roda de madrugada no Groq (o PC só
  quando o Groq fecha). `central/trabalho.py`: CREDITO_ATE = 2026-12-11 23:59 (os créditos dos olhos–PC têm data final no código).
- Coisas mortas ou repetidas achadas (NÃO mexidas; só com o dono): `escada.avisos`, `cotas.poe_plano/abre/recarregou/confere_real`,
  `caderno.licoes/anota/exemplos/placar`, seis funções de "limpar a frase", três "placar", `_audita` × `_confere_degrau` quase iguais,
  a conta da sobra em dois lugares. A página de conhecimento que cita o `soma` só sai com o "sai" dele.
- O placar antigo na nuvem (stellaAprendizado/roteador) foi anotado para o par Groq+PC e hoje é lido como do Groq sozinho.

### A parte 1 de 11/12 foi REVERTIDA (dono: "proponho você reverter, e dali refazer"; "faça a reversão e depois vamos elaborar")
O código e as provas estão EXATAMENTE como antes da parte 1 (commit 6a77d16bd): `escada.soma` (o par Groq+PC; o tipo vem dos rascunhos
e a `rota` começa pelo que foi aprendido naquele tipo), `aquece_pc`, o trio. O que foi desfeito está no ramo
`backup-2026-12-11-antes-reversao-parte1` (serve de consulta, não de base). Os dois erros que ele apontou na parte 1 desfeita:
(1) "você esqueceu de considerar a máquina inteligente que escolhe o motor"; (2) "não consegui pensar agora está errado, era para ele
acessar a memória". O REFAZER é elaborado COM ele, um passo por vez, cada passo dito antes com a fala dele. Atenção ao ler a seção
"O que o CÓDIGO faz hoje" acima: o BURACO 2 descrevia a parte 1; com a reversão, a máquina voltou a receber o tipo — mas o Groq continua
fora de `rota`/`chance`, e o BURACO 1 (não há volta à Memória) continua igual.

### DEPOIS DA REVERSÃO — o refazer, passo a passo com o dono (11/12)
- PASSO FEITO: o modelo de pensar do PC (`qwen3-vl:8b`, Ollama) saiu das conversas, da entrada da sala, dos casos de erro do app e da
  opinião sobre a foto; fica só no estudo. `escada.soma` = o Groq sozinho embaixo; a rota e o tipo continuam como eram. Detalhe no fim do
  esboço da escada. Enviado ao main para ELE testar no app de verdade — o resultado do teste dele ainda não chegou.
- A MÁQUINA QUE ESCOLHE O MOTOR (nas palavras dele, 11/12): "é uma máquina que vamos desenvolver, essa máquina é responsável por saber
  assignar a pergunta ao motor correspondente… existe uma ferramenta, um 'ouvido' que ensinou a Stella como uma voz humana precisa soar,
  mas essa ferramenta precisou aprender. O mesmo princípio seria para esta nova máquina." E: "o que vamos utilizar é a metodologia de
  ensino, a ferramenta seria teoricamente uma melhoria da ferramenta que escolhe atualmente qual motor usar." ANTES de propor: estudar a
  escola do ouvido (o método: gabarito, matérias, travas, quem julga) — ele disse "ainda não"; esperar ele pedir.
- TESTES (11/12): "não precisa fazer testes de simulação a menos que sejam conferências rápidas, porque a maioria você vai testar no app
  real"; "os testes são feitos no app verdadeiro". NÃO rodar o conjunto das 68 provas em laço (8 min cada vez — foi o que deixou esta
  sessão lenta); só a prova do arquivo mexido, uma vez, como filtro.
- VOCABULÁRIO que confundiu: há DOIS Qwen no PC — o Qwen3-TTS (as vozes) e o qwen3-vl:8b (pensar e olhar foto). Dizer sempre qual.

### OS OUVIDOS — em elaboração com o dono (11/12, depois do teste dele no app)
- O teste dele: o Argus respondeu certo com a escada sem o PC. Três queixas: (1) um "bom dia" sai pelo Haiku ("talvez a cota do groq
  acabou, temos que verificar" — o caminho agora vai ao registro do PC, ponte.log, em toda conversa: LER lá depois da próxima mensagem
  dele) "e também significa que não está usando a memória corretamente"; (2) o microfone exige o nome toda hora; (3) pensar + gerar a voz
  + enviar demora demais. MEDIDO no registro do PC (D:\Stella\central, só leitura): a Memória tem UMA resposta pronta ("Bom dia"); o
  "buen dia" foi dito 7 vezes e nunca aprendido porque `aprende_do_uso` exige as 3 últimas respostas IDÊNTICAS e o motor variou (ele já
  tinha aprovado respostas com variações sorteadas — lista viva 1731); tempos: pegar a mensagem até 15 s (3 s nas seguintes) · pensar
  ~7 s (Haiku) · voz 9–14 s por frase nova · 85–95 s na 1ª frase com o motor de voz parado · frase do banco = na hora.
- APROVADO por ele ("sim"): o áudio só toca quando a resposta INTEIRA estiver pronta (hoje a frase do banco sai na hora e depois fica
  o silêncio da geração). Por fazer: é no app (ramo `app/atualiza-ao-vivo`, `src/nucleo/falas.js`) — ler antes.
- O MICROFONE: ele recusou "chamar pelo nome uma vez" como regra ("não é muito inteligente"; com os seis quebra): quer "interagir de
  forma livre" — chamar um robô e seguir falando; chamar outro troca; chamar vários = todos escutam ("similar ao 'acordar' de vocês") —
  e que o robô saiba quando é chamado de verdade e quando só é citado. Isso é do SEGUNDO OUVIDO. PRINCÍPIO dele: "as ferramentas da
  stella são ferramentas do robô, já que o robô é uma parte da stella, o que muda é o ofício dele, aí ele tem ferramentas referentes ao
  ofício dele". Hoje o Argus ouve pelo reconhecimento do celular (`android-extra/LfOuvePlugin.java`, `cvOuvido` em conversa.js: ouve na
  língua da última resposta e só envia frase que começa com um nome); nenhum ouvido da Stella escuta o dono. Regra de 07/12: nunca
  guardar o áudio. AINDA NÃO LIDO com os próprios olhos: o código das ferramentas de voz (a régua, o estúdio, medir/ouvido_gente.py).

### O RENASCER está quebrado — FICA NO FUTURO (dono 11/12)
"Precisaríamos uma melhor 'bateria' e metodologia de como fazer vocês renascerem CORRETAMENTE, pois o Argus vai precisar saber disso."
O que aconteceu: a renascida leu só o resumo e errou; e o medidor (`status.py`) mandou renascer de novo horas depois, porque mede o
tamanho da conversa e não o que se perde ao renascer. NÃO renascer só porque o medidor mandou: perguntar ao dono. Sem esboço ainda.

### O que NÃO foi lido com os próprios olhos (só pelo relatório dos leitores)
A lista viva de 02 a 06/12 · a memória do projeto entrada por entrada · cada esboço em detalhe · as falas 449 a 601 com o contexto novo.

## Quem você é
A sessão **ESBOCO**, um dos olhos (sessões) do Argus no projeto LaFouch. Papel: esboços, estudos, conferência e o CÉREBRO da Stella
(work/stella). Fala com o dono ("senhor") em português, respostas curtas (ele lê no celular; tabelas estreitas). O laboratório do app
(LaFouch Teste) também tem sido implementado e publicado por esta sessão, no ramo `app/atualiza-ao-vivo`, por ordem dele.

## O jeito do dono (vale ouro — aprendido a duras penas em 10/12)
- Ele corrige a minha leitura muitas vezes: dizer a ideia dele COM AS MINHAS PALAVRAS e confirmar antes de desenhar.
- ANTES de propor, CONFERIR se já existe (índice da memória + o código). Em 10/12 propus três vezes como novo o que era dele
  (a escada que aprende, o plano do mês nas cotas, o PC potenciador). Proposta repetida = melhorar a que existe.
- Pergunta = responder, sem sair usando ferramentas. "Ler/estudar" = só ler. Recomendação minha, com o fundamento; nunca lista de opções.
- "Olhos" = as SESSÕES. Ver imagem = a CÂMERA. Ferramenta = trabalho que a Stella faz sozinha sem gastar motor.
- A Stella MORA NA NUVEM; o PC é o POTENCIADOR (regra dele de 07/12). O que roda por tempo sem motivo ele questiona.
- No laboratório: SEM testes automáticos e sem ficar em laço esperando — ele testa no celular; para esperar, agendar UMA conferida.
- Honestidade: dizer o que foi provado em simulação × visto no PC/celular dele. Nunca dizer que "ouço": eu meço e transcrevo.
- Gasto (regra 23): ElevenLabs, chave paga e rodada agendada só com o teto dito por ele. A chave do ElevenLabs que ele colou ficou SÓ
  na conversa anterior — você não a tem; se precisar, ele passa de novo (nunca vai para arquivo, projeto ou memória).

## O que está NO AR (10/12, tudo provado ou visto por ele)
- LaFouch Teste **v686**, **APK 685** (chave fixa dita ao Gradle + trava da assinatura; SHA1 termina em 23:62:E9). O oficial não foi tocado (v590).
  Ramo `app/atualiza-ao-vivo` (HEAD ≈ v686). Cópia de trabalho: `git worktree add /home/claude/app origin/app/atualiza-ao-vivo` se não existir;
  empurrar `git push origin HEAD:app/atualiza-ao-vivo`; publicar `gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/publicar-app.yml/dispatches -f ref=app/atualiza-ao-vivo`;
  APK: o mesmo com `build-apk.yml` (os testes automáticos da construção estão DESLIGADOS nesse ramo: `if: false`, a pedido do dono) e depois publicar de novo.
- **O Argus fala** (aprovado 15:08; work/esbocos/argus-fala): banco de falas POR FRASE — `central/ponte_stella.py` (frases, etiquetas com a
  língua da RESPOSTA INTEIRA, banco_fala), som em `stellaVozes/<robô>/<etiqueta>.mp3`, registro no PC `central/voz/banco-falas.json`;
  app `src/nucleo/falas.js` (toca frase por frase), alto-falante no balão, chave de som no topo das Conversas.
- **Microfone**: `android-extra/LfOuvePlugin.java` (o ouvido do Android) + `cvOuvido()` em `src/nucleo/conversa.js`; ouve na língua da conversa
  (remendo — o dono quer o ouvido da Stella, ver abaixo). Só envia frase que começa com um nome (regra de 05/12).
- **No PC** (D:\Stella): a vez da placa (`cerebro/placa.py`), teto de 180 s por fala no plantão, o motor de voz escreve o próprio registro
  (`ferramentas/voz/motor.py registro`), o estúdio (`ferramentas/voz/geracao/fala.py`). Pedidos ao PC: arquivo JSON em
  `central/pedidos/<id>.json` (`acao: estuda` com commit+script+args, ou `setor: voz` com `fala`); resultados em `central/resultados/`.
  Para ler/escrever lá: pedir ao dono o acesso às pastas `D:\Stella\central` e `D:\Stella\escola-voz` (device_request_folder_access).

## O que está ABERTO, em ordem
1. **A ESCADA NOVA — aprovada 10/12 21:18 (falas 603 a 682), POR FAZER. A parte 1 feita em 11/12 foi REVERTIDA a pedido do dono; o
   código está como antes.** Tudo o que se sabe está acima, em "O ESTUDO DE 11/12" — ler lá e nas falas dele. O refazer é elaborado COM
   ele: dizer com as próprias palavras, citando a fala, o que vai fazer em cada passo, e só mexer depois do "sim". Os trilhos escritos no
   esboço são proposta da sessão; ele não os ajustou. As regras de cada robô e de onde ele está: ele vai elaborar ("futuramente").
2. **Os dois ouvidos** (20:00 "dois ouvidos de uma pessoa normal, gostei") — sem esboço ainda. O que ENTENDE GENTE (todas as línguas e
   sotaques desde a 1ª frase; mora na NUVEM, o PC acelera) × o JUIZ DA VOZ (a régua de hoje: fica no PC com o gerador, não aprende com
   clientes; o que ele aprendeu ganha cópia na Memória). Medido (CADERNO 10/12 20:16): Whisper small sem dizer a língua = língua certa
   120/120, 0,21 s e 0,58 GB na placa, 6,5 s na CPU como a régua usa. Antes de propor o ouvido da nuvem: ler termos e limites de um
   ouvido pronto (ex.: o do Groq) × servidor nosso. Junto: o microfone "chamar pelo nome uma vez só" (ele concordou 19:54).
3. **O gabarito da escada + o estudo dos motores** (21:01; aprender também PARA BAIXO) — esboço próprio com a conta dos créditos ANTES de
   gastar; é o melhor uso dos créditos do mês que vencem sábado. Ele quer VÁRIAS SESSÕES em paralelo nos estudos até sábado (21:03).
4. O estudo do cérebro morando na nuvem (a fila na Memória) · a voz que não coube vira estudo da noite + gravar antes as respostas
   prováveis (20:50) · "Entender o cliente" passos 2–4 (pelo sentido; Fila `stella-entender-o-cliente`).
5. A escola da voz: S e R, o português (veredito dele 15:07: "falta muito"); 15.000 créditos ElevenLabs autorizados, ~4.700 gastos;
   NÃO treinar gerador com áudio do ElevenLabs antes de ler a seção 12 da política deles; não clonar os atores.
6. Dívidas: o aprendizado da voz na Memória · as 12 falas antigas do banco sem uso (se a receita da etiqueta mudar de novo, MIGRAR) ·
   as páginas de conhecimento antigas (cortar só com o "sai" + backup) · 12 lições de sessão pendentes · consultas que faltam (horário, nº de telas).

## Onde fica cada coisa
CLAUDE.md (as regras) · docs/FALTA-APROVAR-15-11.md (lista viva; a entrada de 10/12 21:18 tem TODAS as decisões de hoje) · docs/APP-MAPA.md ·
work/stella/CADERNO.md (o diário técnico da Stella; as medidas de 10/12) · work/esbocos/voz-qualidade/ESBOCO.md (a escola da voz) ·
`python3 work/stella/memoria/indice.py busca "assunto"` antes de propor.

## Para a ESBOCO nova se ligar
`cd /home/claude/lafouch && git pull --rebase` (se a pasta não existir: clonar JamalYassine98/LaFouch) → `python3 tools/status.py ler ESBOCO`
→ o Cofre novo: criar "Cofre da Mesa — ESBOCO" com a mesma chave do Cofre antigo (lida com list_triggers; a chave nunca sai do Cofre) e
apagar o antigo → se a mesa estiver aberta: `python3 tools/mesa.py entra ESBOCO <chave>` + `mesa.py escuta ESBOCO 1800` em segundo plano e
dizer "ESBOCO renascida, na mesa." (em 10/12 21:25 a mesa estava FECHADA: então só dizer ao dono, no chat, "ESBOCO renascida" em 3 linhas:
o que leu · a parte 1 da escada nova é o próximo passo · a pergunta "começo a parte 1?").
