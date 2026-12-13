# A SUA TELA AO VIVO PARA O ARGUS E AS SESSÕES — esboço (ESBOCO, 13/12/2026 15:2x) — esperando o dono
Pedido: aprovado no conceito 13/12 14:43 ("se eu vejo a câmera ao vivo, por que você não vê nessa mesma capacidade?") e o olho que
acha o que deu errado (14:46). Quadro: 1-faixa-vendo.jpg (Hoje = v705 no simulador · Proposta = a mesma tela com a faixa).

## O que muda na tela (e por quê)
1. O senhor pede no chat ("Argus, olha a minha tela"); o pedido já é o "Pode" (a mesma regra do "vem na minha tela", 14:38).
2. O Android mostra a janela DELE ("Começar a gravar ou transmitir com LaFouch Teste?"). Não dá para tirar: o Android exige a sua
   permissão a cada vez que a gravação da tela começa (regra do sistema, MediaProjection). Ninguém vê sua tela sem esse toque.
3. Enquanto o Argus vê, a FAIXA de sempre fica verde e diz "ARGUS VENDO A SUA TELA · PARAR". Tocar nela para na hora.
   Fundamento: o mesmo lugar e o mesmo verde da mesa ligada ("tvOn", regra 17: verde = certo/ligado); nada de ícone novo.
4. A gravação para sozinha quando o senhor fecha o app, toca em PARAR, ou depois de 10 min sem o Argus pedir de novo.

## O que muda por dentro (não é tela)
- Uma peça nova no APK: LfTelaPlugin (android-extra/), ao lado do LfFoto. Grava a tela inteira em vídeo (H.264, 30 quadros/s, o
  codificador do próprio celular — leve na bateria) e guarda só os ÚLTIMOS 20 s num anel no celular.
- O que sobe à nuvem de teste: um quadro por segundo para a câmera ao vivo (o mesmo caminho das fotos da sala) e, quando o senhor
  diz "olha isso" ou o olho acha algo, os 20 s do anel em vídeo — é o vídeo que o senhor gravava à mão para o bug que pisca.
- O olho que acha o que deu errado (no PC, sem IA): compara cada quadro com o anterior. Uma mudança grande que volta em menos de
  0,3 s = "piscou"; a tela parada mais de 3 s depois de um toque = "travou"; um quadro todo preto ou branco = "apagou". Só esses
  pedaços vão à IA para olhar, com o momento exato — o resto não gasta nada.
- Por que vídeo e não fotos seguidas (o LfFoto que já existe): o LfFoto copia ~2 vezes por segundo; o bug que pisca dura 1 a 2
  quadros (30–60 ms) e passa entre duas fotos. Só o vídeo do sistema pega.

## Como fazer (jeito natural, regra 12)
- APK: LfTelaPlugin (MediaProjection + MediaCodec + anel de 20 s); patch no tools/patch-android-impressora.py (o mesmo que copia
  os plugins); permissão FOREGROUND_SERVICE_MEDIA_PROJECTION no manifesto (Android 14 exige o serviço em primeiro plano).
- App: a faixa (tvFaixa, um lugar só) ganha o estado "vendo"; o chat-unico entende o pedido pela escada (o PC devolve "olhar").
- PC: olho_tela.py em work/stella/robos/argus/motor (ao lado da câmera), lê os quadros e o vídeo e marca os momentos.
- Precisa de um APK novo (o senhor instala). Sem o APK novo, o app mostra "precisa do app novo" e nada muda.

Não testado em aparelho. Aprovar = implementar no TESTE; o APK sai quando o senhor pedir.
