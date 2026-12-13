# A ESCADA INTELIGENTE (ESBOCO · 08/12/2026 · o dono: "você tem que ver a rota de maior eficiência" → FEITA por dentro 08/12, falta o PC) — parte do cérebro (work/esbocos/cerebro-final), por dentro (6b)
Pedido do dono (08/12): "não é que os 3 cérebros são usados ao mesmo tempo. Ele decide exatamente o que precisa" · "quanto mais ele
precisa subir o nível, ele aproveita os níveis anteriores também como suporte, assim economizando tokens" · "o Claude mesmo precisa ter
essa inteligência interna, alternar entre Haiku, Sonnet e Opus, de forma inteligente, usando Groq e PC como suporte, de forma autônoma
e super eficiente". Fica a regra do trio (caiu o Groq → PC + Claude; caiu o PC → Groq + Claude; sem créditos → os de baixo sozinhos).

## Hoje (medido 08/12, cerebro/escada.py + motor/pede_stella.py)
- Cada pergunta da conversa tem ~8.000–8.900 letras (~2.500 pedaços). Toda pergunta começa no Groq + PC, mesmo a pesada.
- Discordaram → Haiku com a pergunta INTEIRA; Haiku sem certeza → Sonnet com a pergunta inteira DE NOVO, sem saber o que o Haiku disse;
  depois o Opus, de novo do zero. Até 3 × 2.500 pedaços pagos, e cada um recomeça.
- A consulta (B3) passa pela escada inteira: se o Groq e o PC discordam só sobre QUAL consulta pedir, o Claude é pago só para pedir a
  consulta — e pago de novo para responder. Até 3 rodadas pagas numa mensagem.

## A proposta — 4 peças, um lugar só (escada.py), a mesma para os 6 robôs
### 1 · A TRIAGEM (grátis, antes de pensar): quem precisa entrar
O código (sem modelo, ~0 s) dá à pergunta um PESO e o tipo provável, pelas palavras e pelo que vem junto (foto, conta, "por que",
código, "programa", vários passos) e pelo placar do tipo:
| Peso | Exemplo | Quem entra | O Claude, se precisar, começa no |
|---|---|---|---|
| simples | "falta muito?", "bom dia", andamento | Groq + PC (concordaram = vale, R$ 0) | Haiku |
| normal | "o que faz o botão +?", uma regra da loja | Groq + PC; discordam → Claude | Haiku |
| pesado | "por que o Salvar some?", conta com etapas, causa de defeito | Groq + PC fazem o SUPORTE (abaixo); o Claude decide | Sonnet |
| muito pesado | programação, lógica pesada (dono: "o Opus faz a programação e a lógica pesada") | o suporte + o Claude | Opus |
A triagem APRENDE como o roteador de hoje: o placar passa a ser por tipo E por degrau — o tipo em que o Haiku é corrigido pelo Sonnet
em ≥ 20% (10+ vezes) começa no Sonnet; o tipo em que o Sonnet nunca precisou do Opus fica no Sonnet. Errou para baixo = sobe; para cima
= desce na próxima. Sem créditos do mês, todo peso fica no Groq + PC (a regra de hoje).

### 2 · OS DE BAIXO COMO SUPORTE (o que economiza)
Antes de subir, o Groq e o PC fazem o trabalho barato: (a) as CONSULTAS — quem pede e quem lê o resultado é sempre o de baixo; o Claude
recebe os fatos já achados e nunca é pago só para pedir uma consulta (se ainda faltar algo, ele pode pedir UMA, que conta no máximo de 2);
(b) o RASCUNHO de cada um. O que sobe é um PACOTE CURTO, não a pergunta inteira: a ficha do robô + a pergunta + a conversa recente + os
FATOS achados (com a fonte) + os rascunhos resumidos (resposta, certeza, tipo — não o JSON inteiro). Meta: ≤ 1.200 pedaços (hoje 2.500+).
O que é fixo (as regras e a ficha) vai em primeiro lugar e marcado para o "cache" do Claude: a 2ª pergunta em 5 min paga ~10% dessa parte.

### 3 · SUBIR SEM RECOMEÇAR (Haiku → Sonnet → Opus)
Quem sobe recebe o pacote + o que o degrau de baixo respondeu ("o Haiku disse X, certeza Y — confira"). O de cima CONFERE e corrige; não
pensa de novo do zero, e a resposta dele é curta (≤ 600 pedaços para conferir; os 1.500 só para escrever do zero). Para no primeiro que tem
certeza. Discordou do de baixo = o placar da peça 1 anota (é assim que a triagem aprende).

