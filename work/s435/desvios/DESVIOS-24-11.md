# Desvios da reclamação do dono (24/11 02:28) — conferidos no app PUBLICADO v641 · ESBOCO, 29/11/2026

Pedido do dono (29/11 14:18): conferir o app real, listar cada desvio com imagem Aprovado × Publicado e a causa (regra 12), pedir uma prova nova ao Argus para cada um e mandar à APP na Fila, **para entrar depois da Fase 3**.

**Base:** www/ do main (v641), simulador de celular 407×832 (o tamanho do Xiaomi 13T do dono), escuro, dados de teste, nuvem ligada. Aprovados: índice de `work/s435/implementar/PLANO-IMPLEMENTAR-APP-23-11.md`, mais o "sim, saem" do dono às 24/11 02:28 (as frases embaixo do título).
**Imagens:** `D01_…jpg` a `D08_…jpg` nesta pasta. Fotos soltas: `pub_<tela>_esc.png`. Conferência pelo DOM: `checa_v641.json`. Teste do voltar: `voltar641/` (v1.log e v2.log).
**NÃO testado em aparelho real:** nada aqui rodou no celular. A lista de erros de 24/11 (`work/s435/lista-erros/PARTE-1…5.md`) continua valendo. Este arquivo confere de novo cada item dela no v641 e junta os da reclamação.

## Ordem para a APP (depois da Fase 3)
Uma família por vez, com foto antes de publicar e o "OK ESBOCO":
D00 (já, junto com a v642) → D04 janelas → D01 voltar/"‹ Início" → D02 frases → D03 "+" redondo → D05 Regras → D06 Cópias e nuvem → D08 quebras e plural → D09 o resto.
D06 (só a janela do backup) e D07 (Pendências) precisam primeiro de esboço da ESBOCO (regra 5), porque nenhum esboço aprovado desenha essas telas.

---

## D00 · URGENTE — o celular não recebe a v641 (é por isso que o "voltar não funciona" no aparelho)
- **O que acontece:** o `www/app.js` publicado diz `APP_BUILD = 640` e `APP_NOME = '5.59.0'`, mas o `www/sw.js` e o `www/version.json` dizem 641 / 5.60.0.
  - `node build.js --check` no main responde: "www/app.js desatualizado".
  - Ajustes › Atualização mostra "5.59.0 (640)" no v641.
- **Efeito no APK:** a atualização automática lê `version.json` (v641) e baixa o `app.js`. Ela confere se o arquivo traz `var APP_BUILD = 641;`, não acha, e recusa o arquivo como "arquivo incompleto" (app.js, perto da linha 28545). Nunca instala. O celular do dono fica na 640 ou antes, sem o conserto do voltar da v641.
- **Causa (12a):** o número da versão foi subido no sw.js e no version.json DEPOIS do `node build.js`, e o app.js não foi montado de novo. O selo do Argus não roda o `build.js --check`, por isso a publicação passou.
- **Jeito natural (12b–d):** o número mora num lugar só. O `build.js` grava o número no sw.js, no app.js e no version.json no mesmo passo, e ninguém sobe número à mão. A regra 21 passa a dizer "subir o número = rodar o build".
  - A v642 (Fase 2) troca o sistema de atualização, mas tem de sair montada certa. O main de hoje continua quebrado até lá.
- **Prova no Argus (12e) — FEITA 29/11 (`work/argus/setor_app/versao.py`, prova `parte9b_versao.py` 5/5):** `setor_app/porta.py` (rápida e completa) roda `node build.js --check` e confere que APP_BUILD do app.js = v do sw.js = v do version.json = build do docs/novidades.json. Se um dos quatro for diferente, não há selo.
- **É conserto por dentro (6b):** nenhuma tela muda. Vai à APP agora, por recado, para entrar na v642.

## D01 · Voltar e "‹ Início" — imagem D01_voltar_sem_inicio.jpg
- **Voltar no v641 (simulador):** a seta "‹", o voltar do navegador e o do Android (simulado) deram a mesma tela nos 21 caminhos testados (Peças, Dinheiro, Ajustes, Preços › Regras/Ofertas, Site › Pedidos, Resultados, Clientes, Marketing, Atacado). Janela aberta fecha antes de voltar.
  - A reclamação de 24/11 02:28 foi feita na v640, antes do conserto. No APK, o conserto não chegou por causa do D00.
