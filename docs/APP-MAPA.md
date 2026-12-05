# MAPA DOS APROVADOS — app e site (o lugar ÚNICO do "certo")
Pedido do dono em 18/11/2026 ("o estudo do app + todos os aprovados num lugar só"). Refeito pela ESBOCO em 29/11/2026, com o "sim" do dono às 15:00.
O mapa de 19/11 tinha parado na v563. Ele está em `work/obsoletos/APP-MAPA-19-11.md` (histórico, não vale).

## 0. Como usar (vale para TODAS as sessões)
- **Uma tela = uma linha:** o ÚLTIMO esboço aprovado dela, o estado no app e o desvio conhecido. Se não está aqui, não está aprovado.
- **Toda aprovação do dono atualiza este mapa no MESMO commit.** Também atualiza a lista viva (`docs/FALTA-APROVAR-15-11.md`), que é o histórico completo, e a memória. Este mapa é o retrato de agora.
- **Aprovado novo substitui o antigo nesta linha.** O antigo vai para `work/obsoletos/` (regra 7).
- **Regra da base (dono 25/11 10:29):** o que está APROVADO, mesmo ainda não implementado, é a base; onde não há esboço aprovado, a base é o app real. Nem o app de hoje nem um esboço antigo são a verdade sozinhos: cada diferença é decidida pelo aprovado mais novo + regras 13–17 (dono 25/11 08:15).
- **Ordem de implementação:** não mora aqui. Está na Fila (docs/STATUS.md) e no plano geral (`work/ideias/PLANO-IMPLEMENTACAO-GERAL.md`). Hoje: Fase 2/3 (v642, APP) → Fase 4 modularização → consertos do Início → Titan câmbio → … → Fila 108 (desvios).
- **Quem implementa** abre a linha da tela e faz EXATAMENTE o esboço dela + as regras do §1.
- **Quem confere** compara a foto com o esboço da linha.
- **O índice do plano de 23/11** (`work/s435/implementar/PLANO-IMPLEMENTAR-APP-23-11.md`) aponta para cá. A cópia antiga dele está em obsoletos.
- **O Argus lê este mapa** (`work/stella/robos/argus/motor/mapa.py`, desde 29/11). Os retratos de 26/11 (`work/stella/robos/argus/retratos/app/`) são o app daquele dia ("retrato = hoje"). A §6 diz quais erros cada uma guardou, e a porta avisa até a ESBOCO regravar o retrato com o conserto.

