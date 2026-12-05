# Caderno da Stella → Argus (esboço ESBOCO · organizado com calma em 05/12 07:20)

Um documento só, sempre a última versão (regra 7). O histórico de cada decisão está na MEMORIA-PROJETO (05/12 06:39–07:20).
Desenho para o dono: artefato "Colmeia Stella: o sistema que aprende" (https://claude.ai/artifact/Ci3ZTSFxDEPFdkYpcig2v1).

## 1. Quem é quem
- **A Stella é o sistema** (dono 06:41: "é da Stella que nasce o Argus"). Tudo o que é comum mora nela: o cérebro com a escada, o caderno, o índice da memória, o estudo diário e a fila da placa.
- **Os robôs nascem dela**: cada um é a Stella com uma área e um ajuste próprio. O **Argus** é o de telas, testes e consertos, e trabalha na sala ao vivo. Robô novo já nasce sabendo o que a colmeia sabe.

- **Onde mora (dono 05/12 07:40–07:49)**: "não é Argus setor Stella, é Stella setor Argus". A Stella nasce em **work/stella/** e APONTA para o Argus (work/stella/robos/argus fica onde está: "o Argus, tecnicamente, já está pronto"; renomear 160 arquivos quebraria o PC, o GitHub e a nuvem). A Stella fica com a CENTRAL, o escudinho. O plantão recebe o pedido "stella" como dele (roda work/stella/provas/prova_*.py no PC) e a pausa "só conferências" deixa a Stella passar, como a voz e o gesto (provas leves, sem placa).

## 2. Por quê (palavras do dono)
- "Tirar esse gargalo, com novas melhorias ao sistema ao vivo, é o primeiro passo antes de tudo" (o carro híbrido: gasta menos e roda mais rápido).
- "O Argus mexe e faz tudo e passa tudo em texto, de uma vez, para o Claude analisar."
- "Todas as IAs precisam aprender, a colmeia Stella é o sistema." · "Quanto antes terminarmos, antes ela começa a aprender de nós."
- O gargalo medido em 04–05/12: na sala, o Claude só vê o app quando roda uma checagem (20 s a 1 min cada); entre duas respostas, ninguém escuta o dono.

## 3. Princípios (valem em todos os passos)
1. **Cuidado especial** (dono 06:51: "não pode ter erros, porque se vier com erros vai nos atrapalhar"): a prova escrita antes do código (o que é certo e o que nunca pode acontecer) · um conferidor de fora (sessão nova, juiz interno) · teste no PC de verdade, no laboratório (teste na nuvem não conta) · um passo por vez, com o ok do dono · backup antes de tocar dados (regra 8) · parar sempre num ponto seguro, nunca pela metade e ligado.
1b. **O Claude testa SEMPRE, pessoalmente** (dono 05/12 08:22: "EU QUERO que você especificamente teste sempre, a Stella é especial pra mim"). Nada da Stella é "pronto" sem os 5 sinais: (1) a prova escrita antes passa aqui; (2) o envio conferido (o que foi pedido = o que foi enviado = o que chegou ao GitHub); (3) a prova roda NO PC pelo plantão e dá PROVAS OK; (4) o Claude OLHA o resultado de verdade (o arquivo, a tela, o registro), não só a mensagem "ok"; (5) a resposta ao dono diz o que foi testado e o que não foi. Faltou um sinal = não está pronto, e o dono fica sabendo qual.
2. **PC potenciador, nuvem reserva** (dono 03/12 10:35, reafirmado 05/12 07:09): uma regra só, nos dois sentidos — PC vivo, o trabalho vai ao PC; senão, à nuvem; o PC voltou, o trabalho volta para ele.
3. **Ensinamentos sem hierarquia** (dono 05:45): o dono, o Claude e o Opus da Stella ensinam juntos. Meta realista: capaz de consertar os erros futuros, não igual ao Claude.
4. **Orçamento por conserto** (dono 07:19): sem teto mensal fixo; o dono diz quanto há para cada conserto e faz a recarga. A Stella pergunta antes de subir a escada paga e para no limite dito (regra 23).
5. **Mundo fixo é seguro**: as mãos que o Argus já tem (emulador e simulador, rede só da cópia, aprovado 02/12) continuam como estão. Só as mãos na SALA (o celular do dono) esperam o vazamento fechado.
6. **Nada publica sem as travas de hoje**: Argus, selo, OK ESBOCO, regras 20 e 21.
7. **Antes de propor, procurar o que o dono já decidiu** (lição de 07:09: o "PC potenciador" foi proposto como novo, mas era de 03/12).

## 4. O caminho em 7 passos (dono 07:15–07:16)
Cada passo começa com a sua prova escrita e só começa quando o anterior estiver provado e com o ok do dono.

**Passo 1 · A Stella saber o que vale** (só lê; nada é mexido)
- 1.1 O índice da memória — FEITO (work/stella/memoria/indice.py; 2.772 trechos; 0,2 s; testado aqui, não no PC).
- 1.2 Numa busca sobre uma tela, o índice mostra primeiro a linha do mapa (APP-MAPA), que é o que vale; esboço que o mapa não cita aparece com o aviso "não está no mapa". — FEITO 05/12 (prova escrita antes: work/stella/provas/prova_indice.py, 7/7). Achado: sala-argus está na Fila (implementar) mas não no mapa — buraco do mapa, para a super limpeza.
- 1.3 Toda sessão busca no índice antes de propor — FEITO 05/12 (regra 2 do CLAUDE.md). Falta: testar no PC (o índice no Windows/WSL).
- A limpeza das pastas SAIU daqui: vira a "super limpeza", projeto próprio, depois (dono 07:35).

**Passo 2 · O PC avisar que está vivo** — sem isso a Stella não sabe se usa o PC ou a nuvem. A ponte escreve o sinal (stellaMaquinas/pc); conserta também o "PC desligado / procurando o PC" falso. Quem: ESBOCO (ponte) + NUVEM (regra de escrita).

**Passo 3 · Olhos e ouvidos do Argus na sala** — o fim do gargalo. Só lê e escuta.
- APP: ao ligar a sala, cria `stellaPedidos {para:'argus', acao:'sala_entra', dados:{codigo, vence}}` (opção B do dono 06:50, "é o longo prazo"; o mesmo caminho da voz). Ordem `texto`: a tela em texto (a "coleta retrato" do laboratório já devolve as peças com texto, posição, cor e letra — é a base pronta). Os erros do app vão junto com a resposta. Esboço montável antes (ESBOCO).
- NUVEM: o crachá do `argus` entra com o código e escreve mensagens `de:'argus'`; o código nunca sai da sala nem vai ao projeto.
- ESBOCO: a ponte aceita `sala_entra` e liga o **vigia** (lê a sala de 1 em 1 s, responde "recebido", monta o PACOTE: mensagem + tela em texto + erros do app + log do PC + trechos do índice sobre o assunto); a sessão do Claude lê o pacote numa chamada só (`espera`, que volta no segundo em que chega algo).
- Junto: as caixas aprovadas que faltam, "Fale com a Stella…" (Mesa, 03/12 08:40) e "Fale com o Argus…" (sala, 03/12 14:17).
- Detalhes que não podem ser esquecidos: PC desligado → o pedido espera e o app mostra "Argus ausente" (o caminho de hoje continua) · o Argus só confirma e monta o pacote, uma sessão só responde · a tela em texto pode ter preços e nomes: só nuvem de testes, PC e Claude, nunca o projeto · a sala vence em 55 min: o vigia sai e volta com o código novo · o Claude só lê quando está acordado (numa sessão, fica na espera longa) · o vigia ganha provas no Argus (regra 12e) · enquanto o app não publica, nenhum atalho (nada de colar código no PC); prova com um pedido de teste no lafouch-teste.

**Passo 4 · O primeiro caso: o vazamento** (defeito de 05/12 06:46: "aparelho principal" escolhido no LABORATÓRIO apagou a base do app PRINCIPAL). O dono discordou de uma "parte 0": "com a Stella podemos fechar esse vazamento, e é justamente o treinamento perfeito para ela".
- Antes: conferir que a cópia automática da base REAL existe e está boa (no laboratório aparece "Nenhuma cópia"); quem faz: o Argus e o Claude (dono 07:19).
- O Argus REPRODUZ o apagão no mundo fixo (emulador + duas nuvens de mentira, "laboratório" e "produção"), sem tocar no celular nem na base real · a Stella acha na memória como a sincronização foi feita · o Claude e o Opus acham a causa · o conserto passa pela APP/NUVEM, o juiz e as travas · o caso inteiro vira a **primeira aula** do caderno.

**Passo 5 · Mãos do Argus na sala** (esperando o ok do dono) — só depois do vazamento fechado. Vocabulário próprio de navegação: "volta", "aba" pelo NOME, "toca" por PARTE do nome. Causa do problema de hoje: a sala reaproveitou as mãos do conferidor, que excluem a navegação de propósito ("aba n" conta um menu escondido; a barra de baixo e o "‹ voltar" ficam fora; "toca" exige o texto inteiro e exato). Mexe no app → esboço montável.

**Passo 6 · Ver o Argus trabalhando ao vivo e conversar com ele** (dono 07:06; o escritório fica para depois: "é um escritório, não o próprio Argus"). É o fundamento de 03/12 14:12 ("o trabalho é a cena") com a tela de verdade: cada olho manda a tela em que está, com o mouse do Argus tocando, e o dono conversa com ele ali. Pelo princípio 2: PC ligado → vídeo direto PC → celular (Wi-Fi de casa, ou ligação direta tipo videochamada); PC desligado → quadros pequenos pela nuvem, só enquanto o dono olha, dentro da cota grátis. Os olhos só mostram o mundo fixo (nada de dados reais).

**Passo 7 · O cérebro que aprende**
- Escada (aprovada 02/12): PC local → Groq → Haiku → Sonnet → Opus; o simples no PC, o difícil sobe; nunca dá o selo (juiz interno). Orçamento por conserto (princípio 4).
- Conhecimento base desde o dia 1: os mesmos arquivos que o Claude lê (CLAUDE.md, memória, mapa, como-funciona, atlas, lista viva, status, provas, banco de erros), pelo índice. Mais: os erros e lições do Claude, manuais de tarefa (conferir esboço, achar a causa, montar o patch) escritos aos poucos, e o histórico (6.256 commits, ~190 consertos explicados).
- Caderno único: situação → o que foi feito → por quê → resultado → ok/não do dono.
- Estudo diário: de dia trabalha e anota; placa livre → pratica (refaz casos sem ver a resposta e confere); madrugada → treina (ajuste leve por robô); manhã → prova (só troca se melhorar; caso ensinado pelo dono nunca piora). Pedido do dono pausa o estudo na hora.
- Placa dividida (4060 Ti 8 GB + 64 GB de RAM): voz e cérebro revezam pela fila da placa; a troca RAM↔placa precisa ser provada antes (falhou na voz em 04/12).

**Depois**: PENDENTE PARA O ARGUS (dono 05/12 08:00–08:01, "o conferidor sufoca tanto que é ineficiente para os testes"; foco agora é a Stella): liberdade para trabalhar e testar, travas só nas bordas — hoje o vocabulário fechado, o toque pelo nome exato, as mãos que não navegam e o ritmo de 5 min dão falha falsa, telas não alcançadas, rodada lenta (~30 min) e teste cego ao lado · o escritório do Argus (reforma do dono) · os outros robôs nascendo da Stella · as sessões entrarem sozinhas na sala (dono 07:19: "fica pra depois") · a placa nova (recomendação: RTX 5060 Ti 16 GB; Compras Paraguai 04/12 a partir de US$ 838) · a VOZ (parada pelo dono 07:20: "é enfeite, não é o que precisamos agora": motor quente, "PC desligado" falso, voz que some da tela).

## 5. Os primeiros exercícios do Argus (dono 07:19: "são os exercícios perfeitos")
Do retrato de hoje, v653 × aprovado:
1. Pendências: "Titan · 3 urgentes" com 1 bolinha vermelha e 3 amarelas; total "4 urgentes" com 1 vermelha.
2. "Margem da loja em 2,0%": 2ª linha cortada ("…14 di"), fere a L4.
3. "Conferir o caixa" e "Caixa de hoje não bate" com a mesma frase; a "de hoje" fala de ontem.
4. "Natal" (Semp) sem ›.
5. Linha da pendência: aprovado = 1 linha + hora à direita; hoje = 2 linhas + ›, sem hora.
6. Sala do Argus: "entre na nuvem em Ajustes para ver o Argus" em 2 linhas no lugar dos números; Pendências "1 coisa" × "2 · 1 urgente".
7. Mesa: o globo bem maior e mais alto, com órbitas diferentes.
8. Vozes: o último resultado e o Ensinar somem ao voltar (parado com a voz).
9. Mãos na sala: "aba", "view", voltar, toca exato (é o passo 5).

## 6. Retrato do começo (v653, 05/12 06:56–07:05)
- Central (× super patch 04/12, que vence o central-pc de 02/12): IGUAL na estrutura (título, contagem, abas em dois blocos, Ferramentas › Vozes, robôs, Últimos estudos). Diferenças = exercícios 1–5.
- Vozes: IGUAL (voltar, título, robôs, frase, Gerar); "procurando o PC…" = passo 2.
- Mesa (× esboco_mesa_conversa + "sem topo" 03/12): IGUAL (sem topo e sem barra, título + "Señor, Tu Eres La Luz, Amén", globo com a cruz, os seis com o número, vermelho no urgente, "fora do ar"). Falta a caixa "Fale com a Stella…" (passo 3). Globo = exercício 7.
- Sala do Argus em repouso (× esboco_sala_argus_final 03/12): IGUAL ("‹ STELLA", barra, as três escolhas, a cena com o estado, OLHO n, parede de olhos, Pendências ⌄ | Mesa de trabalho ›). Falta "Fale com o Argus…" (passo 3). Não visto: a sala trabalhando, o Início com a cruz, os outros robôs.

## 7. Limites honestos
- O cérebro local (7–8B em 8 GB) fica bom no repetitivo e conhecido; o inédito sobe na escada.
- Conhecimento (a memória) não é habilidade: consertar sozinho vem dos casos, da prática e do treino.
- O Opus da Stella não tem a conversa do Claude na memória: trabalha com o pacote, o caderno e os documentos. Por isso o caderno bem feito é a peça central.

## 8. Pontos em aberto (conferência de conflitos, 05/12 07:23 — dono: "COM CALMA")
- A1. (resolvido 07:35: a limpeza saiu da Stella) Tirar os esboços velhos pode atrapalhar quem implementa: só mover o que NENHUM lugar aponta (mapa, Fila, STATUS, COMO-FAZER) e combinar antes com a APP pelo status (o dono já pediu em 28/11: limpar só quando ninguém estiver implementando).
- A2. As caixas "Fale com a Stella…/Argus…" são da 112b no mapa ("só com a IA"); no caderno estão no passo 3 (quem responde é o vigia + o Claude). Pergunta ao dono: podem vir no passo 3, antes da IA completa?
- A3. Os passos 3, 4 e 5 precisam da APP, que faz um item por vez na ordem da Fila (regra 3c). Pergunta ao dono: a Stella passa à frente do resto na Fila da APP?

## 9. O plano do dono para a limpeza (05/12 07:26–07:31)
- "Toma MUITO cuidado para não excluir semanas de progresso; eu só quero implementar a Stella de forma limpa." · "Por que toda vez que tentamos limpar não tiramos o lixo e sim as coisas importantes?" · "Eu pedi pra ter uma pasta limpa somente com o que está aprovado, e esse aprovado é substituído; assim a pasta aprovada sempre é o que desejo" (regra 7; 22/11; 28/11) — NÃO FOI CUMPRIDO pelas sessões: erro nosso, não do dono.
- Causa (por que a limpeza tira o importante): decide-se pelo sinal errado ("alguém aponta?", "é velho?"); o importante (estudos, ferramentas, o porquê) costuma não ser citado e o lixo costuma ser; quem limpa não viveu a história e não abre o conteúdo (erro de hoje: argus-aro-banco é o estudo de como o aro funciona, base da corrente aprovada 01/12); nada nasce marcado.
- "Não adianta a Stella nascer perfeita se você cometer erros; seus ensinamentos sairiam errados." Primeiro o Claude trabalha certo, depois ela aprende com ele.
- PLANO: "vamos implementar a Stella de forma limpa, e juntos vamos limpar, nós como o time que somos; ela vai aprender com a gente."
  1. Marcar sem mover: cada pasta que o mapa aponta ganha a etiqueta "aprovado em …; o arquivo que vale é …". Risco zero.
  2. Item por item, juntos: abrir, ler, mostrar ao dono com o motivo; só então mover para work/obsoletos. Nada se apaga; backup antes (regra 8).
  3. Trava no Argus (aprovada 28/11): commit que substitui um aprovado sem mover o velho no mesmo passo é recusado.
  4. Daqui para frente, o que nasce, nasce marcado (aprovado / estudo / rascunho); rascunho em lugar próprio, descartável.
  5. A limpeza inteira vira caso do caderno: a Stella aprende, fazendo junto, a regra "o aprovado substitui; o velho vai para obsoletos" e o jeito de julgar abrindo o conteúdo.
- 05/12 07:35 · DONO: "nós vamos fazer uma SUPER limpeza e um super patch de correção; por enquanto, vamos nos focar na Stella". A marcação/limpeza das pastas SAI do passo 1 e vira projeto próprio, depois. Nada foi marcado nem movido. Achado do levantamento (guardar para a super limpeza): o mapa aponta 21 pastas de esboço; argus-sinal-destino.jpg É citado (linha 158) e argus-aro-banco é estudo de base — ficam; central-pc vale inteira, exceto a aba Máquinas do esboco_central_stella.jpg (vencida pelo super-patch/esboco_voz_central.jpg 04/12).
