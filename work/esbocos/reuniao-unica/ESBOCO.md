# UMA REUNIÃO SÓ + CADA OLHO É UMA SESSÃO — APROVADO pelo dono 08/12 ("aprovado") · o estudo: ESTUDO.md (o §2 "8 mãos dentro da
Plantas" foi SUPERADO na conversa: "fica esquisito, 1 olho teria 8 olhos dentro")
Pedido do dono 08/12: "vocês sessões ficarão como parte do Argus, serão os olhos dele … no escritório dele" · "eu posso falar com
vocês no escritório particular e também na sala de reunião da Stella" · "as sessões seriam o upgrade para esses olhos" · tirar as
partes velhas, juntar as reuniões numa só.

## O aprovado
1. CADA OLHO = UMA SESSÃO + UMA CÂMERA (um para um, os 8): Esboço · APP · Site · Nuvem · PC · Plantas · Ideias · Ajudante.
   - Na CONFERÊNCIA do Argus os 8 olham ao mesmo tempo, como hoje (cada um a sua parte das telas, com a câmera dele) — a câmera é o
     navegador automático do PC (grátis); o CÉREBRO só entra quando uma câmera acha diferença (primeiro o PC e o Groq, o Claude só sem
     certeza — a escada inteligente). Nunca 8 sessões do Claude acordadas assistindo.
   - Fora da conferência, cada olho faz o trabalho da sessão dele. A PLANTAS (a conferente) junta o que os 8 viram e diz o que difere do
     aprovado; o SELO continua do Argus.
2. O CARTÃO DE CADA OLHO (um só desenho, o mesmo tamanho nos 5 estados — regra 15), nesta ordem: NA MESA (a tela dela ao vivo, o
   ponteiro, a fala em balão; tocar = a visita) · CHAMADO (chamando… + Chamar ›) · NO PC (o pedido do olho–PC: o que faz; ao fim, o
   resumo) · CONFERINDO (a tela que a câmera dele confere; amarelo = aviso; tocar = a câmera ampliada de hoje) · LIVRE.
3. O ESCRITÓRIO DO ARGUS (a Sala): o Argus no alto, o aro dos 8 olhos (os cartões), Pendências ⌄ | Mesa de trabalho ›, e a conversa
   PARTICULAR (o chat único).
4. A SALA DE REUNIÃO DA STELLA: a mesa redonda dos robôs no alto; rolando, a MESA: Abrir mesa (Quem vem) · quem está (o Argus e os
   olhos que entraram) · "+" · Fechar mesa · Esboços na mesa · Reuniões anteriores (a ata, aprovada 07/12). Ali o dono fala com TODOS.
5. SAEM: a tela "Reunião" (o quadrado do Início no Teste, o lugar na navegação), o "Olho 1…8", as duas grades de câmeras (fica uma).

## Para funcionar (do estudo §4) — quem faz
- O app ver o "NO PC": o PC conta à nuvem o que cada olho faz (stellaMaquinas/pc, a chave nova) — NUVEM (a regra) + ESBOCO (o PC).
- A Ajudante sem cadeira na sala: só trabalha pelo PC, até a NUVEM a pôr na porta (functions/sala.js).
- A conferência: as câmeras 1–8 passam a ter o nome do olho (motor/fila.py e aovivo.py: a câmera n = o olho da sessão n).
- O montável (mudanca.patch, sobre o chat único) + as fotos Hoje × Proposta + a prova no celular do dono na mesa (18b).

## O MONTÁVEL (ESBOCO 08/12) — mudanca.patch (o chat único P1–P4 + esta parte, base.txt = app/atualiza-ao-vivo) · na mesa: "reuniao-unica"
Fotos (simulador, filtro): esboco_escritorio.jpg (Hoje × os 4 estados do olho) · esboco_sala_reuniao.jpg (Hoje Reunião + Stella × a Stella
no alto e rolada até a mesa) · esboco_inicio.jpg (sai o quadrado Reunião).
- 89a: o CARTÃO do olho (olhoEstado/olhoCartao, um lugar só, 5 estados) — o aro do escritório e a mesa da Stella usam o mesmo; os 8 olhos
  com o nome da sessão (SA_NOMES; RETRATOS = Plantas, o nome da porta da sala). Sai o "Olho N" e o reuCamHtml (a 2ª grade).
