# MESA DA STELLA: o único "como fazer" (ESBOCO 02/12 12:4x)
Junta num lugar só o que vale da Mesa. Decisões do dono:
- 02/12 11:20: Mesa de comando v15 APROVADA.
- 02/12 12:21–12:36: a 112a foi juntada na Mesa de comando; um item só; nada de ideia velha ao lado da nova.

O resto foi para `work/obsoletos/esbocos/mesas-superadas-02-12/`. Backup antes: ramo `backup-2026-12-02-1236-antes-limpeza-mesas`.

## Onde está cada peça (só o último)
- **Visual da Mesa:** este `mesa.html` + `saida/mesa-lab_escuro.mp4` (v15). O histórico das versões está no `LEIA.md`.
- **Os seis:** `../mesa-stella/`:
  - `IDENTIDADES.md` (29/11 17:14);
  - `PERSONALIDADE-*.md`: Semp, Titan, Lulinet, Laulinet e Argus (a Elia fica por último);
  - `VIDA-SEMP.md`;
  - retratos `retratos/512` e `retratos/169`, com o Argus de descanso e o aro (01/12);
  - cenas `videos/`.
- **Aro do Argus:** `../argus-aro-3d/`. **Sala do Argus (escritório dele):** `../argus-sala/`.
- **Início (cruz na luz):** `../inicio-stella-cruz/` (Fila 134, depois desta Mesa).
- **Base do código, por enquanto:** `../mesa-112a/mudanca.patch` (Notificações, Mesa, Todas as pendências e escritórios, sem a 112b). O esboço montável novo desta pasta nasce dele. No MESMO commit em que o montável novo estiver pronto, a `mesa-112a/` e os Projetos dela (`work/stella/robos/argus/projetos/app/mesa-112a-*.json`) vão para os obsoletos, e o `inicio-stella-cruz` é remontado por cima do montável novo.

## O que vale, por baixo (dados e lugares: vinham da v1 e da v2)
1. **Sino = Notificações**, só o que ACONTECEU. A lista é uma só (`notifAgora`). Cada aviso nasce com o campo `robo` (titan, semp, lulinet, laulinet…) e `aviso:true` quando é "aconteceu" (pedido novo, atualização, mensagem, pagamento). O número do sino conta só esses.
2. **Duas telas, cada uma com o seu título:** `v-notif` = Notificações e `v-mesa` = Stella.
   - `mesa` entra na tabela das telas (`src/40-formatos-venda.js`), na pilha do voltar (raiz como o Início) e na busca única.
3. **As pendências:**
   - **"Todas as pendências"** é uma linha só, embaixo da mesa, que abre no lugar (⌄, família `details/summary.dbS`). Nasce FECHADA.
   - À direita, "N urgentes" em vermelho, se houver, e o total. Aberta, mostra as pendências separadas por robô (rótulo `.lbl` + `.nvLista .nvL` + ponto do 85).
   - A frase curta nasce no próprio aviso. O que abre janela não leva "›".
4. **Tocar num robô = o ESCRITÓRIO dele** (lugar ›, `v-robo` com `S.rbK`):
   - "‹ STELLA" pela família Voltar (pilha `nvP`);
   - título = o nome; cabeçalho com o retrato de 72 px, o papel e "aprende com o senhor" (no Argus: "só informa");
   - "Pendências · N" com as linhas do setor; vazio = "nada para o senhor agora".
   - O escritório do Argus é a **Sala do Argus**.
5. **Uma regra para todos os seis** (MESA = id, nome, papel, posição, retrato), sem código por robô.
6. **Consertos que vêm junto:**
   - o Titan (`97w-guardiao.js`) só lê a conferência do caixa, nunca a sugestão "Fechar o dia?" (são duas funções em `98-fechamento.js`);
   - "Fechar o dia?" leva ao fechamento (Dashboard › Hoje) e nunca fecha num toque;
   - a cor principal vai por classe (`.pri`), e sai `[data-act="fechar"]` da regra com `!important`.
7. **A cor do link** "Ver todas as conferências do Titan" é um remendo antigo (`#v-notif … !important`). Ela entra na família dos links na modularização.

## O que vale, por cima (o visual: v15, aprovado 02/12 11:20)
- **A aba:** a aba inteira da Stella é azulada, um laboratório; o resto do app segue no escuro.
- **A mesa:** uma mesa de cientista com o projetor e o HOLOGRAMA do globo.
- **A cruz:** no alto, à frente de tudo, branca. Nunca muda e não é botão.
- **Os seis:** no azul do holograma, virados para a luz, bem afastados do globo. Só o aviso tem cor: amarelo para atenção, vermelho para urgente.
- **Cada linha é o canal ao vivo** (presença, Fase B2): acesa = de pé; tracejada = fora do ar; grossura = volume; linha entre dois = conversando.
- **Cada envio corre em FILA**, nunca dois no feixe ao mesmo tempo:
  1. o ponto anda pela linha;
  2. a lente do projetor toma a cor do dado;
  3. o feixe fino acende e o fluxo sobe;
  4. o globo absorve NO INSTANTE do toque (uma faixa e um toque leve da cor, depois volta ao azul);
  5. no fim, o orbe do robô ganha a cor do dado e volta ao neutro.