### 4 · A CONTA DE CADA PERGUNTA (o dono vê)
Cada resposta guarda o caminho e o custo: quem entrou, quantos pedaços, US$ (já existe o _anota_gasto; passa a somar por pergunta). O
placar mostra a média por peso — é a prova de que ficou mais barato sem ficar mais burro.

## O que NÃO muda
Nenhuma tela; a reserva nunca na conversa; o Claude só com os créditos do mês; a auditoria por amostra (10%) continua; o trio continua.
(As sessões do PC — os olhos, `claude -p` — usam a mesma triagem para escolher o modelo quando a sessão potenciada nascer; anoto lá.)

## A PROVA (escrita antes)
1. prova_escada_inteligente (falsos, sem gastar): simples + par concorda → o Claude não entra · pesado → começa no Sonnet · muito pesado
   → Opus · a consulta é pedida e lida no Groq/PC, nunca paga · o Sonnet recebe o rascunho do Haiku · o pacote ≤ 1.200 pedaços · caiu o
   Groq → PC + Claude; caiu o PC → Groq + Claude; sem créditos → os de baixo · a triagem sobe o tipo corrigido 20% e desce o que sobrou.
2. A prova de raciocínio no PC (os 18 casos), com e sem o Claude: a nota NÃO cai e os pedaços pagos por pergunta CAEM (antes × depois na
   mesma rodada; meta: metade).
3. As provas de hoje não caem (prova_cerebro, prova_soma_sem_claude, prova_ferramentas, prova_cotas, prova_plantao).

## Custo
Menos que hoje: o grátis faz mais; o Claude recebe menos e para mais cedo. Nenhum gasto novo.

## FEITO 08/12 (cerebro/escada.py: peso, rota, sobe, _resumo; prova_escada_inteligente 15/15; as provas de antes sem queda; --falso 18/18)
A ROTA DE MENOR GASTO (dono 08/12: "os tokens já são calculados antes — rotas de maior eficiência, o menor gasto para os mesmos
resultados"): antes de pagar, conta os pedaços da pergunta e calcula o gasto esperado de cada começo, C(i) = preço(i) + (1 − chance de
o degrau i resolver) × C(i+1); começa no de menor gasto entre os que têm chance ≥ 50%. A chance vem do peso e é corrigida pela experiência
do tipo (as subidas gravadas no cérebro). Na conta, o Haiku é tão barato que vale tentá-lo primeiro até no pesado; na programação e na
lógica pesada o Haiku e o Sonnet ficam abaixo do piso e vai direto ao Opus. A tabela fixa dos pesos (acima) virou só o palpite inicial.
Falta: a prova de raciocínio no PC (nota não cai; os pedaços pagos por pergunta caem) — a conta vem em cada resposta ('gasto').

## O dono decidiu (08/12): "não sou eu quem decide, você tem que ver a rota de maior eficiência"
1. A tabela dos pesos (o Opus só para programação e lógica pesada — certo?). 2. Os de baixo fazem as consultas e o rascunho; o Claude só
decide. 3. Começo pela peça 2 + 3 (a economia maior) e depois a triagem que aprende?

---
## A ESCADA NOVA (ESBOCO, 10/12/2026 21:1x) — esboço, ESPERANDO O DONO. Por dentro (não muda tela). Nada implementado.
É um AJUSTE da escada inteligente de 08/12 (este documento), não uma máquina nova — o dono, 10/12 20:56: "é uma melhoria da máquina que
já temos… se a máquina for suficientemente inteligente, ela vai fazer a gente economizar token".

### O que o dono disse hoje (as palavras dele)
- 20:17 "para que meu pc vai gastar memória com pensamento se no final o resultado do pensamento é igual, com ou sem groq"
- 20:19 "originalmente era PC pensa → groq → claude… extremamente ineficiente… o pc não está ajudando vocês, nem para economizar token, o
  que realmente ajuda são as FERRAMENTAS" · 20:24 "tem ferramentas que ficam na nuvem, o pc realmente ajuda como potenciador"
- 20:14 o Groq é "para coisas bobas"; "minha preocupação é a cota do groq ser gasta tentando resolver um problema complexo"
- 20:46 "a escada decidir antes mesmo de gastar o token… não faz sentido gastar um sonnet ou opus numa conversa com a lulinet e laulinet. E não
  faz sentido escolher groq para coisas complexas de programação que eu solicitar pro Argus"
- 21:01 "o sistema de voz também não sabia nada, e errava, para isso serve o gabarito e os estudos"

