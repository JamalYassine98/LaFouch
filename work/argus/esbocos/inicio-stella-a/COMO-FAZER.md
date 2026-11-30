# Início · sai o cartão "Vendido hoje", a Stella ganha os seis retratos (ESBOCO 30/11 12:0x, ideia do dono 11:59)

Esboço: `esboco_inicio_stella_claro.jpg` e `_escuro.jpg` (celular do dono: Hoje · A Editorial · B Capa).
Mudança: `mudanca.patch` (A) e `../inicio-stella-c/mudanca.patch` (B), base = commit em `base.txt`.

**Aprovados incluídos:** Mesa da Stella v2 (29/11 20:11: o aviso do Início vira "Stella" e abre a Mesa; o sino só conta o que
aconteceu — por isso 12 → 1) · retratos dos seis (29/11 18:39, ordem S.T.E.L.L.A) · tela sem cartão (104: o conteúdo fica nas
margens da tela) · **Consertos do Início (26/11, em pausa, `work/esboco/inicio/COMO-FAZER-INICIO.md`)** — faltaram na 1ª versão deste esboço (dono 12:20) e entraram: quadrados da mesma altura, linha de baixo alinhada, subtítulo numa linha (frases curtas, FAM_V 5), "Nenhum ainda", espaço 16, "›" iguais. O plural "vendas" (v642) não aparece: o cartão que o usava sai.

## Versão 2 (dono 30/11 12:27: "nenhuma proposta" — o número em Resultados quebra quando a venda cresce, fica "Dia e mês";
## a Stella estava feia → padrão de luxo). A primeira A e a B foram para work/obsoletos/esbocos/.
Nas duas: sai o cartão "Vendido hoje" (`src/89-inicio.js`, ícone `hero`, TODAS as regras `.hero` do CSS e a exceção
`:not(.hero)` do `98-botoes-barra.js`); a Stella fica sem cartão (104), entre dois fios finos (`--line2`), toque = a Mesa;
os seis retratos na ordem S.T.E.L.L.A (`STELLA` ao lado de `MESA`, `src/89-notificacoes.js`), anel vermelho (`--bad`) em quem
tem urgente (`roboDe` da Mesa); "Tudo em ordem" quando não há nada.
- **A · Editorial** (`inicio-stella-a`): à esquerda o rótulo da família `.lbl` "STELLA", a frase "7 coisas para olhar" em Fraunces
  20 px e, embaixo, "N urgentes" em vermelho; à direita os retratos de 32 px sobrepostos 8 px e o "›".
- **B · Capa** (`inicio-stella-c`): no centro, os seis retratos de 44 px lado a lado (8 px entre eles), "Stella" em Fraunces 24 px
  e embaixo "7 coisas para olhar · N urgentes ›"; 24 px acima e abaixo.

## Consertos do Início (26/11) — como no COMO-FAZER-INICIO, em código
Frases curtas na tabela FAMILIAS e `FAM_V` 5 (o aparelho recebe as frases uma vez) · `.tgrid` com `grid-auto-rows:1fr`, gap 8 · `.tl` vira grade de 4 linhas, subtítulo na 4ª, sem quebra · um bloco só para `.tl .tp` (sai o `!important` antigo e o `.tp.w`) · `['.tgrid', '.tl .tn,.tl .tp']` no `LISTAS_CABE` (a letra do grupo desce se não couber) · `#v-inicio{gap:16px}` e sai a margem da busca · `.guardCh` com `--mute`, sem opacidade · Clientes "Nenhum ainda".

## Comparador Hoje × Proposta (celular, claro e escuro) — toda diferença tem motivo
sino 12 → 1 (Mesa v2) · "Titan · 7 coisas" → bloco da Stella (Mesa v2 + esta proposta) · cartão "Vendido hoje" sai (proposta) ·
os quadrados sobem e ficam da mesma altura · frases curtas e "Nenhum ainda" (consertos de 26/11) · a Stella (A ou B). Nenhuma outra.
Letra 1,0 · 1,15 · 1,3: nada sai do lugar; as linhas de baixo dos quadrados na mesma altura em cada fileira.

Testado no simulador: as duas propostas abrem sem erro, o toque na Stella abre a Mesa. Letras 1,0/1,15/1,3 medidas. NÃO testado: aparelho real, tablet, PC.
