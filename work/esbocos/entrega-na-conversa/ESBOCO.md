# ESBOÇO — a entrega única na conversa (dono 20/12) — esboço pronto, esperando o dono
O dono: "o sistema consegue me enviar vídeo de animações e todas as coisas [que] você consegue preparar aqui?" · "por que não fazemos uma lista
de tudo que você consegue fazer?" (work/esbocos/stella-fala/PODERES.md) · "sim" ao esboço do caminho único de entrega.
A lista mostrou: a cabeça já FAZ o vídeo, o PDF, a planilha, a página; a conversa é que só carrega texto e foto. Em vez de um poder por tipo,
UM caminho de entrega para qualquer arquivo — a imagem de hoje vira um caso dele.

## A tela — `1-a-entrega-unica.jpg` (9 quadros; montável: `base.txt` + `mudanca.patch` + `fotos.py`, na cópia do app de verdade, v756)
HOJE (só texto: "ele ficou no PC") · o VÍDEO no balão (um cartão: ▶, o nome, "Vídeo · 0:08 · 2,1 MB", ›) · tocar: o vídeo toca onde a foto amplia ·
o PDF · a planilha · o texto longo (o resumo no balão, a resposta inteira no arquivo) · baixando · não carregou · a imagem (igual a hoje).
- O cartão é da MESMA família do cartão da aula (a mesma peça dentro do balão); "›" = sai daqui (regra 16); o que o arquivo é vai escrito
  ("Vídeo", "PDF", "Excel", "Texto", "Página"), o nome sem a extensão.
- A imagem baixa sozinha (como hoje); o vídeo e os documentos só quando o dono toca (podem ser grandes).

## Como fazer (o jeito natural; regra 12)
- **A cabeça:** UMA marca, `ARQUIVO{<caminho>}` (qualquer arquivo dentro da pasta dela; uma por resposta) — no lugar da `IMAGEM{…}`. A resposta
  que não cabe no balão vai inteira num arquivo de texto, com o resumo na fala. Vale para todos (a regra geral da conversa).
- **O PC:** `arquivo_da_fala` no lugar de `imagem_da_fala`: a imagem → JPEG até 1.600 px (como hoje) · o vídeo → MP4 que o celular toca, até 720p
  (o ffmpeg que a ponte já usa), com a duração · os documentos da lista (pdf, docx, xlsx, csv, pptx, txt, md, html, zip) → como estão. Fora da
  lista, grande demais ou fora da pasta → "não consegui mandar o arquivo" (nunca um programa: apk, exe, bat).
- **A nuvem (teste):** a regra do que a ponte pode subir passa de "só JPEG" para os tipos da lista, cada um com o seu tamanho máximo — só criar,
  nunca trocar nem apagar, com o crachá do Argus (como hoje).
- **A resposta:** `arquivo: {cam, tipo, nome, tam, seg}` no lugar de `foto`.
- **O app:** `m.arquivo` no lugar de `m.fotoNuvem` (as imagens já guardadas passam ao formato novo uma vez, ao abrir); `cvArq` (o balão conforme o
  tipo), `chatArquivoDe/Baixa/Abre`, e a foto ampliada (`zoomFoto`) passa a tocar vídeo.
- **SAI no mesmo passo:** `IMAGEM{…}`, `imagem_da_fala`, o campo `foto`, `m.fotoNuvem`, `chatFotoDe`, `cvFoto`, `CHAT_FOTOS`.

## O que o dono decide
a) Os tamanhos máximos: proponho vídeo até 25 MB e documento até 20 MB.
b) Uma entrega por resposta (como a imagem hoje), ou várias?

## Não conferido (dito antes)
- No APK do celular, abrir um documento baixado: usei o link de baixar comum; pode ser que no aplicativo ele precise do "compartilhar" que o
  app já tem. Só o teste no celular diz.
- O MP4 tocando no celular (a foto do esboço usa outro formato, porque o navegador de fotografar não toca MP4).
- O esboço NÃO passou pelo comparador Hoje × Proposta (regra 11); as fotos foram olhadas uma a uma por mim (um defeito achado e consertado:
  o cartão "não carregou" estourava o balão).
- Quanto do armazenamento grátis do projeto de teste ainda sobra.
