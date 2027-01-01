# ARGUS — Agente de Revisão e Garantia Unificada de Sistemas (aprovado 24/11/2026 15:30)
Porteiro do site e do app: um motor só, dois setores. Plano: PLANO-ARGUS.md · estudo: ESTUDO-ARGUS.md.

## Parte 0 · chão firme (24/11, feita)
- motor/aparelhos.py — faixa de aparelhos por lógica (320 → 2560) + o celular do dono (aparelho_dono.json) como mais um; modos de cada setor.
- motor/loja.py — loja de teste do Argus (dados/loja_normal.json), no mesmo formato em que o app guarda; cenários normal, vazio, cheio, nomes_longos; relógio parado em 24/11/2026 15:00.
- motor/abrir.py — a porta do app (passa por work/kit/sim.py), com a loja entrando pelo armazenamento do app. A porta do site entra na Parte 7.
- provas/parte0_chao.py — relógio, loja, cenários, "mesma tela 2× = igual" (3 telas × 3 aparelhos × 2 temas) e a autoprova (1 ponto colocado tem de ser visto). Resultado 24/11: 23 de 23 ok.

## Parte 1 · o retrato (24/11, feita)
- motor/esboco.py — o esboço é uma mudança no src/ (patch) aplicada numa CÓPIA do app em /tmp e montada com o build.js: feito com as peças de família, como a OBRA vai fazer; o src/ real nunca muda. Guardado em esbocos/<id>/ (mudanca.patch + base.txt).
- motor/retrato.py — grava o retrato: as peças que aparecem (texto, caixa, letra, cor, fundo, borda, desenho do ícone) nos dois temas, título e tela, cenário, relógio, caminho e as LIGAÇÕES (cada botão tocado de verdade: sai para…, abre ali, janela de baixo, nada; botão de perigo não é tocado). valida(): aprovada só com a linha na lista viva; substitui(): a anterior vai para work/obsoletos/argus-retratos.
  · ORIGEM (dono 30/11 11:38): quem monta a cópia carimba de qual commit (e esboço) ela nasceu — `esboco.carimba`, chamado por `esboco._monta` (app) e `lfsite.monta` (site), no arquivo servido `argus_origem.json`; cada foto do Retrato guarda `temas.<modo>.origem`, lida da própria página fotografada (`js/origem.js`); sem carimbo = None. Nenhum lote grava origem (os antigos `site_commit` e `commit` saíram). Prova `provas/parte11c_origem.py` 7/7.
- provas/parte1_retrato.py — 15 de 15 (roda numa pasta de teste em /tmp, não suja os retratos de verdade): 3 telas gravadas e regravadas iguais (peças e ligações), esboço demo-iva na cópia ("IVA" e "10%" à direita) sem mexer no app real, proteção (pendente / inválida / aprovada) e a troca para obsoletos.

## Parte 2 · o comparador (24/11, feita)
- motor/compara.py — app × retrato, peça por peça, pelo que aparece: posição e tamanho ±1 px; cor, fundo, borda, raio, letra iguais; ícone com o mesmo desenho e traço. Ruído (abre o app 2×): vira "não conferido", nunca some. Deslocamento em cascata vira UMA diferença.
- provas/parte2_compara.py — 19 de 19: app × a próprio retrato = igual (3 telas × 2 temas), autoprova com 10 estragos (todos vistos), cascata, ruído e o esboço demo-iva × app de hoje mostrando o que falta implementar.
- Saíram para work/obsoletos/titan-trocado-pelo-argus-parte2-24-11/: titan/compara.py, fichas/, indice.py, lado.py, triagem.py, molde_de_esboco.py, titan.py, moldes/, gabarito/, novo/.

## Parte 3 · toques (24/11, feita)
- motor/toques.py — as ligações do app × as do retrato (botão reconhecido pelo nome que aparece e pela ordem, nunca pelo nome do código) e as regras de toque: › sai e o voltar volta ao mesmo ponto · ⌄ abre ali, fecha no 2º toque, toques rápidos não deixam pela metade · janela de baixo sem "×"/"Fechar", fecha com Esc, tocando fora e arrastando, e pergunta "Sair sem salvar?".
- provas/parte3_toques.py — os toques com estragos colocados (o botão quebrado é reconhecido pelo nome que aparece, nunca pelo nome do código). Quem anda pelo app inteiro, e diz o código que ninguém roda, é o mapa (setor_app/mapa_do_app.py, 01/01).
- Saíram para work/obsoletos/titan-trocado-pelo-argus-parte3-24-11/: o explorador do Titan, datas.sh.