- 97: a tela Reunião sai (renderReuniao, o ACT, o quadrado do Início, o nome na navegação, o #v-reuniao); reuPainelHtml = a mesa na sala
  de reunião da Stella (abrir/quem vem · quem está · + · fechar · esboços). As 8 cadeiras (+ Plantas e Ideias, que a porta já aceita).
- 89b: o "no PC" de cada olho lido de stellaMaquinas/pc {olhos:{APP:{faz}}} a cada 30 s (PREPARADO: o PC e a regra da NUVEM vêm depois).
- O que mostra a fala da sessão: a câmera dela na Stella ou o olho dela no escritório (o chat único, chatFala; reuFala).
- Contagem (antes → depois): 97-reuniao 255 → 240 · 89a 86 → 113 (o cartão) · 89c 105 → 36 · teste-ao-vivo 419 → 396 · style.css 3396 → 3394.
FALTA (não é tela): as Reuniões anteriores (a ata, 07/12) entram aqui na próxima parte · o PC contar o "no PC" e a NUVEM aceitar a chave.
- AJUSTE do dono 08/12 ("voltar a temática azulada da caixa de mensagens; ele tá sem caixa"): na família da Stella a caixa volta ao azul (html.semBarra .cvz, uma regra pela família) e a caixa presa mora numa FAIXA com o fundo da tela + o degradê (o esboço conversa-com-fundo de 07/12 entra aqui). Pendências | Mesa de trabalho: o dono vai trazer a proposta dele.

## A CONVERSA DE 08/12 À TARDE (o desenho B, decidido com o dono — falta o esboço montável; "não faz esboço ainda")
- O ESCRITÓRIO = o cartão que se adapta (os desenhos de antes desta conversa — desenho_cartao_unico.png e desenho_B_integrado.png — estão SUPERADOS em work/obsoletos/esbocos/reuniao-unica-desenho-b-superado-08-12: mostravam a linha de aviso, o rosto enorme com fundo de outra cor e o chat por cima do menu; dono 08/12 noite: "isto está ERRADO"; vale ESTE texto): parado, o Argus é o fundo (o rosto inteiro
  dentro do quadro, sem o círculo preto); trabalhando, o rosto vai para o canto (abaixo do "‹ Stella", nunca por cima) e as câmeras
  ocupam o lugar. As 8 câmeras: deslizar para o lado (a 4ª aparece cortada) · as que trabalham primeiro · 8 bolinhas com a cor do estado.
- PENDÊNCIAS = o pé do cartão do Argus ("Pendências · 7 ›"), leva à tela dela: os AVISOS entram sozinhos como "Novos" (nenhuma linha
  de aviso na tela); no oficial, tocar = ver a foto/vídeo (sem alarme falso) e embaixo "Iniciar o laboratório" (o backup: dados reais +
  código); no laboratório, quem está em cada uma e "Aplicar no oficial · N" (a lista + a digital, ou "Argus, publica"). Sem o "+": a
  pendência nasce falando com o Argus.
- A CÂMERA amarela leva à TELA do problema: o ponteiro do Argus na zona, o balão explica; "Argus, mostra como deveria ser" = ele mostra
  o aprovado e volta; o dono responde pela conversa: "é bug" → Pendências; "pode ignorar" → descarta.
- A MESA AO VIVO nos dois: no OFICIAL os olhos conferem e tocam só para OLHAR (o que mudaria algo de verdade — vender, salvar, apagar,
  preço — é bloqueado); no LABORATÓRIO tocam em tudo (acham mais bugs) e conferem de novo depois do conserto (a prova): só o que está
  provado vai ao "Aplicar no oficial". A cópia do laboratório = a foto do oficial no "Iniciar".
- CHAMAR uma sessão: pelo PC, sozinho (ela entra na mesa, a câmera acende); PC desligado = o "Chamar ›" abre a conversa ATUAL do olho
  (a mais nova — a Fênix de agora; o endereço em docs/status/sessoes.json; uma conversa por olho, parte 4 das potenciadas).
- A BATERIA DOS OLHOS (o setor do Argus; a Stella sabe a eficiência): o Argus mede o tamanho de cada conversa (C) e o custo de nascer de
  novo (B = ler o CLAUDE.md, a Fênix e a memória); renascer se paga em N ≈ 12,5·B/(C−B) mensagens (o cache relê a ~10%; a 1ª leitura
  ×1,25) — com N pequeno e trabalho pela frente, ele manda renascer, sempre num intervalo natural. B e o desconto do plano medidos nas
  primeiras Fênix de verdade.