- **Desvio que fica:** Preços, Clientes, Atacado e Pendências abrem do Início **sem "‹ Início"** (aprovado 54: "‹ INÍCIO"). É o item 2a da lista de 24/11.
- **Causa:** `src/99c-navegacao-s435.js` `nvDesenha()` só desenha o "‹" quando `S.nvP.length >= 2`. O Início não entra na pilha, então uma tela aberta do Início tem pilha de 1 e fica sem voltar visível.
- **Jeito natural:** o Início é a raiz da pilha, e toda tela que não é aba mostra "‹ <de onde veio>" pela mesma função.
- **Prova nova:** `voltar.py` e `voltar2.py` viram prova do Argus.
  - Toda tela fora das 5 abas tem "‹ <origem>".
  - Os 3 jeitos de voltar dão a mesma tela em todos os caminhos do explorador.
  - Nenhuma janela fica aberta depois do voltar.
  - Roda também no Android emulado.

## D02 · Frase explicativa embaixo do título (83; o dono disse "sim, saem" em 24/11 02:28) — imagem D02
- **Ficam no v641:**
  - Pendências: "O que precisa de você agora."
  - Regras: "O que cada preço precisa cobrir"
  - Clientes: "Quem compra na loja e no atacado."
  - Atacado: "Lojistas, lotes e pedidos em quantidade."
  - Catálogo: "Escolha a peça e venda."
  - Fornecedores: "Compras e lotes, de cada distribuidora"
  - Reservas: "Caixa, contas e reserva", mais o parágrafo "De G$… na carteira…"
  - Índices de grupo: Peças, Site, Resultados.
- **Fornecedores:** a frase SOBRE o título (print do dono, v640) não aparece no v641 simulado, nem com letra 1,3×. Fica a prova.
- **Causa:** cada tela escreve o próprio topo à mão, com `<div class="crumb">texto fixo</div>`. São 15 arquivos: 89-notificacoes, 96-clientes, 98z-atacado-tela, 11-estoque-lista, 97z3-precos, 99c (índices), 92-despesas, 95-caixa, 97-cambio-aba, 97-hist-busca, 97z5-compras, 95-pedidos, 98z-s374, 97y, 97z4. Não existe uma função única do topo.
- **Jeito natural:** uma função só para o topo (título + "‹ origem" + ação "+" ou ícone). Ela não aceita frase fixa, só um resumo de DADOS (ex.: "16 referências · US$ 113 a custo"). Os 15 topos escritos à mão saem.
- **Prova nova:** nenhuma frase de `work/s435/varredura/TEXTOS-EXPLICATIVOS.md` aparece em nenhum lugar do explorador. Nenhum texto fica em cima de outro no topo (caixas que se cruzam) nas 3 letras e nos aparelhos da faixa.

## D03 · Adicionar = "+" redondo ao lado do título (regra 15, aprovado 86 v2) — imagem D03
- **Desvio:** Despesas "+ Nova" (pílula), Caixa "+ Novo objetivo" (botão largo dentro do cartão), Atacado "+ Novo acesso" (pílula).
- **Causa:** cada tela desenha o próprio botão de adicionar. Os que já estão certos (Inventário, Fornecedores, Clientes) usam outro caminho.
- **Jeito natural:** é a ação "+" da função do topo do D02 (uma só). O título de seção (Objetivos da loja) usa a mesma peça. Os botões de texto "+ …" saem.
- **Prova nova:** nenhum botão cujo texto começa com "+" seguido de palavra em tela ou janela (fica só a linha "+ Nova cor ›" do 88, que é linha, não botão). Todo "+" de adicionar é redondo, 44 px, ao lado do título.