## Parte 4 · o medidor de família (24/11, feita)
- motor/familia.py — UM medidor com as regras 13–17: L1 eixo do bloco, L2 ícone no centro da linha, L3 espaços 8/16/24/32/48 entre blocos, L4 texto de uma linha não quebra nem corta, toque ≥ 44 px, "+" redondo, números (G$ 25.000 · US$ 3,79 · 18/11), cores da paleta oficial (lida do próprio CSS), ícones com um traço, movimento (uma curva e um tempo; nada se mexe com "reduzir movimento"), mesmo verbo, tela vazia = ícone + frase + explicação; e a família inteira em todas as telas (mesma função = mesma aparência).
- provas/parte4_familia.py — 15 de 15: autoprova com 14 defeitos colocados (cada um aparece como achado novo) + o medidor nos 40 primeiros lugares do explorador, nos dois temas e com "reduzir movimento". Achados do app em provas/parte4_achados_do_app_24-11.json (a conferir com os retratos na Parte 6: onde o dono aprovou diferente da regra, vale o aprovado e o Argus mostra o conflito).
- Saíram para work/obsoletos/titan-trocado-pelo-argus-parte4-24-11/: titan/familia.py, medir.py, prova_medidor.py, roteiro.py, relatorio/. Os medidores do kit (mede.js e outros) ficam até a Parte 7 (o Argus atual do site ainda usa).

## Parte 5 · setor App, a porta do app (24/11, feita)
- setor_app/modos.py — claro E escuro · as 3 letras do app (1×, 1,15×, 1,3×; no simulador o texto cresce na mesma proporção, a letra de verdade é no emulador) · biometria (tecla da digital) e PIN (cenários 'bloqueio' e 'biometria' na loja de teste).
- setor_app/porta.py — `rapida` (a cada passo) e `completa` (antes de publicar, só ela dá selo): autoprova · tests/run.py · retratos válidos · comparador · toques · medidor nos modos (5 aparelhos × 2 temas × 3 letras; o que é igual ao aprovado vira "regra × aprovado, o dono decide") · tempo com a loja cheia · mapa (lugar sem retrato) · erros do passeio · código morto · segurança (provas da NUVEM) · selo.
- motor/tempo.py (abrir ≤ 3 s, toque ≤ 500 ms), motor/selo.py (selo só para o mesmo commit; o publicar confere — ligação no publicar na Parte 8, com o dono), motor/autoprova.py (estragos + versão antiga v641 reprovada nos erros conhecidos).
- Emulador Android (de graça, repositório público): .github/workflows/argus-android.yml + setor_app/no_emulador/ — tela do Xiaomi do dono (1221×2712, 3×), fuso America/Asuncion, letras reais 1,0/1,15/1,3, claro e escuro; coleta dentro do WebView do APK; setor_app/emulador.py busca e compara (falta/sobra + medidor). Medido: área útil do APK = 407 × 832 (as barras do Android ocupam 72) → o simulador passou a usar 407 × 832 para o celular do dono.
- provas/parte5_setor_app.py — 10 de 10 (rápida e completa). Porta completa com 2 retratos de TESTE: 12 etapas, autoprova ok, tests/run.py ok, comparador ok, sem selo por 4 etapas com falha (toques, medidor nos modos, tempo com a loja cheia, mapa) — achados reais do app em provas/parte5_porta_completa_24-11.json; Android em provas/parte5_android_24-11.json.
- Saíram para work/obsoletos/gabaritos-trocados-pelo-argus-parte5-24-11/: work/kit/base_app.py, work/s435/varredura/aprovados.py, work/s349/ap.py (os scripts antigos de esboço que os usavam ficam como registro).

## Limpeza e ferramentas novas (24–25/11, pedido do dono 21:26: "perfeito, limpo, sem redundância")
- Um lugar só: todo código que roda dentro da página mora em motor/js/ (base.js com o que é visível, o que se toca, a linha, o nome da tela e a janela; retrato, família, tempo, voltar, relógio, loja) e setor_app/js/ (letra, biometria, erro ao salvar). Python e o emulador leem os MESMOS arquivos (motor/js.py). Os botões de perigo moram só em motor/perigo.py. Relógio parado igual no simulador e no Android (js/relogio.js).
- Gestos com o dedo de verdade (motor/dedo.py: arrasta): rolar (a tela rola, a barra de abas fica, nada rola de lado), arrastar a janela para fechar, tocar fora, e teclado subindo (o campo e o "Salvar" continuam à vista). Janela de baixo × caixa no meio da tela (regra 15).
- Estados: "erro ao salvar" (o app tem de avisar, e o aviso é igual em todas as telas), sem internet, reduzir movimento, PIN e biometria — todos na lista de modos; modo que não rodou = "não conferido" (trava).
- Contraste: texto legível sobre o fundo (padrão WCAG AA: 4,5:1; texto grande 3:1) no medidor único.
- Dados antigos na versão nova (motor/migracao.py): a loja guardada pela versão publicada e pela v641 abre igual na versão nova.
- Onde a diferença nasceu (motor/origem.py): busca binária nas versões; provado apontando a v635 como a que refez Preços.
- Tempo no Android (loja cheia, os mesmos limites de motor/tempo.py). O Android roda sem internet de fora, como o simulador (a cotação de verdade mudava números).
- Provas de novo, depois da limpeza: Parte 0 23/23 · 1 15/15 · 2 19/19 · 3 12/12 · 4 15/15 · 5 rápida 11/11 e completa 11/11 (16 etapas) · ferramentas novas (provas/parte6_ferramentas_novas.py) 12/12. Android: comparador 0 diferenças com os retratos de teste.

