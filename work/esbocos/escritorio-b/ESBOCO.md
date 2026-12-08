# O CARTÃO QUE SE ADAPTA — o escritório do Argus (ESBOCO · 08/12/2026 noite · esboço pronto — esperando o dono)
Ordem aprovada 08/12 noite, item 4 (o desenho). Base: o texto da conversa de 08/12 à tarde (work/esbocos/reuniao-unica/ESBOCO.md,
"A CONVERSA DE 08/12 À TARDE") — os desenhos de antes dela foram para work/obsoletos/esbocos/reuniao-unica-desenho-b-superado-08-12
(dono 08/12 noite: "isto está ERRADO": a linha de aviso, o fundo do Argus de outra cor, a cabeça enorme, o chat por cima do menu).

MONTÁVEL: mudanca.patch sobre base.txt (0047d68df = a v668 do ramo app/atualiza-ao-vivo) + arquivos/ (o vídeo do Argus no azul da tela).
Aprovados incluídos: a reunião única (cada olho = uma sessão, o cartão do olho de 5 estados, sai a tela Reunião) e o chat único P1–P4
(work/esbocos/reuniao-unica/mudanca.patch inteiro) + esta parte. Fotos (simulador = só filtro; a prova é no celular do dono, na mesa):
esboco_parado.jpg · esboco_trabalhando.jpg · esboco_pendencias.jpg · esboco_camera.jpg (Hoje × Proposta, Xiaomi 13T). fotos.py refaz.

## O que muda (toda diferença Hoje × Proposta, e o porquê)
1. UM cartão só: o Argus, as câmeras e Pendências moram no mesmo cartão (o pé é Pendências). Sai a cena com o quadro cinza.
2. PARADO (nenhum olho trabalhando): o rosto inteiro no quadro (208 px, menor que o desenho velho), SEM quadro de outra cor nem círculo:
   o vídeo do Argus foi refeito no MESMO azul-noite da tela (#040a15) — o de hoje tem fundo cinza (#101116), era o "conflito".
   "Em repouso" embaixo do rosto, numa linha (nunca por cima dele).
3. TRABALHANDO: o rosto vai para o canto (48 px, abaixo do "‹ Início/Stella", ao lado do nome); a linha diz "conferindo · 9/24 telas";
   a barra fina = o progresso; as 8 câmeras deslizam para o lado (3 inteiras + a 4ª cortada), quem trabalha primeiro; no cartão pequeno
   só o NOME do olho (a tela já aparece na foto; o texto nunca é cortado — L4); 8 bolinhas com a cor do estado.
4. O AVISO NÃO TEM LINHA NA TELA: a câmera fica amarela (e a bolinha dela) e Pendências diz "· 1 novo" em amarelo; aberta, o aviso é a
   1ª linha ("Plantas achou: …").
5. TOCAR NA CÂMERA AMARELA = a tela do problema (a visita): a zona tracejada + o BALÃO ("Plantas achou" + o que achou). A tela visitada
   termina ACIMA da faixa da conversa (mostrada inteira, sem corte) — a conversa nunca cobre o menu dela. O mesmo vale para a câmera da
   Reunião (um lugar só: html.visita --cxAlt; o balão .vsBal também sobe).
6. Saem da linha de cima "31 toques" e "1 aviso" (o aviso mora em Pendências; os toques ficam na câmera ampliada).
7. Saem "AO VIVO", "OLHO 1 · livre" e o carrossel de 3 (viram a fila que desliza).
Sem login/nuvem, a linha diz o porquê ("entre na nuvem em Ajustes para ver o Argus"), como hoje — nunca "em repouso" inventado.

## PERGUNTAS AO DONO (as respostas mudam o esboço)
A. "Mesa de trabalho ›" (leva a Ajustes): o desenho/conversa B só tem Pendências no pé — SAI ou FICA (como 2ª linha do pé)?
B. No balão da câmera amarela ficou "Agora × aprovado ›" (as fotos do aviso de hoje). Pela conversa, o certo é "Argus, mostra como
   deveria ser" (ele mostra o aprovado e volta) — isso pede o cérebro (B2). Fica a linha até lá, ou sai já?
C. Pendências abre NO LUGAR (⌄) como hoje; a tela própria de Pendências (› com "Novos", Iniciar laboratório, Aplicar no oficial) é a
   parte seguinte — de acordo?

## Como fazer (para a APP, jeito natural — regra 12)
- 89a: renderSalaArgus = um cartão (.saB) com três partes (cab, meio, pé); o meio é o rosto (parado) ou a fila (trabalhando);
  saTrabalhando() decide, pelo MESMO olhoEstado() do cartão do olho (um lugar só). Sai o saMon (o aro de 3) e o reuCam de 3.
- style.css: saem .saCena/.saQ/.saV/.saCar/.saLb/.saFaixa/.saF/.saRec/.saBloco/.saMon.on/.saMon.e/.saMon.d/.saTh; entram .saB/.saCab2/
  .saRosto/.saQuadro/.saFila/.saMon.fila/.saPend; html.visita --cxAlt (a faixa da conversa) no lugar do --chao: 72px.
- arquivos/www/img/stella/vida/argus-calmo.mp4 = o mesmo vídeo com o fundo trocado pelo azul da família (ffmpeg colorkey 0x101116 →
  #040a15); é o único lugar que usa o vídeo (VIDA.argus).
- 89b: window.__saEsboco (só com #test, como o __reuEsboco) — a rodada e as fotos para fotos e provas.
- Contagem: 89a 113 → 112 linhas · style.css 3397 → 3405 (antes do chat único: ver reuniao-unica).