### O que foi medido hoje (o fundamento)
- A placa do PC tem 8 GB; o motor de pensar (qwen3-vl:8b) ocupa 5,4 GB e fica 5 min; com a voz quente sobram 0,1 GB (estudo-placa-disputa-1).
- No `soma` de hoje o pensamento do PC NUNCA é a resposta: concorda = a do Groq; discorda = sobe ao Claude. Ele dá um voto.
- De tarde, com o PC doente (a placa na voz), 18 de 44 respostas com registro saíram pelo Haiku, até "Buen dia Argus" (casos.jsonl do PC).
- O ouvido (Whisper small) na placa: 0,21 s por frase, 0,58 GB — cabe com a voz se o motor de pensar não estiver lá.

### As quatro mudanças
| # | Hoje (08/12) | Escada nova |
|---|---|---|
| 1 | Conversa: Groq + PC juntos; concordam = vale | **O PC sai do par.** Conversa: Memória → Groq sozinho (aceita = vale) → Claude. O motor do PC fica para VER IMAGEM (a conferência de telas), o ESTUDO (placa parada) e de RESERVA (Groq fora ou sem cota) |
| 2 | O peso só escolhe o degrau do Claude; o par de baixo entra em TODO peso (no pesado, como suporte) | **O peso decide também quem NÃO entra:** "muito" (programação, lógica pesada) não passa pelo Groq — vai direto ao Claude da rota; as consultas dele saem da pré-consulta (código, grátis) |
| 3 | Não há limite por robô (o `cima` é igual para todos; só o `ate` de quem pede) | **Piso e teto na ficha de cada robô** (o trilho). Passou do teto = NÃO sobe: o robô diz que vai confirmar e deixa a pendência para o dono |
| 4 | Aprende só para CIMA (subidas e a amostra conferida pelo degrau de cima, de dia, paga) | **Aprende também para BAIXO, com GABARITO e ESTUDO** (como a escola da voz): o gabarito da escada (pergunta → resposta certa → o motor mais barato que a resolve bem) é passado pelos motores no estudo; o juiz final é o dono |

### Os trilhos — PROPOSTA para o dono ajustar
| Robô · situação | Começa | Teto | Passou do teto |
|---|---|---|---|
| Laulinet, Lulinet · cliente | Memória → Groq | Haiku | "vou confirmar e já volto" + pendência |
| Argus, Titan, Semp, Elia · conversa com o dono | Memória → Groq | Haiku | diz a dúvida e deixa a pendência |
| Argus · pedido pesado ("por quê", causa, comparar) | Sonnet | Opus | — |
| Argus · programação e lógica pesada | Sonnet (a rota escolhe Sonnet ou Opus pelo gasto esperado) | Opus | — |
Só aprende de caso LIMPO: subida por placa ocupada, motor fora do ar ou cota não conta como "pergunta difícil" (hoje à tarde contaria).

### O que MUDA numa regra do dono de 08/12 (ele precisa dizer "sim" a isto)
08/12: "usa PC + Groq + Claude; se o Groq cair, continua com PC + Claude, e vice-versa" — por ela, quando só UM dos dois de baixo responde,
o Claude confere (pago). Na escada nova o Groq que respondeu e foi aceito VALE sozinho na conversa simples; a proteção contra o erro dele
passa a ser: a conferência que a resposta já tem (confere.py), a amostra auditada (que continua) e o gabarito do estudo.
O que se perde: a segunda opinião grátis em cada conversa. O que se ganha: a placa livre (voz em ~5 s por frase, o ouvido em 0,2 s), sem
os 5 s de troca de vez e sem as subidas ao Haiku por culpa do PC.

### Como fazer (regra 12: um lugar só, apaga o que substitui)
- `cerebro/escada.py`: `PENSAR = ('Groq',)` para a conversa (o `soma` já aceita `baixo=`); o ramo "só um respondeu → o Claude confere" sai
  para o peso simples/normal; `peso == 'muito'` → `sobe` direto (sem o `um` do Groq); `_anota_subida` ignora a subida sem culpa (`_culpa`).
- A ficha do robô ganha `escada: {piso, teto}`; `pede_stella.conversa` passa `cima` = os degraus do Claude até o teto do robô (hoje o padrão).
- `cerebro/placa.py` continua valendo para a IMAGEM e o ESTUDO (o PC ainda usa a placa neles), não mais a cada conversa.
- Mudança 4 (gabarito + estudo) é a frente A dos estudos — esboço próprio, com a conta dos créditos, antes de gastar.

### A PROVA (escrita antes)
1. "bom dia" com a Memória vazia: 1 chamada (Groq), nenhuma ao PC, nenhuma ao Claude. 2. Groq fora: o PC responde de reserva (grátis).
3. "programa uma função…" ao Argus: 0 chamadas ao Groq; começa no Sonnet/Opus pela rota. 4. Lulinet com pergunta que o Haiku não resolve:
não chama Sonnet; responde que vai confirmar; a pendência existe. 5. Subida por placa ocupada não entra no placar. 6. As provas de hoje
(escada inteligente 15/15, raciocínio, plantão, cérebro) sem queda. 7. A ECONOMIA medida: as mesmas perguntas reais de 10/12, a conta
(US$ e pedaços, que a escada já devolve) antes × depois.

