# STATUS — MONTADO AUTOMATICAMENTE por tools/status.py (NÃO editar à mão)

**Como usar (CLAUDE.md regra 1):** no começo de CADA pedido do dono: `python3 tools/status.py ler <SESSÃO>`; antes de mexer: `comeco`; ao terminar: `fim`; item da Fila: `fila`; recado: `recado`. Nunca editar este arquivo à mão.

## Onde está o estudo de cada parte (ler o que já existe, não refazer)
- App: docs/APP-MAPA.md (ler primeiro) · docs/APP-BOTOES.md · docs/APP-COMO-FUNCIONA.md · CODEMAP.md (módulos de src/)
- Site: docs/SITE-COMO-FUNCIONA.md · docs/ATLAS-SITE.md (medidas reais, 13/11)
- Decisões do dono: docs/MEMORIA-PROJETO.md · pendências: docs/FALTA-APROVAR-15-11.md (lista viva)

## Papéis (CLAUDE.md regra 1b)
- APP — implementa e publica: **S436** (só ela mexe em src/ e www/).
- SITE — implementa e publica: **S429**.
- NUVEM — implementa (functions/ e firestore.rules, segurança): **"NUVEM · implementa"** (antiga "Estudo · dados"); a publicação da função é o dono que roda no PC.
- Demais sessões: esboço, estudo e conferência.
- **Nomes das conversas no app do dono (aprovados 19/11 14:08)** — usar estes nomes ao falar com o dono:
  - "APP · implementa" = S436 · "SITE · implementa" = S429 · "Esboço · famílias" = S435 · "NUVEM · implementa" = sessão da nuvem e segurança (antiga "Estudo · dados"; estudo do item C em docs/ESTUDO-ESTOQUE-SITE-19-11.md).

## Em andamento

| Sessão | Agora | Arquivos marcados |
|---|---|---|
| APP | v642: atualização ao vivo + canal de teste — rebase no main e Argus completo | src, www |
| ESBOCO | anotar ideias Argus IA + reunião de custos com o Titan | docs/MEMORIA-PROJETO.md, docs/FALTA-APROVAR-15-11.md |
| SITE | 114 + ícone do menu: porta completa até SELO DADO (nomes novos) | catalogo/index.html, catalogo/js/lf-site.js |

## Fila