## D04 · Janelas: Adicionar e Chegou mercadoria na família velha (regra 15, aprovados 44a e 88) — imagem D04
- **Desvio 1:** Adicionar abre como caixa no TOPO, sem a alça. É a `.modal` velha (`#addModal`, src/11 e src/12).
- **Desvio 2:** Chegou mercadoria abre uma 2ª janela por cima, com o botão "Fechar", a frase "Duas opções." (src/87-nota-compra.js:46) e "Preencher à mão" repetido.
- **Aprovado:** janela de baixo com alça. Chegou mercadoria troca o conteúdo da mesma janela (etapa "‹ Adicionar"), sem "Fechar", sem frase e sem repetir.
- **Causa:** o Adicionar e o Chegou mercadoria ficaram na família `.modal`, e as outras janelas já usam a de baixo.
- **Jeito natural:** os dois entram na janela de baixo única, e a `.modal` sai se mais ninguém usar.
- **Prova nova:** toda janela aberta pelo explorador é a de baixo, com alça, sem "Fechar" nem "×", e nunca há duas janelas abertas ao mesmo tempo. O `toques.py` já tem a regra; falta cobrir o Adicionar e as etapas dele.

## D05 · Preços › Regras fora do 62 — imagem D05
- **Desvio:**
  - "IVA · 10%", "Colchão · 13,0%" e "Cotação nos preços · G$ 6.800" levam o valor no título. No 62 o valor fica à direita da linha.
  - Só "Contas do mês" tem ícone; no 62 toda linha tem o seu.
  - Aberta, "Taxas da maquininha" tem a frase de ajuda embaixo (sai, 83).
  - Nesta foto os campos já são linha fina (82). A "caixa com arco" e o "∧" desalinhado do print do dono (v640) não aparecem no v641; ficam na prova.
- **Causa:** `src/97z3-precos.js` `regrasHtml()` mistura duas famílias de linha: `tiLinha` (ícone, título, resumo, valor, ›) só na 1ª linha, e `dFold` (src/89-dash-abas.js), que não tem lugar para ícone nem para valor. Por isso o valor foi colado no título.
- **Jeito natural:** uma linha só (ícone · título · resumo · valor · ⌄ ou ›) para as duas, com o `dFold` ganhando ícone e valor, ou virando a mesma peça. Os títulos voltam a ser só o nome.
- **Prova nova:**
  - Toda linha de uma mesma lista tem as mesmas peças (ícone, valor à direita).
  - Nenhum título de linha termina em "· <número>".
  - O "⌄"/"∧" fica centrado na linha (L2).

## D06 · Ajustes › Cópias e nuvem e a janela "Arquivo de backup" — imagem D06
- **Desvios (itens 4a–4f da lista de 24/11, todos ainda no v641):**
  - ~~Instagram sem "⌄"~~ — CORRIGIDO 29/11: não é desvio. O dono decidiu em 25/11 08:13 e 09:55 que fica assim (linha só de estado; ele ainda não tem Instagram).
  - Aberta: título grande serifado "Ainda sem cópia" + "sem cópia ainda". Repete a linha (src/98z-pc-s244.js:52 e :64).
  - As linhas de dentro começam na margem; nas outras dobras, no eixo do texto (L1).
  - "30/10/2026, 16:30" → "30/10 · 16:30" (regra 17).
  - Segurança aberta: o parágrafo longo sai (83).
  - Atualização: "Versão 5.59.0 (640)" com 3 tamanhos de letra → um tamanho (e o número errado é o D00).
- **Janela "Arquivo de backup":**
  - "Voltar no tempo" centrado com o "›" solto embaixo. Repete a linha que já existe na dobra.
  - "Exportar" e "Importar" em dois botões grandes.
- **Causa:**
  - `src/97z-voltar-tempo.js:185` ENXERTA o "Voltar no tempo" dentro do `backupHtml()` com `h.replace('<section class="card col">', …)`. É remendo de texto, regra 12d.
  - O `backupHtml()` é o bloco velho de cartão (Backup / Exportar / Importar), aberto dentro de `nvxJanela`.