## O dedo de verdade (aprovado 25/11 08:13; o Argus gravava as linhas ⌄ do Ajustes como "não faz nada")
- motor/dedo.py — UM jeito de tocar para tudo (retrato, toques, explorador, tempo, PIN, Android emulado): o dedo encosta no meio do botão e solta (no PC, o botão do mouse); se outra coisa está por cima, o dedo pega ela ("coberto por"). Saiu o clique por comando (A.tocar) e o motor/js/tempo.js (agora base.js: vigia/parou).
- O que o toque fez = INSTANTE antes × depois (base.js: alvo/instante/depois): sai para · abre a janela de baixo · abre o menu · abre ali · troca a escolha · mostra aviso · já é a escolha · nada. Saiu a regra "a página cresceu 8 px".
- Botão que não faz nada é falha (toques.regras); linha só de estado não pode ser botão.
- Letra grande do jeito do Android (motor/js/letra.js, abrir.abre(letra=…)): os tamanhos do CSS crescem antes de o app desenhar; o app continua descendo a letra quando não cabe. Serve ao app e ao site.
- O caminho até um setor de Preços mora num lugar só (retrato.precos); as 7 cópias do caminho de Regras saíram.
- Trava (autoprova): linha que só abre com o dedo, aba que troca, menu solto, botão que não faz nada, letra 1,3× que ainda desce, tela que muda sozinha sem parar — 6 de 6 vistos.
- Tela parada que muda sozinha sem parar (motor/tempo.py: muda_sozinha; base.js: sozinha) = falha "laço", e os tempos de toque daquela tela ficam "não conferidos" (uma causa, um achado). Achado real 25/11: a barra de baixo do app muda 60×/s parada (recado à OBRA).
- A letra do simulador × a do Android (setor_app/emulador.py: letra_igual): mesmo texto, mesmo tamanho (até 0,5 px). Diferença achada 25/11: Compras 1,15× — o simulador desenha com Inter e o Android com Roboto (mais estreita), então só no simulador a lista desce um degrau de letra.

## Base de cada retrato (dono 25/11 10:29)
- O retrato de cada coisa = o último APROVADO dela, mesmo que ainda não implementado; onde não há esboço aprovado, o retrato é o app real. O que o app não tem e o aprovado tem aparece como "falta implementar".

## Letras do Android e sinal × destino (aprovado 25/11 10:07)
- As telas de celular abrem num navegador que só enxerga as letras de um Android (motor/letras/android.conf: Roboto; serifa Liberation Serif; máquina DejaVu Sans Mono) — como no celular, "Segoe UI", "Inter", system-ui e sans-serif viram Roboto. O PC fica como está. Um navegador por tipo de letra (abrir.navegador_de). A Noto Serif do Android não está instalada aqui (a serifa ainda difere).
- O sinal bate com o destino (toques.regras, regras 15–16): "›" leva a outra tela, e ela tem "‹ voltar" · "⌄" abre ali · não existe "tela por cima" (camada opaca que cobre a tela: base.js porCima) · aba troca a vista ali e cada grupo tem 2–3 abas · "+" redondo abre a janela de baixo com "Salvar". O sinal é lido pelo texto ou pelo desenho da setinha na tela (base.js sinal).
- Quando o retrato APROVADO faz o mesmo que o app, a regra vira aviso "regra × aprovado (o dono decide)" e não trava (ex.: "Gerenciar grupo ›" do 48a; Instagram que não faz nada).
- O voltar também é tocado com o dedo (voltar.js só acha o botão "‹"). Só o caminho até a tela (A.aba, retrato.precos) usa clique por comando: é preparação, não conferência.
- Trava: 21 de 21 na autoprova (o sinal, a tela por cima, 4 abas, o "+" e a Roboto incluídos).
- O app de hoje é MONTADO do código do commit atual (esboco.hoje, uma vez por commit), como o APK e a publicação — não o www/ guardado (que ficava com o número de versão de antes: 5.59.0 × 5.60.0).
- A versão do app é dado, não desenho (compara.mesma_versao + js/versao.js): o número gravado no retrato vira o da versão conferida.
- Android emulado: Android 16 (api 36, o do celular do dono, com a tabela de fusos nova — o 34 punha o horário de verão antigo do Paraguai e as horas saíam 1 h antes); animações do sistema LIGADAS como no celular do dono (desligadas, o WebView diz "reduzir movimento" e o app troca a linha das abas por um sublinhado); desenho por software (swiftshader); fuso UTC−3 fixo (aparelho_dono.json explica). Antes de cada tela, o armazenamento do app é zerado como num aparelho novo (js/loja_poe.js) — antes a aba escolhida numa tela passava para a próxima.
- Provas 25/11 (depois de tudo): Parte 0 23/23 · 1 15/15 · 2 19/19 · 3 12/12 · 4 15/15 · 6 14/14 · 5 rápida 11/11 · autoprova 21/21 · Android emulado (claro e escuro, 3 letras): app × retrato 0 diferenças, letra simulador × Android 0.

