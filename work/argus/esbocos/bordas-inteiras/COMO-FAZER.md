# Bordas inteiras (aprovado pelo dono 30/11 07:30 — "prefiro A, na sua proposta")
Regra: nenhuma borda, contorno (outline) ou anel (box-shadow 0 0 0 Npx) com número quebrado.
- 1,5 / 1,6 px → **1 px** (22 bordas + o contorno do cartão do Inventário em duo + o anel 0 0 0 1.5px da linha 747).
- Rodinhas de carregando `.nvSp` (2,4 px) e `.impSp` (2,5 px) → **2 px**.
Por quê: nenhuma tela desenha meio ponto — 1,5 px saía 1 px no PC e 1,33 px (4 pontos) no celular; cada tela mostrava diferente.
Como fazer (jeito natural, um lugar só): só www/style.css, trocar os valores (mudanca.patch nesta pasta, base = base.txt). Nada mais muda.
Comparador Hoje × Proposta no simulador: 25 telas × claro/escuro = 0 diferenças (o PC já arredondava para 1 px). No celular as linhas
ficam 1 ponto mais finas (4 → 3 pontos), iguais às outras 310 bordas de 1 px do app. Dashboard não abriu nos dois (passo do retrato
"Vendido hoje · # vendas" — o mesmo problema que a APP já conhece, não é deste esboço).
Trava no Argus (ESBOCO faz): prova "borda com meio pixel" — qualquer border/outline/anel com valor quebrado no CSS = FALHA.
Esboço visual: esboco-borda-chk-claro.png / -escuro.png (pasta borda-chk) — opção A escolhida.
