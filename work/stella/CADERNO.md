# Caderno da Stella

Um documento só, sempre a última versão (regra 7). Reorganizado em 05/12 17:4x (o de antes está no ramo
backup-2026-12-05-antes-caderno); o histórico de cada decisão está na MEMORIA-PROJETO (04/12 e 05/12). Desenho para o dono: artefato
"Colmeia Stella: o sistema que aprende" (https://claude.ai/artifact/Ci3ZTSFxDEPFdkYpcig2v1).

**Onde estamos (05/12 17:40):** a Stella essencial está pronta (passos 1–3). Agora: **A MESA** (§5) — a ferramenta com que se faz
todo o resto. Depois: as melhorias do Argus que sobrarem, o vazamento, o cérebro aprendendo.

## 1. Quem é quem
- **A Stella é o sistema** (dono 05/12 06:41: "é da Stella que nasce o Argus"). Tudo o que é comum mora nela: a central, a memória
  e o índice, as provas, as ferramentas, o cérebro com a escada, este caderno e o estudo diário.
- **Os robôs nascem dela**, na ordem S.T.E.L.L.A: Semp, Titan, Elia, Lulinet, Laulinet, Argus. Cada um é a Stella com uma área e um
  ajuste próprio. Hoje só o **Argus** está implementado (telas, testes e consertos); os outros têm a pasta e o fio esperando.
- **Um cérebro só** (dono 05/12 14:31–14:33): a Stella é a IA; os seis robôs pedem a ela, cada um com o seu ofício e a sua identidade.
  Uma fila (cliente primeiro), um gasto, um caderno. **A IA ensina e a lição vira REGRA**: cada acerto dela confirmado pelo dono pode
  virar regra fixa do robô — assim ele erra menos e depende cada vez menos da IA. A IA nunca dá o selo.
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
6. **PC potenciador, nuvem reserva** (dono 03/12 10:35): PC vivo, o trabalho vai ao PC; senão, à nuvem. Todos têm o Groq grátis;
   o PC só soma (dono 05/12). Pago (Haiku em diante) só com o dono (regra 23).
7. **Uma central só** (dono 05/12 09:31): a Central Stella do app; o escudinho do PC não tem tela própria, é atalho.
8. **Uma ordem só para os seis** (dono 05/12 10:36): o relógio de seis — 1 Semp embaixo à esquerda · 2 Titan em cima à esquerda ·
   3 Elia no alto · 4 Lulinet em cima à direita · 5 Laulinet embaixo à direita · 6 Argus na base. Vale no Início e no escudinho;
   a Mesa já segue a mesma ordem no sentido do relógio (o ponto de partida dela se elabora depois).
9. **Ensinamentos sem hierarquia** (dono 05:45): o dono, o Claude e o Opus da Stella ensinam juntos. Meta: capaz de consertar os
   erros futuros, não igual ao Claude.
10. **Orçamento por conserto** (dono 07:19): o dono diz quanto há para cada conserto e recarrega; a Stella pergunta antes de subir a
    escada paga (regra 23).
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
**A ORDEM (dono 05/12 12:20; atualizada 15:48 e 16:42):** (1) a Stella essencial — passos 1 a 3, FEITOS → (2) **A MESA**, a
ferramenta: o time compartilhando o mesmo app (inclui as mãos do Argus e o ver ao vivo) → (3) o plano da estrutura do app (passo 0
do laboratório) → (4) as melhorias do Argus que sobrarem → (5) o super patch e a super limpeza. O vazamento (passo 4) fica para
quando o laboratório for ao oficial (dono 16:47). Cada parte começa com a sua prova escrita e com o ok do dono.

### Feito
**Passo 1 · A Stella saber o que vale** — o índice da memória (work/stella/memoria/indice.py) mostra primeiro a linha do mapa e avisa
"não está no mapa"; toda sessão busca nele antes de propor (regra 2). Prova 7/7 aqui e no PC.

**Passo 2 · O PC avisar que está vivo, de verdade**
- O sinal de vida honesto (central/saude.py): vivo, online, atualizado; cada etapa com prazo; passou do prazo = travado. Os arquivos
  de estado se gravam de um jeito só (saude.grava: no Windows a troca espera o leitor soltar).
- O escudinho é **a Stella no PC** (central/stella.pyw em %LOCALAPPDATA%\Stella, dono 13:56): a cruz com os seis raios na ordem do
  relógio, cada um na cor do estado do seu robô; um clique abre a Central; menu: estado · robôs · Pausar/Continuar · Religar ·
  Desligar. Religa sozinho quando o plantão trava; se atualiza sozinho, nunca com código quebrado nem no meio de um pedido.
- A ponte conta o estado à Central (stellaMaquinas/pc) e atende pausar, retomar, religar e conversa (do celular).
- O motor quente da voz só vale com o código de hoje (sai sozinho quando o código muda; o plantão aposenta o velho; prova_motor 10/10).
- Falta: ver "PC ligado" na tela Vozes do celular (exercício 11) · jogar fora as cópias velhas do escudinho (a sessão PC confere antes).

**Passo 3 · Olhos e ouvidos do Argus na sala** — TESTADO AO VIVO (05/12 13:07, v654, sala 265146): o dono toca "Ligar laboratório",
o Argus entra em ~1 s e responde com a tela que vê. As ordens do vigia seguem a regra da sala (ARGUS-0001…9999; 96147e7472). Quem
nunca dorme é o Argus no PC: ouve na hora e responde; as sessões leem quando acordam (regra 1c). Só lê e escuta.

**O cérebro ligado** (passo 7, a 1ª parte): a escada (cerebro/escada.py: PC Ollama → Groq grátis; pagos só com o dono), o Argus pede
pela pede_stella.py (olhar foto, frase, conversa com a ficha dele) e o caderno de lições (cerebro/caderno.py). O GRANDE MOMENTO
(05/12 15:34, PC): a Stella olhou 4/4 fotos reais pelo Groq, 9 achados. Falta: os vereditos do dono → as primeiras lições (dono 19:16: no FINAL, depois de terminar tudo).

### Agora: A MESA (um patch só; dono 15:44–17:39) — work/esbocos/reuniao · mesa-compartilhada
O dono, as sessões e o Argus em volta do mesmo LaFouch Teste, com os mesmos dados (a sincronização do app é o cano — provado com dois
aparelhos no emulador, 05/12 17:0x). Cinco partes; cada uma vira esboço, o dono lê, e no fim APP + NUVEM + PC implementam juntos:
1. **A Reunião** — APROVADA 05/12 17:26 (v2) + ponteiros/Argus azul/sair da câmera (v3–v4): câmeras de quem está na mesa, esboços na
   mesa, UM chat só (preso na Reunião, botão nas outras telas), CHAMAR = a câmera pequena flutuando, o ponteiro de cada um que nunca
   some enquanto a sala vive, sair pela pilha ("‹ de onde veio").
2. **A porta das sessões** — o crachá da equipe = o login da sala (código do dono, 1 h); NUVEM: regra provada no emulador (fluxo
   completo + 6 travas: nunca se aprova, nunca troca a base, nunca lê fora da mesa); APP: "Entrar como sessão" no laboratório.
   CHAMAR (dono 20:56): MANUAL — o dono abre a mesa, marca quem vem e diz "vem" a cada sessão; ela entra com a PRÓPRIA chave
   (fora do chat e do projeto). Acordar sozinho tentado e encerrado (plataforma não junta API + campainha): work/obsoletos/CHAMAR-…
3. **O aparelho e as MÃOS do Argus** (era o passo 5 "mãos na sala"; ideia do dono 15:27 + a junção da ESBOCO 17:37): as mãos mexem no
   aparelho DELE (o Teste no navegador do PC, entrando pela mesma porta), não no celular do dono — por isso não esperam o vazamento.
   Mãos livres: "volta", "aba" pelo nome, "toca" por parte do nome; travas só nas bordas. RAPIDEZ: medir antes (hoje cada olhada
   leva 20 s–1 min e uma rodada ~3 h) e desenhar o conserto com os números. A câmera da Reunião mostra o aparelho dele com o ponteiro azul.
4. **O escritório do Argus** (dono 15:50): a caixa de conversa na Sala dele — o PC já responde (ponte, ação 'conversa', lugar sala ×
   mesa); falta a NUVEM aceitar a ação e a tela.
5. **Sair da Stella** (exercício 10): o caminho de volta ao app, a mesma regra da câmera aberta.
Teste final: primeiro no emulador (dois aparelhos, como 05/12); depois de verdade — o dono no celular, o Argus no PC e as sessões.

### Depois
**As melhorias do Argus que sobrarem** (diagnóstico: work/esbocos/argus-melhorias/DIAGNOSTICO.md): primeiro CONFIANÇA (terminar a
rodada, a autoprova passar, guardar cada falha com o motivo e o veredito), depois VELOCIDADE (os toques 17 de 26 min, a autoprova
6 min; conferir de novo só o que a mudança pode ter afetado). Parte 1a (a rodada que não cai) feita: 31,8 min no PC, autoprova OK.

**Passo 4 · O vazamento** (05/12 06:46: "aparelho principal" escolhido no LABORATÓRIO apagou a base do app PRINCIPAL; visto 16:44:
o oficial zerado na 5.17.0 (524)). Fica para quando o laboratório for ao oficial (dono 16:47). O Argus reproduz o apagão no mundo de
teste (duas nuvens de mentira), a Stella acha na memória como a sincronização foi feita, o Claude e o Opus acham a causa; o caso
inteiro vira a primeira aula do caderno.

**Passo 7 · O cérebro que aprende** (o resto): conhecimento desde o dia 1 (o que o Claude lê, pelo índice, os erros e lições, os
manuais e o histórico) · estudo diário (de dia trabalha e anota; placa livre pratica; madrugada treina; manhã prova — só troca se
melhorar; pedido do dono pausa na hora) · placa dividida (4060 Ti 8 GB + 64 GB): voz e cérebro revezam.

**Mais adiante:** o Argus 100% (as qualidades da voz como régua; gestos com memória e variações) · os outros robôs nascendo da
Stella · as sessões entrando sem código · a placa nova · a VOZ (parada: "é enfeite").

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
- A caixa "Fale com a Stella…" (Mesa da Stella, 03/12 08:40): vem junto da Mesa (como a do Argus) ou depois?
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
