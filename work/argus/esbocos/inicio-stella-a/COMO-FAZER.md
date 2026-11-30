# Início · sai o cartão "Vendido hoje", a Stella ganha os seis retratos (ESBOCO 30/11 12:0x, ideia do dono 11:59)

Esboço: `esboco_inicio_stella_claro.jpg` e `_escuro.jpg` (celular do dono: Hoje · Proposta A · Proposta B).
Mudança: `mudanca.patch` (A) e `../inicio-stella-b/mudanca.patch` (B), base = commit em `base.txt`.

**Aprovados incluídos:** Mesa da Stella v2 (29/11 20:11: o aviso do Início vira "Stella" e abre a Mesa; o sino só conta o que
aconteceu — por isso 12 → 1) · retratos dos seis (29/11 18:39, ordem S.T.E.L.L.A) · tela sem cartão (104: o conteúdo fica nas
margens da tela) · **Consertos do Início (26/11, em pausa, `work/esboco/inicio/COMO-FAZER-INICIO.md`)** — faltaram na 1ª versão deste esboço (dono 12:20) e entraram: quadrados da mesma altura, linha de baixo alinhada, subtítulo numa linha (frases curtas, FAM_V 5), "Nenhum ainda", espaço 16, "›" iguais. O plural "vendas" (v642) não aparece: o cartão que o usava sai.

## A — o que muda
1. Sai o cartão "Vendido hoje · N vendas · G$ …" do Início (`src/89-inicio.js`), com o ícone `hero` e TODAS as regras `.hero` do
   CSS (12d); a exceção `:not(.hero)` do `98-botoes-barra.js` sai junto. O Dashboard de hoje continua em Resultados › Dashboard.
2. A linha da Stella (`guardInicioHtml`, `src/97w-guardiao.js`) vira um bloco de três linhas, sem cartão (104):
   os seis retratos de 40 px sobrepostos 8 px, na ordem S.T.E.L.L.A (Semp, Titan, Elia, Lulinet, Laulinet, Argus), quem tem
   urgente com o anel vermelho (`--bad`, o mesmo da Mesa) · "›" à direita, no centro dos retratos · "Stella" · embaixo
   "N coisas para olhar · N urgentes" (urgentes em vermelho) ou "Tudo em ordem". Toque = a Mesa (`view mesa`).
3. A ordem S.T.E.L.L.A mora num lugar só (`STELLA`, ao lado de `MESA` em `src/89-notificacoes.js`); quem tem urgente vem de
   `roboDe` da Mesa (uma regra para os seis). Espaços 8/16 (L3); "›" alinhado pelo centro (L2).

## B — igual à A, mais
4. Embaixo de "Resultados", no lugar de "Dia, mês e histórico": "Hoje · G$ 360.000" (o vendido de hoje, ao vivo) —
   `grpFraseViva(g)` em `src/95-barra-grupos.js`, ao lado de `grpAviso`: vale para qualquer grupo que tenha o Dashboard.

## Consertos do Início (26/11) — como no COMO-FAZER-INICIO, em código
Frases curtas na tabela FAMILIAS e `FAM_V` 5 (o aparelho recebe as frases uma vez) · `.tgrid` com `grid-auto-rows:1fr`, gap 8 · `.tl` vira grade de 4 linhas, subtítulo na 4ª, sem quebra · um bloco só para `.tl .tp` (sai o `!important` antigo e o `.tp.w`) · `['.tgrid', '.tl .tn,.tl .tp']` no `LISTAS_CABE` (a letra do grupo desce se não couber) · `#v-inicio{gap:16px}` e sai a margem da busca · `.guardCh` com `--mute`, sem opacidade · Clientes "Nenhum ainda".

## Comparador Hoje × Proposta (celular, claro e escuro) — toda diferença tem motivo
sino 12 → 1 (Mesa v2) · "Titan · 7 coisas" → bloco da Stella (Mesa v2 + esta proposta) · cartão "Vendido hoje" sai (proposta) ·
os quadrados sobem e ficam da mesma altura · frases curtas e "Nenhum ainda" (consertos de 26/11) · B: a frase de Resultados. Nenhuma outra.
Letra 1,0 · 1,15 · 1,3: nada sai do lugar; as linhas de baixo dos quadrados na mesma altura em cada fileira.

Testado no simulador: as duas propostas abrem sem erro, o toque na Stella abre a Mesa. Letras 1,0/1,15/1,3 medidas. NÃO testado: aparelho real, tablet, PC.
