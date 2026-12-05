# Início · sai o cartão "Vendido hoje", a Stella vira a cruz na luz (ESBOCO 30/11, ideia do dono 11:59; v4 13:02)

Esboço: `esboco_inicio_stella.jpg` (celular do dono: Hoje × Proposta, claro e escuro).
Mudança: `mudanca.patch`, base = commit em `base.txt`.

**Aprovados incluídos:** Mesa da Stella v2 (29/11 20:11: o aviso do Início vira "Stella" e abre a Mesa; o sino só conta o que
aconteceu — por isso 12 → 1) · retratos dos seis (29/11 18:39, ordem S.T.E.L.L.A) · tela sem cartão (104: o conteúdo fica nas
margens da tela) · **Consertos do Início (26/11, em pausa, `work/esboco/inicio/COMO-FAZER-INICIO.md`)** — faltaram na 1ª versão deste esboço (dono 12:20) e entraram: quadrados da mesma altura, linha de baixo alinhada, subtítulo numa linha (frases curtas, FAM_V 5), "Nenhum ainda", espaço 16, "›" iguais. O plural "vendas" (v642) não aparece: o cartão que o usava sai.

**APROVADO pelo dono 30/11 13:05.** O `mudanca.patch` vem por cima da Mesa só com a 112a (`../mesa-112a/`, 30/11 13:1x) — nada da 112b; a tela do Início ficou igual pixel a pixel.

## Versão 4 (dono 30/11 13:02: "me dá o esboço da sua sugestão") — o símbolo C ajustado: a CRUZ NA LUZ
S.T.E.L.L.A = "Señor, Tu Eres La Luz, Amén" (homenagem do dono a Jesus Cristo). Entre as 5 propostas do símbolo
(`esboco_simbolo_propostas.jpg`, `simbolos.py`) a ESBOCO recomendou a C (a E parece o símbolo comum de "IA" e não mostra quem tem
urgente), com dois ajustes: saem os seis raios curtos, e a cruz nunca muda de cor. As versões anteriores estão em work/obsoletos/esbocos/.
- Sai o cartão "Vendido hoje" (`src/89-inicio.js`, ícone `hero`, TODAS as regras `.hero` do CSS e a exceção `:not(.hero)` do
  `98-botoes-barra.js`). A Stella fica sem cartão (104), entre dois fios finos (`--line2`), toque = a Mesa.
- O símbolo (`guardInicioHtml`, `src/97w-guardiao.js`): SVG 24×24 em 56 px, traço 1,6 da família dos ícones, cor `--accent-fg`;
  o círculo da luz (r 5,8), a cruz fina dentro dele (sempre na cor da luz) e SEIS raios — um por robô, na ordem S.T.E.L.L.A
  (`STELLA` ao lado de `MESA`, `src/89-notificacoes.js`) no sentido do relógio, como um relógio de seis (dono 05/12 10:36): 1 Semp embaixo à esquerda,
  2 Titan em cima à esquerda, 3 Elia no alto, 4 Lulinet em cima à direita, 5 Laulinet embaixo à direita, 6 Argus na base
  (ângulo do raio n = ((n − 2) × 60 − 90)°, n = 0 para o Semp); a mesma ordem no escudinho do PC; o raio de quem tem urgente
  (`roboDe` da Mesa) fica `--bad`, traço 2.
- Ao lado: "Stella" em Fraunces 22 px e "N coisas para olhar · N urgentes" (ou "Tudo em ordem"); "›" à direita.

## Consertos do Início (26/11) — como no COMO-FAZER-INICIO, em código
Frases curtas na tabela FAMILIAS e `FAM_V` 5 (o aparelho recebe as frases uma vez) · `.tgrid` com `grid-auto-rows:1fr`, gap 8 · `.tl` vira grade de 4 linhas, subtítulo na 4ª, sem quebra · um bloco só para `.tl .tp` (sai o `!important` antigo e o `.tp.w`) · `['.tgrid', '.tl .tn,.tl .tp']` no `LISTAS_CABE` (a letra do grupo desce se não couber) · `#v-inicio{gap:16px}` e sai a margem da busca · `.guardCh` com `--mute`, sem opacidade · Clientes "Nenhum ainda".

## Comparador Hoje × Proposta (celular, claro e escuro) — toda diferença tem motivo
sino 12 → 1 (Mesa v2) · "Titan · 7 coisas" → bloco da Stella (Mesa v2 + esta proposta) · cartão "Vendido hoje" sai (proposta) ·
os quadrados sobem e ficam da mesma altura · frases curtas e "Nenhum ainda" (consertos de 26/11) · a Stella. Nenhuma outra.
Letra 1,0 · 1,15 · 1,3: nada sai do lugar; as linhas de baixo dos quadrados na mesma altura em cada fileira.

Testado no simulador: as duas propostas abrem sem erro, o toque na Stella abre a Mesa. Letras 1,0/1,15/1,3 medidas. NÃO testado: aparelho real, tablet, PC.
