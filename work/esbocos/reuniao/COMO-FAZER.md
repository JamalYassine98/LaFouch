# A Reunião (só no LaFouch Teste) — ESBOCO 05/12/2026 17:2x · APROVADO v2 17:26 + v3 (ponteiros, 17:26) + v4 (dono 17:31: Argus azul, sair da câmera) · esperando o dono
Substitui o esboço "Esboços no celular" (v3 aprovado 02/12 15:17): o mesmo quadrado virou a NOSSA MESA DE REUNIÃO (dono 05/12 15:44–15:48).
Esboço: `esboco.jpg` (7 quadros). Mudança: `mudanca.patch` sobre `base.txt` (= v654, origin/app/atualiza-ao-vivo). Fotos: `fotos.py`.
As câmeras do esboço são fotos de verdade do v654 (`img/`), cada uma com a tela que a sessão teria aberta.

## O que entra (só quando CANAL.nome === 'teste'; o oficial não muda nada)
- Início: o quadrado **Reunião** (família dos lugares), com "N na mesa" (verde) · "N para aprovar" (amarelo) · "mesa fechada".
- Tela `reuniao` "Reunião": no topo "4 na mesa · até 17:40" (a hora em que a sala vence); a GRADE das câmeras (2 por linha) — cada câmera
  é o MESMO monitor dos olhos do Argus (.saMon), com a etiqueta "● APP · Clientes"; embaixo "Esboços na mesa" (a lista aprovada, ›);
  e a CONVERSA presa embaixo (só a caixa, sempre à vista) — é a MESMA conversa do laboratório (tvConversa: a sala, as mesmas mensagens).
- Em QUALQUER outra tela do Teste com a mesa aberta: o botão redondo da conversa (o que já existe) — abre a mesma conversa.
- CHAMAR (dono 17:20): "ESBOCO, vem ver" → a sessão entra e APARECE numa câmera pequena flutuando na tela do dono (em cima do botão
  da conversa, nunca tampa o + do título), com a tela DELA ao vivo. Tocar = cresce (a câmera aberta) · arrastar = muda de canto ·
  arrastar para fora = dispensa (volta para a mesa). Vários chamados = empilhados.
- Tocar numa câmera → tela `reucam` (lugar ›, "‹ Reunião"): a tela da pessoa grande (o mesmo quadro da câmera ampliada do Argus),
  o que ela faz ("implementando · Clientes") e a conversa presa embaixo.
- Mesa fechada (sem sala aberta): a tela vazia da família — "Abra o código em Ajustes › Ligar laboratório…".
- Abrir um esboço e decidir: IGUAL ao aprovado v3 (faixa amarela "ESBOÇO · nome" + "Decidir ⌃" → Aprovar / Pedir ajuste).

- O PONTEIRO DE CADA UM (dono 17:26: Argus e todas as sessões; não desaparece): um ponteiro por sessão com o nome ("Claude · APP",
  "Argus"), na tela do dono, nasce na 1ª ação ou ao atender um chamado e FICA enquanto a sala vive (parado = mais apagado, 04/12 01:43);
  o MESMO desenho por cima de cada câmera, no ponto em que ele está na tela dele (sempre aceso ali; etiqueta à esquerda perto da borda).

