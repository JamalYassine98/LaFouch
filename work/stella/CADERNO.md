# Caderno da Stella

Um documento só, sempre a última versão (regra 7). Reescrito limpo em 05/12 11:20; o histórico de cada decisão está na
MEMORIA-PROJETO (04/12 e 05/12). Desenho para o dono: artefato "Colmeia Stella: o sistema que aprende"
(https://claude.ai/artifact/Ci3ZTSFxDEPFdkYpcig2v1).

## 1. Quem é quem
- **A Stella é o sistema** (dono 05/12 06:41: "é da Stella que nasce o Argus"). Tudo o que é comum mora nela: a central, a memória
  e o índice, as provas, as ferramentas, o cérebro com a escada, este caderno e o estudo diário.
- **Os robôs nascem dela**, na ordem S.T.E.L.L.A: Semp, Titan, Elia, Lulinet, Laulinet, Argus. Cada um é a Stella com uma área e um
  ajuste próprio. Hoje só o **Argus** está implementado (telas, testes e consertos); os outros têm a pasta e o fio esperando.
- **"A ferramenta sabe fazer, o robô sabe quem é"** (dono 05/12 08:30): a voz e o gesto são ferramentas da Stella; a voz e os gestos
  de cada robô moram na pasta dele.

## 2. Por quê (palavras do dono)
- "Tirar esse gargalo, com novas melhorias ao sistema ao vivo, é o primeiro passo antes de tudo" (o carro híbrido).
- "Todas as IAs precisam aprender, a colmeia Stella é o sistema." · "Quanto antes terminarmos, antes ela começa a aprender de nós."
- O gargalo medido em 04–05/12: na sala, o Claude só vê o app quando roda uma checagem (20 s a 1 min); entre duas respostas,
  ninguém escuta o dono.

## 3. Princípios (valem em todos os passos)
1. **Cuidado especial** (dono 06:51: "não pode ter erros"): a prova escrita ANTES do código (o que é certo e o que nunca pode
   acontecer) · um passo por vez, com o ok do dono · backup antes de tocar dados (regra 8) · parar sempre num ponto seguro.
2. **O Claude testa SEMPRE, pessoalmente** (dono 08:22: "a Stella é especial pra mim"). Nada é "pronto" sem os 5 sinais: (1) a prova
   escrita antes passa aqui; (2) o envio conferido no GitHub (tools/envia.py); (3) a prova roda NO PC pelo plantão e dá PROVAS OK;
   (4) o Claude OLHA o resultado de verdade (a foto, o arquivo, o registro), não só o "ok"; (5) a resposta diz o que foi e o que
   NÃO foi testado.
3. **Nós testamos, não o Argus lento** (dono 05/12 09:46): o conferidor de hoje faz direito, mas é lento demais para conferir a
   Stella; ela é testada pelas provas dela, pelo emulador e pelo PC. **O upgrade do Argus vem logo depois do essencial da Stella**
   (dono 12:22: "se a gente não pegar o Argus o quanto antes, todos os outros consertos vão demorar demais") — ver §5, a ordem.
4. **Teste primeiro, nada de achismo** (dono 05/12): antes de afirmar uma causa, provar — o "plantão preso por falta de internet"
   de 05/12 era, na verdade, um envio que falhou calado (por isso nasceu o envia.py).
5. **PC potenciador, nuvem reserva** (dono 03/12 10:35): PC vivo, o trabalho vai ao PC; senão, à nuvem; o PC voltou, volta para ele.
6. **Uma central só** (dono 05/12 09:31): a Central Stella do app; o escudinho do PC não tem tela própria, é atalho.
7. **Uma ordem só para os seis** (dono 05/12 10:36): o relógio de seis — 1 Semp embaixo à esquerda · 2 Titan em cima à esquerda ·
   3 Elia no alto · 4 Lulinet em cima à direita · 5 Laulinet embaixo à direita · 6 Argus na base. Vale no Início e no escudinho;
   a Mesa já segue a mesma ordem no sentido do relógio (o ponto de partida dela se elabora depois).
8. **Ensinamentos sem hierarquia** (dono 05:45): o dono, o Claude e o Opus da Stella ensinam juntos. Meta: capaz de consertar os
   erros futuros, não igual ao Claude.
9. **Orçamento por conserto** (dono 07:19): o dono diz quanto há para cada conserto e recarrega; a Stella pergunta antes de subir a
   escada paga (regra 23).
10. **Mundo fixo é seguro**: as mãos do Argus no emulador continuam; as mãos na SALA (o celular do dono) esperam o vazamento fechado.
11. **Nada publica sem as travas de hoje**: selo do Argus, OK ESBOCO, regras 20 e 21.
12. **Antes de propor, procurar o que o dono já decidiu** (índice da memória, regra 2) — e conferir o que já existe no app de teste
    (lição de 05/12: a Central já estava no LaFouch Teste desde a v649).

- **Um cérebro só (dono 05/12 14:31–14:33):** a Stella é a IA; os seis robôs pedem a ela, cada um com o seu ofício e a sua
  identidade (work/stella/cerebro/escada.py: PC → Groq grátis; pagos só com o dono). Uma fila (cliente primeiro), um gasto, um
  caderno. **A IA ensina e a lição vira REGRA**: cada acerto dela confirmado pelo dono pode virar regra fixa do robô — assim ele erra
  menos e depende cada vez menos da IA. A IA nunca dá o selo.

## 4. A casa da Stella (aprovada 05/12 08:30 · FEITA 05/12)
```
work/stella/
  CADERNO.md        este caderno
  casa.py           o endereço de tudo (ninguém conta pastas até a raiz)
  central/          o plantão, a ponte, o escudinho e o sinal de vida (saude.py)
  memoria/          o índice da memória
  provas/           as provas da Stella (o PC roda todas no pedido "stella")
  ferramentas/      voz, gesto
  robos/            argus, semp, titan, elia, lulinet, laulinet
work/esbocos/  work/kit/  work/obsoletos/
```
- Mudança feita só de caminhos (98197f05e6 + 7bd7e2ecc8): a prova da casa confere que só o caminho mudou (até o commit da mudança),
  que nada sumiu, que ninguém monta caminho em pedaços e que o histórico só cresce. O PC foi alinhado às 10:20.
- Os robôs: a ficha comum em robos/COMO-SAO-OS-ROBOS.md e a identidade de cada um em robos/<robô>/identidade/ (cad9eca832).
- **O PC (D:\Stella, dono 13:29: "a Stella tem que estar pronta antes do Argus"):** o endereço do PC só existe no casa.py (pc_central,
  pc_ferramenta, pc_aprendizado_voz, pc_robo); ninguém escreve D:\Argus à mão (a prova da casa barra). D:\Stella\central = a caixa ·
  ferramentas\voz (qwen-tts, dados\vozes-paraguai, aprendizado = o banco de erros) · ferramentas\gesto\LivePortrait ·
  robos\<robô>\vozes e gestos · _para_apagar\ (o dono apaga). O escudinho leva a casa junto. Mudança: a sessão PC desliga, move e
  só então o código novo chega (para o plantão nunca procurar uma pasta que ainda não existe).
- Fica para a super limpeza: separar os 103 resultados por robô (o ensaio de 05/12: 7 do Argus, 1 do Semp, 49 sem robô certo).

## 5. O caminho
**A ORDEM (dono 05/12 12:20–12:23):** (1) a Stella pronta no essencial — passos 1 a 3 → (2) o Argus entra na sala (fim do passo 3)
→ (3) as MELHORIAS DO ARGUS (o upgrade, no mundo fixo) → (4) as sessões se conectam junto com ele (Conectar sem código) →
(5) um TIME DE CONSTRUÇÃO (o Argus e as sessões na sala) faz o resto em paralelo: o vazamento (passo 4, a primeira aula), as mãos
(5), o ao vivo (6), a interface da Central e o cérebro (7). As mãos na sala continuam esperando o vazamento fechado.
Cada passo começa com a sua prova escrita e com o ok do dono.

**Passo 1 · A Stella saber o que vale** — FEITO. O índice da memória (work/stella/memoria/indice.py) mostra primeiro a linha do mapa
e avisa "não está no mapa"; toda sessão busca nele antes de propor (regra 2). Prova 7/7 aqui e no PC.

**Passo 2 · O PC avisar que está vivo, de verdade** — FEITO do lado do PC (05/12):
- O sinal de vida honesto (central/saude.py, um lugar só): vivo, online, atualizado; cada etapa com prazo; passou do prazo = travado,
  mesmo com o coração batendo (o caso de 05/12 de manhã). A busca do código desiste sem internet e conta por quê.
- O escudinho é **a Stella no PC** (aprovado 10:53, implementado; o programa se chama `central/stella.pyw` e mora em %LOCALAPPDATA%\Stella — dono 13:56): a cruz na luz com os seis raios na ordem do relógio de seis, cada
  raio com a cor do seu robô (verde esperando · amarelo trabalhando, sem internet ou pausado · vermelho travado ou parado · apagado =
  ainda sem fio) e o círculo vermelho quando alguém trava (opção C); um clique abre a Central; menu: o estado · uma linha por robô ·
  Abrir a Central · Pausar/Continuar · Religar · Desligar a Stella. Religa sozinho quando o plantão trava ou quando o dono pede
  (do menu ou de longe); só a cópia oficial liga o plantão (as outras abrem a oficial e anotam onde estavam); se atualiza sozinho,
  nunca com código quebrado e nunca no meio de um pedido (provado no PC às 11:03).
- A ponte conta o estado à Central em stellaMaquinas/pc (quando muda e a cada 2 min; testado contra as regras da NUVEM no emulador,
  12/12) e atende pausar, retomar e religar vindos do celular.
- O motor quente da voz só vale com o código de hoje (05/12 13:08): sai sozinho quando o código muda ou some; o plantão aposenta
  o velho a cada 5 min (prova_motor 10/10). Caso: um motor de 04/12 seguiu rodando por um caminho apagado, segurando a RAM e o Qwen.
- Os arquivos de estado se gravam de um jeito só (saude.grava): no Windows a troca espera o leitor soltar (caso: 6 "Permission
  denied" no estado.json com o escudinho lendo).
- Falta: ver "PC ligado" na tela Vozes do celular (precisa do login da Nuvem no app) · jogar fora as cópias velhas do escudinho
  (sim do dono 10:46; a sessão PC confere ~/pc-conferir antes).

**Passo 3 · Olhos e ouvidos do Argus na sala** — FEITO e TESTADO AO VIVO (05/12 13:07, LaFouch Teste v654, sala 265146): o dono toca
"Ligar laboratório", o Argus entra em ~1 s e responde só o dono com a tela que vê ("Estou vendo a tela ajustes…"). Conserto no
caminho: as ordens do vigia seguem a regra da sala, ARGUS-0001…9999 (antes 6 dígitos → recusadas → "não consegui ler"; 96147e7472).
Com isso a **Stella essencial está pronta**. Só lê e escuta.
- APP: ao ligar a sala, cria `stellaPedidos {para:'argus', acao:'sala_entra', dados:{codigo, vence}}` (opção B do dono 06:50) ·
  NUVEM: o crachá do argus entra com o código e escreve mensagens `de:'argus'` · ESBOCO: a ponte aceita `sala_entra` e liga o
  vigia (lê a sala de 1 em 1 s, responde "recebido", monta o pacote: mensagem + tela em texto + erros + log do PC + trechos do índice).
- Junto: as caixas aprovadas "Fale com a Stella…" (Mesa, 03/12 08:40) e "Fale com o Argus…" (sala, 03/12 14:17).
- **Na frente da Fila da APP** (dono 05/12 11:46): a peça do app deste passo vem antes do app-so-escuro e da Mesa.
- **Quem nunca dorme é o Argus no PC** (dono 11:50–11:51): ele ouve na hora e responde "recebido"; as sessões do Claude leem o pacote
  quando acordam (em toda resposta, regra 1c) ou ficam de plantão quando o dono avisa "vou testar". Assim o dono nunca fala sozinho.
- **Depois, o Conectar sem código para as sessões** (proposta do dono 11:49): ele clica em "Conectar" e as sessões recebem o código
  sozinhas — a nuvem põe o mesmo código numa caixinha privada do GitHub (variável do repositório: fora dos arquivos e do histórico,
  só o dono e as sessões leem) e apaga quando a sala fecha. Reaproveita a entrega automática do código ao Argus.
- Cuidados: PC desligado → o pedido espera e o app diz "Argus ausente" · uma sessão só responde · a tela em texto pode ter preços e
  nomes: só nuvem de testes, PC e Claude · a sala vence em 55 min · o vigia ganha provas · nada de colar código no PC.

**Passo 4 · O primeiro caso: o vazamento** (05/12 06:46: "aparelho principal" escolhido no LABORATÓRIO apagou a base do app
PRINCIPAL). Antes, conferir a cópia automática da base real ("Nenhuma cópia" no laboratório). O Argus reproduz o apagão no mundo
fixo (duas nuvens de mentira), a Stella acha na memória como a sincronização foi feita, o Claude e o Opus acham a causa, o conserto
passa pela APP/NUVEM e pelas travas; o caso inteiro vira a primeira aula do caderno.

**Passo 5 · Mãos do Argus na sala** — só depois do vazamento fechado. Vocabulário próprio de navegação ("volta", "aba" pelo nome,
"toca" por parte do nome); hoje a sala usa as mãos do conferidor, que excluem a navegação de propósito. Mexe no app → esboço montável.

**Passo 6 · Ver o Argus trabalhando ao vivo e conversar com ele** (dono 07:06; o escritório fica para depois). PC ligado → vídeo
direto PC → celular; PC desligado → quadros pequenos pela nuvem, só enquanto o dono olha. Só o mundo fixo, nada de dados reais.

**Passo 7 · O cérebro que aprende**
- Escada (02/12): PC local → Groq → Haiku → Sonnet → Opus; o simples no PC, o difícil sobe; nunca dá o selo.
- Conhecimento desde o dia 1: os arquivos que o Claude lê, pelo índice, mais os erros e lições do Claude, manuais de tarefa e o
  histórico (commits e consertos explicados).
- Estudo diário: de dia trabalha e anota; placa livre → pratica; madrugada → treina; manhã → prova (só troca se melhorar). Pedido do
  dono pausa o estudo na hora. Placa dividida (4060 Ti 8 GB + 64 GB): voz e cérebro revezam; a troca RAM↔placa precisa ser provada.

**As melhorias do Argus (logo depois do passo 3, pela ordem acima)**: liberdade para trabalhar e testar, travas só nas bordas —
hoje o vocabulário fechado, o toque pelo nome exato, as mãos que não navegam e o ritmo de 5 min dão falha falsa e rodadas de ~3 h.
**Depois**: o escritório do Argus · os outros
robôs nascendo da Stella · as sessões entrarem sozinhas na sala · a placa nova (RTX 5060 Ti 16 GB) · a VOZ (parada: "é enfeite").

## 6. A Central Stella
- Existe no LaFouch Teste desde a v649 (super patch 04/12): Pendências | Máquinas; Máquinas = Ferramentas da Stella (Vozes) · os seis
  · o robô escolhido (o que faz, Pausar) · Últimos estudos — o desenho que vale é work/esbocos/super-patch/esboco_voz_central.jpg
  (venceu a aba Máquinas do central-pc de 03/12).
- Dados primeiro, a tela depois (dono 10:55): o PC já conta o estado; a tela Vozes já lê o "PC ligado" (mas no celular do dono
  ficou em "procurando o PC…" — exercício 11); a aba Máquinas ainda não
  lê a nuvem ("sem notícia") — entra quando se elaborar a interface da Central (dono 11:09), junto com o Religar e o estado honesto.
- O app La Fouch do Windows (para o clique do escudinho abrir a Central) vem depois da interface (dono 11:09).
- Para a interface: o PC conta "pausado" também na pausa "só conferências" (a voz e as provas seguem) — a tela deve dizer
  "conferências pausadas", não só "pausado". O PC já conta o estado sem erro (sessão PC 11:42: maquina.json regravado a cada 2 min,
  nenhum "Central (segue)").

## 7. Os primeiros exercícios do Argus (dono 07:19: "são os exercícios perfeitos")
Do retrato da v653 × aprovado: (1) "Titan · 3 urgentes" com 1 bolinha vermelha e 3 amarelas · (2) "Margem da loja em 2,0%" com a 2ª
linha cortada (fere a L4) · (3) "Conferir o caixa" e "Caixa de hoje não bate" com a mesma frase · (4) "Natal" sem › · (5) linha da
pendência em 2 linhas sem hora (aprovado: 1 linha + hora) · (6) Sala do Argus com "entre na nuvem em Ajustes…" no lugar dos números ·
(7) o globo da Mesa maior e mais alto · (8) Vozes: o resultado some ao voltar · (9) mãos na sala (é o passo 5).
Vistos ao vivo em 05/12 11:24–11:43 (laboratório, v653): (10) dentro da Stella não há como sair para Ajustes — o dono fica preso
(sem a barra, aprovado 03/12, mas falta o caminho de volta ao app) · (11) a tela Vozes fica em "procurando o PC…" com o dono
logado: o app só pergunta pelo PC com o login da Nuvem do app (S.nuvem.rt); a causa ainda está para confirmar · (12) as mãos da sala
não chegam à Central ("view" diz que a tela não existe; "toca" não acha Máquinas) — o passo 5.

## 8. Limites honestos
- O cérebro local (7–8B em 8 GB) fica bom no repetitivo e conhecido; o inédito sobe na escada.
- Conhecimento não é habilidade: consertar sozinho vem dos casos, da prática e do treino.
- O Opus da Stella não tem a conversa do Claude: trabalha com o pacote, este caderno e os documentos. Por isso o caderno é a peça central.

## 9. Em aberto
- As caixas "Fale com a Stella…/Argus…" são da 112b no mapa ("só com a IA"); no caderno estão no passo 3 (responde o vigia + o
  Claude). Pergunta ao dono: podem vir no passo 3?
- A Mesa: o ponto de partida dos seis lugares (hoje o fundo à esquerda; o ícone começa embaixo à esquerda) — elaborar depois.

## 10. A super limpeza (projeto próprio, depois da Stella)
- O que o dono quer: "Toma MUITO cuidado para não excluir semanas de progresso" · "uma pasta limpa somente com o que está aprovado,
  e esse aprovado é substituído" (regra 7; não foi cumprido pelas sessões — erro nosso) · "assim TUDO funciona direitinho, e todo o
  lixo vai embora" (11:12).
- Por que a limpeza costuma tirar o importante: decide-se pelo sinal errado ("alguém aponta?", "é velho?"); o importante (estudos,
  ferramentas, o porquê) costuma não ser citado; quem limpa não abre o conteúdo; nada nasce marcado.
- O jeito: (1) marcar sem mover — cada pasta que o mapa aponta ganha a etiqueta "aprovado em …; o arquivo que vale é …"; (2) item por
  item, juntos: abrir, ler, mostrar ao dono com o motivo, só então mover para work/obsoletos, com backup; (3) trava no Argus: quem
  substitui um aprovado move o velho no mesmo passo; (4) o que nasce, nasce marcado (aprovado / estudo / rascunho).
- **A casa limpa também para o APP, o SITE e a NUVEM** (dono 11:11), com o método da casa da Stella: desenho primeiro · só caminhos ·
  prova antes e depois · histórico só cresce · cada área pela sua sessão (ESBOCO desenha e prova) · backup e selo · uma área por vez,
  a de menor risco primeiro, nunca no meio de uma implementação.
- Achados guardados: o mapa aponta 21 pastas de esboço · argus-sinal-destino.jpg É citado (linha 158) e argus-aro-banco é estudo de
  base — ficam · sala-argus está na Fila e não no mapa (buraco do mapa) · 39 arquivos com o endereço por extenso
  (/home/claude/lafouch) → casa.raiz() · a limpeza inteira vira caso do caderno.
