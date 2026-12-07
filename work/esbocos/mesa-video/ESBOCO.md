# MESA · VÍDEO DE VERDADE (ESBOCO 06/12 21:1x — dono 21:07 "quero opção 2"; 21:10: "o mesmo sistema de vídeo para todos os olhos do
# Argus no escritório dele e a tela de todas as sessões, assim fica tudo uma coisa só")
Hoje a câmera é FOTO (≤ 1 por segundo + o app busca a cada 2 s) → "atualiza como slides". Vira VÍDEO ao vivo, como uma chamada.

## Prova de conceito (feita aqui, poc.py): o caminho funciona
O Chrome do aparelho FILMA a própria aba (CDP Page.startScreencast: ~44 quadros/s prontos) → um transmissor desenha num canvas →
canvas.captureStream() → WebRTC → o outro lado recebe num <video>: conectou, 12 quadros/s nos primeiros 4 s, com imagem
(poc_recebido.png). Falta subir a nitidez (o WebRTC começa baixo e sobe; dá para pedir "detalhe" e uma taxa mínima).

## Achado que decide o desenho
As sessões do Claude rodam na nuvem da Anthropic e NÃO alcançam o celular por vídeo direto (UDP bloqueado — testado: STUN não responde).
O PC do dono alcança (mesma casa/rede). Então: TODOS OS APARELHOS MORAM NO PC — o do Argus e o de cada sessão. A sessão continua
mandando as ordens dela pela mesa (como já faz) e o aparelho dela, no PC, obedece; o vídeo sai do PC direto para o celular.

## UM SISTEMA SÓ (regra 12c): o "Transmissor" do PC
- Um módulo só no PC (work/stella/central/video.py): para cada aparelho aberto (Argus na mesa, os 8 olhos do Argus na conferência,
  cada sessão), filma a aba e transmite. Só transmite para quem está OLHANDO (a Reunião ou a visita aberta no celular) — sem ninguém
  olhando, nada sai (não pesa no PC nem nos outros robôs).
- A apresentação (oferta/resposta WebRTC) passa pela nuvem de teste: salas/{código}/video/{quem} — NUVEM (regra: só o dono e a equipe
  da sala; vence com a sala). O vídeo em si não passa pela nuvem (não gasta a cota).
- No app (APP): a câmera e a visita mostram o <video> quando ele chega; sem vídeo (rede ruim), a FOTO de hoje continua de reserva.
  Nenhuma tela nova: o desenho aprovado (câmera, visita, ponteiro, balão) é o mesmo — muda só que anda ao vivo.
- O ponteiro continua por cima (vem junto pela mesma sala).

## Em partes (cada uma com prova e teste no celular do dono)
V1 PC: o Transmissor + o aparelho do Argus em vídeo (NUVEM: a regra da apresentação; APP: o <video> na câmera e na visita).
V2 os 8 olhos do Argus no escritório dele (o mesmo Transmissor).
V3 os aparelhos das sessões no PC (as ordens delas pela mesa; o vídeo pelo Transmissor) — some o aparelho na nuvem.
Rede do celular (4G) que bloqueia o caminho direto: precisa de uma "ponte" (TURN). Há opções grátis com conta do dono — só se precisar
e com o ok dele (regras 22/23); em casa, no Wi-Fi, não precisa.

## V1 MONTÁVEL (ESBOCO 06/12 21:5x) — prova provas/prova_video.py 11/11 no simulador (o vídeo mostra a troca de tela em 0,13 s)
- PC (FEITO, work/stella — o PC pega sozinho, sem religar): central/video.py (o Transmissor) ligado no aparelho do Argus
  (robos/argus/maos/aparelho.py); a apresentação pela sala com o crachá dele (SinalSala).
- APP: video-app.patch sobre app/atualiza-ao-vivo (a8a2c2cc5): src/nucleo/video.js (VS: uma conexão por quem tem câmera, só com a
  Reunião ou a visita aberta; avisa o PC ao sair) + reuImagem (vídeo → foto → olho, um lugar só, na grade e na visita) + a ronda chama
  vsGarante/vsFecha + CSS .saTela video = o mesmo quadro da foto. Nenhuma tela nova.
- NUVEM: video-regras.patch (firestore.teste.rules: videoPede só o celular dono da sala; videoResp só o crachá de QUEM; get dos dois)
  + a faxina da sala leva videoPede/videoResp junto.
Teste final: no celular do dono, com a mesa aberta (regra 18b): a câmera e a visita do Argus andando ao vivo.
