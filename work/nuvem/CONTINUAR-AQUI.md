# NUVEM · implementa — CONTINUAR AQUI (guardado 29/11/2026 13:30, troca de conta)

Sessão NUVEM: única que mexe em `functions/` e `firestore.rules` (e storage/teste). Ler antes: CLAUDE.md, docs/NUVEM-COMO-FUNCIONA.md,
docs/PUBLICAR-NUVEM-GITHUB.md, este arquivo. Começo de cada pedido: `python3 tools/status.py ler NUVEM`.

## Estado da loja real (lafouch-2f6bd)
- Funções no ar = `functions/` do main (último deploy do dono 24/11, commit 4bbadb03: avisarSuspeita/avisaUrgente). Regras no ar = firestore.rules do main.
- Loja real: só com "OK ESBOCO" + ordem do dono. Permissões novas na loja: só o dono (Cloud Shell). Publicar funções/regras: GitHub `publicar-nuvem.yml` (onde=loja, ramo=main).

## Feito (Fase 3 — área de testes, liberada 28/11 17:25) — tudo no main
1. `tools/regras-teste.py` → `firestore.teste.rules`/`storage.teste.rules` (= loja + relatorios/), `firebase.teste.json`; prova `teste-regras-teste.js`.
2. `functions/ambiente.js`: projeto/dono/chave num lugar só; no teste e-mail e mídia NÃO saem → `saidas/`. Prova `teste-ambiente.js`.
3. Leitor: `python3 tools/relatorios.py [dias]` (workflow `ler-teste.yml`, conta github-le só leitura). Prova `teste-le-teste.js`.
4. lafouch-teste configurado sem chave (`tools/configura-publicar-nuvem.sh teste`, número 518966776962, dados em `tools/teste-projeto.json`).
   A conta github-publica do TESTE ajusta o próprio teste: a NUVEM roda `configurar-teste.yml` (dono não precisa mais do Cloud Shell para o teste).
5. Publicado no teste: 26 funções + regras (Firestore e Storage).
6. Pacote do cupom (ramo `nuvem/pacote-teste` = ramo nuvem/pacote-cupom-24-11 sobre o main com ambiente.js) publicado SÓ no teste
   (`publicar-nuvem.yml` onde=teste ramo=nuvem/pacote-teste). Prova real `teste-cupom.yml` → 27/27 ok (run 46192313028).
7. App Android `com.lafouch.app.teste` criado no lafouch-teste (`app-android-teste.yml`); dono guardou o segredo GOOGLE_SERVICES_JSON_TESTE.
   Recado à APP com a regra do relatório (28/11 23:50).

8. (30/11) Destaque das avaliações no Início (26a/26c, por dentro 6b): ramo `nuvem/destaque-avaliacoes` (7085b900; Argus no emulador
   1558/1558, estragos 5/5, run 46462596623). No teste roda o ramo `nuvem/teste-30-11` = destaque + pacote do cupom (cherry-pick do 538be4df):
   publicado no lafouch-teste 30/11 (run 46468187419, 26 funções) e cupom real 27/27 (run 46468869941). Loja real: junto com APP e SITE,
   com OK ESBOCO + PUBLICAR do dono (decidido 30/11 13:57). Daqui em diante o teste usa nuvem/teste-30-11 (não mais nuvem/pacote-teste).

9. (02/12) Stella: central APROVADA 12:49 (work/nuvem/ESBOCO-STELLA-CENTRAL-02-12.md), B5 feito pelo dono (GROQ_KEY e ANTHROPIC_KEY em lafouch-2f6bd), B4 APROVADO 13:22 (work/nuvem/B4-TESTLAB-PELA-NUVEM-02-12.md). Dono 13:26 (opção A): tudo isso ESPERA o LaFouch Teste instalado; depois fatias só no teste. Até lá: apoio à APP.

10. (03/12) Central da Stella LIBERADA (dono 03/12: LaFouch Teste pronto). Ramo `nuvem/stella-f1` = fatia 1 (regras stella*) + fatia 2 (porta stellaPasse). No TESTE roda o ramo `nuvem/teste-03-12` = stella-f1 + destaque + pacote do cupom: regras publicadas 03/12 (run 47126740675) e tudo (run 47133036913, 27 funções; stellaPasse criada); emulador 3644/3644 + 9/9 estragos (run 47129899804); cupom real 27/27 (run 47133794761). Falta o dono rodar work/nuvem/F2-CRACHA-COMANDOS-03-12.md (conta stella-pc sem chave). Loja real: nada.

11. (03/12 15:36, dono: o Argus entra PRIMEIRO no LaFouch Teste) No TESTE agora roda o ramo `nuvem/teste-03-12b` = teste-03-12 (Stella f1+f2, destaque, cupom) + Argus AO VIVO da Sala (stellaArgus + fotos no Storage, só no teste): publicado 03/12 (run 47179286936, 27 funções + regras do Firestore e do Storage); emulador 3644/3644, 9/9 estragos e 30/30 do ao vivo (run 47176116247); cupom real 27/27 (run 47180021580). Crachá do PC funcionando (sessão do PC, ~14:50, com --include-email). Loja real: nada.

## Aprovado e esperando outros
- Pacote do cupom da loja + VIP só com e-mail (aprovado 24/11): parte da nuvem PRONTA e provada no teste. Espera APP (emitir px com email/venda/total;
  repetir em motivo 'tente'; lojaDesfaz) + SITE (motivo 'conta' → Entrar/Criar conta) + OK ESBOCO + ordem do dono → então merge do ramo no main e publicar na loja.
- Fatia 6c (aprovada 28/11 23:59, work/ideias/COMO-FAZER-CANAL-DE-TESTE-SITE.md): site de teste usa o lafouch-teste e manda relatórios de erro +
  números das ferramentas (provador, leitura, atendente; sem imagem) para a área de testes. DEPOIS das 5 fatias do app. Na nuvem vai precisar:
  regra nova em tools/regras-teste.py para os números das ferramentas (campos e limites a combinar com o SITE) + leitor mostrar.
- Titan-cérebro na nuvem (27/11, teto US$10/mês): pausado pelo dono até a modularização.
- Bancard vPOS: dono reenviar documentos quando o portal voltar (500/520); integração só depois da aprovação.
- Cupom partes 3 (caixa: um desconto, nada em OFERTA) e 4 (datas na loja); App Check "exigir": decisão do dono.

## Próximo passo exato
1. `python3 tools/status.py ler NUVEM`; responder recados (APP pode pedir ajustes do relatório; conferir com `python3 tools/relatorios.py 1` quando o 1º relatório chegar).
2. Se nada novo: esperar o dono. Não publicar na loja real sem OK ESBOCO + ordem.

## Como testar aqui
`cd functions; for t in teste-*.js; do NODE_PATH=/tmp/stub/node_modules node $t; done` (stub de @simplewebauthn/server: criar /tmp/stub/node_modules/@simplewebauthn/server/index.js
com exports vazios, sem rede para npm). Push: `git stash; git pull --rebase; git push origin HEAD:main; git stash pop`. Workflows: só `gh api` REST (sem GraphQL).
