# CONTINUAR AQUI — sessão APP · implementa (S436), guardado em 29/11/2026 13:30 (troca de conta)

Antes de tudo: reler CLAUDE.md, rodar `python3 tools/status.py ler APP` e fazer os recados.

## No ar
- App publicado: **v641** (voltar único, 24/11). O main NÃO tem nada da Fase 2/3 (o v642 que subiu sem querer em 26/11 foi desfeito no e87cbc26).

## Em andamento (pronto, NÃO publicado) — ramo `app/atualiza-ao-vivo`, último commit **797b2ecf**
Tudo com OK ESBOCO da Fase 2 + 3 (recado 29/11 05:07). Falta só o SELO do Argus e o PUBLICAR do dono.
1. **Atualização ao vivo (Fase 2, v642)** — work/esboco/atualiza/COMO-FAZER-ATUALIZA-AO-VIVO.md: pacote inteiro `www-<v>.zip` + soma sha256 (tools/pacote.js só faz o zip); src/97-atualiza.js (CapacitorUpdater download/set; `appPronto()` 1× no fim do 1º desenho: notifyAppReady + limpeza ≤2; versão que não abriu vira `{ruim}`); sai o /*LOADER*/ do www/index.html, o cache lafouch-upd, lf_upd e o cronômetro de 4 s; APP_NAT=2; nº do APK = versionName (build-apk grava; `CapacitorUpdater.current().native`); PC: desktop/pc-atualiza.js serve o app inteiro de userData/app/<v>, desktop/zip.js, sem `/__pronto` em 10 s volta para a boa, ≤2 pastas (`node desktop/teste-pc.js`: 18 ok). Junto: 1b plural (`nPl` no src/40, "Vendido hoje · 5 vendas").
2. **Canal de teste (fatias 1–4)** — work/ideias/COMO-FAZER-CANAL-DE-TESTE.md, **opção A do dono (28/11 19:24)**: UM pacote só; quem diz "sou o teste" é a CASCA (o APK de teste abre em `https://lafouch-teste`).
   - `src/nucleo/canal.js` = único "se é teste": CANAL.atualiza (/version.json ou /teste/version.json), CANAL.apk (LaFouch- / LaFouch-Teste-), CANAL.marca (faixa "TESTE · vNNN"), CANAL.nuvem (loja ou lafouch-teste; `#projteste` dos tests/sync-*.py também), CANAL.sincroniza, CANAL.relatorio.
   - Fatia 2: `tools/canal.js` — publicar-app.yml → só /teste/ (pacotes na release **app-zips**, imutáveis por versão + teste.json/oficial.json); `promover-app.yml` (PUBLICAR do dono, input versao) → oficial = o MESMO pacote (confere a soma); site montado num lugar só (raiz = oficial promovido; antes da 1ª promoção, o www sem zip/soma; /loja/ do repositório; /teste/ = o mais novo). build-apk.yml não publica mais o Pages.
   - Fatia 3: build-apk.yml gera os DOIS APKs (tools/patch-android-canal.py: sabores oficial/teste, com.lafouch.app.teste, "LaFouch Teste", ícone com T, hostname lafouch-teste); release: LaFouch-<n>.apk e LaFouch-Teste-<n>.apk. Segredo GOOGLE_SERVICES_JSON_TESTE já guardado pela NUVEM (28/11 23:50).
   - Fatia 4: `src/nucleo/relatorio.js` (só no teste: erro → login anônimo → relatorios/<uid>_<hora>_<0-19> do lafouch-teste, ≤20/h; foto=false por enquanto).
   - build.js junta as pastas src/nucleo|estilo|familias|cerebro|atualiza antes da raiz (trava de limpeza: arquivo novo só em pasta de família).
   - Provas novas em tests/run.py: "atualização ao vivo", "pacote e canal", "canal", "relatório de erro" (+ APK/PC). Docs: docs/APP-COMO-FUNCIONA.md DO RAMO (seções v642 e Canal fatias 1–4 + Pastas).
   - Fotos para a ESBOCO: work/s436/canal/ (no ramo).

## Próximo passo exato
1. `git checkout app/atualiza-ao-vivo && git rebase origin/main` (o Argus ganhou consertos: d66d576bf conhecidos do Android, 618695c86 versão nos toques); `node build.js`; commit se mudar.
2. `python3 work/argus/setor_app/porta.py completa` (leva ~4 h aqui; rode com timeout longo, ex. 21000 s, em segundo plano) até **SELO DADO**; `python3 work/argus/motor/selo.py app`.
   - A última completa (b8537623) deu SEM SELO por: tests 393/394 instável com a máquina carregada (sozinho 394/394), toques "versão 5.61.0" (ESBOCO consertou), tempo "tela muda sozinha 180/s" (defeito de HOJE: #slider/#mainnav a cada quadro — também no main), mapa 63 (Fase 1), limpeza (consertada no 797b2ecf), Android 200 (ESBOCO gravou conhecidos).
3. Com o selo: avisar o dono; no PUBLICAR dele: push do ramo no main (vai SÓ para /teste/) e gerar os APKs (`gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/build-apk.yml/dispatches -f ref=main`); o dono instala o oficial novo e o LaFouch Teste; promover ao oficial só com o PUBLICAR: `gh workflow run promover-app.yml -f versao=642`.
4. Depois: Fase 4 (modularização, work/esboco/modular/PLANO-MODULAR.md) e a fila (consertos do Início → titan-cambio …), uma parte por vez com o dono.

## Outros ramos (nada pendente)
- app/varre-medidor: rascunho da varredura do app real sem a base. · app/lista-erros: só o 1b (já está no atualiza-ao-vivo). · app/voltar-24-11: já publicado na v641.

## Cuidado
- O `tools/status.py` agora trabalha numa cópia própria do main (consertado pela ESBOCO): pode rodar no ramo sem empurrar o ramo para o main.
- O selo vale para UM commit: nada muda depois dele.