- **A ordem do dono** faz o caminho contrário.
- **O ritmo:** um só (`RITMO`), calmo, sem pulos e sem brilho estourado. Com "reduzir movimento", nada anda: ficam só as cores e as linhas.
- **Dados de verdade:**
  - a presença, a entrada e os pedidos vêm da central da Stella (`stella/presenca`, `stella/entrada`, `stella/pedidos`), desenhada pela NUVEM e esperando o dono;
  - o urgente e a atenção vêm das pendências (item 3);
  - "conversando" = uma conversa real entre dois robôs.

## A vida em repouso (APROVADA pelo dono 02/12 13:34: entra já, antes da IA)
- Cada retrato respira em vídeo: as cenas "parado" e "parado 2" de cada um (aprovadas 29/11). O Argus usa o aro calmo com os olhos (01/12).
  Os arquivos são pequenos, de 256 px e ~285 KB os onze juntos, em `arquivos/www/img/stella/vida/`.
- As cenas começam e terminam no mesmo quadro neutro e são sorteadas sem repetir. Há dois vídeos por robô, e a troca é só de textura (nunca trocar o `src`).
- Tocam só com a Stella aberta e a tela acesa. Com "reduzir movimento", o retrato fica parado.
- O MESMO mecanismo recebe depois as cenas que reagem (ouvindo, pensando, contente), com a IA.

## Decisões técnicas (aprovadas 02/12 12:52)
- O 3D vem à parte (`www/mesa-lab.mjs` + `www/lib/three.module.min.js`) e só carrega ao abrir a Stella.
- A animação para fora da tela. Sem 3D, fica a mesa parada.
- A câmera enquadra pela LARGURA (13:29: "achatados"): a mesma proporção do v15 em qualquer altura. Ao mudar de tamanho, a cena se redesenha na hora.
- Retratos e vídeos são arquivos do app (`www/img/stella/`), não embutidos no código. Os ids são `lulinet` e `laulinet`.

## Depois, só com a IA (112b; NÃO entra agora, e botão que não funciona não entra)
- **Na Mesa:** falar com todos (escrito e microfone), e responde quem é do assunto, na própria Mesa.
- **No escritório:** a conversa só com ele + Hoje · Lições · Caderno · Aulas (lição = janela de baixo com Salvar e "Apagar lição" vermelho + Voltar).
- **As cenas de vídeo no retrato:** a troca é por esmaecimento entre dois vídeos; nunca trocar o `src` de um vídeo só.
- **Bilíngue, a voz e o modo visita com a digital:** mapa, linha da Mesa.
- **Ensinar conversando** (pedido da NUVEM 02/12): o desenho vem depois.

## Provas no Argus
- o número do sino = só os "aconteceu";
- cada pendência tem um robô; o retrato de cada lugar existe;
- urgente ⇒ vermelho e "N urgentes" na linha fechada;
- "Todas as pendências" nasce fechada;
- tocar num robô abre o escritório do mesmo robô, e "‹ STELLA" volta à Mesa;
- nenhum texto quebra linha (L4);
- linha com "›" leva a outra tela (sinal × destino);
- a fila do feixe nunca tem dois envios ao mesmo tempo;
- com "reduzir movimento", nada anda;
- a cruz nunca muda de cor.

## Conserto do "12" do sino (02/12 15:2x)
Remontado com o conserto aprovado (work/esbocos/notif-lida-ao-abrir): o "lido" ao abrir a tela (AO_ABRIR/AO_SAIR no 40-formatos-venda; Câmbio junto). Sem erro nas fotos.

## Ajuste aprovado 03/12 (dono 07:57–10:21) · FATIA 1 já no montável
- **A Stella é um espaço especial:** dentro da Mesa e da Central Stella não há o topo (LA FOUCH e sino) nem a barra de acesso rápido (`html[data-view=mesa|central]` no CSS). Sair = o voltar do celular (a pilha leva ao Início).
- **O globo abre a Central Stella** (`v-central`, lugar ›, "‹ STELLA" pela pilha): um botão invisível do tamanho do globo (`.msGlobo`, em `mesa-lab.mjs`, acompanha o holograma). A cruz não tem função própria.
- **Sai a linha "Todas as pendências"** da Mesa: as pendências por robô (urgentes primeiro) moram na Central, parte **Pendências**.
- **Central Stella = escolha de dois lados** (`.seg`, `ACT.ctAba` em 97w-guardiao): Pendências | Máquinas. Máquinas, até a fatia 2 (o plantão do PC escreve na nuvem), mostra a tela vazia: ícone + "As máquinas ainda não falam com o app" + explicação. Na Central a cor de ação é o azul da Stella (variáveis da área).
- **O globo mais alto** (`CENTRO` 3,6) e o laboratório na tela inteira (`.msLab` fixo, 100dvh).
- Fotos: `saida/fatia1_*.jpg` (celular do dono, escuro). Testado no simulador: Mesa abre sem erro, toque no globo → Central, Pendências | Máquinas, "‹ STELLA" volta à Mesa. NÃO testado em aparelho real.
- **Fatia 2** (Máquinas com dados) e **fatia 3** (caixa de conversa única, conversa na mesa de reunião, teclado + holograma, Conversas, o sim com a trava azul) ficam para depois — esboços em `../central-pc/app/`.
