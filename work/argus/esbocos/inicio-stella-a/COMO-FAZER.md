# Início · sai o cartão "Vendido hoje", a Stella ganha os seis retratos (ESBOCO 30/11 12:0x, ideia do dono 11:59)

Esboço: `esboco_inicio_stella.jpg` (celular do dono, claro e escuro: Hoje · Proposta A · Proposta B).
Mudança: `mudanca.patch` (A) e `../inicio-stella-b/mudanca.patch` (B), base = commit em `base.txt`.

**Aprovados incluídos:** Mesa da Stella v2 (29/11 20:11: o aviso do Início vira "Stella" e abre a Mesa; o sino só conta o que
aconteceu — por isso 12 → 1) · retratos dos seis (29/11 18:39, ordem S.T.E.L.L.A) · tela sem cartão (104: o conteúdo fica nas
margens da tela). O plural "vendas" (v642) não aparece: o cartão que o usava sai.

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

## Comparador Hoje × Proposta (celular, claro e escuro) — toda diferença tem motivo
sino 12 → 1 (Mesa v2) · "Titan · 7 coisas" → bloco da Stella (Mesa v2 + esta proposta) · cartão "Vendido hoje" sai (proposta) ·
os azulejos sobem 9 px (o cartão saiu e a Stella é mais alta) · B: a frase de Resultados. Nenhuma outra.

Testado no simulador: as duas propostas abrem sem erro, o toque na Stella abre a Mesa. NÃO testado: aparelho real, tablet, PC,
as 3 letras.