- **Jeito natural:** o enxerto sai, porque "Voltar no tempo" já é linha da dobra. A janela fica só com o backup, em linhas da família.
- **Precisa de esboço antes (regra 5):** nenhum esboço aprovado desenha esta janela. A ESBOCO faz o esboço, e ele vai ao dono.
- **Prova nova:**
  - Nenhum texto de linha aparece duas vezes na mesma tela + janela.
  - Nenhum `.replace(` sobre HTML de outra família no src/ (a trava dos remendos).
  - Data sem ano no ano corrente.
  - Uma letra por linha.

## D07 · Pendências — imagem D07 (só Publicado: não há esboço aprovado desta tela)
- **Desvios:**
  - "Ver margem" em 2 linhas (L4).
  - O texto encosta na barra colorida da esquerda (L1: falta o espaço).
  - "Caixa de hoje não bate" e "Fechar o dia?" com a mesma frase "Sem vendas há mais de 1 hora" (o mesmo assunto duas vezes).
  - Textos longos ("O dólar está 2,4% acima da menor cotação de 14 dias. Dólar da loja: G$ 6.600.").
  - "12 produto(s)".
  - O histórico em letra serifada de título.
- **Causa:** `src/89-notificacoes.js` monta cada aviso com botão de texto livre e frase própria. Não usa a linha da família nem a função de caber (L4). Dois avisos nascem da mesma conta (sem vendas há 1 h) sem se juntar.
- **Precisa de esboço antes:** a ESBOCO faz o esboço (linhas da família, "›" no lugar do botão de texto, um aviso por assunto). Junta-se depois com a ideia STELLA de 28/11 22:43, que muda o mesmo aviso.
- **Prova nova:**
  - Nenhum botão com o texto em 2 linhas, em nenhuma tela (L4 nos botões).
  - Nenhum texto a menos de 8 px de uma barra ou borda vizinha.
  - Dois avisos com a mesma frase na mesma tela = falha.

## D08 · Linhas que quebram e plural "(s)" — imagem D08
- **Desvios:**
  - Histórico: "3 vendas · 1 despesa · lucro G$ 82.153" vai a 2 linhas, e as linhas do dia ficam com alturas diferentes (17a).
  - Início: legenda dentro dos quadros (1a: no último aprovado, 149n, os quadros têm só ícone e nome, com a mesma altura).
  - Plural: Início "3 venda(s)", Despesas "5 conta(s)" e "1 registrado(s)", Pendências "12 produto(s)".
- **Causa:**
  - Cada texto calcula o próprio plural com "(s)".
  - Não há uma função única de caber (L4) para as linhas.
  - A função `nPl` da v642 (1b) só cobre "vendas".
- **Jeito natural:** uma função de plural para todo o app (a `nPl` vale para todas as palavras) e uma função de caber por grupo (a letra do grupo diminui).
- **Prova nova:**
  - Nenhum "(s)" no texto do explorador.
  - Nenhuma linha de lista ou botão com texto quebrado nas 3 letras.

## D09 · O resto da lista de 24/11, conferido de novo no v641
- **Ainda lá:**
  - 9a Compras com vagas de nome igual ("Armações · Feminino · Metal" 3×). Causa primeiro: lógica ou falta o que diferencia.
  - 8a Inventário sem "Parados e sobrando ›" e "N preços para corrigir".
  - 12a Reservas "G$ 0" e Câmbio "Faltam US$ 2.708" na letra serifada.
  - 13b Reservas: "Faltam G$ 18.739.908" ao lado de "G$ 5.599.905 na carteira, G$ 5.599.905 já têm dono". A conta não fecha à primeira vista.
  - 16a Catálogo: "470 peças" e "· Varejo · G$" em tamanhos diferentes.
  - 20b Site: Resumo e Vitrine com o mesmo ícone.
  - 21b Atacado: o estado sem nuvem é só um texto.
- **Não conferidos de novo hoje** (valem como em 24/11, a APP confere na foto): 7a/7b ficha da peça · 15a peça aberta no Catálogo · 22a texto de Ofertas · 24a/24b · 25a/25b.
- **Prova:** cada um entra na prova da família dele (D02, D03, D08), mais uma prova de "número grande = uma letra só" (regra 17).
