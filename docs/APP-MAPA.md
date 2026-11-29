# APP — MAPA DOS APROVADOS (o lugar ÚNICO do "certo" do app)
Pedido do dono em 18/11/2026 ("o estudo do app + todos os aprovados num lugar só"). Refeito pela ESBOCO em 29/11/2026, com o "sim" do dono às 15:00.
O mapa de 19/11 tinha parado na v563. Ele está em `work/obsoletos/APP-MAPA-19-11.md` (histórico, não vale).

## 0. Como usar (vale para TODAS as sessões)
- **Uma tela = uma linha:** o ÚLTIMO esboço aprovado dela, o estado no app e o desvio conhecido. Se não está aqui, não está aprovado.
- **Toda aprovação do dono atualiza este mapa no MESMO commit.** Também atualiza a lista viva (`docs/FALTA-APROVAR-15-11.md`), que é o histórico completo, e a memória. Este mapa é o retrato de agora.
- **Aprovado novo substitui o antigo nesta linha.** O antigo vai para `work/obsoletos/` (regra 7).
- **Quem implementa** abre a linha da tela e faz EXATAMENTE o esboço dela + as regras do §1.
- **Quem confere** compara a foto com o esboço da linha.
- **O índice do plano de 23/11** (`work/s435/implementar/PLANO-IMPLEMENTAR-APP-23-11.md`) aponta para cá. A cópia antiga dele está em obsoletos.
- **O Argus lê este mapa** (`work/argus/motor/mapa.py`, desde 29/11). As plantas de 26/11 (`work/argus/plantas/app/`) são o app daquele dia ("planta = hoje"). A §6 diz quais erros cada uma guardou, e a porta avisa até a ESBOCO regravar a planta com o conserto.