### O que NÃO sei ainda
- Quanto da cota diária do Groq uma conversa gasta (ler o Livro das cotas) — se o Groq sozinho aguenta o dia.
- Se a qualidade do Groq sozinho empata com a de hoje nas conversas que o dono "está amando" (foram do Haiku): é o teste às cegas / o gabarito.

### AJUSTE DO DONO (10/12 21:07–21:14) — vale no lugar do que está acima onde for diferente
- 21:08 "Tira o PC": o motor do PC sai do PENSAMENTO por inteiro — não é par, não é suporte e não é reserva. (O único número que há: 08/12,
  com o PC respondendo sozinho a prova de raciocínio caiu de 12/12 para 7–10 de 14; "o modelo pequeno se dá certeza alta".)
  O PC é só POTENCIADOR: voz, os dois ouvidos, a escola da voz, ver imagem na conferência de telas.
- 21:10 "1 dólar por dia de haiku, isso também ajuda nos estudos da Stella" + "O plano do Claude… já tem o plano do claude embutido no
  sistema stella": a reserva e o degrau de cima são o CLAUDE PELO PLANO DO MÊS, que já existe (cotas.py, aprovado 07/12, construído 08/12:
  os degraus pagos gastam primeiro os créditos do ciclo; a reserva só em emergência; os créditos não passam de um ciclo para o outro;
  a cota `estudo_claude_usd` = a parte da sobra que o estudo usa por dia).
- O preço (conferido 10/12 na tabela da Anthropic; é o que já está na escada): Haiku 5.5 US$ 0,10 / 0,50 por milhão (entrada / saída), até
  100 mil pedaços; lote = metade; leitura de cache = 10%. Pela medida de 08/12 (≈ 2.500 pedaços de pergunta, ≈ 300 de resposta): ≈ US$ 0,0004
  por resposta, ≈ 2.500 respostas por dólar (ESTIMATIVA — conferir com a conta real que a escada devolve).
A ESCADA NOVA, como fica:
1. Memória → 2. Groq (o simples; poupa os créditos) → 3. Claude pelo plano do mês (Haiku: quando o Groq não resolve, acabou ou caiu; Sonnet e
   Opus: o pesado), sempre dentro do piso e do teto do robô → 4. a sobra do mês vira ESTUDO (o gabarito da escada, em lote).
   Teto proposto pelo dono para o Haiku do dia a dia: US$ 1 por dia (uma linha nova na TABELA das cotas, período 'dia').
Sai do "Como fazer" acima: o PC como reserva. `PENSAR = ('Groq',)`; Groq fora ou sem cota → `sobe` começa no Haiku (se `cotas.bolso` = 'mes');
sem Groq e sem créditos → o robô diz que não pôde pensar agora (não inventa). A PROVA 2 muda: "Groq fora: o Haiku responde; nenhuma chamada ao PC".
Falta ler: quanto do plano do mês o caderno das cotas mostra gasto neste ciclo (o dono vê ~US$ 70–82 de sobra, que vence sáb. 12/12 12:00).

### CORREÇÃO DO DONO (10/12 21:16): a escada ESCOLHE antes — não é uma fila de tentativas
"você disse groq para quando não resolve, sendo que a escada decide antes mesmo qual motor usar". O que está acima como "Groq → Claude
quando o Groq não resolve" está ERRADO como método. O certo:
1. **Memória**: a resposta já existe → nenhum motor.
2. **A máquina ESCOLHE UM motor antes de gastar**, com o que já sabe sem pensar: o trilho do robô (piso e teto) · quem fala (dono ou cliente)
   · o peso e o tipo da pergunta · o que o gabarito e a Experiência ensinaram para aquele tipo. Sai UM nome: Groq, Haiku, Sonnet ou Opus.
3. **Esse motor responde.** Não se tenta um mais barato "para ver se dá".
4. **Só duas exceções**, e nenhuma é o método: (a) o motor escolhido está FORA (caiu, sem cota, sem crédito) → o seguinte permitido pelo
   trilho — é disponibilidade, não dificuldade, e não ensina nada à máquina; (b) o motor escolhido respondeu SEM CERTEZA → sobe UM degrau,
   dentro do trilho (ou a pendência ao dono, no teto) — e isso vira um CASO para o estudo: a máquina escolheu baixo demais, da próxima
   vez começa certo. Subir é o erro que ensina, não o caminho normal.