## 1. Regras aprovadas que valem para TODAS as telas (aplicar sempre por cima do esboço da tela)
| # | Regra | Esboço / onde está | Estado |
|---|---|---|---|
| 101 | Só a cor da marca troca pela oficial: claro #943d6f; escuro, letra e link #bf8ba9. Fundos, cinzas e avisos ficam. Também a cor solta no CSS (#8d3a69, #8a2f66, #a2447c, #b4528a) | `work/s435/oferta96/esboco_101_so_a_cor_oficial.jpg` | publicado v632 |
| 100 | Botão principal só contorno (o acetinado foi descartado) | decisão 23/11 11:25 | publicado v632 |
| 80/80b | Barras: um trilho 140C | `work/s435/barras/esboco_80_*`, `esboco_80b_*` | publicado v632 |
| 81 | Família dos botões (principal, pequeno, perigo com "Voltar" embaixo). Apagar foto = aviso "Foto na lixeira · Desfazer", sem janela | `work/s435/botoes/esboco_81_*`, `esboco_81b_*` | publicado v632 |
| 82 | Campos em linha fina (a busca fica como está, sem a palavra "Buscar" — dono 23/11 15:44) | `work/s435/varredura/esboco_82_*` | publicado v632 |
| 83 | Textos explicativos saem (lista `work/s435/varredura/TEXTOS-EXPLICATIVOS.md`). **+ dono 24/11 02:28: as frases embaixo do título também saem ("sim, saem")** | `work/s435/varredura/esboco_83_*` (v3) | v632 em parte · **D02** |
| 84 | Ícones: um conjunto, traço 1,6, caixa 24 × 24, centro do ícone no centro do texto (prova no Argus, 1 px); NENHUM emoji na tela; nas mensagens ao cliente fica no máximo 1 emoji discreto no fim (dono 23/11) | `work/s435/varredura/icones/esboco_84_*` | publicado v632 |
| 85 | Avisos de dois tipos; o aviso com Desfazer é neutro | `work/s435/varredura/avisos/esboco_85_*` (v2) | publicado v632 |
| 86 | Um rótulo e uma linha de lista (título 16/500 · frase 13/400) | `work/s435/varredura/titulos/esboco_86_*` (v2) | v632 em parte · **D03, D05, D08** |
| 87 | Pílulas ▾ viram linhas com janela | `work/s435/varredura/pilulas/esboco_87_*` | publicado v632 |
| 88-formato | Canto "Lente" 14 px na família de botões (23/11 11:05) — superado: no site pelo B1 (29/11), no app pelo 100 (23/11 11:25) — regra do mais novo (dono 30/11 08:43) | `work/ideias/11-formato/` | superado |
| 89a | Bolinha de atenção #e0ac00; texto de atenção #b7791f | `work/s435/pendentes/esboco_89a_*` (v3) | publicado v632 |
| 104 | Tela sem cartão (também Caixa e Vender; catálogo em 2 colunas) | `work/s435/semcartao/esboco_104_*` | publicado v632 |
| 100-traço | Traço da última linha: COM traço sempre, uma regra só para todas as listas (saem `.nvLista .nvL:last-child{border-bottom:0}` e a exceção `#invFim`) | `work/esbocos/traco-ultima-linha/` (25/11 08:13) | espera "implementar" |
| 107 | Estado "sem internet": faixa única abaixo do logo, igual em todas as telas | `work/s435/semnet/` (24/11 11:15) | espera "implementar" |
| 147/voltar | Navegação: "‹ <de onde veio>" em versalete; um voltar só (seta, navegador e Android fazem o mesmo passo) | `work/s434/147-*`; `work/s435/voltar/COMO-FAZER-VOLTAR.md` | v641 · **D00, D01** |
| cartão | Cartão de cupom = o de LUXO do cliente (`functions/email.js luxo()`; componente `work/s435/varredura/cartao_luxo.js`). Pessoal vinho oficial (#562340 → #341527 → #1f0d17); VIP e aniversário preto e ouro; evento na cor do evento; o `.cupCard` simples sai | 98 v5/v6, 103 v3 | espera (Partes 5 e 7) |
| bordas-inteiras | Nenhuma borda, contorno ou anel com número quebrado: 1,5/1,6 px → 1 px; rodinhas de carregando (2,4/2,5 px) → 2 px (dono 30/11 07:30, opção A) | `work/esbocos/bordas-inteiras/` (COMO-FAZER.md, mudanca.patch) · visual `work/esbocos/borda-chk/` | implementar (Fila 125) |
| L1–L4, 15, 16, 17 | Alinhamento, mesma função = mesmo botão, três tipos de link, palavras/números/estados | CLAUDE.md | regras fixas |

## 2. Tela por tela (celular; PC e notebook terão design próprio depois)
Estado: "v6xx" = publicado nessa versão · "espera" = aprovado, falta o "implementar" ou a vez · "pausa"/"gaveta" = o dono parou.
Desvio: ver `work/s435/desvios/DESVIOS-24-11.md` (conferido no v641, 29/11).

### Início e Pendências
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Início | Consertos do Início (26/11): quadrados numa linha, mesma altura, subtítulo curto, plural, espaço 16, › iguais · `work/esboco/inicio/COMO-FAZER-INICIO.md`, `esboco_inicio_1/2/3.jpg` (base: 149n 19/11 e Titan no Início) | **pausa** (dono 27/11 10:37: antes a modularização) | D08 (quadrados, "3 venda(s)") |
| Mesa da S.T.E.L.L.A (Notificações × Mesa + escritório de cada robô) | **AJUSTE APROVADO 03/12 07:57 (caso especial da Stella):** sem o topo (LA FOUCH e sino) e SEM a barra de acesso rápido dentro da Stella (dono 10:21: espaço especial, diferente do app; PC/tablet da Mesa fica para o futuro) · o GLOBO abre a CENTRAL STELLA (Pendências | Máquinas; Máquinas com os retratos e a bolinha; a mesma tela abre com UM clique no escudinho do PC — o escudinho é a Stella no PC, APROVADO 05/12 10:53: `central-pc/app/esboco_escudinho_menu.png`) · sai a linha "Todas as pendências" · CAIXA DE MENSAGENS embaixo, quem é chamado responde ali (112b) · sino só nas outras telas — base `work/esbocos/central-pc/` (INVENTARIO.md, app/) · CAIXA DE CONVERSA ÚNICA (dono 03/12 08:40): campo "Fale com …" com microfone dentro + enviar ao lado, a mesma na Stella, nos 6 robôs e na Sala do Argus (sai o botão único estilo WhatsApp) · conversa na mesa de reunião (balão no lugar de cada robô; quem fala cresce e o rosto reage; linha entre dois acende; globo mais alto) — `central-pc/app/mesa_reuniao.mp4` + `esboco_texto_grande.jpg` — **APROVADO 03/12 08:55** (a mensagem do dono aparece acima da caixa e some quando respondem; texto grande: caixa cresce até 4 linhas, enviado mostra 2 linhas e "…", toque abre tudo numa janela de baixo; resposta longa do robô igual). **APROVADOS 03/12 09:09:** balão nunca cobre outro retrato · ícone de Conversas no começo da caixa (janela "Conversas") · Central no PC com Pendências e Máquinas lado a lado · o sim no balão do robô + trava da La Fouch azulada em janela de baixo (`central-pc/app/`). **TECLADO APROVADO 03/12 10:14:** teclado, Mesa e holograma num movimento só (tempo do teclado do Android); o holograma se recolhe no projetor e volta a se formar ao enviar (cruz por último); caixa 16 px acima do teclado (`central-pc/app/mesa_teclado.mp4`). **MESA DE COMANDO v15, APROVADA 02/12 11:20, com a 112a juntada (02/12 12:21–12:36)**: o ÚNICO "como fazer" é `work/esbocos/mesa-lab/COMO-FAZER.md` — por baixo: sino = Notificações (só o que aconteceu), Mesa = Stella, "Todas as pendências ⌄" fechada com os urgentes, tocar no robô = o escritório dele com "‹ STELLA" (o do Argus = a Sala do Argus, `work/esbocos/argus-sala/`), uma regra para os seis, os consertos do "Fechar o dia?"; por cima: a aba azul de laboratório, a mesa de cientista com o holograma do globo, a cruz branca no alto, os seis no azul (só o aviso tem cor), cada linha = o canal ao vivo, cada envio em fila pelo feixe; dados de verdade da central da Stella. Os seis: `work/esbocos/mesa-stella/` — IDENTIDADES (29/11 17:14), retratos (29/11 18:39; Argus de descanso com o aro 01/12), cenas em videos/ (Semp, Titan, Lulinet, Laulinet, Elia, Argus), fichas PERSONALIDADE-* (Semp, Titan, Lulinet, Laulinet, Argus; a Elia por último) · **cenas do Argus: quando cada uma aparece APROVADO 02/12 17:28 (PERSONALIDADE-ARGUS.md §Cenas)**, VIDA-SEMP; nomes: Lulinet (Luna) e Laulinet (Lana) · **MODO VISITA dos robôs APROVADO (dono 29/11 19:42 + 02/12 11:56 e 12:13–12:16): SEM tela e SEM botão, só o comportamento — o robô reconhece pela voz/conversa que não é o dono; NA DÚVIDA É VISITA; apresenta-se e fala só do público (loja, peças do site, como funciona), nada de vendas/números/clientes/planos, não lê avisos nem pendências em voz alta, não aceita ordem que mude algo ("Isso eu confirmo com o senhor"), na língua da visita; o Argus age como os outros (desde 01/12 07:55 ele é IA; ficha APROVADA 02/12 12:32: `work/esbocos/mesa-stella/PERSONALIDADE-ARGUS.md`): apresenta-se como o segurança, sério e educado, fala só do público e nunca conta resultado de conferência (dono 02/12 12:31); só no celular do dono, por ora, e o dono pode mostrar a central inteira. MUDANÇA SÓ COM A DIGITAL do dono, sem ser chata: conversar/ver/sugerir/explicar nunca pede; pede só no "sim" final do que mexe na loja (preço, cupom, publicar, dinheiro, apagar), com o dedo no leitor (sem senha, sem tela nova); uma digital vale para o pacote de mudanças aprovadas juntas; depois dela, 5 min livres (acaba na hora se a tela travar); o pequeno e reversível com Desfazer (lembrar, marcar como visto) não pede. Entra com a 112b (robôs com IA).** Superados em `work/obsoletos/esbocos/mesas-superadas-02-12/` (etapa 1, v2, Pendências em linhas/110, globo). | aprovada — falta o esboço montável juntado (ESBOCO), depois IMPLEMENTAR (APP, Fila mesa-comando, depois do app-so-escuro); 112b (conversa, cenas, lições, voz) só com a IA | D07 · D01 · **CENTRAL NA NUVEM APROVADA 02/12 12:49** (regras + função da Stella, NUVEM): `work/nuvem/ESBOCO-STELLA-CENTRAL-02-12.md` — robôs do app com o login do dono (biometria), Argus com crachá; o robô decide o urgente e aprende no chat; silêncio do app; 90 dias; pedido que mexe na loja só com a digital |
| Início › Stella (e sai o "Vendido hoje") | **APROVADO 30/11 13:05** (esboço v4): sai o cartão "Vendido hoje" (o Dashboard de hoje fica em Resultados) · a Stella = **a cruz na luz** ("Señor, Tu Eres La Luz, Amén"): círculo da luz com a cruz fina (nunca muda de cor) e seis raios, um por robô na ordem S.T.E.L.L.A — **posições ajustadas pelo dono 05/12 10:36** (como um relógio de seis, no sentido do relógio: 1 Semp embaixo à esquerda, 2 Titan em cima à esquerda, 3 Elia no alto, 4 Lulinet em cima à direita, 5 Laulinet embaixo à direita, 6 Argus na base; a mesma ordem no escudinho do PC; `central-pc/app/esboco_raios_posicoes.png`); urgente = o raio dele vermelho · "Stella" em Fraunces + "N coisas para olhar · N urgentes", sem cartão, entre dois fios finos; toque = a Mesa · `work/esbocos/inicio-stella-cruz/` (COMO-FAZER.md, mudanca.patch) · inclui os consertos do Início (26/11) e precisa da Mesa 112a | implementar (Fila 134; depois da 112a e junto dos consertos do Início, que estão em pausa) | D08 |
| Organização da casa: Início B + Sala de cada robô (Stella) | **FUNDAMENTO APROVADO 03/12 14:12** (MEMÓRIA 03/12 14:12): Início = Finanças·Titan · Marketing·Semp · Pessoas·Luna (`work/esbocos/organizacao-casa/esboco_inicio_B.jpg`); na Stella, tocar no robô = a SALA dele: o trabalho é a cena (ele ao vivo + a tela real do trabalho), fila dos trabalhos do dia, carimbo, Pendências ⌄ \| Mesa de trabalho › numa faixa azulada, conversa embaixo, numa tela de celular (`work/esbocos/titan-sala/fechando/`). 1º: **Sala do Argus no celular APROVADA 03/12 14:17** (`work/esbocos/salas-celular/esboco_sala_argus_final.png`; Mesa de trabalho do Argus = Ajustes até ser elaborada; fora da Stella o dono trabalha com ajuda, na Stella vê eles trabalhando; o que pede o sim do dono é ajuda, na mesa de trabalho) | aprovado — montável em partes (ESBOCO) | — |
| Esboços no celular (só no LaFouch Teste) | **APROVADO 02/12 15:17 (v3)** · `work/esbocos/esboco-no-celular/` (esboco.jpg + mudanca.patch + arquivos/ + COMO-FAZER.md): no Início do Teste o QUADRADO "Esboços" (família dos lugares; "N para aprovar" / "nenhum esperando"); tela "Esboços para aprovar" (a lista do GitHub); abrir = o Teste vai à cópia montável do esboço (nuvem de testes); faixa amarela "ESBOÇO · nome" + "Decidir ⌃" (44 px) → janela de baixo: Aprovar (na hora + "Desfazer" no aviso curto) · Pedir ajuste (etapa "‹ Decidir", texto, Enviar); sair = o voltar do aparelho na 1ª tela do esboço volta à lista (99c). O oficial não mostra nada disto | a implementar (APP, com a v642 do Teste) · ligar: NUVEM (decisão em esbocos/<id> da nuvem de testes) + ESBOCO (workflow que publica cada esboço em teste/esbocos/<id>/) | — |
| Sino / reserva suspeita | 74r v3 · `work/s435/titan/reserva/esboco_74r_*` | v640 | — |

### Preços (Titan)
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Preços (escritório) | 54 · `work/s435/guardiao/esboco_54_*` (nome Titan) | v635 | D01 (sem "‹ Início") |
| Regras | 62 · `work/s435/titan/esboco_62*` | v636 | **D05** · D02 |
| Ofertas | 63 · `work/s435/titan/esboco_63*` | v637 | D09 (22a texto, a conferir) |
| Ficha e janela Oferta | 64 + 94 de/por honesto (`work/s435/preco56/esboco_94_*`) + 96c "Na loja e no site" (`work/s435/oferta96/esboco_96c_*`) | v637 | — |
| Atacado (margens) | 65 + 65b · `work/s435/titan/esboco_65*` | v638 | — |
| Ferramentas | 66 · `work/s435/titan/esboco_66*` + E se…? fica "dólar, fornecedor, cupom e mais" (25/11, `work/esbocos/ese-texto-inteiro/`) | v639 | — |
| Histórico do Titan | 67 · `work/s435/titan/esboco_67*` | a conferir (não achei a versão) | — |
| Preço de mercado | 95 · `work/s435/preco56/esboco_95_*` | espera | — |
| Titan que aprende o mercado | APROVADO 27/11 10:31, SEM placar na tela (acertos, erros e lições por dentro, no Histórico do Titan) · `work/esboco/titan/COMO-FAZER-TITAN-MERCADO.md`, `esboco_titan_cambio.jpg`, `esboco_titan_precos.jpg` · cérebro: `work/esboco/cambio/PROPOSTA-TITAN-CAMBIO.md` (teto US$ 10/mês, 27/11 10:21) | **pausa** (27/11 10:37) · depois do cérebro na NUVEM | — |
| Escada de preços | 77 · `work/s435/escada/esboco_77_*` (degraus de G$ 10.000) | espera (vai com o Completar peça) | — |

### Vender
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Catálogo | 104 (2 colunas) + 96 v5 (`work/s435/oferta96/esboco_96_oferta_na_loja_v5_*`: oferta vale na loja e no site, sem opções de desconto na peça em oferta) | 104 v632 · 96 espera | D02 · D09 (16a) |
| Compartilhar peças | "Separado para você" FICA (link `lafouch.com/s/REF.REF~Nome`, par do compartilhar de várias peças; dono 19/11 12:19 — não mexer) | publicado | — |
| Peça aberta no Catálogo | 147 (um título, um voltar) | v562 | D09 (15a, a conferir) |
| Carrinho e janela Desconto | **98 v6** · `work/s435/oferta96/esboco_98_carrinho_simples_v6_*` | espera (Parte 5; depende da NUVEM) | — |
| Pagamento | 96d v2 (`esboco_96d_pagamento_cliente_v2_*`) + 93 tudo arredondado (`work/s435/preco56/esboco_93_*`) | espera (Parte 5) | — |
| Depois da venda | 96f v2 (`esboco_96f_depois_da_venda_v2_*`): só o aviso "Presente de 10% na conta da Ana" | espera (Parte 5) | — |
| Lembrete do kit | 99d v2, quadros 2 e 3 (`work/s435/lote99/esboco_99d_presentes_da_data_v2_*`) | espera | — |

### Peças
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Peças (grupo) | 48a · `work/s435/compras/esboco_48a*` | v629 | D02 |
| Inventário | 52b/52d/52e + 58h · `work/s435/implementar/COMO-FAZER-INVENTARIO-52.md` | v625–v628 | D09 (8a: falta "Parados e sobrando") |
| Ficha da peça | 134 + 136a (19/11), com o voltar 149v | publicado antes de 23/11 (versão a conferir) | D09 (7a/7b, a conferir) |
| Adicionar | **44a** · `work/s435/cadastro/esboco_44a_adicionar.jpg` (janela de baixo) | v634 com desvio | **D04** |
| Chegou mercadoria | troca o conteúdo da mesma janela, etapa "‹ Adicionar" (44/88) | v634 com desvio | **D04** |
| Nova peça (Preencher à mão) | 44b/44c + 88 passos 1 e 2 · `work/s435/cadastro/esboco_44*`, `work/s435/duasportas/esboco_88_*` ("Continuar · cores"; cada cor "sem foto") | v634 | D04 (janela) |
| Estúdio | 43 (`work/s435/giro/COMO-FAZER-43.md`: tela do grupo Peças com "‹ PEÇAS", "?" redondo, barra de baixo, sem "×") + 45 fluxo + 88 passos 3 e 4 | **fora** até o dono liberar · o app de hoje é o ANTIGO (abre por cima com "?" e "×", ESBOCO 25/11 10:27) | (antigo, não é D) |
| Compras | 51 + 51b · `work/s435/implementar/COMO-FAZER-COMPRAS-51.md` | v629–v631 | D09 (9a vagas repetidas) |
| Fornecedores | **89b** · `work/s435/pendentes/esboco_89b_*` (menos a frase do título, 24/11) | v633 | D02 |

### Dinheiro
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Caixa | 86 v2 + 104 · Objetivos com "+" redondo | v632 com desvio | **D03** |
| Pode tirar e imprevistos | 79 v4 · `work/s435/gavetas/esboco_79_*` | espera (Parte 6) | — |
| Reservas | 86 v2 | v632 | D02 · D09 (12a, 13b) |
| Despesas | 86 v2 ("+" redondo; "venceu há 9 dias · sem valor") | v632 com desvio | **D03** · D08 |
| Câmbio | 62 (só o dólar e as trocas) + 135i | v636 | D09 (12a) |
| Lucro real | 99b v2 · `work/s435/lote99/esboco_99b_lucro_real_v2_*` (linha "Descontos") | espera (Parte 6) | — |

### Resultados, Clientes, Atacado
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Resultados (grupo), Dashboard | 65f (Desempenho do mês ⌄, Curva ABC ⌄) | v628 | D02 |
| Histórico | 86 v2 | v632 | D08 (linha quebra) |
| Clientes | 133a/133j (19/11) + tela vazia P5 | publicado antes de 23/11 (versão a conferir) | D01 · D02 |
| Atacado (lojistas) | 135c ("+" redondo, tela vazia) | publicado antes de 23/11 com desvio | **D03** · D01 · D02 · D09 (21b) |

### Site (no app), Marketing
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Site (grupo) | B3 "Resumo" (v572) | publicado | D02 · D09 (20b ícone) |
| Pedidos online | 46c (`work/s435/switch/esboco_46c_pedidos.jpg`) + 74r | v633 / v640 | — |
| Painel do site no app | 58a–58h (vai no item 67) **+ 26a APROVADO (30/11 11:32)**: no Resumo (58a), em AGORA, a linha "Avaliações · N nova · N no Início ›"; em Site › Avaliações (58g), cada Publicada na ordem da v5 (estrelas e data → nome · cidade · peça → texto) com a chave "Destacar no Início" — só liga com nota 4 ou 5, frase de 40 a 160 letras e peça à venda; senão apagada com o motivo em amarelo; "N de 5 no Início"; ao ligar a 6ª o app pergunta qual sai; peça repetida = aviso; a frase nunca se edita; nuvem: "destaque" só o dono muda · `work/ideias/26-destacar/esboco-26a-app-avaliacoes.jpg` (app58.py) | espera |
| Semp · Marketing › Criar | Semp parte 1 APROVADA 26/11 11:29 (`work/esboco/semp/esboco_S1*`, `COMO-FAZER-SEMP-1-CRIAR.md`) e parte 2 (Estúdio ↔ Marketing) guardada · decisões de 25/11 (Flow, elenco, agenda, "o Marketing de hoje tem botões demais") na lista viva | **gaveta** (dono 26/11 11:51) | — |
| Marketing do Semp | 70 / 70b / 73s · `work/s435/semp/esboco_70*`, `esboco_73s_*`, `COMO-FAZER-MARKETING-70.md`; Destaque da semana 71 (= 68 / 53, `work/s435/implementar/COMO-FAZER-DESTAQUE-53.md`) | **gaveta** junto com o resto do Semp (dono 29/11 16:11: na hora de implementar, os robôs viram IAs da colmeia S.T.E.L.L.A) | D09 (23a) |
| Cartões | 96e (`esboco_96e_*`) + 97a (`esboco_97a_*`) + regras do cupom Próxima compra e das datas festivas (dono 23/11 09:36–09:37: ganha, não se dá; um por vez; 7 dias + 30 dias; não soma; o Titan decide 5% ou 10%; na data, gesto e não desconto maior) | espera (Parte 7) | — |
| Temática, Natal e Kits | 103 v3 (`work/s435/lote99/esboco_103_natal_e_kits_v3_*`: toda data com ›) + 106 ofertas da data (`work/s435/ofertasdata/esboco_106_*`) | espera (Parte 7) | — |
| Para presente | 67 v4 | esboço pronto — esperando o dono | — |

### Ajustes
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Ajustes | 46d (`work/s435/switch/esboco_46d_ajustes.jpg`) + 89a: Contas ligadas e Este aparelho. **Instagram sem ⌄ FICA** (linha só de estado; "por enquanto não faz nada porque não tenho Instagram", dono 25/11 08:13 e 09:55) + **sem Tema, o app só no escuro (APROVADO 02/12 12:02)**: sai a linha "Tema" e todo o claro · `work/esbocos/ajustes-sem-tema/` (esboco.jpg + mudanca.patch + COMO-FAZER.md) | v633 (sem Tema: a implementar) | — |
| Cópias e nuvem (aberta) | 82 (campos) + 86 v2 (linhas) | v632/v633 | **D06** |
| Janela "Arquivo de backup" | esboço `work/esbocos/backup-janela/` (29/11: Exportar e Importar em linhas; sai o Voltar no tempo enxertado) | esboço pronto — esperando o dono (Fila 111) | **D06** |
| Segurança, Atualização | 83, 86 v2 | v632 | D06 (4e, 4f) |

## 3. Aprovado como caminho, sem tela ainda (não é para implementar sem o dono)
- Modularização (27/11 10:40): `work/esboco/modular/PLANO-MODULAR.md`.
- Atualização ao vivo + canal de teste (Fase 2): `work/esboco/atualiza/COMO-FAZER-ATUALIZA-AO-VIVO.md`, `work/ideias/COMO-FAZER-CANAL-DE-TESTE.md` (APP fazendo a v642).
- Lista viva só com o último aprovado (28/11 22:10): depois da Fase 3.
- Colmeia S.T.E.L.L.A, falar com o Semp e o Titan, vozes (28/11): ideias, sem esboço.
- **Argus na colmeia S.T.E.L.L.A (decisão do dono 01/12 07:55, substitui a de 28/11 22:42 "Argus fora, fiscal independente"):** o Argus faz parte da colmeia como o segurança sério, fechado com todos, que cuida e protege — senta à Mesa (retrato próprio), vê tudo e só informa; continua independente nas regras (não aprende as lições dos outros; ninguém da colmeia muda as regras dele nem o cala; só o dono manda nele); barra o erro de qualquer um antes de chegar ao dono ou ao cliente, avisando com respeito. Ganha inteligência de IA para enxergar melhor (completa × parcial, par de olhos de IA PC→Groq→Claude, de onde vem a falha, resumo de 5 linhas), mas a decisão de travar fica nas regras fixas e nos olhos que medem. Teto da IA do Argus: US$ 10/mês. O resto do Argus novo (30 olhos que se completam, mapa das falhas com 2 olhos por tipo) o dono ainda está elaborando — nada implementado.
- **Comunicação entre os robôs (dono 28/11 22:42; nomes e Argus atualizados 02/12 12:30):** separados no trabalho (papel, cérebro e lições próprios), unidos na base (uma verdade só: dados, catálogo, regras); comunicar "do jeito correto". Semp↔Titan (campanhas × margem/estoque/câmbio; peças paradas; oferta discreta de luxo) · Titan→Lulinet (Luna) (preços, cupons, regras; desconto fora da regra vai ao Titan e ao dono) · Lulinet (Luna)→Semp (o que as clientes perguntam/procuram) · Laulinet (Lana)→Lulinet (Luna) (grau estimado e formato quando a cliente quer comprar) · Laulinet (Lana)→Semp (só totais, sem nomes) · Laulinet (Lana)→Titan (graus mais comuns → estoque de leitura) · Titan→Laulinet (Lana) (graus em estoque, informar sem empurrar) · venda volta como lição de calibragem (só números gerais, sem dado de saúde por nome). Argus: na colmeia, vê tudo e só informa (linha acima); Elia à parte (só o dono). Tudo passa pela central da Stella, visível só ao dono; mudança de preço/regra/cupom só com o "sim" dele e a digital (modo visita, linha da Mesa).
- Elia (29/11 16:15): IA só do dono, para conversar e se aproximar do Senhor, com o versículo do dia (texto exato da tradução escolhida). Sem esboço.
- Foto de perfil da cliente (ideia do dono 30/11 13:44–13:47, NA GAVETA, sem esboço): a cliente toca no círculo do perfil na Minha conta e tira a foto com a câmera que o site já tem (opcional); permissões separadas e desmarcadas (perfil · avaliações públicas); termos de uso da imagem atualizados com consentimento claro; aparece direto nas avaliações (sem aprovação do dono); AUTORIDADE TOTAL da cliente: a foto mora num lugar só (as avaliações só guardam quem escreveu), remover = o arquivo e as miniaturas apagados e a foto some de tudo na hora; nunca copiada para posts/Semp; sem foto = a inicial num círculo; menores sem foto pública; prova no Argus da remoção.
- Orçamento por valor no Atacado (ideia do dono 30/11 14:42, NA GAVETA, sem esboço): na ficha do lojista, o dono monta um orçamento especial a partir do quanto ele tem para gastar (ex.: US$ 200 · 300 · 400) — escolhe as peças e vê o que sobra do valor; o orçamento fica guardado na ficha do lojista. Dono gostou (14:48) das 3 propostas da ESBOCO: o Titan sugere a montagem dentro do valor (giro, estoque, mínimo do atacado, margem) e mostra quanto sobra · validade por causa do câmbio (e, se quiser, peças separadas no estoque nesse período) · envio por link/PDF de luxo no WhatsApp e "fazer de novo" no mês seguinte. CUIDADO do dono: nada de duplicados na aba Atacado — refazer ou ajustar atualiza o orçamento que já existe (um por lojista e por vez), nunca cria outro igual.
- Argus repartido (ideia do dono 30/11 15:39–15:45, NA GAVETA, sem esboço; o dono tem medo de quebrar o Argus, que está eficiente): UM Argus só que reparte a porta em pacotes que rodam juntos (claro, escuro, letras, aparelhos); com o computador do dono ligado, os pacotes de desenho rodam lá (Linux no WSL, ambiente idêntico ao daqui); desligado, tudo aqui; a medida de tempo sempre numa máquina só (nova × publicada lado a lado; freio de processador para imitar celular fraco); Android e nuvem aqui; selo só se todos os pacotes passarem; pacote que falhar ou cair roda de novo aqui. Chega só depois de rodar numa cópia lado a lado com o Argus de hoje e dar o MESMO resultado várias vezes, com backup.
- Teste ao vivo no celular — **APROVADO pelo dono 03/12 17:39 ("Aprovado, vamos lá"), PRIORIDADE MÁXIMA: antes de qualquer outra coisa ("isso permite que todo o resto flua")**. Esboço: work/esbocos/teste-ao-vivo/ (esboco_teste_ao_vivo_escuro.jpg + COMO-FAZER.md): Ajustes › Este aparelho › "Testar com o Claude" (só no LaFouch Teste) → código de 6 números (60 min, "Novo código") → a sessão entra na sala da nuvem de teste → roteiro no vocabulário fechado (aba, toca, rola, digita, espera, coleta, foto; nada de código da nuvem) → a faixa do canal fica verde "CLAUDE TESTANDO n/N" (tocar abre a janela com "Parar o teste") → no fim só o resumo + as fotos do que deu diferente. Sem senha nem chave; 5 códigos errados bloqueiam; tudo some em 1 h. Ordem: NUVEM (sala + função + regras) → ESBOCO (Argus fala com a sala; montável refeito só no escuro sobre a v643) → APP (linha, janela, faixa, condutor, foto da tela). Fila 123. **Ajuste APROVADO 03/12 21:59:** ícone de COPIAR na janela do código (botão redondo de 44 px ao lado do número, que fica no eixo da janela; copia a mensagem pronta 'Claude, entra no Teste ao vivo do LaFouch Teste (vNNN) com o código NNNNNN — vale até HH:MM.'; aviso verde 'Copiado: cole para o Claude', numa linha; 'Novo código' com 32 px acima, para o aviso não encostar no 'Vale por') + conserto por dentro da janela que abria e fechava no mesmo toque (src/97-janela.js: tocar fora = toque que começa no fundo). Esboço montável: work/esbocos/teste-ao-vivo-copiar/ (base 6d6dcff29). **Super patch partes 1+2 APROVADAS 04/12 00:24** (Fila 124): mouse do Claude + "Fale com o Claude" no Teste ao vivo; Vozes (ferramenta da Stella) dentro da Central › Máquinas aprovada — `work/esbocos/super-patch/`. **Chat do laboratório REFEITO, APROVADO 04/12 02:05 (provisório, emergência):** um painel, dois estados — `work/esbocos/super-patch/esboco_chat_refeito.jpg`.
- Setor voz do Argus no PC do dono (ideia 30/11 17:37–17:39, NA GAVETA): conferir as vozes no PC (som não muda entre Windows e Linux); o Argus de TELAS fica na nuvem, onde os Retratos foram feitos (no Windows as letras desenham diferente).
- Tomada inteligente (ideia 30/11 17:40–17:42, NA GAVETA; amplia a tomada única de 28/11): cada tarefa vai ao cérebro certo (Claude = decisões do Titan e estudos do Semp · Groq = conversa, atendimento, legendas · cérebro PEQUENO na 4060 Ti = reserva quando o Groq cai ou o limite acaba); prioridade (cliente esperando e o dono primeiro; pesado de madrugada); UMA fila da placa (voz e ouvido carregados no horário da loja, o resto carrega e descarrega na ordem; 8 GB sem estourar); plano B automático Groq → local → Haiku (frase nova sem o PC sai em texto, a voz nunca troca). Placa futura, se o dono quiser: 16 GB (RTX 5060 Ti) já dispensa a fila; a mesma tomada só passa a deixar mais coisa carregada.

## 3b. Decisões pendentes do dono (anotadas, sem resposta ainda)
- "Gerenciar grupo ›" abre janela de baixo (48a) × regra 16: o dono pediu o esboço da opção "sem ›" (29/11 16:20) → `work/esbocos/gerenciar-grupo/`, Fila 109, esperando o dono.
- Lote 1 dos retratos (dono 25/11 08:13): ficam como hoje a bolinha amarela, Instagram sem ⌄, sem ★, sem rótulo FERRAMENTAS e "Contas" maiúscula — decidido; nada pendente.

## 4. Não implementar (superados, reprovados, na gaveta) — tudo em work/obsoletos/
- **Superados:** 55, 65d, 78, 97b, 99a, 99c, 99d (janela), 100 acetinado, 102, 96 v1–v4, 98 v1–v5, 49b/49c, 50, 74 (pelo 74r), 81c.
- **Reprovados:** 36 logo leve, 49a, 76c, 76d, 72c/72d.
- **Gaveta (dono 26/11 11:51):** Semp 1 (criar) e Semp 2 (Estúdio) · `work/esboco/semp/`.
- **Os aprovados de 18–19/11 (132–150):** entraram no "implementar tudo" (v563–v624) ou foram trocados pelas varreduras 80–89 (23/11). O mapa antigo com eles está em `work/obsoletos/APP-MAPA-19-11.md`.

## 5. Argus (aprovado, por dentro do conferidor — não muda tela)
- 30/11 09:16 (dono): nomes — **Retrato** = a tela como está hoje (o app/site como está; trava se mudar) · **Projeto** = o esboço aprovado ainda não implementado (o Argus avisa "falta implementar"; implementado com OK ESBOCO, o Projeto vira Retrato). Refazer os Retratos velhos e fazer os Projetos de tudo que está aprovado: sessão RETRATOS (`work/stella/robos/argus/PROMPT-SETOR-RETRATOS.md`).
- 30/11 08:30 (dono: "aprovado"): (1) letra grande — o Argus anota o valor como o navegador guardou (19.5px, não 19.50px), cresce UMA vez; (2) tempo de mentira (fake-timers, BSD) desde o primeiro instante na FOTO: relógio, temporizadores e animações do CSS só andam quando o Argus manda (abre e avança 3 s em passos de 0,1 s); relógio de verdade nos testes de tempo e toque; animação = avança 1 s, confere, avança; retratos que mexem sozinhas regravadas uma vez; (3) coleta do Android: resultado de cada passo gravado (passo que falha = não conferido com motivo), espera a tela parar (não 1,2 s fixo), sem internet por proxy morto (o aparelho segue "conectado", sem a faixa "sem internet").
- 30/11 07:30: prova "borda com meio pixel" (border/outline/anel com número quebrado = FALHA) · borda comparada em pontos do aparelho no Android · relógio parado de verdade na FOTO e adiantado pelo Argus em passos nos testes de movimento · letra grande cresce UMA vez só (prova).
- Toque de dedo (25/11 08:13: `work/esbocos/argus-toque-de-dedo.jpg`) · letra Roboto nas telas de celular (25/11 10:07, `letra-roboto*.jpg`; já no `motor/abrir.py`) · sinal × destino (25/11 10:07, `argus-sinal-destino.jpg`) · defeitos conhecidos só avisam, defeito novo trava (28/11 16:55) · mapa dos aprovados (29/11, `motor/mapa.py`) · versão montada (29/11, `setor_app/versao.py`).

## 5b. Ferramentas de hoje
- Simulador e retratos: Argus (`work/stella/robos/argus/LEIA.md`; abrir o app: `work/stella/robos/argus/motor/abrir.py`). O `aprovados.py`, o `base_app.py` e o `ap.py` antigos foram aposentados em 24/11 (obsoletos).
- Conferência rápida do app publicado: `work/s435/desvios/ap2.py`, `checa.py`, `fotos.py`.
- Botões de cada tela: `docs/APP-BOTOES.md` (19/11, antigo; o Argus explorador é o atual).

## S. SITE (lafouch.com) — o mesmo mapa, a parte do site
O detalhe de cada bloco mora no "como fazer" da sessão (IDEIAS em `work/ideias/`, SITE em `work/s429/`). Aqui fica a linha do "certo" de cada página e para onde apontar.
Como o código do site funciona: `docs/SITE-COMO-FUNCIONA.md` e `docs/ATLAS-SITE.md` (não repetem este mapa).
No ar: site **1795685498** (catalogo 17f3e97, 26/11). Retratos do Argus: 59, do site de hoje (aprovadas 28/11 16:55; falta gravar o campo de aprovação — ver o "continuar daqui" da RETRATOS).

### S1. Ambiente e regras do site inteiro (o mais novo vale)
| Regra | Último aprovado / onde | Estado |
|---|---|---|
| Onde o site mora (sem GitHub) | Continua na **Cloudflare Pages**, publicado **direto do PC do dono** (sem o GitHub no meio); fotos e vídeos do site: a NUVEM escolhe (Firebase Storage ou Cloudflare), num lugar só | aprovado 03/12 12:08 · fazer: sessão do PC prepara o caminho; SITE publica por ele; NUVEM troca o destino do midia.js |
| Cor no site | Logo em versão escura **#5A2443** no site; ação ("o que se toca": botão principal, ‹ voltar, links, número da sacola, links do rodapé) **#5A2443**; a oficial #943D6F fica na placa, sacola e Instagram (dono 29/11 12:18) · `work/ideias/19-provador/luxo/COMO-FAZER-B1.md` fatia 1 | Fila 34 · implementar |
| Fundos e cores de apoio | Papel #F4EEEC só no que é de OLHAR (Início, página da peça, catálogo); **papel claro #F9F6F5** em tudo o que se USA (topo sempre, camadas, sacola, entrega, pagamento, conta, ferramentas); topo e camadas com o MESMO fundo; pedra #E9DFDC no cartão da peça; tinta #2A1F27; **cinza #72656D** (4,82:1); vinho #5A2443 no logo e nas ações; a oficial #943D6F só em itens físicos (dono 29/11 15:20–16:04) · `work/ideias/16-padrao-luxo/ESTUDO.md` §46–47, `work/ideias/21-movimento/esboco-21c*`, `esboco-21d*` | aprovado · implementar (base visual) |
| Botão principal | Cheio #5A2443, cantos 2 px, Inter 500 13 px caixa alta .12em, "ADICIONAR À SACOLA" (29/11 12:10–12:58; fatia 2 do B1); **52 px na peça; 44 px nas telas de formulário e ferramentas** (Minha conta, 29/11 19:29; 56 px só no teste de leitura, público de mais idade) | Fila 34 |
| Bolinhas | Regra única no site inteiro: medida da capa 8·16·24; neutras (branco translúcido sobre foto, tinta translúcida no papel); vinho só no logo e no que se toca (29/11 13:11, fatia 14) | Fila 34 |
| Identidade "revista" | Revista no conteúdo, função clara no resto; a folha; o choque é a divisão; ferramenta ≠ revista · `work/ideias/18-inicio-inteiro/APROVADOS-INICIO.md` | aprovado |
| Nomes e cores das peças (Semp) | Nome francês próprio por peça + frase de efeito; cor = uma palavra de material precioso (26–27/11) · APROVADOS-INICIO.md | aprovado |
| Imagens fixas × ligadas à peça | Guias com foto fixa; blocos ligados a uma peça acompanham a peça (28/11 06:15–06:18) · APROVADOS-INICIO.md | aprovado |
| Fotos do Semp | Padrão 3/4 com a peça inteira (29/11 12:58); regras de esgotado (28/11 08:11) | aprovado |
| Últimas unidades | Estilo calmo; NUNCA "não volta" (28/11 08:02); uma função só (achado 28/11 08:04 → modularização) | Fase 4 |
| WhatsApp → Atendente de IA | Atendente no lugar do WhatsApp, mesmo lugar e tamanho em todas as páginas (28/11 16:46, v94) · APROVADOS-INICIO.md · **movimento da esfera (30/11 08:39)**: dá UMA volta ao aparecer e para na imagem aprovada; a parada é SEMPRE no fim do ciclo, nunca no meio (dono 30/11 08:40) — a v93 começa e termina na imagem aprovada, então não há pulo; o limite de 5 s vem de o ciclo inteiro durar ≤ 5 s (a v93 de 5,7 s tocada um pouco mais rápido), não de cortar; volta a girar enquanto a atendente fala ou escreve e, no PC, ao passar o mouse — quando ela termina de falar ou o mouse sai, a esfera completa o ciclo em andamento e só então para; reduzir movimento = sempre parada (WCAG 2.2.2) | Fila 31 · depois da modularização |
| Movimento do site inteiro | **Camadas** (menu, busca, conta, sacola) DESCEM do topo em 0,7 s, curva cubic-bezier(.165,.84,.44,1), transform (nada de clip-path), fio vinho 2 px na borda da frente, conteúdo 250 ms depois (450 ms) e some primeiro (200 ms) ao fechar; foco: logo, ícones e botões flutuantes somem; o ✕ no lugar da sacola entra girando ¼ de volta; volta ao mesmo ponto da rolagem (29/11 15:34–16:04) · `work/ideias/21-movimento/` (camada-desce.js v3, DECISOES.md) — substitui 61/61c · **Páginas** (peça, Comparar, catálogo): navegação EDITORIAL — a atual se apaga e a nova acende no lugar em três tempos (foto subindo 8 px · nome e preço · o resto), ~0,8 s, as duas se cruzam (nunca tela vazia), 60 quadros/s, só opacidade e transform; voltar = o inverso, mesmo tempo (30/11 01:47, CONDIÇÃO: muita fluidez) · `work/ideias/19-provador/luxo/esboco-B2-navegacao-editorial.mp4` · **Abrir no lugar (⌄)**: a folha cresce por cima, nada some, ⌄ gira para ⌃; nível dentro de nível fecha junto, a folha desce UMA vez (30/11 01:28–01:37) · `esboco-B2-tamanho-ideal.mp4` · reduzir movimento: só aparece/some em 150 ms · **Revelar ao rolar (21g, 30/11 03:22)**: cada bloco do Início entra UMA vez ao aparecer (opacidade + sobe 8 px, 420 ms, a curva única) e cada foto surge do borrado para a nítida no espaço já reservado (nada pula); saem o sininho e a bolinha pulsando do botão flutuante; reduzir movimento = nada se mexe · `work/ideias/21-movimento/esboco-21g-revelar-ao-rolar.mp4` (sobras/revela.py) | aprovado · implementar (movimento) |
| Vídeo cinema e som | Vídeo dentro da página: entra sozinho, mudo, laço 6–10 s quando meio visível, para ao sair; UM ícone II/▶ translúcido no canto de cima à direita e toque no filme pausa; som só quando o Semp marca "com som" (liga/desliga, sem volume); família do som = mesmo ícone traço fino para filme, Lana e Luna, sem círculo no papel e com círculo translúcido sobre imagem, escolha lembrada uma vez (29/11 16:25–16:33) · `work/ideias/21-movimento/cinema.js`, `esboco-21e*`, `esboco-21f*` | aprovado · implementar |
| Letra | Fraunces 400 (arquivo completo de @fontsource; o subconjunto "titulos" dava letra errada) e 500–600; poucos tamanhos por tela (título 24–28, texto 15, botão 13 caixa alta) (29/11) · `work/ideias/16-padrao-luxo/ESTUDO.md` §51 | aprovado |
| Marca nos textos | Sempre "La Fouch", separado (29/11 19:33) | aprovado |
| Família de botões, cor e formato (23/11) | 75 (09q acetinado) · 87 (cor oficial) · 88 (canto "Lente" 14 px) — **superados pelo B1 de 29/11** (dono 30/11 08:43: "sempre a regra do mais novo") | superado |

### S2. Página por página
| Página | Último aprovado | Estado |
|---|---|---|
| Início | Redesenho inteiro (capa Margaux/Odéon, faixa colada com Provador e Teste de leitura, Feminino \| Masculino, Novidades e Os mais pedidos 2 por bloco, Lucien, Para lojistas, rodapé) · `work/ideias/18-inicio-inteiro/APROVADOS-INICIO.md` · **ORDEM aprovada (30/11 07:27)**: capa · faixa · Para cada uso · Novidades · Lucien · Feminino | Masculino · Os mais pedidos · Como fica no rosto · Quem já usa · lojistas · avisos · rodapé (`work/ideias/25-ordem-inicio/inventario-ordem-inicio.jpg`); **+ 4 consertos APROVADOS (30/11 07:48)**: (1) Para cada uso em MOSAICO opção A — Solar grande à esquerda, Leitura e Armações empilhadas à direita, ~320 px, nome em Fraunces sobre a foto SEM flecha (dono 07:36), fotos pela ficha do ESTUDO §58 (vertical 3:4, rosto no terço de cima, terço de baixo calmo, pequenas bem fechadas); (2) uma peça aparece UMA vez — "Os mais pedidos" pula o que já está acima (Novidades, Lucien, Quem já usa) e completa com os próximos mais pedidos (regra num lugar só); (3) "Como fica no rosto" com nome do Semp + "Cor · preço"; (4) avisos com o título "Antes de todo mundo" (es: "Antes que nadie"); (5) EXCEÇÃO aprovada (30/11 08:22): "Como fica no rosto" pode repetir peça já mostrada acima (é a peça viva, no rosto — reforça a vontade); ordem dos vídeos: primeiro os de peças que ainda não apareceram no Início, depois os repetidos; nunca vídeo de peça que não existe; (6) Feminino | Masculino também SEM flecha (dono 30/11 08:33), igual ao Para cada uso; ficha de foto do Semp APROVADA (30/11 08:39) para as 5 fotos desses dois blocos: vertical 3:4 (1800 × 2400), rosto e óculos no tracejado, terço de baixo calmo (nome + véu), pequenas bem fechadas · `work/ideias/25-ordem-inicio/esboco-25c-ficha-de-foto.jpg` · `work/ideias/25-ordem-inicio/` (esboco-25a, esboco-25b, ordem.js) | conceito · implementar com o redesenho (depois do Semp) |
| Página da peça | **B1 v21 de luxo** (29/11 12:58) · `work/ideias/19-provador/luxo/COMO-FAZER-B1.md` (14 fatias) **+ Avaliações v5** (29/11 14:46: seção sempre depois do vídeo; nota só com 5+; 3 mais recentes + "Ver todas as N ›"; sem barras, filtro nem selo; sem seção com 0) · `work/ideias/20-avaliacoes/` **+ vídeo cinema** (S1) | Fila 34 · implementar |
| Provador virtual | Parte 1 (28/11 23:50) + **B2 parado APROVADO 30/11 01:01**: instantâneo (a armação entra no rosto ao abrir e acompanha a cabeça; sem "Olhe de frente", sem 2 s, sem "Vire o rosto devagar"); foto limpa; "Deslize para provar"; UMA fileira contínua (Esta peça · Você viu, últimas 4 · Combinam com você ● · Outras peças), armações inteiras 4 por vez, bolinhas centradas; nome · cor · preço e "Ver a peça ›" na mesma linha; "Comparar ›" na linha do rosto; Comparar AUTOMÁTICO (combinam + provadas), "Tirar" com DESFAZER 5 s (vale para Comparar e Você viu); sem coração; foto do Comparar = a pose dela, sozinha, + tocar na imagem tira (dica uma vez só); tamanho ideal e Medidas abrem no lugar · `work/ideias/19-provador/luxo/esboco-B2-provador-1.jpg`, `-2.jpg`, `b2-prop.js` (o resto em APROVADOS-PROVADOR.md e FALTA-APROVAR 30/11 00:30–01:37) · **sem câmera (dono 30/11 10:58–11:04, substitui a regra das 08:43)**: aparelho sem câmera (PC sem webcam) = o botão do Provador NÃO aparece; sem foto da galeria; câmera bloqueada = tela "Libere a câmera para provar" com o desenho do navegador dela e os 3 toques (Android: ícone ao lado do endereço › Configurações do site › Câmera › Permitir; iPhone: ícone ao lado do endereço › Ajustes do site › Câmera › Permitir, desenho conforme a versão do iOS), "JÁ LIBEREI" tenta de novo, "Agora não" volta à peça — **APROVADO 30/11 11:39** · `work/ideias/28-provador-sem-camera/esboco-28b-camera-bloqueada.jpg` **+ 28c APROVADO 30/11 11:41**: o site distingue pela resposta do navegador — sem câmera = sem o botão; bloqueada no SITE = guia do navegador (28b); bloqueada no CELULAR (sistema tirou a câmera do Chrome/Safari) = guia das Configurações (Android: Apps › Chrome › Permissões › Câmera › Permitir) / Ajustes (iPhone: Apps › Safari › Câmera › Permitir); câmera EM USO = "A câmera está em uso" + TENTAR DE NOVO; navegador que esconde as câmeras mostra o botão e cai num destes casos · `esboco-28c-camera-sistema-e-em-uso.jpg` · conferir num Android e num iPhone de verdade antes de publicar | Fila 33 · implementar (a conferir no celular: acompanhar liso e as fotos do Comparar) |
| Formato do rosto (Descubra seu formato) | IDEIAS 01 (21/11 17:25) — **substituído pelo Provador** (28/11 23:50) · **a tela SAI** (30/11 03:22): todo link para ela ("Qual óculos combina com o meu rosto?") abre o Provador; falta resolver quem não tem câmera ou não autoriza (estudo) | superado · implementar (tirar) |
| Guias e dúvidas (Ajuda › Dúvidas frequentes · Dicas e cuidados · guias) | **24a + 24b + 24c** (30/11 03:22): Dúvidas e Dicas com a MESMA linha fina (Inter 15 tinta, 56 px, linha em cima e embaixo), sem óculos, caixa, rótulo nem frase de baixo; só a seta muda (Dúvidas ⌄ abre a resposta no lugar, uma aberta por vez · Dicas › abre outra página); "‹ Ajuda" em tinta 15, título Fraunces 24; "sacola" e "Teste de leitura" (sem Mochi); o guia vira PÁGINA com o topo aprovado e "‹ Dicas e cuidados" (navegação editorial), sem "ESCOLHA CERTA", título 24 / subtítulos 20 / texto 15 em tinta, "IMPORTANTE" em quadro fino tinta sem rosa, graus com vírgula; a esfera fica · `work/ideias/24-guias-duvidas/` (guias.js, roda.py, inventario-guias-duvidas.jpg) | aprovado · implementar |
| Menu (celular) | 08g enxuto (22/11 22:47) · `work/ideias/08-menu-luxo/` | espera "implementar" |
| Camadas (menu, busca, conta, sacola) | **21 movimento v3** (29/11 15:34): descem do topo — ver S1 "Movimento". Supera 61/61c (22–23/11) · `work/ideias/21-movimento/` | aprovado · implementar (movimento) |
| Busca | 74 (23/11 00:17 e 00:30) + conteúdo 08l v3 dentro da camada (21) | espera "implementar" |
| Catálogo | **22a** (29/11 16:54): cartão "folha" pedra, nome do Semp, sem coração, referência nem UVC, bolinha de cor só com 2+ cores, "Cor · preço" · `work/ideias/22-padrao-telas/esboco-22a*`, `catalogo.js` | aprovado · implementar |
| Sacola → entrega → pagamento | **22b** (29/11 18:29): papel claro, "Sua sacola" Fraunces 28, etapas em texto, linha de peça sem caixa, − N +, botões cheios vinho em caixa alta, "‹ etapa anterior", Retirar/Delivery de dois lados, linhas finas, PIX em PRETO (manual Pix), sem a esfera · `work/ideias/22-padrao-telas/esboco-22b*`, `sacola.js` · "carrinho" vira "sacola" | aprovado · implementar |
| Minha conta | **22c + 22d** (29/11 19:38): papel claro, sem caixa, abas com traço vinho, campos em linhas finas, SALVAR 44 px, Conta do Google numa linha com "Sair" à DIREITA, Excluir em vermelho, endereços em linha com Editar/Remover, Pedidos e Cartões vazios no padrão ("Você ainda não tem cartão de desconto"), sem WhatsApp · `work/ideias/22-padrao-telas/esboco-22c*`, `esboco-22d*`, `conta.js` · **Avaliar a compra 26c APROVADO (30/11 11:32)**: TAREFA na janela de baixo por cima do pedido entregue (22c: número Fraunces 17, "Avaliar a compra ›"); "Avaliar a compra" Fraunces 24, a peça (nome do Semp + cor), estrelas em tinta, "Conte como ficou (opcional)" em linha fina com o texto na linha, botão "ENVIAR" (cheio, vinho profundo, 2 px), embaixo a frase de como aparece (primeiro nome, inicial e cidade) + "Termos e privacidade" — SEM chave de permissão (enviar = aceitar); depois de enviar, na mesma janela: o formulário se apaga e "Obrigado, María." / "Ficamos felizes que a <peça> tenha encontrado você." / quando aparece acende no lugar (as duas trocas se cruzam, a janela nunca fica vazia, altura na curva aprovada); fecha arrastando/tocando fora numa descida só; nunca volta sozinha; o pedido passa a mostrar "Opinião enviada ✓" · `work/ideias/26-destacar/esboco-26c-avaliar-janela.jpg` + `.mp4` (video.js = o tempo de cada passo) | aprovado · implementar |
| Teste de leitura (Lana, antiga Mochi) | Conversa **23d** aprovada (29/11 22:48): Lana em cima, motor de verdade (tchau, ajusta os óculos, bandeja de lentes, ponteiro), 5 etapas (perto/longe, idade, preparar, medida em régua fixa, resultado com VER ÓCULOS e GUARDAR MEU GRAU), a Luna por trás · `work/ideias/23-ferramentas/ROTEIRO-LANA.md`, `esboco-23d-conversa-lana-real.mp4` | gaveta: depende da Lana virar IA (Groq + vozes do PC) e da reformulação dela |
| Idioma e rodapé | 73b (23/11 11:28) | espera "implementar" |
| Temáticas | 12e (6 datas na cor oficial profunda) + 95 sem enfeite (24/11 00:35–00:38: IMPLEMENTAR) + 64 campanha + 65 efeito do evento (06d) · `work/ideias/12-tematica-base/`, `06-tematica/` | Fila do SITE, na ordem |
| Seleção da data | 66 / 29a DESCARTADOS (dono 30/11 10:58): TODAS as temáticas (e a Coleção da data) serão reformuladas do ZERO depois que as famílias estiverem estruturadas e o design instalado | depois da modularização |
| Prévias de link | 15c (rosé suave, só a foto) · esboço pronto — esperando o dono | esperando |
| PC estilo Madë | 72 — **OBSOLETO** (dono 30/11 10:08): superado pela página da peça B1 e o topo aprovados; o PC é estudado de novo a partir do celular aprovado | obsoleto |
| Ícone da conta no menu | centralizado (26/11 06:55) · `work/s429/icone-conta-menu/` | implementado, esperando o selo |
| Ano Novo noite | o ícone da conta some do topo (achado da RETRATOS, 28/11) | conserto: esboço primeiro |
| Desconto exato | sem cortar no milhar (NUVEM/dono 24/11) | esboço a fazer |
| Presentes da data no site | pedido 23/11 11:02 (base: 99d do app; cartão de luxo do e-mail) | esboço a fazer |
| Avaliações | v5 APROVADA (29/11 14:46) — está na linha da Página da peça; nunca avaliação inventada · **no Início: "Quem já usa" 20c APROVADO (30/11 06:57)** — depois de "Como fica no rosto" (antes de Para lojistas); carrossel de 3 a 5 blocos INTEIROS da largura da tela, um por vez, para em cada um, bolinhas da regra única, nunca passa sozinho (0 destacadas = sem bloco; 1 = sem bolinhas); cada bloco: nome · cidade → a frase (Inter 15, 40 a 160 letras, sem editar, na língua em que foi escrita) → o cartão da peça comprada (família do Início: folha pedra, nome e cor; tocar = a peça); sem estrelas, sem nota da loja, sem data, sem círculo de inicial; cada bloco uma peça DIFERENTE, de preferência fora das fileiras de cima; só avaliações verdadeiras marcadas "destacar" no app, com o sim da cliente para nome e cidade; PC: 3 blocos lado a lado · `work/ideias/20-avaliacoes/esboco-20c-avaliacoes-inicio.jpg` (inicio/aval-inicio.js) · **foto da cliente:** estudo à parte, depois dos fundamentos e regras (dono 30/11 10:08) | aprovado · implementar com a peça |
| Ferramentas que pegam antes | IDEIAS 04 (22/11 04:55) · `work/ideias/04-ferramentas/ESBOCO.md` | espera "implementar" |
| Canal de teste do site | 6ª parte (28/11 23:59) · `work/ideias/COMO-FAZER-CANAL-DE-TESTE-SITE.md` | depois das 5 fatias do app |
| Painel do site | sai quando tudo estiver no app (58 no app, item 67) | depois |

### S3. Conflitos achados entre aprovados do site (o mais novo vale — CONFIRMADO pelo dono 30/11 08:43: "sempre a regra do mais novo"; não precisa mais perguntar)
- **Botão principal:** 75/87 (23/11: acetinado, cor oficial) e 88 (23/11: canto "Lente" 14 px na família toda) × B1 (29/11: cheio #5A2443, cantos 2 px). Pela regra 7 vale o de 29/11 no site. O 88 também está marcado "SITE e APP": no app, o botão principal é só contorno (100, 23/11 11:25).
- **Cor de ação no site:** 87 (#943D6F) × 29/11 (#5A2443 no que se toca). Vale o de 29/11 no site; no app continua #943D6F (101).
- **Fundo:** 64 (22/11: fundo padrão branco) × B ponte (28/11) × fundos de 29/11 15:20–16:04. Vale o de 29/11 (S1 "Fundos e cores de apoio").
- **Preço do Lucien:** R$ 95 na página × R$ 125 na sacola e no Início (achado 29/11) — conserto por dentro: um preço só, o do cadastro.
- **Fraunces:** no simulador o título do teste de leitura caiu numa letra de fora — conferir o carregamento da fonte (achado 29/11).

## 6. Retratos do Argus × desvios abertos (o Argus lê ESTA tabela: `work/stella/robos/argus/motor/mapa.py`)
As 26 retratos de `work/stella/robos/argus/retratos/app/` foram gravadas do app de 26/11 ("retrato = hoje", dono 26/11 12:28). Onde o retrato guardou um erro, ele está aqui.
**Como fecha um desvio:**
1. A APP conserta (commit sem push) e manda as fotos.
2. A ESBOCO confere as fotos com o esboço da linha da tela (§2) e dá o "OK ESBOCO Dxx".
3. A ESBOCO regrava o retrato desta tela com o app consertado (`retrato.substitui`: a antiga vai para obsoletos) e tira o D desta tabela, no mesmo commit.
4. A APP roda a porta completa, recebe o selo e publica.

Enquanto o D estiver aberto, a porta do app mostra o aviso "desvio aberto" e, se a tela mudar, avisa que a mudança precisa do OK da ESBOCO.
A diferença continua FALHA (nada passa sozinho).

| retrato | tela | desvios abertos |
|---|---|---|
| app-inicio | Início | D08 |
| app-pendencias-notif | Pendências | D07 D01 D02 |
| app-precos-dash | Preços | D01 |
| app-clientes-clientes | Clientes | D01 D02 |
| app-atacado-ata | Atacado | D01 D02 D03 D09 |
| app-caixa | Caixa | D03 |
| app-despesas-desp | Despesas | D03 D08 |
| app-reservas-dash | Reservas | D02 D09 |
| app-cambio-fx | Câmbio | D09 |
| app-catalogo-vendas | Catálogo | D02 D09 |
| app-compras | Compras | D09 |
| app-inventario-estoque | Inventário | D09 |
| app-pecas | Peças | D02 |
| app-site-grp | Site | D02 D09 |
| app-resultados-grp | Resultados | D02 |
| app-ajustes | Ajustes | — |
| app-dashboard-dia | Dashboard | — |
| app-dinheiro-grp | Dinheiro | — |
| app-dinheiro-grp-grupo | Dinheiro › Grupo | — |
| app-pecas-grp-grupo | Peças › Grupo | — |
| app-ferramentas | Preços › Ferramentas | — |
| app-marketing-mkt | Marketing | — |
| app-pedidos-online | Pedidos online | — |
| app-vendas | Vendas | — |
| app-catalogo-vendas-ajustes-do-catalogo | Catálogo › Ajustes do catálogo | — |
| app-catalogo-vendas-ler-haste | Catálogo › Ler haste | — |

**Telas com desvio e SEM retrato** (o explorador do Argus já marca "lugar sem retrato"; o retrato nasce do app consertado, depois do OK ESBOCO):
Regras (D05 D02) · Fornecedores (D02) · Histórico (D08) · Ajustes › Cópias e nuvem, Segurança, Atualização e a janela do backup (D06) · Adicionar e Chegou mercadoria (D04) · Ofertas.