## Parte 7a · o chão do setor Site (25/11)
- setor_site/lfsite.py: o site de um commit do catalogo (sem build: git archive), servido uma vez por rodada (o commit de quando ela começou). A 1ª retrato do site terá base no ef883de (19/11) + aprovados.
- A loja de teste do site entra pelo caminho de verdade: /dados/inicio.json e as leituras do Firestore (produtos, config/site) respondidas com o retrato congelado dados/site_loja_normal.json (17 peças reais). Cenários: normal, vazio, cheio (119), nomes_longos. Escrever na nuvem e as funções ficam cortadas (a Parte 7c responde por elas).
- Modos do site (aparelhos.MODOS['site']): só claro · temáticas sem, natal, anonovo de dia e de noite (21:00), mães, pais, halloween, bf, bf-quase (a semana antes) · letra 1×/1,1×/1,2× · PT e ES pelo idioma do aparelho.
- As letras que o site baixa do Google (Inter e Fraunces) são servidas daqui. Limite: a Fraunces 500 não está nesta máquina; a 500 usa a 600 (títulos um pouco mais grossos que no ar) — some se a rede para instalar pacotes for liberada.
- O mundo parado ganhou o sorteio fixo (Math.random sempre na mesma sequência, js/relogio.js) e o "parar" (base.js: animação que acaba vai ao fim, a que repete fica no começo) antes de medir e fotografar. Enfeite vivo da página (data-lfvivo, regra do próprio site: neve, pétalas) não é peça da tela.
- abrir.pagina = o que é comum ao app e ao site (aparelho, internet de fora cortada e anotada, base, relógio, letra). A letra grande entra no fim do <head> (ou depois da última folha de estilo, onde o <head> não é escrito, como no app) e também cresce as folhas que chegam depois.
- Prova: provas/parte7a_site_chao.py — 27/27.

## Parte 7b · retratos e conferência do site com o mesmo motor (25/11)
- retrato.SETORES: o app (claro/escuro, retratos/app) e o site (as 9 temáticas, retratos/site); a tela guardada leva setor e endereço (retrato.tela_de: um lugar só para compara, toques, origem, porta, emulador).
- O servidor da cópia do site atende como o GitHub Pages (setor_site/servidor.py: /catalogo → catalogo.html, 404 → 404.html). O catalogo daqui é raso: a cópia busca a história quando precisa (ef883de).
- No site a tela é o endereço (o título do destaque muda sozinho). Uma camada que sobe com "‹ voltar" em cima é outra TELA, não janela de baixo (base.js: A.voltar, que também acha a setinha "‹" desenhada). Janela de baixo deixa a tela de trás à vista em cima.
- Toque que sai do site: "abre fora: wa.me" (a página tentou ir para fora) ou "abre outra página" (aba nova) — antes saía "nada". O voltar do aparelho usa o voltar de verdade (pode trocar de página no site). A rolagem de onde se tocou é a de antes do toque. A dobra (⌄) é que tem de fechar no 2º toque; aria-expanded numa linha com texto também é dobra.
- Prova: provas/parte7b_site_retrato.py — 8/8 (site × próprio retrato = igual; estrago visto; 19/11 × hoje = 335 diferenças; toques e medidor rodam no site).

## Parte 7c · as conferências próprias do site (25/11)
- setor_site/etapas.py: busca, carrinho, preços, cupom, compra pela nuvem, idioma e fotos, rede, consulta do Mochi, a página por dentro, girar. Cada resultado é ok / ACHADO / não conferido; uma que quebra vira "não conferido" com o motivo (nunca some).
- Tudo pelo caminho da cliente: depois de pôr no carrinho, a janela "Adicionado" → "Finalizar compra". O cupom chega pelo link lafouch.com/t/CÓDIGO (a 404 só aceita 4 a 24 letras/números) — o campo do código no carrinho saiu de propósito.
- A nuvem de teste (setor_site/nuvem.py) dá também o selo do App Check (reCAPTCHA de mentira + troca no Firebase) e anota se cada chamada levou o selo.
- Internet fraca = a régua do Lighthouse para celular (562,5 ms, 1,47 Mbit/s).
- Prova: provas/parte7c_site_etapas.py — 11/11 (todas rodam; estragos vistos: português no espanhol, foto quebrada, chamada sem selo, nuvem fora na compra; quebra vira "não conferido").
- Site de hoje: 66 resultados, 2 ACHADOS — o "+" do carrinho passa o estoque da cor (31 com estoque 5; só a reserva barra depois) e um cupom escrito à mão no aparelho (lf_cup) aparece como desconto sem a nuvem confirmar.

## Parte 7d · a segurança de verdade da nuvem (25/11)
- setor_nuvem/retrato_nuvem.json: quem pode o quê em cada coleção do banco (todos · dono = uid E e-mail · dona do documento; "fechada" = só o servidor). É a regra aprovada como tabela, não cópia do firestore.rules.
- setor_nuvem/regras.mjs, no emulador do Firebase (GitHub: .github/workflows/argus-nuvem.yml; não toca na nuvem publicada): 49 coleções × 6 pessoas (sem login, cliente, outra cliente, dono, dono falso de e-mail, dono falso de uid) × ler/listar/criar/mudar/apagar + o cadastro da cliente (até 30 campos). Prova a si mesmo com 4 estragos numa cópia das regras (cupons abertos, dono sem e-mail, cliente lê outra, pedido direto no banco).
- setor_nuvem/seguranca.py: os testes das funções aqui (o que falta pacote fica "não conferido" e o GitHub confere) + o emulador no GitHub. Fecha por padrão: sem resultado = falha.
- motor/github.py: um lugar só para subir a versão, disparar, esperar e baixar (o Android do app usa o mesmo).
- Prova: provas/parte7d_nuvem.py — 9/9 aqui, 12/12 com --github (regras 1558/1558 = retrato; 4/4 estragos vistos; 26 testes das funções ok).

