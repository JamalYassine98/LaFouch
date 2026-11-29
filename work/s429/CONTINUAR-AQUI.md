# SITE · implementa — CONTINUAR AQUI (troca de conta, 29/11/2026 13:2x)

Sessão SITE (nome no status: SITE). Antes de tudo: reler CLAUDE.md, `python3 tools/status.py ler SITE`, docs/SITE-COMO-FUNCIONA.md e ATLAS-SITE.md.

## Site no ar
- Versão **1795685498** = catalogo **17f3e97** (26/11 06:4x): conserto das camadas (desfeita a limpeza 2bd291d), publicado sem selo por exceção única do dono. Depois disso, TUDO exige selo (regra 20, Argus novo).
- As 4 diferenças × original 19/11 são PROPOSITAIS (dono 26/11 06:51): sem caminho Catálogo › … › ref na peça, coração sem círculo branco, WhatsApp mais alto na peça (celular), ícone da conta no menu só com contorno.
- Plantas do site aprovadas (Fase 1 fechada, dono 28/11 16:55, feitas pela PLANTAS).

## PRÓXIMO PASSO EXATO (liberado pelo dono 28/11 16:55)
**Ícone da conta no menu centralizado** (aprovado e implementar 26/11 06:55): implementado e esperando o selo.
1. `cd /home/claude/catalogo && git pull --ff-only origin main` (o ramo local guardado/icone-conta-menu some na troca de conta; use o patch).
2. `git am /home/claude/lafouch/work/s429/icone-conta-menu/conserto_bdc4398.patch` — se a versão no index.html/version.json conflitar, refazer à mão: só `padding:0;` logo depois de `#drw .dacc .dav{width:42px;height:42px;` + versão nova (`date +%s`) no version.json e nas 3 marcas do index.html (B='…', lf-i18n.js?v=…, lf-site.js?v=…).
3. Atualizar SITE-COMO-FUNCIONA (a seção "Ícone da conta no menu" diz PRONTO, ESPERANDO O SELO: trocar para a versão publicada) → commit do catalogo SEM push.
4. `python3 work/argus/setor_site/porta.py completa` até **SELO DADO** → `python3 work/argus/motor/selo.py site` ok → push do catalogo → `node build.js` e subir **só www/loja** (nunca www/app.js nem www/version.json: `git checkout -- www/app.js www/version.json` depois do build).
5. Marcar na Fila (01-icone-conta-menu) e na lista viva com a versão.
Nota: em 26/11 a porta deu SEM SELO por 3 etapas — plantas do site ainda não existiam e os 2 achados conhecidos das conferências ("+" passa o estoque; cupom forjado no aparelho). Se esses 2 achados ainda travarem o selo, perguntar ao dono antes.

## Na Fila do SITE, na ordem (aprovados, esperando a vez)
- Conserto novo (achado da PLANTAS, 28/11): na temática **Ano Novo noite** o ícone da conta some do topo — esboço primeiro.
- Itens 94+95 temáticas (IMPLEMENTAR do dono 24/11 00:38): work/ideias/12-tematica-base/COMO-FAZER.md (12e, 12f-SUPERADO), copia5.py.
- Aprovados 23/11 que esperam o "implementar": 61c/08k2 camadas pelo lado do botão (+ apagar a regra v452 `html.v5:has(#layer .scrim.pg) .top{position:fixed…}` que fazia o destaque subir 91 px), 73b rodapé, 64, 65, 73, 74, 75, 87 cores (#943d6f), 88 formato "Lente" (work/ideias/09, 10, 11).
- Presentes da data no site (pedido 23/11 11:02; base esboço 99d do app) — esboço a fazer; cartão do cliente = o de luxo do e-mail (functions/email.js luxo()).
- NUVEM 24/11: desconto exato no site, sem cortar no milhar (descDe em lf-site.js).
- **Fila 34 — página da peça de luxo** (aprovada 29/11 12:58 + 13:04–13:11): work/ideias/19-provador/luxo/COMO-FAZER-B1.md (13 fatias + fatia 14 das bolinhas; logo escura e cor de ação #5A2443).
- Canal de teste do SITE (aprovado 28/11 23:59): fatia 6a (js/lf-canal.js + ramo teste do catalogo) — SÓ depois das 5 fatias do app.
- Plano geral (work/ideias/PLANO-IMPLEMENTACAO-GERAL.md, aprovado 28/11 08:31): Fase 4 do site começa por "Últimas unidades" (.ulin, uma função só) e pelas camadas do loja.html.

## Ferramentas e registros desta sessão
- work/s429/volta-25-11/RELATORIO.md — por que nenhuma versão antiga servia (25/11).
- work/s429/desfaz-limpeza/ — ferramenta desfaz.py/css.py, esboços Hoje × Proposta × Original, fotos do no-ar e saídas do Argus (camadas 45/45, site 84 ok).
- work/s429/icone-conta-menu/ — esboço, COMO-FAZER, patch e a porta completa de 26/11.
- Simulador do Argus novo: work/argus (LEIA.md). Para fotos rápidas usei lfsite.abre(pw, aparelho, porta, rota) + etapas.toca/peca/_cart_com_peca.
