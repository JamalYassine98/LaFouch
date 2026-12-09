# A REUNIÃO NOVA — trabalhar sem puxar o dono (dono 08/12 23:0x) — APROVADO 08/12 23:1x ("Excelente, aprovado"); falta o montável (ESBOCO)
Dono: "o app é a minha CASA; convido vocês para consertarem a GELADEIRA (bug); não faz sentido eu ser puxado para a cozinha se estou
no quarto (câmeras ou outra sessão do app), a menos que você me CHAME para inspecionar a geladeira". Substitui: o ponteiro preso ao
lugar (work/obsoletos/esbocos/mesa-nova-a-ponteiro-no-lugar-superado-08-12). Base v668 (0047d68df). Fotos: esboco_celular.jpg
(fotos.py: as telas são as REAIS com os mesmos dados; o chamado é desenho por cima). Aprovados incluídos: mesa sem prazo, a Reunião
(05/12), a visita (06/12), o ponteiro de cada um com o nome, o chat único (o chamado vem do topo, como o WhatsApp — 08/12).

## HOJE × PROPOSTA (a foto)
HOJE: a ordem de uma sessão (aba/toca/view) mexe na tela DO DONO — ele está em Peças e é levado para Ajustes.
PROPOSTA: 1) o senhor fica onde está; nada mexe na sua tela. 2) Na Reunião, a câmera de cada um é o CÔMODO dele, ao vivo
("ESBOÇO · em Ajustes", "Argus · em Vendas"), com os mesmos dados da casa. 3) Só quando um de nós chama: o aviso do topo "Senhor, venha
ver: Ajustes › Sincronização · Ir ›". 4) "Ir ›" = o senhor entra no cômodo (a mesma tela, o ponteiro de quem chamou
trabalhando); o "‹" do topo diz de onde o senhor veio ("‹ PEÇAS") e o devolve lá. Tocar numa câmera também entra (a visita de hoje).

## Como fazer (a ideia; o montável depois do ok)
Cada cômodo = o MESMO app (o mesmo index.html, a mesma origem = os mesmos dados) aberto escondido dentro do app do senhor, um por
sessão na mesa; as ordens da sessão vão para o cômodo DELA, nunca para a tela do senhor. A câmera é o próprio cômodo em miniatura (ao
vivo, sem foto); entrar = o cômodo cresce para a tela inteira; sair = volta a ser câmera. O chamado é uma ordem nova ("chama",
com a tela e o botão) que vira o aviso do topo. Cuidados: dois desenhos do app escrevendo nos mesmos dados (o laboratório da parte
seguinte resolve: os cômodos usam a cópia); o celular com 3–4 cômodos abertos (medir memória no aparelho do senhor).

Dono 08/12 23:2x: "a casa e a geladeira foi só para te dar a minha ideia, para passar o CONCEITO" → nada da comparação vai ao app (o aviso diz "Senhor, venha ver: <tela> › <botão>").

## O MONTÁVEL (ESBOCO no PC, 08/12 noite) — pronto para a APP (Fila 144)
`mudanca.patch` = o patch INTEIRO sobre 0047d68df (o do escritorio-b, que já leva a reunião única e o chat único, + esta parte) e
`arquivos/` (o vídeo do Argus, do escritorio-b). Monta com `esboco._monta`; refaz com `gera_patch.py <base pura> <cópia de trabalho>`.
Fotos: `esboco_montavel.jpg` (fotos_montavel.py — o app de verdade, nada desenhado por cima; celular do dono, só escuro, letra 1×).
Aprovados incluídos: a reunião única, o chat único P1–P4, o escritório do Argus v4 (escritorio-b), a mesa sem prazo, a visita (06/12),
o ponteiro de cada um com o nome, e esta ideia (08/12 23:1x).