- O ponteiro do ARGUS no azul de sempre (#5cc8ff, o da Stella); o das sessões no rosa (--rato num lugar só).
- SAIR da tela de alguém (dono 17:31, "para não ficar preso"): a câmera aberta é um lugar comum — "‹ <de onde veio>" em cima, o voltar
  do aparelho e arrastar da borda (a pilha de sempre, 99c). Aberta pela câmera pequena em Peças = "‹ Inventário" e volta para Peças,
  com a câmera pequena no canto; aberta pela Reunião = "‹ Reunião". Provado nas fotos (pip_aberta → pip_volta).

## Lógica (um lugar só, nada de remendo)
- Ponteiro: o tvRato do teste-ao-vivo virou UM POR SESSÃO (TV_RATOS; classe .tvRato no lugar do #tvRato) — o mesmo desenho na tela e nas câmeras.
- Quem está na mesa = a SALA do teste ao vivo (o código do dono, 1 h): cada sessão que entrou pela porta salaEntra é uma cadeira; o
  Argus tem cadeira fixa. A câmera = a última foto que o aparelho dela mandou para a sala (salas/<c>/fotos, regra já no ar).
- UM chat só: a Reunião não tem caixa própria; o CSS (html[data-view=reuniao|reucam]) prende o painel da tvConversa embaixo, e tocar
  na caixa presa abre a conversa inteira (uma linha no teste-ao-vivo.js). Quem está "aqui" (chamado) = quem.<SESSÃO>.aqui na sala.
- Arquivo novo `src/97-reuniao-teste.js` (substitui o `97-esbocos-teste.js` do v3, que não chegou a ser implementado); vai para
  `src/familias/laboratorio/` quando o passo 0 for aprovado.

## Partes seguintes (depois do OK)
2. As câmeras de verdade: o aparelho de cada sessão manda a foto para a sala (só enquanto o dono olha; peça NUVEM + APP).
   FEITO 06/12 00:3x (ESBOCO, por dentro, sem tela nova): `tools/mesa.py entra` liga o APARELHO DA SESSÃO em segundo plano
   (`mesa.py aparelho`, o mesmo aparelho.na_mesa do Argus — um lugar só; vigia.maos_na_mesa só o chama) e as ordens usam a MESMA porta
   dele (ao_vivo.porta_guardada: ~/.mesa/<SESSÃO>.json, 600, fora do projeto, vence com a sala) — um crachá só por sessão. Acabou o turno
   da sessão = a câmera fica na última foto ("parado = mais apagado", 04/12 01:43). Provas: prova_mesa_argus ARGUS 6/6 e ESBOCO 6/6
   (o dono vê a tela da ESBOCO na Reunião), prova_porta_sessao 7/7. NÃO testado: a nuvem de verdade (o token da porta trocado duas
   vezes — pelo app do aparelho e pelas ordens) e o celular do dono: vai no teste da v655.
3. Chamar de verdade: a sessão lê o chamado e escreve 'aqui' na sala; dispensar escreve aqui = false (regra da NUVEM).
E a peça da mesa compartilhada (work/esbocos/mesa-compartilhada): o crachá da sala para as sessões entrarem na sincronização.

## Testado (simulador, celular do dono, escuro, letra 1×)
Hoje × Proposta montados do v654; 7 telas sem erro de página (a mesa aberta = a sala ligada pelo __tvEsboco). NÃO testado: aparelho real, câmeras de verdade, conversa de verdade.

## Mesa parte 4 — a conversa no ESCRITÓRIO do Argus (ESBOCO 05/12 19:1x; desenho já aprovado: a Sala 03/12 14:17 + a caixa única 03/12 08:40)
- A CONVERSA virou UM COMPONENTE SÓ (`src/nucleo/conversa.js`, cvCria): a da Mesa (tvConversa) e a do escritório usam o mesmo — o
  mesmo desenho, presa (doca) ou o botão redondo, o painel, a caixa "Fale com …" com o MICROFONE dentro (a fala vira texto, quando o
  aparelho sabe) e o enviar redondo. O CSS de `#tvConversa` virou `.cvz` (um lugar só); a doca é a classe `.doca`.
- Na Sala do Argus (`src/89c-sala-argus-conversa.js`): a conversa presa embaixo, no azul dele; enviar = stellaPedidos
  {para:'argus', acao:'conversa', dados:{texto, lugar:'sala'}}; o app olha o pedido a cada 3 s até 1 min; feito = a fala dele;
  falhou/PC fora = ele diz isso (nunca mudo). A conversa da Mesa some no escritório (lá a conversa é com ele) — escolha da ESBOCO.
- Falta ligar: NUVEM aceitar a ação 'conversa' (recado de 05/12). O PC já responde (ponte, prova_plantao caso 21).
- Fotos: `fotos4.py` → esboco_escritorio_conversa.jpg (Hoje × Proposta × a conversa). A Reunião refeita com o componente: sem erro.

## Ajuste 05/12 20:2x (conferência das fotos da APP, e229c504a) — a MESA VIVA vem da sala
Nas fotos da APP a Reunião dizia "mesa fechada" com a sala do laboratório LIGADA (a faixa "CLAUDE TESTANDO"): o esboço só enchia a
mesa pelo __reuEsboco. Agora a mesa sai da sala (um lugar só): aberta = o código vale (esperando/testando); na mesa = quem entrou
pela porta (`sessoes` do documento da sala, lido na ronda de 2 s que já existe → TV.sessoes); chamados = S.reuChama (gravado ao
abrir). `reuSala()` no 97-reuniao-teste.js; __reuEsboco só nas fotos (REU.esboco). Provado: sala testando com ARGUS e ESBOCO →
"2 na mesa · até 21:10" e 2 câmeras; as 15 telas dos esboços sem erro.

## Esboço 05/12 21:4x — CHAMAR › (um botão só) (espera o dono; substitui o "Copiar chamado" de 21:1x; acordar sozinho encerrado 20:56)
Na câmera de quem foi marcado e ainda não chegou (reuCamHtml, p.vem): botão "Chamar ›" (data-act reuChama) abaixo de "chamando…":
copia "Mesa aberta até HH:MM — <NOME>, entre na mesa." (reuChamado; sem código: a sessão entra com a própria chave, tools/mesa.py),
avisa "Chamado copiado · cole e envie" (lfToast 'ok') e abre a CONVERSA da sessão (window.open no endereço mais novo dela). Sem endereço
conhecido (ou um que não seja https://claude.ai/code/session_…): o MESMO "Chamar ›" copia e abre a lista de conversas
(https://claude.ai/code) com o aviso "Chamado copiado · escolha a conversa do <ID>" (dono 21:46: um botão só). Os endereços: CANAL.atualiza +
'sessoes.json' ({APP: url, …}) — o status monta das assinaturas Claude-Session dos commits (a sessão que renasce assina com o endereço
novo no 1º commit); publicar junto do teste no Pages (parte 2, por dentro). O apagado do chamado passa do cartão para .saLivre/.saEt —
o botão fica aceso (44 px). Mesa fechada: "chame cada um pela câmera dele". Prova: fotos5.py → esboco_chamar.jpg (endereço javascript: recusado).

## Esboço 05/12 22:4x — CONVERSAS · PARTE 1: A CAIXA PADRÃO (espera o dono; dono 22:21–22:28: o desenho aprovado das Conversas da
## Stella, 03/12 09:09 opção A, vira o de TODAS as conversas — Reunião, Sala do Argus e o botão flutuante; a Mesa da Stella é a parte 2)
- src/nucleo/conversa.js (cvCria): a caixa sai de dentro do painel e mora sozinha: ÍCONE DE CONVERSAS (.cvHist, dois balões) no começo
  do campo + "Fale com …" + microfone + enviar (48 px). O ícone (ou puxar a caixa para cima) abre a janela "Conversas" (título serifado,
  alça, fecha no ⌄, puxando para baixo, fora ou Esc): HOJE inteira (a sua fala à direita; a dos outros com o ROSTO e "Nome · 08:40")
  + ANTES (um ⌄ por dia, com a primeira fala e a data). Tocar no campo NÃO abre mais a conversa: só escreve.
- PRESA (doca): a sua última fala fica acima da caixa até responderem; a resposta de HOJE vai para o lugar de quem falou (o.fala) —
  na Reunião, um BALÃO em cima da câmera dele (reuFala → REU.fala, .reuBal, a mesma entrada dos balões da Stella); a sua fala nova tira
  os balões de antes. Sem lugar (ex.: Sala do Argus, ou quem não está na mesa): a resposta fica acima da caixa, com o rosto.
- Novas opções do cvCria: quem(m) = o nome, rosto(m) = a foto (img/stella/<robô>.jpg; sem foto = a inicial), fala(m). Sai 'titulo'.
- CSS: o bloco .cvz inteiro trocado; sai a regra velha .tvB .tvQuem e o bloco "doca" antigo (a caixa dentro do painel).
Fotos: fotos6.py → esboco_conversas_reuniao.jpg e esboco_conversas_janela.jpg.

## Esboço 05/12 22:5x — CONVERSAS · PARTE 2: A MESA DA STELLA (espera o dono; o desenho aprovado 03/12 08:40–09:09 com a caixa da parte 1)
- src/89c-sala-argus-conversa.js: rbFala(lista, para, lugar, cv, texto) = UMA fala para um robô (o caminho do escritório do Argus,
  agora para todos: saEnvia → rbFala(…, 'argus', 'sala')); saPede ganha o lugar ('sala' | 'mesa', a regra da NUVEM já aceita 'mesa').
  msConversa(): a caixa padrão PRESA na Mesa ("Fale com a Stella…", azul do laboratório); fala-se com quem se chama pelo nome no
  começo ("Titan, …"); sem nome, com o Argus. Os outros robôs respondem "ainda não conversa" até a 112b (Stella IA) e a regra da NUVEM.
  msBalao(m)/msPoe: a resposta em BALÃO HOLOGRÁFICO (dono 22:47–22:48: vidro azul-escuro com o fundo desfocado, borda fina que acende,
  o NOME dele em cima, as letras chegando como a fala ≈ 40/s, um FIO DE LUZ até o retrato no lugar da pontinha; do tamanho do texto,
  até 208 px, letra 13) em cima do retrato de quem falou, PRESO PELA BASE (cresce para cima com as letras), nunca cobre outro retrato
  (sobe até ficar livre), se ajeita no quadro seguinte da cena; a sua fala nova tira o balão. Sem 3D: a resposta fica acima da caixa.
- www/mesa-lab.mjs: fala(id) — QUEM FALA CRESCE (retrato +28%, halo, aro clareando, sobe um pouco, suave) e volta ao terminar;
  onde(id) — o nome dele na tela (onde o balão nasce).
- src/89-notificacoes.js: quando a cena nasce, a resposta que esperava vai para o balão (msConversa).
- cvCria: o.fala é chamado a CADA desenho (idempotente; a tela pode ter sido redesenhada); reuFala só redesenha quando muda.
Fotos: fotos7.py → esboco_conversas_stella.jpg.

## Esboço 05/12 23:0x — CONVERSAS · PARTE 3: O MODO CONVERSA (espera o dono; pedido 22:19, respostas faladas 22:23, globo 22:31 "gostei")
- cvCria: o MICROFONE vira o MODO CONVERSA — um toque liga, outro desliga (aria-pressed; "Conversar falando" / "Parar de ouvir").
  Ligado: SpeechRecognition contínuo (pt-BR, parciais na caixa); quando a frase termina (isFinal) ela vai SOZINHA, mas só se começar
  com um NOME de quem está na conversa (o.nomes(); sem acento, sem maiúscula, palavra inteira: "Titanic" não chama o Titan); o resto é
  ignorado (a loja falando em volta). Reabre sozinho quando o aparelho fecha; desliga quando a conversa sai da tela, o app vai para o
  fundo ou 2 min sem fala. Sem permissão do microfone: aviso de erro e desliga. Aparelho sem reconhecimento: o microfone não aparece.
- O NÍVEL da voz (getUserMedia + AnalyserNode, só o volume; nada é gravado nem sai do aparelho) vai para o.ouve(0–1, ligado).
- As respostas que chegam COM O MODO LIGADO são faladas (speechSynthesis pt-BR, a voz do aparelho, grátis); as vozes do Argus e do
  Claude vêm depois (regra 23).
- Desenho: borda da caixa acesa em azul + "OUVINDO" em cima (.cvz.ouve); na Stella, o GLOBO pulsa: www/mesa-lab.mjs ouve(n, ligado) —
  a aura e o anel de luz (.msAura) acompanham o globo como o botão dele; reduzir movimento = brilho fixo.
- nomes: Reunião = Claude, Argus, Esboço + as sessões; Sala do Argus = Argus; Stella = os seis robôs + Stella.
Fotos: fotos8.py → esboco_modo_conversa.jpg (a voz simulada: api.ouvindo(ligado, nível, texto), o mesmo desenho que a voz de verdade chama).
NÃO testado: microfone, reconhecimento e voz de verdade (o simulador não tem) — conferir no celular do dono.