## Parte 7e · a porta do site e o selo por setor (26/11)
- setor_site/porta.py rapida|completa: autoprova (motor + estragos do site, setor_site/estragos.py) · conferências do site · retratos do site válidos · comparador · toques · medidor nos modos do site · tempo com a loja cheia · mapa (página sem retrato, só na completa) · segurança (setor NUVEM) · selo. Só a completa dá selo.
- Modos do site na completa: cada valor de cada modo roda (28 aberturas por tela): no celular do dono as 9 temáticas; em cada aparelho as 3 letras; o espanhol na letra maior; reduzir movimento. Na rápida: celular do dono, sem temática, 1×, PT.
- Mapa: cada página .html do site + carrinho, conta e peça; um retrato cobre a própria rota e as que o dono aprovar como iguais ("vale_para").
- motor/selo.py: o selo vale para o commit do setor — app: o do projeto; site: o do catalogo — e só sem mudança fora dele.
- A porta do app também usa a segurança do setor NUVEM (setor_nuvem/seguranca.py); nenhuma porta chama o Argus antigo (work/fiscal).
- Prova: provas/parte7e_porta_site.py — 17/17.
- O Argus antigo do site e a troca das regras 20/21 esperam o dono: REGRAS-20-21-PROPOSTA.md.

## Parte 8 · relatório, status e camadas (26/11)
- motor/compara.py: cada diferença traz onde está (5º campo: a caixa da peça).
- motor/relatorio.py: foto da tela de hoje × retrato com cada diferença num quadro numerado; vídeo MP4 do toque que falhou (o dedo de verdade, filmado pelo próprio navegador). As portas geram sozinhas em /tmp/argus/relatorio/<setor>/ e listam no resultado.
- motor/anota.py: no fim da porta rodada pelo comando, o resultado entra sozinho na Fila do status (tools/status.py fila … argus-porta-app / argus-porta-site), nunca à mão. Limite: rápida 10 min, completa 30 min — passou, aparece no status.
- TEXTO QUE ATRAVESSA (o defeito do site em 25/11: as cores base sumiram do :root e o menu e a peça abriam sem fundo): base.js A.atravessa — dois textos no mesmo lugar sem nada com fundo entre eles. Entra no medidor (toda tela) e em cada toque (o estado depois do toque fica na ligação). Na autoprova: uma camada sem fundo colocada e um botão que abre outra; os dois têm de ser vistos. Conferido: o site de hoje acusa (peça: “Catálogo” por cima de “Início”; menu por cima do destaque); o de 19/11 e as 5 abas do app (claro e escuro), nada.
- Prova: provas/parte8_relatorio.py — 9/9.
- Conferência nova do site "camadas" (setor_site/etapas.py): Início, Catálogo, Peça, Carrinho com uma peça e Menu, como a cliente chega — nenhum texto aparece através de outro. Site de hoje: ACHADO na Peça, no Carrinho e no Menu; 19/11: ok. Prova 7c agora 13/13.
- PONTE app × site (setor_site/ponte.py, conferência "ponte com o app"): o app monta o que mandaria ao site para cada peça (vitProduto + vitDocBody, o mesmo código do envio; a loja de teste não tem peça marcada para o site, então vale como se todas estivessem, menos o lote aberto); o site abre com esses documentos (lfsite.abre(produtos=…)) e o cabeçalho de cada peça tem de mostrar o código, o nome, o preço (o número do app no formato do site) e o aviso de estoque. Foto fica fora: a loja de teste do app não tem fotos. Prova: provas/parte8b_ponte.py — 3/3 (15 peças iguais; outro preço e "Esgotado" com estoque, de propósito, vistos).

## 26/11 · o Argus antigo saiu (dono 06:23: "elimine o argus antigo, atualize as regras")
- work/fiscal → work/obsoletos/argus-antigo-26-11 (regra 7: o superado vai para obsoletos). Nada do Argus novo usa ele.
- CLAUDE.md regras 20 e 21 trocadas pelo texto aprovado (REGRAS-20-21-PROPOSTA.md): versão → commit → porta completa → SELO DADO → selo.py ok → push.
- Ficam por enquanto (próxima parte, com o dono): os medidores do kit de esboço (work/kit: centro.js, sobre.js, olho.js, alin.js, mede.*), porque o kit.py e esboços de outras sessões ainda os usam rodando — passam para o motor do Argus num passo próprio.