### O que o montável faz (o jeito natural, um lugar só)
1. `src/nucleo/comodos.js` (família própria): um CÔMODO por sessão na mesa = o mesmo index.html num iframe (`?comodo=SESSÃO`), numa
   camada só (#comodos). O iframe nunca muda de lugar no DOM (mudar recarrega o app); quem anda é o transform até a VAGA (.cmdVaga)
   da câmera ou da visita, medida a cada quadro enquanto há câmera à vista. Sai da mesa / a mesa fecha = o cômodo fecha.
2. `canal.js` = o único lugar que sabe "sou um cômodo" (CANAL.comodo): sem faixa, sem mesa, sem conversa; não sincroniza (syncCiclo)
   e não tem as chaves do dono (cmdSoLe: sem nuvem, sem PIN). Os dados: ver D abaixo (o cômodo GUARDA, pela casa).
3. `tvCumpre`: toda ordem de sessão (aba, view, toca, rola, digita, coleta) vai para o cômodo de quem mandou — o MESMO TV_FAZ lá dentro,
   com o ponteiro dela. Ficam na casa só espera, fim, chama e a foto. Ordem sem o nome da sessão ({SESSÃO}-nnnn) é recusada.
4. A FOTO = a do CÔMODO, tirada por ele mesmo (ver B abaixo). A do aparelho (`foto {aparelho:true}`, o LfFoto) só com o senhor no
   cômodo (a visita) — é a conferência. A coleta (o retrato das peças) funciona sempre, no cômodo.
5. Ordem nova `chama {tela, nome}` → o aviso do topo do chat único (lfAvisoTopo ganhou `verbo` e `fica`): "Claude · ESBOCO / Senhor,
   venha ver: Ajustes › Sincronização · Ir ›", fica até o senhor tocar. Ir › = ACT.reuCam (a mesma visita de tocar numa câmera).
6. A câmera (olhoCartao, o mesmo cartão no escritório e na sala de reunião) = a vaga do cômodo; a etiqueta "Esboço · em Ajustes"
   (na grade; na fila do escritório só o nome, como o escritorio-b aprovou). L4: a grade entra no lfCabe (a letra desce, nunca corta).
7. A visita: renderReuCam põe a vaga da tela inteira; o cômodo cresce na curva das telas › (cmdTroca; reduzir movimento = sem animar);
   o dedo do dono entra no cômodo; o "‹" da navegação diz de onde ele veio e o devolve lá.
8. CAUSA achada no caminho: a história do navegador é UMA para o app e os iframes — a guarda do voltar de dentro do cômodo roubava o
   "‹" do dono. O cômodo não guarda passo na história (vlGuarda); o voltar de dentro dele anda sem ela.
9. SAEM (o que isto substitui): `src/nucleo/video.js` inteiro (o vídeo WebRTC do PC), tvLeAqui/TV_FOTOS (a foto "aqui" da sessão),
   tvAqui (`__lfMesa.aqui`), reuVe/REU.vistos, reuImagem/reuPonto (a foto + o ponteiro por cima), reuPip/reuArrasta (a câmera
   flutuante de 05/12), tvRatoSai, o TV_QUEM da ronda; no CSS #reuPip, .reuMini, .saTela .tvRato, .saTela video.
   Contagem (base + escritorio-b → montável): comodos.js 0→104 · teste-ao-vivo 396→339 · 97-reuniao 240→196 · video.js 83→0 ·
   99-render 635→639 · 99c 456→459 · canal 38→43 · chat-unico 176→177 · 98-anim 594→595 · style.css 3403→3404 (≈ −66 linhas).

### Hoje × Proposta — toda diferença (o comparador: comparador.json, retrato.COLETA + compara.py)
- Tela 1 (Inventário, depois da ordem da ESBOCO): IGUAL ao de hoje; só sobram a faixa "TESTE · v668 · CLAUDE TESTANDO 0/0" (a mesa
  está aberta — hoje também diz isso com a mesa aberta) e a faixa da conversa (o chat único, aprovado). O senhor NÃO sai daqui.
- Tela 3 (o chamado): a mesma tela + o aviso do topo (foto, "Claude · ESBOCO", a frase, "Ir ›").
- Tela 4 (a visita × o "puxado" de hoje): o cômodo mostra Ajustes como o de hoje; diferenças e porquê: (a) "‹ INVENTÁRIO" do título
  vira a pílula "‹ Inventário" do dono por cima (a visita aprovada 06/12) — o esboço da ideia dizia "‹ PEÇAS" como exemplo; o nome
  real da tela de onde o senhor veio é Inventário (o "‹" da navegação, regra 16); (b) a barra acende Ajustes (no cômodo a sessão foi
  direto a Ajustes; hoje a ordem deixava Peças aceso — errado); (c) sem a faixa TESTE (a visita a esconde) e sem o botão redondo da
  conversa (a conversa é a do dono, a faixa de baixo); (d) a tela termina 80 px acima: acima da faixa da conversa (a conversa nunca
  cobre o menu dela, escritorio-b item 7); (e) o ponteiro da ESBOCO depois do toque fica parado e mais apagado (o de sempre).
- Telas 2 e 2b (as câmeras): no lugar da foto/vídeo, o cômodo ao vivo, inteiro dentro da câmera ("Argus · em Catálogo",
  "Esboço · em Ajustes"); o resto é o escritorio-b aprovado.

### A PROVA (12e) — work/stella/provas/prova_comodos.py: 23/23 no simulador (só filtro)
ordem de sessão não muda S.view nem a rolagem do dono · muda o cômodo de quem mandou (ARGUS/ESBOCO/APP cada um na sua tela) · coleta e
toca no cômodo · ordem sem sessão recusada · a câmera do escritório e a da sala de reunião mostram o cômodo (iframe à vista, dentro da
vaga, escala ~0,22) e a etiqueta diz a tela · a câmera acompanha a ordem · foto recusada fora do cômodo · chama → aviso → fica → Ir ›
entra (tela inteira, o dedo entra) · ‹ volta ao Inventário · o cômodo sem as chaves da nuvem · a mesa fecha → os cômodos fecham ·
reduzir movimento: a visita entra sem animar · sem erro na página.
MEMÓRIA com 3 cômodos (simulador, JS depois da coleta de lixo): 6,0 MB sem cômodos → 18,6 MB com 3 (+12,6 MB, ~4,2 MB por cômodo;
8.591 nós) → 11,0 MB depois de fechar a mesa (os documentos saem; o resto é o que o senhor abriu: Stella, escritório). No celular do
senhor falta medir (a WebView conta imagens e o desenho fora do JS) — a primeira coisa a ver na mesa.

### Falta / para o dono decidir
A. O chamado FICA no topo até o senhor tocar (o montável) — ou some em 15 s e a câmera de quem chamou fica amarela?
B. A regra 18b ("a sessão abre a tela, toca e tira a FOTO REAL") muda com isto: a sessão trabalha no cômodo; a foto real só com o
   senhor lá (ela chama). Fica assim?
C. O vídeo do PC (video.js + o Transmissor work/stella/central/video.py) sai — a câmera é o cômodo. O lado do PC (Transmissor, o
   "aqui" das sessões) a ESBOCO/APP tira depois da implementação.
D. Os dados: o cômodo SÓ LÊ (nada que a sessão faça lá é guardado) até o laboratório (a parte seguinte) dar a cópia.
Não visto no celular do dono: tudo acima (simulador). No aparelho: medir a memória, conferir que o cômodo não pede biometria/push.

## Respostas do dono (08/12 ~00:0x)
- A (o aviso "venha ver" fica no topo até o dono tocar): SIM.
- C (sai o vídeo das câmeras feito pelo PC; o cômodo ao vivo faz o papel): SIM.
- B (a foto de prova): o dono — "vocês não conseguem tirar suas fotos? (tecnicamente o Argus pode)" → SIM: cada cômodo tira a PRÓPRIA foto,
  sem chamar o dono (o mesmo jeito do Argus no aparelho dele); a regra 18b continua no celular do dono, sem puxá-lo. Conferir no
  celular dele que a foto do cômodo sai igual à tela.
- D (os dados): o dono — "não, isso tira todo o propósito dos testes; a ideia é que podemos DESFAZER e REFAZER quantas vezes for
  necessário para testar os bugs" → o cômodo GUARDA de verdade (os dados do Teste) e as sessões marcam um PONTO antes de cada teste:
  "desfaz" volta ao ponto, "refaz" repete — quantas vezes precisar (ordens novas no vocabulário: ponto · desfaz · refaz; sem tela nova).

## O MONTÁVEL AJUSTADO com as respostas (ESBOCO no PC, 09/12 ~00:3x) — `mudanca.patch` refeito (24 arquivos), mesma base 0047d68df
- **A (o aviso fica até tocar)**: confirmado, já era assim (lfAvisoTopo `fica:true`); a prova espera 5 s e ele continua lá.
- **C (sai o vídeo do PC)**: confirmado, já tinha saído (`src/nucleo/video.js` apagado no patch; #reuPip/video do CSS fora). O lado do
  PC (o Transmissor work/stella/central/video.py) sai depois da implementação.
- **B (cada cômodo tira a PRÓPRIA foto)** — `comodos.js`, cmdRetrata: o cômodo se fotografa sem tocar na tela do senhor. Quem desenha é o
  próprio motor da WebView: o documento do cômodo como está (o DOM, o CSS inteiro do app, a rolagem) vira uma imagem SVG do tamanho da
  tela dele e a WebView a pinta num canvas → JPEG < 400 KB (a mesma regra e o mesmo caminho da nuvem: salas/{c}/fotos/{ordem}.jpg).
  Por que é fiel: é a MESMA WebView, as mesmas letras do aparelho, o mesmo CSS — não é uma imitação. O que uma imagem SVG não busca
  sozinha vai por dentro: imagens e url() do CSS como data:, canvas como imagem, o valor dos campos, a rolagem das listas; o que está
  no meio de uma animação vai como está naquele instante. No simulador: 98,3% dos pixels iguais à tela (média 3,3/255; a diferença é a
  borda fina dos ícones). Limites conhecidos: foto vinda de outro endereço sem permissão (CORS) sai em branco; a barra do Android e o
  que é do senhor por cima (a pílula "‹ Inventário") não estão — a foto é do cômodo, não do aparelho.
  **Conferir no celular**: na visita, a ESBOCO tira as duas da mesma tela — `foto` (o cômodo) e `foto {aparelho:true}` (o LfFoto) — e
  compara pixel a pixel (a mesma conta da prova); e mede o tempo da foto do cômodo (no simulador < 1 s).
- **D (o cômodo GUARDA de verdade + ponto · desfaz · refaz)** — um lugar só (`comodos.js`), sem tela nova:
  · UM escritor no aparelho = a CASA (o app do senhor). O cômodo leva à casa o que a ORDEM da sessão mudou (os dados antes × depois da
    ordem, cmdOrdem); a casa põe só isso por cima dos dados dela, guarda (localStorage + IndexedDB, salvarAgora) e sincroniza pelo
    caminho de sempre; ao guardar, passa os dados a todos os cômodos (cmdEspalha). Ao chegar, o cômodo começa dos dados da casa.
  · CAUSA achada no caminho: o cômodo é o app inteiro, com o relógio dele (câmbio, avisos); se ele também guardasse, dois relógios nos
    mesmos dados brigariam (o aviso "Margem da loja subiu/voltou" ia e voltava entre os dois). Por isso o que muda SOZINHO no cômodo
    fica só na memória dele e a casa o cobre — o relógio é da casa.
  · `ponto` marca os dados ANTES do teste; `desfaz` volta a eles; `refaz` repete o depois — quantas vezes precisar (ordens novas, na
    casa: TV_NA_CASA). Um ponto por sessão, guardado no aparelho (IndexedDB 'estado', chave ponto:<SESSÃO>): sobrevive a fechar o app.
  · O QUE ENTRA no ponto = a cópia de segurança do app (backupDados: os dados da loja — o localStorage do app e as listas grandes do
    IndexedDB — e as fotos, EXATAS: restaurarDados ganhou `exato`). FICA DE FORA o que é deste aparelho (SEM_BACKUP: a nuvem, a
    sincronização, o PIN), as preferências de tela (lf_pg, lf_ajOrd…) e a foto grande original (IndexedDB 'hq': se o teste apagar uma
    foto, o desfaz traz a miniatura de volta, a original não).
  · A NUVEM DE TESTE: o desfaz NÃO volta a sincronização no tempo — ele é uma mudança NOVA (como restaurar uma cópia) que vai à nuvem
    pelo caminho de sempre, e os outros aparelhos do Teste seguem. Assim o ponto não briga com ela. Cuidado: o desfaz volta TUDO ao
    ponto — o que outra sessão (ou outro aparelho) mudou nesse meio também volta (os dados são um só; o laboratório separa depois).
  Contagem (montável anterior → este): comodos.js 104→224 · teste-ao-vivo 339→350 · 99-render 639→640 · 96-ajustes 403→405.

### A PROVA (12e) — work/stella/provas/prova_comodos.py: 44/44 no simulador (só filtro)
Novas: a ordem foto fotografa o cômodo sem pedir o dono nem o APK · a tela do dono (tela, rolagem, aviso) igual antes × depois · a foto
do aparelho fora da visita é recusada · JPEG do tamanho da tela do cômodo, 133 KB · a foto bate com a tela (1,68% dos pixels
diferentes) · desfaz sem ponto / refaz sem desfaz recusados (dizem o que fazer) · o ponto guardado no IndexedDB · 3 voltas seguidas:
a mudança (por ordem, toca) guardada na casa e no aparelho, chega ao outro cômodo, a chave do dono fica; desfaz = o ponto · refaz = o
depois · desfaz = o ponto (a casa, o aparelho e o cômodo; fotos exatas) · o que muda sozinho no cômodo não vai à casa.
Memória (simulador, 3 cômodos, depois de todas as provas): +19,6 MB (~6,5 MB por cômodo; as cópias do ponto e da foto contam).

### O comparador (fotos refeitas: esboco_montavel.jpg ganhou a cena 5, a foto que o cômodo tira de si)
As mesmas diferenças de antes, mais o número do sino (2 × 3) na visita: é o aviso "Margem da loja subiu para 2,0%" que o relógio do
câmbio cria — a casa ficou com 3 no MESMO instante (medido); não vem desta mudança. (Achado à parte para a APP: com os dados de
exemplo esse aviso vai e volta a cada poucos segundos — "subiu"/"voltou" —; vale ver se o limite precisa de folga.)

### Falta ver no celular do senhor (nada disto foi visto no aparelho)
A memória com 3–4 cômodos · a foto do cômodo × a foto do aparelho (fiel?) e o tempo dela · ponto → desfaz → refaz com a sincronização
LIGADA (a nuvem de teste acompanha o desfaz; o outro aparelho do Teste segue) · o cômodo sem pedir biometria/push.

## A ORDEM `diagnostico` (ESBOCO no PC, 09/12) — o GRAVADOR DE BORDO (aprovado 06/12, partes 2 e 4) dentro do montável da Fila 144
Dono 08/12: "essa vai ser a ferramenta da Stella → Argus + sessões, é o que vai facilitar vocês a terem todos os detalhes e debugs
necessários para solucionar de forma limpa". Sem tela nova (não muda nada que o dono vê). `mudanca.patch` refeito (25 arquivos, a mesma
base 0047d68df; entra `src/nucleo/relatorio.js`).
- **A ordem** (vocabulário fechado, `teste-ao-vivo.js` TV_FAZ.diagnostico): `{faz:'diagnostico'}` → a resposta da sala traz
  `diagnostico` = o pacote dos últimos 5 minutos do gravador (o mesmo texto que o erro grave leva sozinho a relatorios/): o aparelho
  (versão, canal, **de qual cômodo**, memória, internet, bateria, tela), os erros com a PILHA, as travadas, a rede, a sincronização e o
  caminho (telas e QUAL botão). Cumprida no CÔMODO de quem pediu, como as ordens de tela (não está em TV_NA_CASA): cada cômodo é o app
  inteiro com o SEU gravador — o pacote de um nunca traz o do outro, nem o da casa do dono. Um lugar só: `relPacote` (relatorio.js).
- **A privacidade na saída** (parte 1, um lugar só para TUDO o que sai do aparelho — o pacote e o erro grave): o texto livre (mensagem
  do erro, console, frase da sincronização) perde toda palavra que existe nos DADOS da loja (PERSIST: clientes, peças, notas, as chaves)
  ou num campo da tela agora (o digitado), todo número (o "#" com que o Argus já junta os casos), o e-mail e o texto entre aspas que não é
  nome técnico; a pilha guarda as linhas "em arquivo:linha:coluna". O endereço da rede diz QUAL coleção, nunca QUAL documento (o uid, o
  código da sala — a chave dela — viram "…"). CAUSA achada: hoje (v668) a mensagem do erro ia crua à nuvem (com o que o app pusesse nela).
- **CAUSA achada pela prova**: o anel enchia de pedidos de câmbio (≈200 num segundo, no cômodo) e o corte "do mais velho" derrubava os
  ERROS — o pacote chegava sem o erro. Agora, cheio, sai primeiro o ROTINEIRO (pedido que deu certo, quadros/s, sincronização ok).
  (Achado à parte para a APP: cada cômodo repete os pedidos do câmbio — 3 cômodos = 3× a rede; o relógio do app roda em cada um.)
- **As sessões**: `ao_vivo.py <código> --sessao <SESSÃO>` com `{"faz":"diagnostico"}` guarda o pacote em work/relatorios/ (fora do
  repositório) e o mostra legível; `python3 tools/relatorios.py pacote <arquivo>` lê qualquer pacote (a resposta, um relatório de
  relatorios/, o pacote puro). Contagem: relatorio.js 190→240.
- **PROVA (12e)** `work/stella/provas/prova_diagnostico.py`: **19/19** no simulador (só filtro) — o erro provocado no cômodo da ESBOCO
  (um botão que quebra, tocado por ordem) está no pacote com a pilha (provaSalvarVenda, arquivo:linha:coluna), mais a promessa recusada e
  o console · o caminho e a rede (sem código da sala, sem chave) · NADA de cliente, cor da peça, valor, digitado, e-mail, telefone, frase,
  chave ou código no pacote nem no erro grave que vai sozinho · o pacote da ESBOCO sem o do ARGUS e vice-versa, a casa sem nenhum · a
  tela do dono parada · relatorios.py lê · o ao_vivo.py aceita. O pacote leva ~10 ms (2.013 vendas). prova_comodos continua 44/44.
- **Precisa da NUVEM** (NUVEM.md item 5): o campo `diagnostico` na regra das respostas da sala — sem ele a resposta é recusada.
- Não visto no celular do dono: tudo (simulador). No aparelho: pedir o diagnóstico de um cômodo e conferir o tamanho e o tempo.

## FILA 145 — OS OLHOS E A OBRA (ESBOCO no PC, 09/12) — dentro do montável (aprovada 08/12 noite: work/esbocos/camera-construindo v2 + v3.1)
`mudanca.patch` refeito (25 arquivos, a mesma base 0047d68df). Fotos: `esboco_olhos.jpg` (fotos_olhos.py — o app de verdade, nada
desenhado por cima; Hoje v668 × Proposta). O MP4 (`esboco_olhos.mp4`) sai do MESMO fotos_olhos.py onde houver ffmpeg (o PC não tem;
a folha de quadros lado a lado vale pela regra 11). O desenho seguido: video2.py/video3.py (a curva .46 s lux-in).
- **O OLHO, um lugar só** (teste-ao-vivo.js, a família `tvOlho*`; CSS `.tvOlho`): UM elemento por sessão, três jeitos que se
  transformam: OLHANDO = o olho dos olhos do ARO do Argus (contorno #a9cde0, íris de luz branca → #8fdcff com o brilho), igual para
  todas as sessões, o nome ao lado; a íris olha para onde ele vai; ao LER (a ordem `coleta`) ele passa pelo título e pelas peças à vista e
  PISCA · TOCAR (aba, toca, e o arrasto `rola`) = vira a SETA do navegador, a ponta EXATA no centro do alvo (o ponto 0,0 é o mesmo nos
  três jeitos), a onda, SÓ ENTÃO o toque, e volta a ser olho (`tvOlhoToca`, um caminho para tudo que é dedo) · ESCREVER (`digita`) = a
  barrinha I FIRME (não pisca), letra por letra, andando com o texto (cada letra é um `input`, como o dedo). Perto da borda o nome passa
  para a esquerda — medido pelo nome de verdade, não um número fixo (L4). Mora no CÔMODO: por isso aparece no cômodo, na câmera (o cômodo
  em miniatura) e na tela do dono quando ele entra (a visita). Reduzir movimento = a regra ÚNICA do app (style.css, o `*` do
  prefers-reduced-motion) + as pausas do JS em 0: troca sem animar.
- **SAI (12d)**: o `.tvRato` inteiro (CSS: a bolinha, a etiqueta, o azul do Argus `.argus`, o apagado), `tvRato/tvRatoVai/tvRatoToque/
  tvRatoHtml/TV_RATOS`, `__tvRato`; `tvRatoNomeDe` → `tvOlhoNome`, `cmdRato` → `cmdOlho`, `__lfComodo.rato` → `.olho`. Nenhum
  `tvRato` sobra no app montado. O Argus no PC (work/stella/robos/argus/maos/maos.py) usa o olho do app (`__tvOlho.toca`) e, num app de
  antes da 145, o ponteiro velho — funciona com os dois (prova_mao_anda 5/5).
- **CAUSA achada no caminho**: a ordem `digita` escrevia no PRIMEIRO campo com aquele nome — a busca do Inventário existe também em telas
  escondidas, e ela escrevia lá (nada mudava na tela). Agora: o campo À VISTA com esse nome.
- **A OBRA — a câmera de quem implementa** (comodos.js `cmdObra*`, 89a `olhoObraDiz/olhoObraLinha`, 97 a visita): o PC conta o
  andamento de verdade em stellaMaquinas/pc → `olhos.<SESSÃO> = {faz, tela, nome, passo, de, estado}` (NUVEM.md item 6). Com a tela e o
  estado, a câmera da sessão "no PC" vira um CÔMODO na OBRA: a tela nasce com as peças de verdade, na ordem do desenho (a marca → o
  título → cada bloco: o rótulo, a linha que se desenha da esquerda, o ícone, o texto, o valor — a ordem do próprio documento, a mesma
  regra para toda tela), acesas até o passo (2 de 5 = 40% das peças); as que chegam entram uma depois da outra (o passo inteiro em até
  ~1,4 s); um redesenho do app no meio refaz a marcação sem piscar (o observador). A câmera: "APP · 2 de 5" na fila, "APP · construindo
  Ajustes · passo 2 de 5" na grade, a linha do andamento no pé; tocar = entrar na obra (a visita) com a etiqueta "APP · construindo
  Ajustes   passo 3 de 5" e a linha. "testando" = a tela inteira, "APP · testando". "pronto" = o aviso do topo "Senhor, venha ver:
  Ajustes · Ir ›" (o mesmo do chama), fica até ele tocar; Ir › = a visita. A obra acabou = o cômodo fecha. L4: a etiqueta da obra e a
  da fila entram no lfCabe (a letra desce, nunca corta) — achado pela foto: "APP · 2 de" saía cortado na fila.
  Contagem (montável anterior → este): teste-ao-vivo 350→406 · comodos 224→281 · 89a +6 · 89b +2 · 97 +2 · 98z 0 (a lista) · style.css
  +16 (−10 do .tvRato, +26 do olho e da obra).

### A PROVA (12e) — work/stella/provas/prova_olhos.py: 38/38 no simulador (só filtro)
Ler = o olho o tempo todo, a íris anda, pisca, anda pelas peças · as cores do aro (#a9cde0, #8fdcff) e o nome · nenhum .tvRato (cômodo,
casa, CSS) · tocar = a seta, a onda antes, a PONTA a 0,5 px do centro do alvo, volta a olho · escrever = a barrinha I, firme, andando a
cada letra (7 letras = 7 input), o campo à vista com o texto, volta a olho · o nome perto da borda passa para a esquerda e cabe (olho e
seta), longe fica à direita · a tela do dono parada · a obra: abre o cômodo na tela certa, a marca primeiro, 42 de 105 peças em 2/5 na
ordem, 4/5 anda sem apagar as de antes, testando = 105/105, sem aviso enquanto testa, pronto = o aviso + Ir › = a visita com a etiqueta
que cabe, um nome comprido cabe, acabou = fecha · reduzir movimento (o olho, a seta, a obra sem animar; a ponta no centro) · sem erro.
Continuam: prova_comodos 44/44 · prova_diagnostico 19/19 · prova_mao_anda 5/5.

### O comparador (comparador_olhos.json)
1. Ajustes com a sessão trabalhando (Hoje, a tela do dono com o ponteiro redondo × Proposta, o cômodo da ESBOCO na visita): 4 — a faixa
   TESTE e os −80 px (o cômodo da Fila 144, já explicados acima) e o OLHO com o nome ("caixa" + "Claude · ESBOCO") = a mudança.
2. O escritório (Hoje v668 × Proposta com a obra): 125 — o escritório do Argus v4 aprovado (escritorio-b) inteiro + a câmera da obra.

### Para o dono decidir / falta
- A obra usa as peças da TELA DO APP QUE RODA no Teste. O aprovado diz "as peças do ESBOÇO APROVADO montado": no simulador o cômodo é o
  montável (= a Proposta); no celular, o esboço é OUTRO pacote (esbAbre troca o app inteiro) e não entra num cômodo. Para a obra mostrar a
  Proposta no celular, o pacote do esboço teria que abrir DENTRO do cômodo — peça grande; fica para o senhor dizer se vale.
- O lado do PC (anotar o andamento e levá-lo à nuvem) e a regra da nuvem: NUVEM.md item 6. Sem eles a câmera fica "no PC" como hoje.
- Não visto no celular do dono: nada disto (simulador). No aparelho: o olho, a seta e a barrinha na visita a um cômodo; a obra com um
  pedido de verdade da APP.
