# UMA REUNIÃO SÓ + OS OLHOS VIRAM SESSÕES — o estudo (ESBOCO 08/12, antes do esboço; dono: "estudar o Argus e a reunião… os olhos
tinham funções antes de virarem sessões, as sessões seriam o upgrade para esses olhos")
Pedido do dono 08/12: (1) "vocês sessões ficarão como parte do Argus, serão os olhos dele, então vocês irão ficar no escritório dele";
(2) "eu posso falar com vocês no escritório particular e também na sala de reunião da Stella"; tirar as partes velhas, juntar as reuniões.

## 1 · O QUE EXISTE HOJE (lido no código, app/atualiza-ao-vivo v668)
A) OS 8 OLHOS DO ARGUS = 8 NAVEGADORES DA CONFERÊNCIA (motor/fila.py): uma rodada vira itens ("Início · escuro · comparador"); até 8
   processos trabalham ao mesmo tempo, cada um com o seu navegador (OLHOS = mín(8, núcleos−1)). Cada olho grava o que faz
   (olhos/<pid>.json) e a FOTO da tela que abriu (aovivo.olho_viu). O ao vivo (motor/aovivo.py Sinal) manda à nuvem, a cada poucos
   segundos: a rodada (feitas/total, toques, avisos, selo) e os olhos [{n 1–8, tela, estado conf|livre|at}] + as fotos
   (stellaArgus/{que}/{n}-agora.jpg) + o AVISO (o último achado: texto, a foto de agora × a aprovada, a ZONA exata).
   → O app (89b) lê isso em S.argusRodada; a SALA DO ARGUS (89a) mostra o aro de olhos em carrossel ("Olho 1…8": a tela de cada um ao
   vivo, amarelo = atenção), tocar = a CÂMERA AMPLIADA (o que o olho conferiu ✓/aviso e o que falta) → FOTOS DO AVISO (agora × aprovado,
   comparar arrastando). Embaixo: Pendências ⌄ | Mesa de trabalho ›. Ou seja: o olho é MÃO (abre tela, fotografa, compara) — sem juízo.
B) AS SESSÕES (os 8 papéis, .claude/agents/: ESBOCO, APP, SITE, NUVEM, PC, PLANTAS, IDEIAS, AJUDANTE) = o JUÍZO: planejam, constroem,
   conferem, decidem o que é diferença. Hoje vivem no app do Claude e, com a mesa aberta, na SALA do laboratório (o código de 1 h).
C) A REUNIÃO (97-reuniao-teste.js): a mesa do laboratório — Abrir mesa (Quem vem) · as CÂMERAS de quem está na sala (a última foto do
   aparelho de cada sessão + o PONTEIRO dela + a fala em balão) · Chamar › (copia "Mesa aberta — X, entre na mesa" e abre a conversa
   dela) · "+" chamar mais · a VISITA (a tela dela inteira) · Esboços na mesa (abrir = o app troca para o esboço, Decidir) · Fechar mesa.
   As cadeiras que a porta aceita (functions/sala.js): ARGUS, ESBOCO, APP, NUVEM, SITE, PC, IDEIAS, RETRATOS (= a PLANTAS).
D) A STELLA (89-notificacoes renderMesa): a mesa redonda 3D dos 6 robôs (o globo, os raios, os envios); tocar no robô = a sala dele.
E) Aprovados e ainda não feitos que mexem aqui: Reunião › conversa de grupo (07/12) e Reuniões anteriores — a ata (07/12).

## 2 · O UPGRADE: CADA OLHO É UMA SESSÃO, E A SESSÃO TEM MÃOS
- Olho N = uma sessão, com o nome (Esboço, APP, Site, Nuvem, PC, Plantas, Ideias, Ajudante) — o juízo que faltava ao olho.
- As MÃOS (os navegadores da conferência) não somem: são a ferramenta dos olhos. A conferência é trabalho da PLANTAS (a conferente):
  a rodada corre nas mãos dela, e o cartão "Plantas" mostra as mãos trabalhando (as fotos ao vivo de cada navegador, o aviso, a zona).
  O que o Argus fazia sozinho (o selo, as regras rígidas) continua dele.