- 26/11 · A.atravessa mede pela caixa das LETRAS (Range dos textos), não pela caixa do elemento: o "‹ voltar" de 44 px com a palavra no meio não conta como encostar no título (falso achado visto no esboço do Semp). Conferido: autoprova ok; site ea1a86f ainda acusa Peça/Carrinho/Menu; 19/11 ok.
## 26/11 · consertos do site que não podem voltar (RETRATOS, dono 08:05: "só quero me certificar de que os bugs estão corrigidos")
- setor_site/consertos.py: uma conferência por bug do site corrigido depois de 19/11 que ainda não tinha prova — pelo FUNCIONAMENTO, não pelo desenho (vale para o design novo). Entram no fim de etapas.TODAS (a porta roda).
  · Esc = voltar (d4ab681): Esc fecha os Filtros e fica no catálogo; conta → carrinho → Esc volta à conta. Visto reprovando em 4e9622f.
  · janela solta (66daaf2): "Abrir a câmera" do formato abre a janela fixa, dentro da tela, com fundo. Visto reprovando em 4b96bd1 (janela em y 4006, transparente).
  · Destaque sem piscar (c6c8a56): nos primeiros 5 s a 1ª foto não some nem troca (sem temática e Natal). Visto reprovando em 17fc91b (foto crua → nada → enquadrada).
  · peça por link direto com foto (080cba4) e cartões do "Comece por aqui" com desenho, PT/ES × celular/PC (df28b35): a falha antiga não se repete no simulador (fotos antigas vinham do Firestore; 2ª pintura com a nuvem real) — provadas com estrago.
- Já tinham prova: versão da página = version.json (df019e5; 66daaf2 reprova), pedido tenta de novo (88f34d3), camadas com fundo (17f3e97).
- Estragos novos (setor_site/estragos.py): foto da peça escondida, cartão vazio, Esc que não chega, janela solta, Destaque que some 250 ms — todos vistos.
- Prova 7c: a trava das camadas agora olha o site de antes do conserto (f224c92), porque o de hoje já está consertado; + os consertos (hoje passam, os 3 de antes reprovam, os 5 estragos vistos).
- Bugs AINDA ABERTOS no site de hoje (17f3e97): o "+" do carrinho passa do estoque da cor (ACHADO do Argus); topo e faixa somem ao rolar e abrir o menu (B4, celular −322 px e PC −290 px; conserto aprovado no 61, espera o implementar) — sem prova na porta até o dono decidir.

## 28/11 · FASE 1 · retratos do SITE como está hoje (RETRATOS, dono 08:31)
- 59 retratos em work/stella/robos/argus/retratos/site/ — uma por lugar do mapa da porta (as 56 páginas .html + carrinho, conta e peça; a peça AC1050 vale para o molde "p/<peça>"), site de hoje = catalogo 7be4697 (versão 1795685498). Gravadas pelo motor: celular do dono nas 9 temáticas + as ligações (dedo). Tablet, PC, 3 letras e espanhol: medidor da porta.
- Ficam PENDENTES (sem aprovação): o dono aprova o fim da fase; aí cada retrato recebe o trecho da linha de aprovação (campo 'aprovacao') e a porta passa a conferir. O mapa já fica coberto (nenhuma página sem retrato).
- Gravar de novo / folhas: work/stella/robos/argus/retratos/lotes/site/grava_site.py <parte> <partes> | folhas (folhas em retratos/lotes/site/folhas/, uma por retrato com as 9 temáticas).
- Visto ao gravar (é o site de hoje, entra assim no retrato): no Ano Novo noite o ícone da conta some do topo; o ⚡/emoji da faixa sai como quadrado no simulador (falta a fonte de emoji na máquina, não é o site).
- 29/11 (RETRATOS, troca de conta): o dono aprovou os 59 retratos em 28/11 16:55; o campo 'aprovacao' dos retratos ainda está vazio (gravação bloqueada na máquina em 29/11) — próximo passo em work/stella/robos/argus/retratos/lotes/site/CONTINUAR-AQUI.md.

## Parte 9 · o mapa dos aprovados (29/11, pedido do dono 15:00 e "sim" 15:07)
- O "certo" do app mora em UM lugar: `docs/APP-MAPA.md`. Os retratos de 26/11 são o app daquele dia ("retrato = hoje") e guardaram erros; a §6 do mapa diz, retrato por retrato, os desvios D que ela guardou (lista em `work/s435/desvios/DESVIOS-24-11.md`).
- Quem lê a §6 é o mapa do app (setor_app/mapa_do_app.py: `desvios`, `avisos`). Sem a §6 a rodada para.
- setor_app/porta.py, etapa 3b "desvios abertos no mapa dos aprovados": só AVISO. Mostra cada retrato com D aberto e, se a tela mudou, diz que é para a TRACO conferir com o esboço e regravar o retrato. Não libera nada: a diferença continua FALHA no comparador.
- Como fecha um D: APP conserta → fotos → TRACO "OK TRACO Dxx" → TRACO regrava o retrato (`retrato.substitui`) e tira o D da §6 no mesmo commit → OBRA roda a completa → selo.
- provas/parte9_mapa.py — o mapa do app: o que foi aprovado, o que uma mudança alcança (com estragos colocados) e a escolha das telas.
- Falta a Parte 10 (trava): sem selo se uma aprovação entrar sem o mapa atualizado no mesmo commit — com o "sim" do dono.
- setor_app/versao.py + etapa 1b da porta (rápida e completa): "versão montada" — o número igual em www/app.js, www/sw.js, www/version.json e docs/novidades.json, e `node build.js --check` em dia; diferença = FALHA (sem selo). É a trava do D00 (o main v641 saiu com o app.js 640, e o APK recusava a atualização). Prova provas/parte9b_versao.py 5 de 5 (cópia em /tmp; o main v641 de hoje é visto).

