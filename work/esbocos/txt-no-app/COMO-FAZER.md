# ESBOÇO 21/12 — o .txt abre DENTRO do app (pedido obra-1221-013713-354). Esperando o dono ("implementar").
Proposta do dono, no chat do app: "quando o arquivo é .txt que vocês enviam aqui, ele abre aqui dentro do app em vez de abrir num navegador externo".

- **Esboço:** `esboco_txt_no_app.jpg` (Hoje × Proposta, celular do dono simulado, app escuro, letra 1×). As fotos soltas estão em `fotos/`.
- **Montável:** `mudanca.patch`, sobre o laboratório `app/atualiza-ao-vivo` em 7ca477e0f (v762). Para refazer as fotos: aplicar o patch, `node build.js`, `python3 work/esbocos/txt-no-app/fotos.py 7ca477e0f`.
- **Aprovados que entram:** a entrega única (chat-único, 20/12) e a linha nova na conversa (v758). O cartão do arquivo não muda.

## A causa
`chatArquivoAbre` (src/nucleo/chat-unico.js) só sabia dois jeitos de abrir: o vídeo no visualizador da foto (`zoomFoto`) e QUALQUER outro
documento com `window.open`, ou seja, no navegador de fora. Não era o tipo do conteúdo (a nuvem manda `text/plain; charset=utf-8`): o app
nunca tentava ler o texto.

## O jeito natural (regra 12)
- **Um visualizador só:** o `zoomFoto` (src/10-estoque-detalhe.js) passa a ser "o visualizador": a foto, o vídeo (`'video'`) e, agora, o texto
  (`'texto'`). O texto aparece numa folha escura (`.fgTexto`, www/style.css): a letra do app (15 px), as cores do tema (painel #161a20, letra
  #e7edf5, linha #2a3441), canto de 12 px, respiro de 16 px, a linha nova respeitada, rolando sozinha, até 720 px de largura no PC. Tocar NO
  texto é dele (rolar, marcar); tocar fora fecha, como na foto e no vídeo. O cartão já tem "›" (sai daqui, regra 16): continua certo.
- **Um lugar só para dizer o que é texto:** `CV_LE` ao lado de `CV_ARQ` (src/nucleo/conversa.js), com `cvArqExt` (a extensão, usada pelo cartão
  e pelo abrir). O texto é baixado inteiro pelo `bfBaixa` (o mesmo da imagem), com os mesmos estados do cartão ("Baixando…", "Não carregou.
  Toque de novo.").
- **Apaga o que substitui:** o parâmetro `video` (verdadeiro/falso) do `zoomFoto` vira `como`; o `zoomFoto(u, true)` sai.

## O que decidi sobre os outros textos
- **.md e .csv** também abrem dentro, como texto puro (a .md sem desenhar a marcação; a .csv sem montar tabela) — são texto simples como o .txt
  e ficam na mesma lista (12c). Se o dono quiser a .csv como tabela ou a .md desenhada, é outro esboço.
- **.html** continua indo ao aparelho: é página, não texto. PDF, Word, Excel, PowerPoint e pacote também, como hoje.

## Testado (simulador, só filtro — regra 18b)
Celular do dono simulado, escuro: Hoje o toque chama `window.open` (vai ao navegador); na Proposta não chama, a folha aparece com a letra e as
cores do app, rola até o fim, tocar no texto não fecha, tocar fora fecha e a conversa volta como estava; nenhum erro na página.
**NÃO testado:** o celular do dono (18b), um .txt de verdade vindo da nuvem (o teste usou o arquivo posto no lugar do download), PC/tablet,
o voltar do Android com a folha aberta (o mesmo da foto ampliada de hoje).