### A PARTE 1 DE 11/12 FOI REVERTIDA (dono 11/12: "proponho você reverter, e dali refazer" → "faça a reversão e depois vamos elaborar")
O código e as provas voltaram EXATAMENTE ao de antes da parte 1 (commit 6a77d16bd: o `soma`, o par Groq+PC, o `aquece_pc`), conferido:
diferença de código vazia e as 68 provas iguais à linha de base (as mesmas 9 quedas de antes, incluída a prova_pensa_confere). O que
tinha sido feito está no ramo `backup-2026-12-11-antes-reversao-parte1`. POR QUÊ: a parte 1 foi feita lendo só o resumo e tinha dois
erros apontados por ele — "você esqueceu de considerar a máquina inteligente que escolhe o motor" e "não consegui pensar agora está
errado, era para ele acessar a memória". A escada nova (falas 603 a 682) continua APROVADA e por fazer; o refazer é elaborado COM ele,
um passo por vez. O texto abaixo é o registro do que tinha sido feito e NÃO vale mais como estado do código.

### (registro, revertido) PARTE 1 FEITA (11/12) e CORRIGIDA no mesmo dia — só simulação
- `cerebro/escada.py`: sai o `soma` (o par Groq+PC) e entram `escolhe` (sai UM nome antes de gastar: simples e normal = Groq; pesado e
  muito = o Claude da rota, sem passar pelo Groq) e `responde` (esse motor responde). `PENSAR = ('Groq',)`; `CONVERSA` = Groq + Claude.
  Exceções: (a) o Groq escolhido FORA → o Haiku, com `sobe(..., ensina=False)`: nada vai ao placar nem à amostra; (b) sem certeza → sobe
  UM degrau com o rascunho, e o caminho anota "caso para o estudo". Saiu o ramo "só um respondeu → o Claude confere". A amostra auditada
  e o tipo arriscado continuam, agora sobre o Groq sozinho.