## 01/12 · Android emulado: internet de fora, abertura limpa, tempo como aviso (dúvidas da OBRA na completa da v642)
- CAUSA do câmbio "de verdade": o proxy morto (30/11) segurava o WebView mas NÃO os pedidos nativos (CapacitorHttp): a La Moneda respondeu
  no claro e no escuro (registro do Android). Agora: DNS privado apontando para um nome que não existe (vale para tudo) e a TRAVA — se o
  registro mostra resposta de um endereço de fora, a rodada daquele tema não vale (`emulador.compara_tudo`).
- CAUSA dos números "que mudam com o dia" só no escuro: o WebView do APK guardava os dados entre aberturas (o simulador abre limpo); o
  escuro faz as medidas de tempo com a loja cheia e isso vazava. Agora cada abertura apaga a origem do app antes de pôr a loja (`coleta.abre`).
- "Vendas não conferido": a coleta do escuro 1× passava do prazo (25 min) nas medidas; agora a tela é gravada ANTES das medidas, o escuro 1×
  tem 60 min e o job 150 min.
- Tempo no Android = AVISO (o emulador não é o celular do dono e não há a versão publicada ao lado); laço/tela que não para continua travando.
- Prova `provas/parte10e_android.py` 8/8; na rodada real de 01/12 a trava acusa a internet de fora nos dois temas.

## 02/12 · ARGUS NOVO · Fase A (aprovada pelo dono 02/12 00:59: esbocos/argus-novo-fase-a/ESBOCO.md) — backup antes: ramo backup-2026-12-02-antes-argus-novo
- A1 MUNDO FIXO — motor/mundo.py, um lugar só para simulador (app e site) e Android: a rede (só a cópia servida responde; resposta de
  fora no registro do Android = a rodada não vale: mundo.fora_no_registro), a ABERTURA LIMPA (js/loja_poe.js devolve o inventário do que
  a origem já tinha; qualquer coisa além do que o próprio Argus põe = vazamento, a tela não vale — no simulador e na coleta do Android),
  e a LETRA antes do lfCabe: a página e o CSS chegam já crescidos de quem serve (mundo.letra_html/letra_css) e js/letra.js faz crescer
  na hora o que o código do app escreve na peça (o estilo da peça vira um intermediário; o valor fica calc(Xpx * var(--argus-letra)):
  desenha crescido e quem lê recebe o escrito, como no Android). abrir.mundo_parado = mundo.confere (para a rodada se quebrou).
  App: só letra 1× (dono 01/12 21:01) em modos.LETRAS, aparelhos.MODOS, roda.sh e emulador.py. Prova: provas/parteA1_mundo.py 11/11
  (os 3 erros da v642 plantados e vistos; o jeito antigo da letra reprova) · parte10b_letra 4/4 (com "quem lê recebe o escrito").
- A2/A3 FILA — motor/fila.py: o trabalho vira ITENS (tela × modo), até 8 olhos (processos, cada um com o seu navegador; ARGUS_OLHOS),
  cada item gravado na hora em ~/.argus/rodadas/<setor>/<commit>-<versão do Argus>/ (fora do projeto); rodar de novo no mesmo commit e
  com o mesmo Argus pula o feito; item que quebra = "não conferido" (nunca "igual"); navegador do olho que cai é aberto de novo;
  progresso.json para a Sala. setor_app/itens.py = o trabalho de cada item (só VÊ); setor_app/porta.py junta e decide como antes.
  O tempo com a loja cheia: um item para abrir cada tela e UM ITEM POR TOQUE (uma tela com muitos botões, como Vendas, prendia um olho
  sozinho por mais de 20 min). Prova: provas/parteA2_fila.py 10/10; porta rápida de ponta a ponta pela fila (02/12, 2 olhos aqui).
- AO VIVO da Sala (Sala do Argus parte 2, 03/12) — motor/aovivo.py, o lado que ESCREVE (o app de teste lê): enquanto a fila trabalha,
  um sinal a cada 2 s (no máximo) substitui stellaArgus/{app|site|cam} no lafouch-teste (rodada, feitas/total, toques, avisos, os olhos
  com a tela de cada um, o último aviso com as fotos e a zona, o selo no fim) e sobe {n}-agora.jpg de cada olho e 0-agora/0-aprovado.jpg
  do aviso (o lugar 0 não some quando o olho segue). A foto do olho nasce num lugar só: retrato._abre_tela (aovivo.olho_viu, a tela
  inteira como o retrato, no máximo 1 a cada 2 s por olho). Entra com o crachá do Argus (stellaPasse + gcloud do PC pela ponte do
  Windows; sem chave no projeto) trocado por login do Firebase. Liga só nas rodadas de verdade (ARGUS_PLANTAO=1); ARGUS_AOVIVO=0
  desliga; uma queda da nuvem só fala uma vez no registro e nunca derruba a conferência. Prova (emulador, regras do teste da NUVEM):
  provas/parteC_aovivo.py 12/12.