## 1. Regras aprovadas que valem para TODAS as telas (aplicar sempre por cima do esboço da tela)
| # | Regra | Esboço / onde está | Estado |
|---|---|---|---|
| 101 | Só a cor da marca troca pela oficial: claro #943d6f; escuro, letra e link #bf8ba9. Fundos, cinzas e avisos ficam. Também a cor solta no CSS (#8d3a69, #8a2f66, #a2447c, #b4528a) | `work/s435/oferta96/esboco_101_so_a_cor_oficial.jpg` | publicado v632 |
| 100 | Botão principal só contorno (o acetinado foi descartado) | decisão 23/11 11:25 | publicado v632 |
| 80/80b | Barras: um trilho 140C | `work/s435/barras/esboco_80_*`, `esboco_80b_*` | publicado v632 |
| 81 | Família dos botões (principal, pequeno, perigo com "Voltar" embaixo). Apagar foto = aviso "Foto na lixeira · Desfazer", sem janela | `work/s435/botoes/esboco_81_*`, `esboco_81b_*` | publicado v632 |
| 82 | Campos em linha fina (a busca fica como está) | `work/s435/varredura/esboco_82_*` | publicado v632 |
| 83 | Textos explicativos saem (lista `work/s435/varredura/TEXTOS-EXPLICATIVOS.md`). **+ dono 24/11 02:28: as frases embaixo do título também saem ("sim, saem")** | `work/s435/varredura/esboco_83_*` (v3) | v632 em parte · **D02** |
| 84 | Ícones: um conjunto, traço 1,6, sem emoji | `work/s435/varredura/icones/esboco_84_*` | publicado v632 |
| 85 | Avisos de dois tipos; o aviso com Desfazer é neutro | `work/s435/varredura/avisos/esboco_85_*` (v2) | publicado v632 |
| 86 | Um rótulo e uma linha de lista (título 16/500 · frase 13/400) | `work/s435/varredura/titulos/esboco_86_*` (v2) | v632 em parte · **D03, D05, D08** |
| 87 | Pílulas ▾ viram linhas com janela | `work/s435/varredura/pilulas/esboco_87_*` | publicado v632 |
| 89a | Bolinha de atenção #e0ac00; texto de atenção #b7791f | `work/s435/pendentes/esboco_89a_*` (v3) | publicado v632 |
| 104 | Tela sem cartão (também Caixa e Vender; catálogo em 2 colunas) | `work/s435/semcartao/esboco_104_*` | publicado v632 |
| 100-traço | Traço da última linha: COM traço sempre, uma regra só para todas as listas (saem `.nvLista .nvL:last-child{border-bottom:0}` e a exceção `#invFim`) | `work/argus/esbocos/traco-ultima-linha/` (25/11 08:13) | espera "implementar" |
| 107 | Estado "sem internet": faixa única abaixo do logo, igual em todas as telas | `work/s435/semnet/` (24/11 11:15) | espera "implementar" |
| 147/voltar | Navegação: "‹ <de onde veio>" em versalete; um voltar só (seta, navegador e Android fazem o mesmo passo) | `work/s434/147-*`; `work/s435/voltar/COMO-FAZER-VOLTAR.md` | v641 · **D00, D01** |
| cartão | Cartão de cupom = o de LUXO do cliente (`functions/email.js luxo()`; componente `work/s435/varredura/cartao_luxo.js`). Pessoal vinho oficial (#562340 → #341527 → #1f0d17); VIP e aniversário preto e ouro; evento na cor do evento; o `.cupCard` simples sai | 98 v5/v6, 103 v3 | espera (Partes 5 e 7) |
| L1–L4, 15, 16, 17 | Alinhamento, mesma função = mesmo botão, três tipos de link, palavras/números/estados | CLAUDE.md | regras fixas |

## 2. Tela por tela (celular; PC e notebook terão design próprio depois)
Estado: "v6xx" = publicado nessa versão · "espera" = aprovado, falta o "implementar" ou a vez · "pausa"/"gaveta" = o dono parou.
Desvio: ver `work/s435/desvios/DESVIOS-24-11.md` (conferido no v641, 29/11).

### Início e Pendências
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Início | Consertos do Início (26/11): quadrados numa linha, mesma altura, subtítulo curto, plural, espaço 16, › iguais · `work/esboco/inicio/COMO-FAZER-INICIO.md`, `esboco_inicio_1/2/3.jpg` (base: 149n 19/11 e Titan no Início) | **pausa** (dono 27/11 10:37: antes a modularização) | D08 (quadrados, "3 venda(s)") |
| Início › aviso | IDEIA 28/11 22:43: "Titan · N coisas" vira "Stella · N coisas", com quem pediu | sem esboço | — |
| Pendências | NENHUM esboço aprovado da tela inteira (só as regras) | precisa de esboço | D07 · D01 (sem "‹ Início") |
| Sino / reserva suspeita | 74r v3 · `work/s435/titan/reserva/esboco_74r_*` | v640 | — |

### Preços (Titan)
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Preços (escritório) | 54 · `work/s435/guardiao/esboco_54_*` (nome Titan) | v635 | D01 (sem "‹ Início") |
| Regras | 62 · `work/s435/titan/esboco_62*` | v636 | **D05** · D02 |
| Ofertas | 63 · `work/s435/titan/esboco_63*` | v637 | D09 (22a texto, a conferir) |
| Ficha e janela Oferta | 64 + 94 de/por honesto (`work/s435/preco56/esboco_94_*`) + 96c "Na loja e no site" (`work/s435/oferta96/esboco_96c_*`) | v637 | — |
| Atacado (margens) | 65 + 65b · `work/s435/titan/esboco_65*` | v638 | — |
| Ferramentas | 66 · `work/s435/titan/esboco_66*` + E se…? fica "dólar, fornecedor, cupom e mais" (25/11, `work/argus/esbocos/ese-texto-inteiro/`) | v639 | — |
| Histórico do Titan | 67 · `work/s435/titan/esboco_67*` | a conferir (não achei a versão) | — |
| Preço de mercado | 95 · `work/s435/preco56/esboco_95_*` | espera | — |
| Titan e câmbio | `work/esboco/titan/COMO-FAZER-TITAN-MERCADO.md`, `esboco_titan_cambio.jpg`, `esboco_titan_precos.jpg` | **pausa** (27/11 10:37) | — |
| Escada de preços | 77 · `work/s435/escada/esboco_77_*` (degraus de G$ 10.000) | espera (vai com o Completar peça) | — |

### Vender
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Catálogo | 104 (2 colunas) + 96 v5 (`work/s435/oferta96/esboco_96_oferta_na_loja_v5_*`: oferta vale na loja e no site, sem opções de desconto na peça em oferta) | 104 v632 · 96 espera | D02 · D09 (16a) |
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
| Estúdio | 43 (`work/s435/giro/COMO-FAZER-43.md`) + 45 fluxo + 88 passos 3 e 4 | **fora** até o dono liberar | — |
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
| Painel do site no app | 58a–58h (vai no item 67) | espera | — |
| Marketing do Semp | 70 / 70b / 73s · `work/s435/semp/esboco_70*`, `esboco_73s_*`, `COMO-FAZER-MARKETING-70.md`; Destaque 71 | Parte 7 · **o dono pôs o Semp na gaveta em 26/11 11:51** (confirmar se o 70 também) | D09 (23a) |
| Cartões | 96e (`esboco_96e_*`) + 97a (`esboco_97a_*`) | espera (Parte 7) | — |
| Temática, Natal e Kits | 103 v3 (`work/s435/lote99/esboco_103_natal_e_kits_v3_*`: toda data com ›) + 106 ofertas da data (`work/s435/ofertasdata/esboco_106_*`) | espera (Parte 7) | — |
| Para presente | 67 v4 | esboço pronto — esperando o dono | — |

### Ajustes
| Tela | Último aprovado | Estado | Desvio |
|---|---|---|---|
| Ajustes | 46d (`work/s435/switch/esboco_46d_ajustes.jpg`) + 89a: Contas ligadas e Este aparelho | v633 | D06 (Instagram sem ⌄) |
| Cópias e nuvem (aberta) | 82 (campos) + 86 v2 (linhas) | v632/v633 | **D06** |
| Janela "Arquivo de backup" | NENHUM esboço aprovado | precisa de esboço | **D06** |
| Segurança, Atualização | 83, 86 v2 | v632 | D06 (4e, 4f) |

## 3. Aprovado como caminho, sem tela ainda (não é para implementar sem o dono)
- Modularização (27/11 10:40): `work/esboco/modular/PLANO-MODULAR.md`.
- Atualização ao vivo + canal de teste (Fase 2): `work/esboco/atualiza/COMO-FAZER-ATUALIZA-AO-VIVO.md`, `work/ideias/COMO-FAZER-CANAL-DE-TESTE.md` (APP fazendo a v642).
- Lista viva só com o último aprovado (28/11 22:10): depois da Fase 3.
- Colmeia S.T.E.L.L.A, falar com o Semp e o Titan, vozes (28/11): ideias, sem esboço.

## 4. Não implementar (superados, reprovados, na gaveta) — tudo em work/obsoletos/
- **Superados:** 55, 65d, 78, 97b, 99a, 99c, 99d (janela), 100 acetinado, 102, 96 v1–v4, 98 v1–v5, 49b/49c, 50, 74 (pelo 74r), 81c.
- **Reprovados:** 36 logo leve, 49a, 76c, 76d, 72c/72d.
- **Gaveta (dono 26/11 11:51):** Semp 1 (criar) e Semp 2 (Estúdio) · `work/esboco/semp/`.
- **Os aprovados de 18–19/11 (132–150):** entraram no "implementar tudo" (v563–v624) ou foram trocados pelas varreduras 80–89 (23/11). O mapa antigo com eles está em `work/obsoletos/APP-MAPA-19-11.md`.

## 5. Ferramentas de hoje
- Simulador e plantas: Argus (`work/argus/LEIA.md`; abrir o app: `work/argus/motor/abrir.py`). O `aprovados.py`, o `base_app.py` e o `ap.py` antigos foram aposentados em 24/11 (obsoletos).
- Conferência rápida do app publicado: `work/s435/desvios/ap2.py`, `checa.py`, `fotos.py`.
- Botões de cada tela: `docs/APP-BOTOES.md` (19/11, antigo; o Argus explorador é o atual).

## 6. Plantas do Argus × desvios abertos (o Argus lê ESTA tabela: `work/argus/motor/mapa.py`)
As 26 plantas de `work/argus/plantas/app/` foram gravadas do app de 26/11 ("planta = hoje", dono 26/11 12:28). Onde a planta guardou um erro, ele está aqui.
**Como fecha um desvio:**
1. A APP conserta (commit sem push) e manda as fotos.
2. A ESBOCO confere as fotos com o esboço da linha da tela (§2) e dá o "OK ESBOCO Dxx".
3. A ESBOCO regrava a planta desta tela com o app consertado (`planta.substitui`: a antiga vai para obsoletos) e tira o D desta tabela, no mesmo commit.
4. A APP roda a porta completa, recebe o selo e publica.

Enquanto o D estiver aberto, a porta do app mostra o aviso "desvio aberto" e, se a tela mudar, avisa que a mudança precisa do OK da ESBOCO.
A diferença continua FALHA (nada passa sozinho).

| planta | tela | desvios abertos |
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
| app-ajustes | Ajustes | D06 |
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

**Telas com desvio e SEM planta** (o explorador do Argus já marca "lugar sem planta"; a planta nasce do app consertado, depois do OK ESBOCO):
Regras (D05 D02) · Fornecedores (D02) · Histórico (D08) · Ajustes › Cópias e nuvem, Segurança, Atualização e a janela do backup (D06) · Adicionar e Chegou mercadoria (D04) · Ofertas.