- **00-volta-emergencia** — publicado — site 1795685498 (catalogo 17f3e97)
- **01-149v-familia-voltar-peca-do-catalogo-fic** — ✅ v563 (19/11) · APP · pedido 19/11 13:31
- **01-icone-conta-menu** — implementado — esperando o selo (catalogo ramo site/fila-01-114, 3935e09)
- **02-150i-familia-icone-redondo** — ✅ v563 (19/11) · APP · pedido 19/11 13:31
- **03-b2-soltar-reserva-urgente-bug-src-95-res** — ✅ v564 (19/11) · APP · pedido 19/11 14:03
- **04-b1-nome-da-cliente-no-pedido-act-pedcli** — ✅ v566 (19/11) · APP · pedido 19/11 14:03
- **05-b3-site-resumo-no-grupo-site-a-linha-e-o** — ✅ v572 (5.49.2, 20/11) · APP · pedido 19/11 14:03
- **06-p1-seguranca-da-reserva-parte-da-nuvem-c** — ✅ publicado pelo dono 19/11 15:03 (Cloud Shell); conferido: cancelar com `refs` = ok:true; reserva vencida da AC1050 apagada; 4 paradas antigas saem na limpeza das 4h · NUVEM · pedido 19/11 14:29
- **07-p1-parte-do-app-depois-do-deploy-do-item** — ✅ v565 (19/11) · APP · pedido 19/11 14:29
- **08-s1-s2-parte-1-nuvem-dono-implementar-19** — ✅ publicado pelo dono 19/11 15:44 (functions + regras); conferido: `conta` livre=ok, `reserva` token sem telefone certo = recusado · NUVEM · pedido 19/11 15:29
- **09-s1-s2-parte-2-site-depois-do-item-8-publ** — ✅ publicado no site 1795192682 (20/11 13:55, junto com a cópia limpa inteira)
- **10-s1-s2-parte-2-app-depois-do-item-8-publi** — ✅ v566 (19/11) — grava em reservasTok E ainda em reservas/ (o site antigo lê de lá); tirar o de reservas/ junto com o item 11 · APP · pedido 19/11 15:29
- **100-botao-principal** — decidido 23/11 11:25: continua só contorno (o design fica, só a cor muda)
- **100-traco-ultima-linha** — aprovado 25/11 08:13 (com traço sempre) — espera o 'implementar' (APP)
- **101-estudio-e-gerenciar-grupo** — Estúdio = esboço 43 aprovado 21/11, falta implementar (não precisa esboço novo); Gerenciar grupo › = aprovado (48a), dono decide se fica
- **101-so-a-cor-oficial** — aprovado 23/11 11:28 — vale para toda implementação (APP avisada)
- **102-natal-luxo** — superado pelo 103 (23/11 13:25)
- **103-natal-e-kits** — aprovado 23/11 13:24 · v3 com o cartão de luxo do Natal
- **105-plano-implementar-app** — IMPLEMENTAR — dono 23/11 13:55 ('implementar tudo de acordo com nossos planos'): APP segue work/s435/implementar/PLANO-IMPLEMENTAR-APP-23-11.md, uma parte por vez (1 base visual → 7 Marketing), consultando o dono a cada parte (regra 3); Estúdio fora
- **106-ofertas-da-data** — aprovado 24/11 00:45 — Parte 7 do plano
- **107-sem-internet** — aprovado — espera implementar
- **108-desvios-24-11** — na fila — APP depois da Fase 3 (dono 29/11 14:18) · D00 já na v642
- **109-gerenciar-grupo-sem-seta** — esboço pronto — esperando o dono
- **11-s1-s2-parte-3-nuvem-depois-dos-itens-9-e** — ✅ publicado 20/11 13:58 (run 44777476972: funções + regras; limpeza do token rodada na hora; sonda 0 falhas) — usuarios/ fechada, token só em reservasTok
- **110-pendencias-familia** — SAI — absorvido pelo 112 aprovado (29/11 20:11)
- **111-backup-janela** — esboço pronto — esperando o dono
- **112-mesa-stella** — IMPLEMENTAR 112a (sem IA) — aprovado pelo dono 29/11 20:11 (Mesa v2); 112b só com a IA
- **113-argus-android-nao-rodou** — a fazer (ESBOCO, Argus): Android com compilação 'failure' = NÃO RODOU, nunca comparar com o resultado de outro commit (sugestão da APP 29/11 20:37)
- **114-site-1-consertos-por-dentro** — implementado (SITE) · ordem 1 de 8 — esperando o selo: falta o campo de aprovação nos 59 retratos do site (OK do dono), porta completa e OK ESBOCO · catalogo ramo site/fila-01-114
- **115-site-2-base-visual** — implementar (SITE) · ordem 2 de 8 — APROVADO 30/11 02:00
- **116-site-3-movimento** — implementar (SITE) · ordem 3 de 8 — APROVADO 30/11 02:00
- **117-site-4-catalogo** — implementar (SITE) · ordem 4 de 8 — APROVADO 29/11 16:54
- **118-site-6-sacola-pagamento** — implementar (SITE) · ordem 6 de 8 — APROVADO 29/11 18:29
- **119-site-7-minha-conta** — implementar (SITE) · ordem 7 de 8 — APROVADO 29/11 19:38
- **12-p1b-orfas-nuvem-dono-implementar-16-12-e** — ✅ publicado pelo dono 19/11 16:21; conferido: `orfas` sem login = sem-permissao · NUVEM · pedido 19/11 16:12
- **120-guias-duvidas** — implementar
- **121-revelar-ao-rolar** — implementar
- **122-avaliacoes-inicio** — implementar
- **123-teste-ao-vivo-celular** — esboço pronto — esperando o dono (ESBOCO 30/11 18:4x; implementar só depois do LaFouch Teste instalado)
- **123-tirar-formato-rosto** — implementar
- **124-ordem-inicio** — implementar
- **125-achados-inicio** — implementar
- **125-bordas-inteiras** — IMPLEMENTAR — aprovado pelo dono 30/11 07:30 (bordas inteiras)
- **126-esfera-movimento** — implementar
- **127-destacar-avaliacoes** — aprovado 30/11 11:32 — vai no 132 (APP) e no 122 (SITE); parte da nuvem: recado à NUVEM
- **128-argus-parte-11** — implementar
- **129-provador-sem-camera** — implementar
- **13-p1b-orfas-app-depois-do-item-12-publicad** — ✅ v567 (19/11) · APP · pedido 19/11 16:12
- **130-aviso-atualizacao** — descartado
- **131-avaliar-a-compra** — implementar
- **132-avaliacoes-destacar** — implementar
- **133-retrato-foto-e-dados-juntos** — esboço pronto — esperando o dono
- **134-inicio-stella-cruz-na-luz** — IMPLEMENTAR (APP) — aprovado pelo dono 30/11 13:05; na ordem: depois da Mesa 112a e junto dos consertos do Início (em pausa até a modularização)
- **14-urgente-interruptor-do-site-some-no-pain** — ✅ publicado no site (catalogo ef883de, 19/11 19:28); CONFERIDO pela S435 no simulador: com o site ligado e desligado o cartão do interruptor fica no topo (prova.py). Dono testou no celular 19/11 19:45: funcionou ✓ · SITE · pedido 19/11 19:03
- **15-camera-do-estudio-so-ela-pegar-antes-dos** — ✅ COMPLETO — parte 1 v568 · parte 2 v569 · parte 3 v570 (19/11) · APP · pedido 19/11 19:25
- **15-previas-de-link** — descartado — analisar o porquê
- **16-padrao-de-luxo** — estudo feito — base para o design de luxo da loja
- **16-peca-incompleta-nao-vai-ao-site** — ✅ v575 (5.50.0, 20/11) — marca e coleção obrigatórias; 19 peças de teste completas e marcadas · APP · pedido 19/11 23:07
- **17-inicio-com-modelos** — esboço pronto — esperando o dono
- **17-urgente-site-inventario-py-566-preso-no** — ✅ FEITO v571 (5.49.1) · APP · pedido 19/11 23:23
- **18-trava-dos-remendos-no-porteiro** — ✅ feito 20/11 01:20 (porteiro, sem versão do app: só teste) · APP · pedido 20/11 00:40
- **18-trava-dos-remendos** — na fila — o dono diz 'implementar' pelo prompt de 20/11 00:40 · APP
- **19-appcheck-parte-3-nuvem** — ✅ publicado pelo dono 20/11 08:11 (functions + regras); conferido: cupom sem selo responde normal (motivo nao), modo anotar
- **20-appcheck-parte-2-site** — ✅ publicado no site 1795192682 (20/11 13:55)
- **21-limpeza-5-canto-de-selos** — ✅ publicado no site 1795192682 (20/11 13:55): selos v2, faixa só no topo, sem modo lista
- **21-s1-s2-parte-3-app** — ✅ v580 (5.50.5, 20/11) — token e pixAuto só em reservasTok · APP
- **22-bug-entrar-na-nuvem-aparelho-novo** — ✅ v573 (5.49.3, 20/11) · APP · pedido 20/11 09:40
- **22-publicar-nuvem-pelo-github** — ✅ funcionando 20/11 08:41 — dono configurou (Cloud Shell); 1ª publicação de teste pelo GitHub: testes ok + Deploy complete
- **23-remendos-parte-1-render** — ✅ v574 (5.49.4, 20/11) — 0 diferenças em 60 telas · APP · pedido 20/11 09:40
- **24-pagamento-parte-1-nuvem** — ✅ parte 1 (12:53) + ✅ parte 2: robô novo colado pelo dono 20/11 20:15, confereUltimos 7/7 autênticos (5 Nubank, 2 Banco Familiar) — falta a parte 3 (preço exato, esboço com o ESBOCO)
- **24-remendos-parte-3-confirmacoes** — ✅ v576 (5.50.1, 20/11) — 0 diferenças em 60 telas · APP
- **25-remendos-parte-2a-destinos** — ✅ v577 (5.50.2, 20/11) — 42 destinos × botões iguais; 0 diferenças em 60 telas · APP
- **26-remendos-parte-2b-grupos** — ✅ v578 (5.50.3, 20/11) — 9 estados de partida iguais; 0 diferenças em 60 telas · APP
- **27-remendos-parte-2c-setview-tabelas** — ✅ v579 (5.50.4, 20/11) — 42 destinos iguais; 0 diferenças em 60 telas · APP
- **28-remendos-trocas-inteiras** — ✅ v581 (5.50.6, 20/11) — 0 diferenças em 60 telas · APP
- **28-s5s7-nuvem** — ✅ completo: nuvem 20/11 23:52 + site 1795234339 ('Enviamos um e-mail para confirmar')
- **29-remendos-parte-4a-dashboard-dia-historico** — ✅ v582 (5.50.7, 20/11) — 0 diferenças em 60 telas · APP
- **29-s6-vip-nuvem** — ✅ publicado 20/11 15:40 (run 44793310738, sonda 0 falhas) — SITE manda o login no 'presentes' e no 'reservar' (recado 15:41)
- **30-s3-pedido-pela-nuvem** — ✅ completo: parte 1 (15:55) + parte 2 SITE v1795215331 (20:25) + parte 3 regras (20:08, run 44834391367; sonda no ar: criar pedido direto = 403)
- **30-vistas-pela-analise** — ✅ v583 (5.50.8, 20/11) · APP
- **31-atendente-ia** — aprovado 28/11 16:46 — implementar (SITE, depois da modularização; fatias pequenas, Argus + OK ESBOCO)
- **31-urgente-camera-branca-ao-gravar-a-volta** — ✅ v584 (5.50.9, 20/11) — falta o dono testar no celular real · APP
- **31-visitas-num-lugar-so** — ✅ completo: APP v583 lê da análise · regras fecham vistas/ (20:08) · SITE tirou o vistaEnvia (v1795225493)
- **32-ao-vivo-e-teste** — aprovado — IMPLEMENTAR: 5 fatias do app (APP) e depois a 6ª, canal do site (6a SITE, 6b APP, 6c NUVEM+SITE; aprovada 23:59)
- **32-esc-filtros-carrinho-voltar-internet-fraca** — ✅ FECHADO pelo dono 21/11 11:13: Esc/voltar e carrinho no ar; internet fraca encerrada (31 s → ~14 s no 4G fraco). Partes restantes do plano guardadas, sem fila.
- **32-urgente-camera-desfocada-ao-gravar** — ✅ v585 (5.50.10, 20/11) — falta o dono testar no celular real · APP
- **33-provador-virtual** — implementar (SITE) · ordem 8 de 8 — vale o B2 (30/11 01:01); da parte 1 (28/11) fica só o que o B2 não refez
- **33-urgente-giro-no-celular-real** — ✅ v586 (5.50.11, 20/11) — falta o dono testar no celular real
- **34-pagina-da-peca-luxo** — implementar (SITE) · ordem 5 de 8 — B1 v21 + Avaliações v5; as fatias 1, 2 e 14 (cor, botão, bolinhas) vão no 115 e a 13 (carrinho → sacola) no 118
- **34-plano-das-ferramentas** — partes 1 e 4 ✅ · APROVADO 22/11 02:22: próxima = comparador/portão com todas as telas do site (~25) → um jeito de medir → telas do app · dono quer renomear o 'porteiro' (esperando o nome)
- **34-qual-e-a-frente-com-o-tratamento-do-giro** — ✅ v587 (5.50.12, 20/11) — pedido do dono 20/11 22:18 ('corrija'); falta o dono testar no celular real
- **35-tratamento-do-giro-parava-no-celular** — ✅ v587 (5.50.12, 20/11) — falta o dono testar no celular real
- **35-varredura-codigo-morto** — ✅ fechada 21/11 (site 1795282455): 67% do programa roda nas provas; saíram 7 funções mortas no total hoje; o resto é fluxo de verdade fora do alcance do simulador — sem suspeito para mostrar
- **36-logo-leve** — REPROVADO pelo dono 21/11 10:26 (perde a nitidez) — o logo fica como está; esboço em work/obsoletos/s430/
- **36-prova-v468-nuvem-segura-instavel** — na fila — investigar (APP)
- **37-ajustes-pecas-grupo-escolha** — aprovado 20/11 23:42 — espera o 'implementar'
- **37-giro-camera-reta-e-peca-reta** — ✅ 40a v615 · 40b v616 · 40c v617 · escolha da frente com a cena torta v618 (por dentro) — falta conferir no celular
- **38-aviso-curto-acima-da-barra-e-com-cor** — ✅ v613 (cor pelo tipo) + v614 (um chão só, 8 px acima da barra/janela)
- **38-giro-tratamento-mais-rapido** — etapa 1 ✅ v607 (tempos no diário) · plano em work/s436/camera-giro/PLANO-ITEM-38.md: B (tratar por trás, resultado idêntico por construção) primeiro; A (ler cada quadro uma vez) ou C (placa gráfica) conforme o diário do celular — ESPERA um giro do dono na v607 + camera.txt
- **39-giro-frente-com-um-lado-apagado** — ✅ v588 (5.50.13, 21/11) — falta o dono testar no celular real; sem trava no porteiro
- **39-pagamento-parte-3-preco-exato** — APP ✅ v606 (5.50.31, 21/11): PIX sem par nas Pendências + janela Ligar a um pedido (chama reserva{acao:'ligar'}); testado com a nuvem simulada — falta um teste de ponta a ponta com a NUVEM real (um pixSemPar de teste) e o SITE terminar a parte dele
- **39-preco-exato-site** — ✅ publicado no site 1795274857 (21/11): sem final único; PIX = brl, Banco Familiar = total
- **40-hospedagem-app-firebase** — parte 1 ✅ 21/11 08:05 (lafouch-2f6bd.web.app, em paralelo) — partes 2 (APP) e 3 (dono) só no fim, antes de lançar
- **41-estudio-galeria-e-peca-na-camera** — ✅ 41a/41b: v619 (marcas) · v621 (câmera diz a peça) · v622 (Galeria da peça com giro no dedo) — 41c esboço pronto, esperando o dono
- **42-cores-e-fotos-nova-cor** — ✅ 42a v623 (sem 'Trocar foto') · 42b v624 ('+ Nova cor ›' com a janela, no Editar) — ficou de fora: sugerir a cor pela foto (precisa de esboço) e o Cadastro de peça nova (work/s436/42/PENDENTE-DONO.md)
- **43-esbocos-37** — ✅ 37a v608 · 37b v609 · 37c v610 · 37d v611+v612 (Ajustes em 3 blocos + Marca) — falta só a linha Instagram: espera o dono/nuvem (work/s436/37d/PENDENTE-DONO.md)
- **43-estudio-no-padrao** — aprovado 21/11 11:07 — espera o 'implementar'
- **43-implementar-tudo-em-partes** — ✅ feito (v589–v624) · lista final GUARDADA (dono 22/11 01:46): reentregar atualizada depois da fase do esboço 'famílias'; nada da lista se aplica antes
- **44-149s-superficie-caixa-e-vender** — publicado v632 (104: todas as telas sem cartão, catálogo 2 colunas)
- **44-cadastro-inventario-no-padrao** — publicado v634 (APP)
- **44-teste-compra-e-vigia** — ✅ 21/11 11:30 — teste de compra de ponta a ponta 14/14 na nuvem de verdade (com limpeza) · vigia diário 06:37 (sonda + erros 24 h + selo) com recado no status
- **45-ideias-formato-preciso-e-elegante** — SUPERADO pelo Provador (28/11 23:50 + B2 30/11 01:01) → Fila 33
- **45-peca-nasce-no-estudio** — só o Adicionar publicado v634; o resto é Estúdio (fora)
- **46-liga-desliga-na-tela-do-assunto** — publicado v633 (46 + 46b + 46c; Site ⏻ fica para o painel do Site 58a)
- **47-painel-do-site-redesenho** — estudo feito — fica para depois (dono 21/11 12:12)
- **48-pecas-compras-parte-1** — aprovado (48a) 22/11 05:44 — vai no item 66 · 48b/48c superados (obsoletos)
- **49-selo-no-botao-que-resolve** — 49a REPROVADO · 49b superado pelo 58 (Modelos vira filtro) · 49c superado — fechado
- **50-giro-sobrando-e-lista** — superado pelo 52 (obsoletos 22/11)
- **52-desfazer-giro-e-precos** — 52a publicado v635 (Preços é linha do Início) · 52b/52d/52e no item 65
- **53-destaque-da-semana-do-semp** — aprovado 22/11 05:56 — vai no item 68
- **54-precos-escritorio-do-guardiao** — escritório v635 · Regras v636 · Ofertas/ficha v637 · Atacado (65/65b) v638 · Ferramentas (66) e Histórico (67) nas próximas partes
- **55-desconto-do-guardiao-no-vender** — SUPERADO 22/11 00:26 (obsoletos) pelos cupons no caixa — esboço novo a fazer; NÃO implementar
- **56-precificacao-guardiao-e-semp** — decidido em conversa (21/11 18:00–23:59) — esboços a fazer em partes
- **57-raio-x-de-precos** — aprovado 22/11 00:19 — espera o app estar pronto e as vendas reais (pedido à NUVEM cancelado)
- **58-painel-do-site** — aprovado (58a–58h) — vai no item 67 · painel web sai depois
- **59-ideias-ferramentas-pegam-antes** — aprovado 22/11 04:55 — espera o 'implementar' (SITE, plano das ferramentas)
- **60-voz-aviso-qr** — ✅ publicado no site 1795341195 (22/11): opção 1 do aviso (PT e ES) + volume padronizado nas 390 falas; dono: tom não precisa regravar
- **61-camadas-um-movimento** — SUPERADO pelo 21 movimento v3 (29/11 15:34) → Fila 116 — regra 7, último aprovado
- **61b-curva-made** — RETIRADO 23/11 11:28 — já está dentro do 61c
- **61c-camada-do-lado** — SUPERADO pelo 21 movimento v3 (29/11 15:34) → Fila 116; a regra v452 do destaque que sobe 91 px sai junto no 116
- **64-tematica-campanha** — campanha espera o 'implementar' (SITE); o 'fundo branco' SUPERADO pelos fundos de 29/11 (papel / papel claro) → Fila 115
- **65-efeito-do-evento** — aprovado 23/11 11:28 (06d campanha em câmera lenta) — espera o 'implementar' (SITE) e as fotos da data
- **65-familia-inventario-lista** — 65a ✅ v625 · 65b/65c ✅ v626 · 65e ✅ v627 · 65f ✅ v628 (Dashboard › Detalhes: Desempenho do mês ⌄ e Curva ABC ⌄) · falta: 65d (janela Adicionar — dúvida com o ESBOCO) e tirar a tela Giro (vai junto com o 66, quando Compras tiver a Lista de compras)
- **66-familia-compras** — parte 1 ✅ v629 · parte 2 ✅ v630 · parte 3 ✅ v631 (aprende sozinho; saem meta por dia, dias de loja e volume; Lista de compras sai do Giro) · falta só tirar a tela Giro (espera o ESBOCO: Perdas e sobras e Vitrine)
- **66-selecao-da-data** — descartado
- **67-familia-site-no-app** — na fila — 'implementar' do dono 22/11 12:51 · APP · 3º (SITE/IDEIAS: Campanha e ordem pelo Semp; painel web sai depois)
- **67-para-presente** — esboço pronto — esperando o dono
- **68-destaque-da-semana-semp** — liberado com o 70 — é a parte 6 do COMO-FAZER-MARKETING-70.md (esboço 71)
- **70-marketing-do-semp** — 'implementar' do dono 22/11 15:49 · setores aprovados 21:56 · COMO FAZER pronto: work/s435/implementar/COMO-FAZER-MARKETING-70.md (6 partes, a 6ª é o 68) · APP
- **72-pc-estilo-made** — obsoleto
- **73-menu-enxuto-luxo** — aprovado 22/11 22:47 (08g) — espera o 'implementar' (SITE)
- **73-setores-semp** — aprovado 22/11 21:56 — vai no item 70 (COMO-FAZER-MARKETING-70.md)
- **73b-idioma-rodape** — aprovado 23/11 11:28 — espera o 'implementar' (SITE)
- **74-busca-e-padrao-camadas** — busca (23/11 00:17) espera o 'implementar' (SITE), dentro da camada do 116; a parte 'conta e carrinho' (00:30) SUPERADA pelo 21/22b/22c
- **74-reserva-suspeita-titan** — SUPERADO pelo 74r v3 (aprovado 23/11 08:05)
- **74r-reserva-suspeita** — APP publicado v640 (sino + Pedidos + janela; lê suspeitas/ da nuvem e apaga ao resolver)
- **75-erros-do-site** — esboço pronto — esperando o dono (75a cartão Atacado no iPad · 75b camadas na peça deitada · 75d 'Ver modelo'; work/s435/siteerros/) · depois SITE
- **75-erros-site** — duplicado de 75-erros-do-site — ignorar
- **75-familia-de-botoes** — no SITE: SUPERADO pelo botão do B1 (29/11, cheio #5A2443, cantos 2 px) → Fila 115
- **76-post-semp** — 76c REPROVADO 23/11 11:23 (76d junto) — obsoletos
- **77-escada-de-precos** — aprovado 22/11 21:52 — espera o 'implementar' (vai com o Titan e o Completar do 45)
- **78-cupons-no-caixa** — SUPERADO pelo 98 v4 (23/11 10:14) — obsoletos
- **79-pode-tirar-e-imprevistos** — aprovado 22/11 22:57 — espera o 'implementar'
- **80-barras** — duplicado de 80-familia-barras (engano da APP) — ignorar
- **80-familia-barras** — publicado v632 (APP)
- **81-familia-botoes** — publicado v632 (APP)
- **82-varredura-campos** — publicado v632 (APP)
- **83-varredura-textos** — publicado v632 (APP)
- **84-varredura-icones** — publicado v632 (APP)
- **85-varredura-avisos** — publicado v632 (APP)
- **86-varredura-titulos-linhas** — publicado v632 + Ajustes aprovado v633 (APP)
- **87-cores-padronizadas** — APP publicado v632 (cor oficial); no SITE SUPERADO pelo 29/11 (ação #5A2443, oficial só no físico) → Fila 115
- **87-varredura-pilulas** — publicado v632 (APP)
- **88-duas-portas** — passos 1 e 2 publicados v634; passos 3 e 4 (Estúdio) esperam o Estúdio
- **88-formato-do-botao** — no SITE: SUPERADO pelo B1 (29/11, cantos 2 px) → Fila 115; no APP vale o 100 (só contorno) — conferir com a ESBOCO
- **89-aviso-amarelo-e-fornecedores** — publicado: 89a v632 · 89b v633 (APP)
- **93-tudo-arredondado** — aprovado 23/11 08:36 — espera o 'implementar'
- **94-de-por-honesto** — publicado v637 (de/por honesto: Catálogo, site, cartões, Marketing e a janela Oferta)
- **94-tematica-tres-camadas** — IMPLEMENTAR (dono 24/11 00:38) — com o SITE, na ordem da Fila; botão e fundo pelos de 29/11 (Fila 115), o resto do 12e vale
- **95-enfeites-traco** — IMPLEMENTAR (dono 24/11 00:38) junto do 94 — sem enfeite
- **95-mochi-luxo** — RECUSADO 23/11 14:46 (obsoletos) — fica só a trava dos braços
- **95-preco-de-mercado** — aprovado 23/11 08:36 — espera o 'implementar'
- **96-oferta-na-loja** — aprovado 23/11 10:14 — espera o 'implementar' (APP; regras do cupom → NUVEM)
- **97-frases-dos-cartoes** — pendente — estudar depois (dono 24/11 00:37)
- **98-carrinho-simples** — aprovado 23/11 13:37 (v6) — espera o 'implementar'
- **99-lucro-kit-realista** — 99b v2 aprovado · do 99d v2 só a contagem e 'Kit de Natal na caixa' (aprovado 13:47); janela superada pelo 103 · 99a cancelado (cartão de luxo no 98 v6)
- **argus-novo** — Partes 0–8 PRONTAS 26/11 — falta só o que depende do dono
- **argus-porta-app** — SEM SELO · completa · 2026-12-01 04:50 · 1 falha(s) · 345.4 min · commit 97c0ee498 · passou do limite de 30 min
- **argus-porta-site** — rápida · rapida · 2026-11-30 02:33 · 1 falha(s) · 14.5 min · commit edc625321 · passou do limite de 10 min
- **argus-regras-20-21** — APROVADO e feito 26/11 06:23
- **argus-repartido** — NA GAVETA (ideia do dono 30/11 15:45) — não esboçar nem mexer no Argus até o dono tirar da gaveta
- **argus-retratos-app** — APROVADO 26/11 12:28 — lote 1 gravado como aprovado; as outras 17 telas do mapa (retrato = hoje) e o Início (= esboço) o ESBOCO grava em seguida
- **argus-retratos-site** — APROVADAS e gravadas nas 59 (30/11 03:08, OK do dono)
- **atualiza-ao-vivo** — implementar — 1º da ordem (dono 26/11 12:28)
- **barra-anima-sem-parar** — conserto por dentro (6b) — esperando a vez na ordem (depois do app de testes): o #slider da barra de baixo troca o style a cada quadro (120/s) e o #mainnav a classe (60/s) em todas as telas, mesmo parado — gasta bateria e trava a medição de tempo dos toques. Achado pela APP na completa de 29/11; igual no main (v641). Causa a achar: animação em laço (requestAnimationFrame/transition sem fim) da barra.
- **celular-de-testes** — ideia aprovada 28/11 08:22 — entra no plano de implementação (logo depois do P0)
- **foto-perfil-cliente** — NA GAVETA (ideia do dono 30/11 13:47) — não esboçar nem implementar até o dono tirar da gaveta
- **inicio-consertos** — PAUSADO pelo dono 27/11 10:37 (antes vem o plano de modularização)
- **inicio-feminino-masculino** — aprovado 27/11 09:08 — conceito do redesenho do Início; implementar com o redesenho (depois do Semp)
- **inicio-ferramentas-icones** — aprovado 27/11 09:42 (v48: faixa com ferramentas + serviços; WhatsApp sempre no canto) — implementar com o redesenho (depois do Semp)
- **inicio-peca-no-modelo-folha** — aprovado 27/11 08:34 — conceito do redesenho do Início; implementar quando o redesenho entrar (depois do Semp)
- **inicio-vitrine-cartao-folha** — aprovado 27/11 09:56 — conceito do redesenho do Início; implementar com o redesenho (depois do Semp)
- **lista-viva-ultimo-aprovado** — APROVADO 28/11 22:10 — fazer depois do app de testes (Fase 3): regra 8 nova + setor lista viva no Argus + limpeza por assunto (só a ESBOCO)
- **modular-ultimas-unidades** — achado 28/11 08:04 — entra no plano de modularização
- **modularizacao** — APROVADO como caminho 27/11 10:40 — começa amanhã pelo P0 (com o dono); nada de implementar hoje
- **motores-semp-titan** — decidido 28/11 20:59: Groq grátis (volume) no lugar da Meta; Claude cérebro; Haiku reserva
- **orcamento-por-valor-atacado** — NA GAVETA (ideia do dono 30/11 14:42) — não esboçar nem implementar até o dono tirar da gaveta
- **pc-montar-apk** — implementado (tools/montar-apk.py) — esperando o pedido do dono para a 1ª montagem; antes: a APP consertar o app.js atrasado
- **provador-virtual** — conceito pronto (ESBOCO 28/11 23:16) — IDEIAS esboça quando o dono pedir
- **semp-1-criar** — NA GAVETA (dono 26/11 11:51) — NÃO implementar
- **semp-2-estudio** — NA GAVETA (dono 26/11 11:51)
- **site-desconto-exato** — esboço a fazer — depois do Argus (dono 24/11 21:01: o conserto do site vem depois)
- **titan-cambio** — PAUSADO pelo dono 27/11 10:37 (antes vem o plano de modularização)
- **titan-cerebro-nuvem** — PAUSADO pelo dono 27/11 10:37 (antes vem o plano de modularização)

## Recados esperando

- para **IDEIAS**: Info: a troca 'planta' → 'retrato' está no main (164b34882b) — Retrato = a tela como está; Projeto = o esboço aprovado (work/argus/projetos). A palavra velha es
- para **NUVEM**: Vigia 30/11 19:53: portas: ok (38 conferências) erros das funções (24 h): nenhum selo de 2026-11-29: analise_com_site=1, analise_sem_robo=100, conta_sem_robo=1,
- para **RETRATOS**: PRONTO — a troca 'planta' → 'retrato' está no main (commit 164b34882b). Nomes novos: work/argus/retratos (era plantas), motor/retrato.py (import retrato; era pl
- para **SEMP**: Ficha de foto aprovada (30/11 08:39) para as 5 fotos de Para cada uso (mosaico) e Feminino|Masculino: vertical 3:4, 1800×2400, rosto e óculos no terço de cima/m
- para **SITE**: Esboço 123 (Teste ao vivo) pronto e enviado ao dono — work/argus/esbocos/teste-ao-vivo/ (COMO-FAZER com APP · NUVEM · ESBOCO). Obrigada pelo conceito.

Histórico antigo (até 19/11 23:50): docs/status/historico-antigo.md


## Últimas mudanças (todas as sessões, mais nova em cima)

- 01/12 10:46 — ESBOCO: anotada na memória e na lista viva a decisão do dono 01/12 10:45: Argus inteiro (aro em duas camadas, saúde do sistema, o futuro)
- 01/12 06:37 — ESBOCO: pronto a–d do Android para a v642
- 01/12 06:12 — ESBOCO: Argus Android: consertos para a v642 (69cbdf7dd8); respostas à APP
- 30/11 18:22 — NUVEM: estudo da sala (Fila 123) e proposta da saída do GitHub (parte da nuvem) em work/nuvem/; 'saidas' fechada no retrato da nuvem (Argus no emulador ok, run 46515249295). Nada publicado.
- 30/11 18:21 — ESBOCO: esboço 123 Teste ao vivo pronto — esperando o dono
- 30/11 17:53 — ESBOCO: troca planta → retrato no main (164b34882b), 23 provas ok; APP, SITE e RETRATOS liberadas; respondida a dúvida da APP (112a item 3: A)
- 30/11 15:46 — ESBOCO: gaveta: Argus repartido; SITE parou
- 30/11 15:45 — SITE: porta completa do 114 parada depois do comparador (6 diferenças, sem selo) para a pausa da ESBOCO; 115 pronto no ramo site/115-base-visual, fotos em work/s429/115
- 30/11 14:49 — ESBOCO: gaveta: orçamento por valor (detalhes); APP parou (porta sem selo, achados do Android para a ESBOCO)
- 30/11 14:42 — ESBOCO: gaveta: orçamento por valor no Atacado
- 30/11 14:06 — NUVEM: destaque + pacote do cupom publicados no lafouch-teste (ramo nuvem/teste-30-11, run 46468187419); prova real do cupom 27/27 (run 46468869941); porta respondendo (destaque=1 ok, destacar sem login = sem-permissao). Loja real intocada.
- 30/11 13:57 — RETRATOS: Parte C: 14 Projetos do app gravados (Mesa 112a ×3, Início Stella ×1, traço ×10), 0 diferenças × esboço, aprovados; pausa para a troca de nome da ESBOCO
- 30/11 13:48 — ESBOCO: gaveta: foto de perfil da cliente; SITE respondeu 'pode' (a porta do 114 ainda roda)
- 30/11 13:35 — NUVEM: destaque das avaliações (26a/26c, por dentro 6b) pronto no ramo nuvem/destaque-avaliacoes (7085b900): loja.js + porta avaliacao; testes 30/30 e Argus no emulador 1558/1558, estragos 5/5 (run 46462596623). Espera o dono publicar.
- 30/11 13:11 — ESBOCO: Projetos: Mesa 112a montável, base do Traço, Início 134 sobre a 112a; RETRATOS avisada
- 30/11 11:57 — RETRATOS: Parte C: 0 Projetos gravados — Mesa v2 mistura 112a/112b, traço com base de 25/11, bordas = 0 diferença no simulador; 14 do app e 28 do site sem esboço montável; lista com a ESBOCO
- 30/11 11:52 — SITE: aprovação de 28/11 16:55 gravada nos 59 retratos do site (valida=aprovada nas 59); work/argus/retratos/site liberada
- 30/11 11:43 — IDEIAS: Provador: 28b e 28c aprovados (câmera bloqueada no site e no celular, câmera em uso; sem câmera = sem botão) — mapa e Fila SITE 129; li o recado da ESBOCO: 11b fechada (o GitHub sai; migração para Firebase/Cloudflare)
- 30/11 10:23 — RETRATOS: Parte B: 10 Retratos do app refotografados (0 diferenças, aprovados); 14 com desvio ficam; Início e Dashboard esperam a v642; proposta da versão do site
- 30/11 10:19 — IDEIAS: Esboços 28a Provador sem câmera, 15d prévias de link, 29a Coleção de Natal, 30a aviso de atualização — esperando o dono; 72 obsoleto
- 30/11 10:08 — RETRATOS: Parte A: 18 Retratos do Mochi refotografados (tempo de mentira), 0 diferenças, aprovadas; backup-2026-11-30-antes-retratos
- 30/11 09:46 — IDEIAS: Correção: a 11a do Argus já foi feita pela ESBOCO às 09:45 (7bc694da, prova 11/11) — não estava esperando o dono; plano corrigido
- 30/11 09:44 — IDEIAS: Argus Parte 11: plano atualizado com as respostas da ESBOCO (cobertura do site, relógio de verdade, bordas dentro da limpeza.py, sem regravar retrato na limpeza, selo como status de commit argus/selo); esperando o sim do dono
- 30/11 09:20 — IDEIAS: 30/11: Quem já usa (20c), Guias e dúvidas (24a-c), ordem do Início e 4 consertos (25a-c), esfera, ficha de foto, Destacar/avaliar (26a, 26c) — aprovados no mapa e na Fila; 26a/26c esperando o dono
- 30/11 02:08 — IDEIAS: aprovados de 29–30/11 no mapa único (§S) + Fila 114–119, 33, 34 na ordem aprovada (consertos → base visual → movimento → catálogo → peça → sacola → conta → provador)
