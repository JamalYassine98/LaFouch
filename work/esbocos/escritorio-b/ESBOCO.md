# O CARTÃO QUE SE ADAPTA — o escritório do Argus (ESBOCO · 08/12/2026 noite · v4 · APROVADO pelo dono 08/12 noite: "Aprovado")
Ordem aprovada 08/12 noite, item 4 (o desenho). Base: o texto da conversa de 08/12 à tarde (work/esbocos/reuniao-unica/ESBOCO.md,
"A CONVERSA DE 08/12 À TARDE") — os desenhos de antes dela foram para work/obsoletos/esbocos/reuniao-unica-desenho-b-superado-08-12
(dono 08/12 noite: "isto está ERRADO": a linha de aviso, o fundo do Argus de outra cor, a cabeça enorme, o chat por cima do menu).

MONTÁVEL: mudanca.patch sobre base.txt (0047d68df = a v668 do ramo app/atualiza-ao-vivo) + arquivos/ (o vídeo do Argus no azul da tela).
Aprovados incluídos: a reunião única (cada olho = uma sessão, o cartão do olho de 5 estados, sai a tela Reunião) e o chat único P1–P4
(work/esbocos/reuniao-unica/mudanca.patch inteiro) + esta parte. Fotos (simulador = só filtro; a prova é no celular do dono, na mesa):
esboco_parado.jpg · esboco_trabalhando.jpg · esboco_pendencias.jpg · esboco_pendencias_entrando.jpg · esboco_camera.jpg (Hoje × Proposta, Xiaomi 13T). fotos.py refaz.

## O que muda (toda diferença Hoje × Proposta, e o porquê)
1. UM cartão só: o Argus, as câmeras e Pendências no mesmo cartão (o pé é Pendências ›). Sai a cena com o quadro cinza.
2. A PÍLULA do estado (Em repouso · Conferindo · Trabalhando · Selo dado) mora AO LADO DO NOME, pequena e neutra (contorno da linha,
   letra apagada) — dono 08/12: "o rosto está sendo tampado pelo Em repouso … ao lado do nome, mais discreta". A linha de baixo só tem
   os números ("8 olhos livres", "9/24 telas"), sem repetir o estado.
3. PARADO: o rosto inteiro no quadro (208 px, o busto apoiado na linha de Pendências), sem quadro de outra cor nem círculo: o vídeo do Argus refeito no MESMO azul-noite da tela
   (#040a15; o de hoje tem fundo cinza #101116 — o "conflito"). Nada por cima do rosto.
4. TRABALHANDO: o rosto no canto (48 px, ao lado do nome, abaixo do "‹ Início"); a barra fina = o progresso; as 8 câmeras deslizam
   (3 inteiras + a 4ª cortada), quem trabalha primeiro; no cartão pequeno só o NOME do olho (o texto nunca é cortado — L4); 8 bolinhas.
5. O AVISO NÃO TEM LINHA NA TELA: a câmera fica amarela (e a bolinha dela) e Pendências diz "1 novo" em amarelo.
6. PENDÊNCIAS = TELA PRÓPRIA (lugar ›, "‹ Sala do Argus"; aprovado na conversa de 08/12): "o que falta com o Argus · fale com ele para
   mostrar um problema"; NOVOS (os avisos entram sozinhos; tocar = as fotos do aviso, agora × aprovado — o aviso NÃO se perde) e PARA O
   SENHOR (o que já havia). Sem o "+". Vazia = ícone + frase + explicação. A entrada é a de toda tela ›: entra pela direita na curva do
   app (S289; quadros em esboco_pendencias_entrando.jpg). Sai a lista que abria no lugar (⌄).
7. TOCAR NA CÂMERA AMARELA = a tela do problema (a visita): a zona tracejada + o BALÃO ("Plantas achou" + o que achou) — SEM o link
   "Agora × aprovado" (dono 08/12: "tira já"; o Argus vai mostrar o aprovado quando pedirem, e as fotos ficam em Pendências). A tela
   visitada termina ACIMA da faixa da conversa — a conversa nunca cobre o menu dela; o mesmo na câmera da Reunião (html.visita --cxAlt).
8. SAEM: "Mesa de trabalho ›" (dono 08/12: "sai"), "31 toques · 1 aviso" da linha, "AO VIVO", "OLHO 1 · livre", o carrossel de 3.
9. O VÍDEO DO ARGUS consertado pela causa (dono 08/12: "as animações dele toda bugada"; "o rosto tão para baixo"): o original tem
   ~60% dos quadros REPETIDOS (congela 4 s e anda aos trancos), um salto num quadro só e a volta do laço pulando; e 16% vazio em cima.
   Agora: só os quadros que andam, o movimento espalhado por igual (quadros intermediários de verdade), o laço fechado (fim = começo),
   sem a faixa vazia (o rosto sobe) e no azul da tela — cada ponto vai ao azul pelo quanto é escuro (sem o halo que o recorte de
   uma cor deixava: dono 08/12 "um sombreado estranho em volta do rosto"); o rosto INTEIRO, sem esmaecer o queixo, apoiado na linha do pé. Receita: video_argus.sh. Lado a lado: esboco_video_argus.mp4 (24 s).
Sem login/nuvem, a linha diz o porquê ("entre na nuvem em Ajustes para ver o Argus"), como hoje — nunca "em repouso" inventado.
BOTÕES (dono 08/12: "seguindo a mesma temática, algo mais neutro"): na família da Stella, pílula e linhas em contorno neutro (a cor da
linha e a letra apagada); o "Iniciar o laboratório"/"Aplicar no oficial" da parte seguinte nasce no MESMO neutro azul-noite, não vinho.

## Respondido pelo dono (08/12 noite)
A. Mesa de trabalho: SAI. · B. "Agora × aprovado" no balão: SAI JÁ (fica em Pendências). · C. Pendências: TELA PRÓPRIA.
Falta (a parte seguinte, esboço próprio): Iniciar o laboratório / Aplicar no oficial e "quem está em cada uma" no laboratório.

## Como fazer (para a APP, jeito natural — regra 12)
- 89a: renderSalaArgus = um cartão (.saB) com três partes (cab, meio, pé); renderArgPend = a tela de Pendências (v-argpend, na lista de
  telas de 40, semBarra, a família azul do CSS, o AO_ABRIR do ao vivo); ACT.saPend e S.saPend saem; o meio é o rosto (parado) ou a fila (trabalhando);
  saTrabalhando() decide, pelo MESMO olhoEstado() do cartão do olho (um lugar só). Sai o saMon (o aro de 3) e o reuCam de 3.
- style.css: saem .saCena/.saQ/.saV/.saCar/.saLb/.saFaixa/.saF/.saRec/.saBloco/.saMon.on/.saMon.e/.saMon.d/.saTh; entram .saB/.saCab2/
  .saRosto/.saQuadro/.saFila/.saMon.fila/.saPend; html.visita --cxAlt (a faixa da conversa) no lugar do --chao: 72px.
- arquivos/www/img/stella/vida/argus-calmo.mp4 = o mesmo vídeo com o fundo trocado pelo azul da família (ffmpeg colorkey 0x101116 →
  #040a15); é o único lugar que usa o vídeo (VIDA.argus).
- 89b: window.__saEsboco (só com #test, como o __reuEsboco) — a rodada e as fotos para fotos e provas.
- Contagem: 89a 113 → 122 linhas · style.css 3397 → 3404 (antes do chat único: ver reuniao-unica).
