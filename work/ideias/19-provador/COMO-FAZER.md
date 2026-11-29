# 19 · Provador virtual (site) — como fazer (IDEIAS)
- Base: work/esboco/provador/CONCEITO-PROVADOR.md (dono + ESBOCO 28/11 23:16) + aprovados de 27/11 (ícone ICP, faixa das ferramentas, não redirecionar se negar a câmera).
- provador.py → provador.js (sobreposição no kit; tokens B ponte; Fraunces + Inter). Estados: lendo · provando · todas.
- Dono 28/11 23:47: recomendadas primeiro (abre só nelas) + último cartão "Provar todas (17) ›"; na lista completa as que combinam têm ● vinho; nenhuma peça escondida.
- Pendente: foto de rosto de frente SEM óculos (prompt passado ao dono, Flow).
## Parte 2 · tamanho e giro (29/11 madrugada, dono dormindo — esboço pronto, esperando o dono)
- Selo "Rosto oval · tamanho ideal ⌄" abre no lugar (⌄ = ler) o tamanho: escala Justa · Ideal · Larga (ponto vinho), frase do porquê, medidas aro · ponte · haste · frente (BR44140: 53 · 18 · 140, gravadas na haste; "frente 136 mm" ilustrativa).
- A armação vira com a cabeça: o ângulo do rosto escolhe o quadro do giro de 360° no mesmo ângulo (quadro = ângulo; frente ≈ quadro 5 no BR44140). A faixa −35°…35° só como ajuda na 1ª vez.
- Esboço: esboco-19-parte2-giro-medidas.jpg (estados 'medidas' e 'giro' no provador.py).
## Parte 3 · câmera negada + página da peça (29/11 madrugada — esboço pronto, esperando o dono)
- Negou a câmera: continua no provador; a peça girando ocupa o lugar do rosto ("‹ arraste para girar ›"), a mesma fileira, "Permitir a câmera ›". Nada de redirecionar (aprovado 27/11).
- Página da peça (real: MEDIDAS 48·21·145 já existem): abaixo delas, 2 linhas finas — "Provar no meu rosto ›" (ícone ICP aprovado; abre o provador nesta peça) e "Comparar com o meu óculos ›" (janela de baixo: onde achar os números na haste, 3 campos, resposta simples + as duas frentes desenhadas uma sobre a outra).
- Achado no esboço: o site tem `.res{display:none}` — classe nova precisa de nome próprio (usei pvres) para não herdar regra antiga.
- Arquivos: provador.py (estado 'negada'), part3.py → part3.js (injeção na página da peça). Esboço: esboco-19-parte3-negada-peca.jpg.
## Parte 3 refeita (dono 29/11 08:47–08:52) — substitui a parte 3 da madrugada (movida para work/obsoletos/)
- Sem câmera = sem provador: o cliente continua na página onde estava, com o aviso curto "Para provar no rosto, é preciso permitir a câmera." Sai a tela da peça girando sem câmera.
- Cada peça tem o seu provador: botão "Provar no rosto" (vinho, ícone ICP) na própria foto, ao lado de "Toque para ampliar"; abre o provador já nesta peça, a fileira começa por ela e segue com as que combinam.
- Comparador novo: "Guardar esta" no provador; com 2+ guardadas, "Comparar (n) ›" → as fotos do cliente lado a lado (até 4) com código · preço · medidas mm, "Ver a peça ›" e "Tirar". Fotos só no aparelho; somem ao sair.
- Sai o comparador antigo (⇆ na página da peça + "Escolha mais um modelo para comparar") e todo o código dele no mesmo passo. Sai também o "Comparar com o meu óculos" (números).
- Na peça real os elementos são .big (foto) e .big .zh ("Toque para ampliar").
- Esboço: esboco-19-parte3-peca-comparar.jpg (provador.py estados 'peca' e 'comparar'; part3b.py → part3b.js).
- Galeria do comparar (dono 29/11 08:59): tocar numa foto abre tela cheia; desliza livre entre as fotos (cada uma assenta inteira), '2 de 3' no topo, miniaturas embaixo, código·preço·medidas + 'Ver a peça ›'; '‹ Comparar' volta à grade. Esboço: esboco-19-parte3-galeria.jpg (estado 'galeria').
## Correções 29/11 09:03–09:05
- "Provador virtual ›" na foto da peça com o ícone EXATO da faixa aprovada (traço .6, cantos de câmera, óculos redondos com hastes) e na família do chip "Toque para ampliar" (mesma cor, letra e altura) — não pílula vinho.
- "Comparar (3) ›" na mesma família e linha do selo da câmera. Causa raiz: o site já tem `.chip` (borda) e `.cmpc` (coluna); todas as classes do provador que batiam com o site ganharam o prefixo `pv-` (achadas por busca no loja.html + lf-site.js). Regra para a implementação: classes novas sempre com prefixo da família.
- Voltar (dono perguntou): recomendação = manter o nome do destino em todo o site (família única, regra 13; padrão da Apple) + arrastar para baixo fecha a galeria.
- 09:09–09:12 (dono: batia na marca d'água, não parecia ação, feio para o luxo): entrada refeita — botão de largura toda logo abaixo da foto, mesma altura/curva do 'Comprar', contorno fino vinho (par provar contorno · comprar cheio), ícone aprovado + 'Provador virtual'; câmera negada = uma linha cinza centrada abaixo do botão.
## 29/11 09:21–09:30 — base = site APROVADO (dono: "comparar com o site APROVADO, não a versão antiga")
- Hoje × Proposta agora com atendente.js (proposta.js: B ponte, atendente) + aprov-peca.js (nome do Semp no título, nome de cor do Semp) na página da peça. Legendas do provador com nome · cor · preço (NOME = mapa do Semp do proposta.py), nunca o código.
- Topo do provador: sai o título "Provador" (desalinhado, sobrando); fica só "‹ <peça>". Comparar: "‹ Provador" sozinho na barra e o título "Comparar" embaixo, à esquerda (padrão das páginas do site).
- Leitura: estado 'grau' — Cor (bolinhas, nomes do Semp) e Grau (+1,00…, mesma família dos botões de grau da página da peça); a foto guardada leva cor e grau. Catálogo de teste não tem peça de leitura: usado o Céleste como exemplo de tela.
- Botão "Provador virtual" (luxo): contorno fino, mesma altura/curva do "Comprar", ícone aprovado, sem sombra/brilho; o "Comprar" continua o único cheio.
## 29/11 09:30–09:35 — leitura = página da peça com Grau (dono: "na aba onde tem grau como ficaria")
- Retirado o estado 'grau' do provador (não era o que o dono queria). Esboço da PÁGINA da peça de leitura: "Provador virtual" no mesmo lugar de todas as peças (abaixo da foto); Cor e Grau ficam como hoje; o grau escolhido vai junto para o provador/foto guardada.
- Alinhamento medido: foto, botão, Grau e Comprar em 15–375 (margem 16). Desalinhado era o estado 'grau' (folha subida sobre os selos) — saiu.
- grau-peca.js monta o Grau com a mesma marcação do site (grauSec), porque o catálogo de teste não tem peça de leitura. Esboço: esboco-19-parte3-leitura.jpg.
- 09:32 (dono recomendou): Grau logo abaixo da Cor (as duas escolhas juntas, perto da foto e do Provador virtual); sai o Grau de perto das Medidas (um lugar só). Medido: margem 16. esboco-19-parte3-leitura.jpg refeito.
- 29/11 09:40 Redesenho de luxo (dono: refazer as duas páginas, fica/sai/refaz) — Parte A inventário: luxo/inventario-A1-peca.jpg (20 itens) e luxo/inventario-A2-provador.jpg (19 itens), com achados medidos (luxo/cap.py + inv.js medem letra, raios, traço dos ícones, transições). Próximo: B (telas paradas Hoje × Proposta), C (movimento e toque).
- 29/11 09:45 Parte A aprovada. Parte B1 (página da peça parada): luxo/peca-luxo.js sobre o site aprovado; esboco-B1-peca.jpg (página inteira + comparador) e esboco-B1-peca-telas.jpg (1ª e 2ª telas em tamanho de leitura). Achado: o site só carrega Fraunces 500/600 e Inter 400–800 → a proposta usa só essas. A bolinha da cor usa a cor que o site já guarda na peça (<i> escondido no botão). Próximo: B2 (provador parado).
- 29/11 09:55 dono: (1) cor = miniatura da peça na cor (padrão do site em todas as categorias), não bolinha → feito, escolhido com traço fino embaixo igual ao grau; (2) coração esquecido longe da armação e compartilhar mal posicionado → os dois juntos ao lado do nome, centrados nele; (3) Comprar liso não é a identidade → volta o degradê (ERRO MEU: o 'Comprar liso' já tinha sido REPROVADO em 13/11 — MEMORIA linha 1996; antes de propor, conferir os reprovados). esboco-B1 v2.
- 29/11 09:59 dono: eram dúvidas, faltou estudo; letra do Comprar genérica; miniatura desalinhada; toda proposta precisa de fundamento (porquê + fonte). → ESTUDO §40 (fontes: Yu et al. 2022 J. Retailing; Teng 2021; Cartier 13px/1,5px; Madë; guia de variantes; Baymard óculos; GoodUI 95; Gestalt). B1 v3: botões e rótulos em caixa alta 13 px 0,12 em (uma medida); miniatura alinhada (causa: inset 6 px da caixa antiga → 0); comparador com porquê e fonte.
- 29/11 10:07 B1 v4 (pesquisa NN/g, Baymard, Madë — ESTUDO §41): favoritar ao lado do COMPRAR, compartilhar no fim, serviço (a confirmar), foto no rosto com legenda, respiro 48. Achado: Madë tem 'Celeste' → trocar o nome provisório.