- PROPOSTA para o cartão de cada olho — o que ele mostra, pela ordem (um lugar só, a mesma regra para os 8):
  1. NA MESA (a sessão entrou na sala): a tela DELA ao vivo, o ponteiro e a fala em balão (o que a Reunião mostrava). Tocar = a visita.
  2. CHAMADA e ainda não chegou: "chamando…" + Chamar › (o de hoje).
  3. TRABALHANDO NO PC (um pedido do olho–PC rodando): "no PC · <o que faz>" e, ao terminar, o resumo. Tocar = o andamento.
  4. CONFERINDO (a rodada nas mãos — só a Plantas): a tela das mãos ao vivo; amarelo = aviso. Tocar = a câmera ampliada de hoje.
  5. LIVRE.
- O ESCRITÓRIO (a Sala do Argus): o Argus no alto (ele ao vivo, o estado), o aro dos 8 olhos (os cartões acima), Pendências ⌄ | Mesa de
  trabalho ›, e a conversa particular (o chat único: "APP, …" — com a mesa aberta, ao vivo; fechada, pelo PC).

## 3 · A SALA DE REUNIÃO DA STELLA (uma reunião só)
- A mesa redonda dos robôs no alto (como hoje). Embaixo (rolando), a MESA do laboratório: Abrir mesa · quem está (as câmeras: o Argus e
  os olhos que entraram) · "+" · Fechar mesa · Esboços na mesa · (aprovado 07/12, vem junto) Reuniões anteriores.
- Ali o dono fala com TODOS: robôs (o balão no lugar do robô) e olhos (o balão na câmera dele) — o chat único já faz.
- SAI: a tela "Reunião" (o lugar dela, o quadrado do Início no Teste e o "Reunião" da navegação) — as partes vão para cá e para o
  escritório; o nome "Olho 1…8"; as duas grades de câmeras (fica uma: a mesma câmera no olho e na reunião).

## 4 · O QUE PRECISA EXISTIR PARA FUNCIONAR PERFEITAMENTE (achados do estudo)
1. O app NÃO VÊ hoje o pedido do olho–PC (ele mora num ramo do GitHub): para o estado 3 o PC tem de contar à nuvem o que cada olho faz —
   o PC já escreve stellaMaquinas/pc a cada 2 min (o "fazendo"); proposta: ali vai também {olho: o que faz} (NUVEM: a regra aceita a
   chave nova). Sem isso o cartão mostra só 1, 2, 4 e 5.
2. A AJUDANTE não tem cadeira na sala (a porta não a aceita): o olho Ajudante só trabalha pelo PC (estado 3) — ou a NUVEM a põe na lista.
3. A conferência hoje numera as mãos 1–8 e o aviso diz "olho n": passa a dizer "mão n da Plantas" (o motor e o app, um nome só).
4. O desenho do cartão "chamando…" da Reunião não cabe no carrossel do escritório (o rascunho de hoje mostrou: ele cobre o vizinho) —
   o cartão do olho é UM só, com os 5 estados no mesmo tamanho (regra 15: mesma função = mesmo botão).
5. Provas no celular do dono, na mesa (18b): abrir a mesa pela Stella · uma sessão entra → aparece na reunião E no olho dela · falar com
   ela nos dois lugares · a visita · fechar · um pedido pelo PC com a mesa fechada → o olho mostra "no PC" e o resumo · uma rodada → o
   cartão da Plantas com as mãos.

## 5 · O dono decide
1. A conferência (as 8 mãos) mostrada DENTRO do olho Plantas — ok? (ou: cada mão num olho, como hoje, só durante a rodada).
2. A ordem dos estados do cartão (na mesa → chamada → no PC → conferindo → livre) — ok?
3. As Reuniões anteriores (a ata, 07/12) entram junto na sala de reunião da Stella — ok?
Depois: o esboço com as fotos Hoje × Proposta (montável, sobre o chat único), e a prova no celular na mesa.