- Palavra aposentada (limpeza.APOSENTADAS): só a palavra velha inteira (a que virou "retrato"); "plantão" e "plantados" são outras palavras (11d 5/5).
- Provas antigas que esperavam a letra 1,3× do app passaram para 1× (parte6 14/14; dono 01/12 21:01).
- A4 ESCOLHA — motor/escolha.py: as telas que mais quebraram vão na frente. No app, quem diz o que abrir é o mapa (01/01): só as telas que a mudança alcança.
- A5 PLANTÃO — central/plantao.py (no Ubuntu do WSL do PC do dono): a ordem da volta; cada parte mora no arquivo dela (atualiza · caixa_do_pc ·
  caminho_da_cabeca · intelecto/de_pe · ciclo · estuda). central/stella.pyw é o escudinho ao lado do relógio (Python comum — o de PowerShell foi barrado
  pelo Kaspersky em 02/12). Instalar: central/instalar-argus.bat + instalar_wsl.sh (dois cliques).
  ESCUDINHO = PLANTÃO (dono 03/12 19:50): o escudinho é o ÚNICO jeito de ligar o plantão (sobe com o Windows; ao abrir tira
  qualquer outro plantão). Sem janela nenhuma. O wsl.exe do plantão mora num "trabalho" do Windows que fecha com o escudinho:
  fechou o escudinho (ou ele morreu) = o plantão para. O escudinho lê a saída do plantão (ESTADO …, quando muda): a saída acabou = o plantão
  saiu, e ele religa na hora; três quedas seguidas = fica vermelho e para. Causa (03/12 19:38): um atualizar-argus.bat ligou um 2º plantão numa janela
  minimizada do WSL; o dono a fechou e o escudinho seguia dizendo "pausado" (olhava a pausa antes do sinal de vida).
  A caixa é a pasta casa.pc_central() do PC (pedidos/ → resultados/<id>/resultado.json + relatório; pausa.json; estado.json). O commit pedido é montado
  numa pasta própria (central/commit_a_parte.py) com o Argus de HOJE dentro (nunca o Argus velho que o commit carregava). central/pausa.py = a pausa.
- A6 ESCADA DE IA — hoje o CÉREBRO DA STELLA, work/stella/cerebro/escada (o conferidor do app pede a explicação das fotos por motor/explica.py; dono 05/12 14:33): (desde 11/12 o modelo de pensar do PC, Ollama qwen3-vl:8b, saiu da escada de sempre — fica só para o estudo, que o nomeia) Groq → Haiku 5.5 → Sonnet 5.5 → Opus 5.5; só nos SUSPEITOS; sobe com
  "não sei"/pouca certeza/sem chave/sem crédito/fora do ar; soma o gasto do Claude (preços de 02/12) e avisa em 80% do crédito; avisa
  chave vencendo (≤ 15 dias); NUNCA mexe no selo. Config sem segredo em ~/.argus/escada.json; chaves só nas variáveis do PC.
  Prova: provas/parteA6_escada.py 13/13 (servidores de mentira, nada gasto).

## 02/12 · completa mais rápida, sem conferir menos (A·B·C·D, dono 15:56–16:02) · prova `provas/parteA7_completa_rapida.py` 10/10
- A: o Android (GitHub hoje; PC/Test Lab depois — D3) é disparado logo depois da autoprova e juntado na etapa dele ("a máquina de lavar").
- B: a lógica (`tests/run.py`) começa junto, num processo próprio (`_fundo`), e é juntada na etapa dela.
- C: `setor_app/modos.TEMAS` = os temas que o APP do commit tem (`temas_do_app`: o claro no CSS ou não). O comparador e o Android só conferem esses.
- D: cada etapa anota `min` (os minutos desde a anterior).
- O 401 min de 01/12 foi do Argus ANTES da fila com olhos (Fase A2). A 1ª completa pela fila ainda não rodou.
- Regras do Android aprovadas (ainda a ligar no `emulador.py` quando sairmos do GitHub): o celular do dono (quando ele abre o teste) → PC → Test Lab virtual → Test Lab físico só na completa para o oficial, versão nova, no grátis (regra 19).

## 01/01 · O MAPA DO APP (setor_app/mapa_do_app.py, dentro do conferidor do app)
- É o app inteiro por dentro, num lugar só: cada tela e cada janela, o caminho até ela, cada botão e o que ele faz, as linhas do código e as regras de desenho que cada uma usa, e o
  aprovado de cada tela. Serve ao conferidor, às mãos, à escola e a quem pergunta: `mapa_do_app.py onde "<a tela ou o botão>"`.
- Ele se atualiza sozinho: saiu uma versão do app, o plantão (ciclo) manda os olhos só às telas que ela mexeu; e o próprio app do Teste conta os caminhos que as pessoas fazem
  (src/nucleo/relatorio.js: só o que está escrito no código do app, nada do que a pessoa escreveu).
- A porta do app pergunta a ele o que abrir: `rapida` = só o que mudou, sem selo · `inteligente` = o que mudou e o que ainda não tinha batido, com toda a força: dá selo · `completa` =
  o app inteiro e o Android. `mapa_do_app.py mudou <pasta do app>` diz, sem abrir nada, que telas uma versão mexeu.
- Saíram, e hoje são um só (`setor_app/mapa_do_app.py`): os caminhos, os dois mapas, o explorador e os lotes de 05/12.