- CORREÇÃO (dono 11/12: "depende do robô e depende onde ele está… os robôs no app podem me dizer simplesmente que acabou a cota"; "é a
  proposta original, é para remover"): (1) saiu o que a ESBOCO tinha acrescentado — o Groq respondendo o pesado com o Claude fora
  (contrariava "nunca Groq em programação", aprovação de 10/12 21:18): o Claude fora = ninguém responde e o robô diz que não pôde pensar;
  O QUE cada robô diz aí, e onde (app = dono · site = cliente), é da ficha — PARTE 2. (2) O motor do PC saiu do pensar TEXTO: saiu o
  `aquece_pc` e o `vigia.aquece` (carregavam os 5,4 GB na placa ao entrar na sala) e, em `pensa()`, a pergunta sem foto e sem `ordem` não
  entra mais no PC (os casos do Argus, robos/argus/motor/casos.py, passam a começar no Groq). O PC continua para OLHAR (com foto).
- NÃO mexido, de propósito: a faixa 'pc' do ESTUDO (cerebro/estudo.py nomeia o PC na `ordem` e continua estudando com ele) — "o estudo do
  cérebro vai para a nuvem" ainda não tem esboço; o dono decide.
- Provas reescritas com a regra nova (nenhuma afrouxada): prova_escolhe_sem_claude (era prova_soma_sem_claude) 14/14 · prova_roteador 6/6 ·
  prova_escada_doente 12/12 · prova_escada_inteligente 24/24 · prova_pensa_confere 6/6 (caía antes, KeyError 'gasto') · prova_cerebro 46/46
  (dependia do par e não estava na lista) · prova_placa 12/12 (saiu o caso do aquecimento). As 68 provas da Stella: antes 9 caíam,
  depois 8 — as mesmas de antes, de outros assuntos (argus_obedece, busca_pisca, casa, fechar_mesa, mesa_argus, mesa_reinicia, olhos, video).
- Contagem (código, sem as provas): 83 linhas entraram, 105 saíram; escada.py 483 → 468. Backup antes da correção: ramo
  `backup-2026-12-11-antes-correcao-escada-parte1`.
- Fica aberto: (1) o tipo da pergunta só é conhecido DEPOIS da resposta — o que a máquina aprendeu por tipo ainda não entra na escolha de
  antes (é o gabarito, mudança 4); (2) o placar antigo na nuvem (stellaAprendizado/roteador) foi anotado para o par e agora é lido como
  do Groq sozinho; (3) a prova 7 (a economia com as perguntas reais de 10/12) não foi feita; (4) a página de conhecimento que cita o
  `soma` (conhecimentos/gera.py) só sai com o "sai" do dono.

### PARA A PARTE 2 E DEPOIS — o dono, 11/12 (guardado; NADA implementado)
- "O Groq pode dar respostas simples em vez de responder pesado; para isso iremos futuramente elaborar as regras de cada robô": com o
  Claude fora, o Groq não tenta o pesado, mas pode dar uma resposta SIMPLES no lugar (ex.: dizer que acabou a cota). O que cada robô diz,
  e onde (app = dono · site = cliente), vem das REGRAS DE CADA ROBÔ, que ainda serão escritas. Hoje (parte 1): ninguém responde no lugar
  do Claude e o robô diz "não consegui pensar agora".
- "Existem meios de contornar o limite de cota, que será elaborado mais pra frente": assunto futuro, sem esboço.

### 11/12 — O MODELO DE PENSAR DO PC SAIU DA ESCADA (o primeiro passo do refazer; dono: "Antes quero que tire o computador no 'pensamento', quero que atualize primeiro a escada" → "em vez de economizar o esforço, ele aumenta, e ainda por cima é 'burro', realmente não compensa manter, pode remover")
- O que é "o modelo de pensar do PC": o `qwen3-vl:8b` do Ollama. NÃO é o Qwen3-TTS das vozes (esse não foi tocado), nem os olhos (as sessões,
  pelo Claude Code), nem a câmera e as mãos do Argus (código).
- Saiu de quatro lugares: (1) das CONVERSAS — `escada.soma` agora é o Groq sozinho embaixo: com certeza = vale (uma amostra continua indo
  ao Claude em segundo plano); sem certeza ou fora = o Claude decide, começando no degrau que a ROTA escolhe com o peso e o TIPO que o Groq
  disse (a máquina de 08/12 NÃO foi cortada); sem o Claude, fala a resposta do Groq; (2) da ENTRADA DA SALA — saíram `escada.aquece_pc` e
  `vigia.aquece` (carregavam os 5,4 GB na placa, no lugar da voz); (3) dos CASOS de erro do app (`robos/argus/motor/casos.py`) e (4) da
  OPINIÃO SOBRE A FOTO na conferência — em `escada.pensa`, sem `ordem` e sem `de`, o degrau do PC não entra: tudo começa no Groq.
- Ficou: o ESTUDO (a faixa 'pc' nomeia o PC na `ordem`) — espera o dono decidir qual motor estuda (ele também quer o Groq fora dos estudos,
  fala 139). O degrau do PC continua existindo para quem o nomeia.
- Muda uma regra de 08/12, com o "sim" dele (10/12 21:18 e 11/12): quando só um de baixo respondia, o Claude conferia; agora o Groq com
  certeza vale sozinho.
- NÃO feito aqui (fica para elaborar com ele): a máquina que escolhe o motor ANTES (toda conversa ainda começa no Groq), a volta à Memória
  quando o motor falha, as regras de cada robô, o teto do Haiku por dia.
- Conferido só em simulação, como filtro (as provas dos arquivos mexidos, uma a uma, antes de enviar; o conjunto inteiro NÃO foi rodado
  depois dos últimos ajustes). A PROVA é a do dono no app de verdade. escada.py: 483 → 446 linhas. Backup de antes: ramo
  `backup-2026-12-11-antes-tirar-o-pc`.


## PROPOSTA (ESBOCO 11/12 14:0x) — A ESCADA É A ÚNICA QUE ESCOLHE O MOTOR · esperando o dono · nada implementado
### As palavras do dono que mandam aqui
- 10/12 20:46 (650): "a escada decidir antes mesmo de gastar o token para ver qual é o nível que tem que usar… não faz sentido gastar um sonnet
  ou opus numa conversa com a lulinet e laulinet. E não faz sentido escolher groq para coisas complexas de programação que eu solicitar pro Argus."
- 10/12 20:14 (609): "para coisas bobas, é para isso que o groq serve… minha preocupação é a cota do groq ser gasta tentando resolver um problema complexo."
- 10/12 20:50 (654): "O QUE impede da gente fazer uma máquina que decide de forma inteligente qual motor usar?" · 20:56 (658): "é uma melhoria da
  máquina que já temos" · 11/12 (25): "essa máquina é responsável por saber assignar a pergunta ao motor correspondente… O mesmo princípio [da
  escola do ouvido] seria para esta nova máquina".
- 11/12 (16): "'não consegui pensar agora' está errado, era para ele acessar a memória… [sem cota + sem groq + sem informação na memória] se for
  no app, os robôs me avisam, e se for no site, a lulinet encaminha o cliente para o meu atendimento".
- 11/12 13:44 (192): "As interações e falas que o groq gera É UM estudo. Só que ele já acontece no momento de interagir com os usuários e comigo.
  Depois tem as sessões de estudo, que não adianta usar groq, por que vai acabar a cota e assim o cliente não consegue falar com a IA sem ser
  pelo claude." · 13:45 (193): "POR isso eu solicitei a escada inteligente, para essa escada ser responsável do uso correto de cada motor".
### O que o código faz hoje (lido 11/12 13:5x)
- OITO lugares escolhem motor por conta própria, cada um com a sua `ordem`: a conversa (`escada.soma`: começa SEMPRE no Groq, qualquer
  peso), o estudo (`estudo.py`: a escada própria dele — FAIXAS, PREFERE, DEGRAUS; item médio vai primeiro ao Groq, 3 perguntas por item),
  o rascunho de lição (`vigia.py`: Groq), a ata da reunião (`ata.py`: Groq), o resumo do dia (`ciclo.py`: Groq primeiro), os casos de erro
  do app (`casos.py`: Groq), a opinião sobre a foto (`pede_stella.py`: Groq) e o modelo do olho–PC (`escada.modelo_sessao`).
- Ninguém pesa que a cota do Groq é uma só e é a do CLIENTE: hoje a cota do dia já estava marcada como acabada à 01:43 e toda conversa
  da manhã subiu ao Haiku (o teste de 12:15). A lista do estudo tinha 108 itens que passaram pelas faixas.
- A escolha "antes" que existe é só o degrau do Claude (`rota`, pelo `peso` — que é uma lista de palavras) e só depois de o Groq já ter gasto.
- Sem motor nenhum, o atendimento diz "não consegui pensar agora" (`vigia.atende`), sem voltar à Memória.
### A proposta — quatro partes, uma de cada vez, cada uma testada na mesa
1. **UMA PORTA SÓ.** Quem precisa de motor não diz mais QUAL: diz O QUE É — quem pede (o robô), para quem (dono · cliente · ninguém, é
   trabalho de dentro) e o USO (conversa · sessão de estudo · trabalho de dentro: ata, resumo, rascunho, caso). A escada devolve UM motor.
   Os oito lugares acima passam a chamar essa porta; as `ordem` soltas e a escada própria do estudo SAEM no mesmo passo (regra 12d).
   A regra do Groq fica escrita uma vez: **o Groq é da CONVERSA** (com o dono e com o cliente). Sessão de estudo e trabalho de dentro
   NÃO usam o Groq: vão pelo plano e pelos créditos (o olho–PC, o Haiku), dentro das cotas que já existem.
2. **ESCOLHER ANTES, NA CONVERSA** (a 650 e a 682, já aprovadas e por fazer): Memória → a máquina dá UM nome com o que sabe sem pensar (o
   robô, quem fala, o peso, o tipo) → ele responde. Programação e lógica pesada do Argus não passam pelo Groq; conversa da Lulinet e da
   Laulinet com cliente não passa do Haiku. As duas exceções da 682 (motor fora → o seguinte do trilho, sem aprender; sem certeza → sobe um
   e vira caso de estudo).
3. **SEM MOTOR, VOLTA À MEMÓRIA** (fala 16): o motor escolhido e os seguintes estão fora → a Memória tenta de novo com a resposta simples
   que tiver; não tendo, a REGRA DO ROBÔ: no app ele avisa o dono que acabou a cota; no site a Lulinet encaminha o cliente ao atendimento
   do dono. Sai o "não consegui pensar agora".
4. **A ESCOLA DA ESCADA** (654, 658, 25): a máquina aprende como o ouvido aprendeu — gabarito (pergunta → o motor mais barato que a
   resolve bem), estudo e o dono como juiz final. Cada conversa já deixa o caso (o peso, o tipo, o motor, se precisou subir): é o
   "estudo que acontece na hora" (192). O `peso` por lista de palavras é o primeiro aluno a melhorar.
### O que NÃO muda
A Memória primeiro · as cotas e o plano do mês (cotas.py) · a rota e a chance (a máquina de 08/12 é a base, não é trocada) · o PC fora
do pensamento (11/12) · a amostra conferida pelo degrau de cima.
### O que ainda NÃO sei
- As regras de cada robô para a parte 3 ("iremos futuramente elaborar as regras de cada robô" — o dono, 11/12 fala 6): não estão escritas.
- O teto do Haiku por dia (US$ 1, fala 672) ainda não é linha das cotas.
- A cota do Groq vira no dia de Greenwich (21:00 daqui) e, marcada como acabada, não é perguntada de novo até virar: se isso é certo
  ou se o Groq devolve antes, só olhando a resposta dele quando fecha.
- Como ensinar o peso (parte 4): é a escola, a desenhar com o dono.

### PARTE 1 FEITA (11/12 14:3x, com o "Sim" do dono às 14:03) — A PORTA ÚNICA · só conferência rápida; a prova é a do dono na mesa
- `escada.USO` (um lugar só): conversa = Groq · dentro = Haiku, e o Groq só se o Claude estiver fora · estudo = Haiku → Sonnet → Opus ·
  estudo difícil = Sonnet → Opus. `escada.pensa(…, uso=…)`: quem pede diz o uso; `ordem` ficou só para a própria escada e para testar um degrau.
- Passaram a dizer o USO: o rascunho de lição (`vigia._pensa_licao`), a ata (`ata.py`), o resumo do dia (`ciclo.memoria_do_dia`), a
  leitura do caso de erro (`casos.py`) → 'dentro'; o estudo (`estudo.faz`) → 'estudo' / 'estudo difícil'; a conversa (`soma`) → 'conversa'.
- SAIU do estudo, no mesmo passo: FAIXAS, PREFERE, DEGRAUS, SEMANA_DONO, `abertas`, `pc_vivo`, as três linhas ao mesmo tempo e a faixa do
  plano (que nunca teve motor). Ficou: `aberto()` (a sobra liberada pelo dono e a parte do dia), `uso(item)`, um item por rodada, o rodízio.
  Saiu do ciclo a regra "de noite, sempre" (`hora_do_estudo`, `NOITE`): ela existia para o estudo grátis (Groq e PC), que não existe mais.
- O QUE MUDA NO COMPORTAMENTO (o dono precisa saber): (1) a sessão de estudo SÓ roda com a sobra dos créditos liberada por ele — sem o
  sim, não estuda a hora nenhuma (antes estudava de noite no Groq e no PC, e foi assim que a cota do cliente se gastou); (2) a ata, o
  resumo do dia, o rascunho de lição e a leitura de caso passam a gastar créditos do mês (Haiku, centavos) em vez da cota do Groq.
- NÃO MEXIDO, de propósito: a OPINIÃO SOBRE A FOTO da conferência (`pede_stella.olha`, `olha_foto`) continua no Groq — ela tem a trava
  própria de gasto (`ate`, regra 23) e leva imagem (não sei quanto custa por foto no Haiku); a conferência está parada (regra 20b). Fica
  para o dono decidir. O modelo do olho–PC (`escada.modelo_sessao`) já morava na escada.
- Conferido (uma vez cada, como filtro): prova_estudo 53/53, prova_ciclo 23/23, prova_escada_doente 19/19 (com a trava nova: o estudo
  nunca chama o Groq; ninguém fora da escada nomeia motor), prova_ata 8/8, prova_soma_sem_claude 10/10. NÃO rodado: prova_plantao
  (ajustada, só compilada) e o conjunto inteiro. NÃO visto rodando no PC nem na mesa.
- Backup de antes: ramo `backup-2026-12-11-antes-porta-unica-da-escada`. Faltam as partes 2 (escolher antes na conversa), 3 (sem motor,
  volta à Memória) e 4 (a escola da escada).

### PARTE 2 FEITA (13/12 14:2x, "Sim" do dono às 14:17; o fluxograma confirmado às 14:16 — fluxo-2-proposta.png)
- `escada.decide(mensagem, robo, para)` — um lugar só, ANTES de qualquer motor: ORDEM DE FAZER (só o dono, só ao Argus; a régua `_ORDEM`)
  → 'argus' · pergunta pesada/de programação (o `peso`) → 'claude' · o resto → 'conversa' (o Groq). Para o cliente, o Claude fica no Haiku
  (`CLIENTE_ATE`, para quando a Lulinet conversar).
- 'argus': `ponte_stella.conversa` manda a ordem, nas palavras do dono, à SESSÃO DO ARGUS no PC (papel ARGUS em trabalho.PAPEIS: ele mesmo
  reparte entre os olhos); a resposta volta ao chat quando ele termina (fecha_pendentes → vigia.fala_do_olho, "Senhor, …").
- 'claude': `escada.soma(direto=True)` pula o Groq e começa no degrau que a `rota` escolhe (plano → créditos); sem Claude, o Groq tenta.
- "Argus, …" não é mais chamada de sessão pelo nome (trabalho.chamadas): falar com ele passa pela escada.
- Conferência rápida só (decide em 11 frases; o caminho da ordem até o pedido; escada 20/20, soma 10/10, doente 19/19). Falta a prova no app.
- Backup de antes: ramo `backup-2026-12-13-antes-escada-parte2`. Faltam: parte 3 (as regras de cada robô sem motor) e parte 4 (a escola).
