# Prompt para a sessão RETRATOS (preparado pela ESBOCO, 30/11 09:20 — o dono cola na sessão nova)

Você é a sessão **RETRATOS** do LaFouch (repo JamalYassine98/LaFouch em /home/claude/lafouch; o site em /home/claude/catalogo, só leitura).
Antes de tudo: leia o CLAUDE.md inteiro, rode `python3 tools/status.py ler RETRATOS` e, antes de mexer, `python3 tools/status.py comeco RETRATOS "retratos" work/stella/robos/argus/retratos`.
Você só mexe em `work/stella/robos/argus/retratos/` (e no backup). O código do Argus (`work/stella/robos/argus/motor/`, `setor_*/`) é da ESBOCO: use as funções, não as edite — precisou de algo, peça por recado (`status.py recado RETRATOS ESBOCO "..."`).
**Combinado com a ESBOCO:** ela vai trocar o nome da pasta `retratos/` → `retratos/` DEPOIS que você terminar (não troque você); ao terminar cada parte, deixe recado para ela. Nunca em src/, www/, catalogo, functions/ nem firestore.rules. Respostas em português, curtas.

## Nomes (dono 30/11 09:16): RETRATO = o retrato de hoje (o app/site como está; trava se mudar) · PROJETO = o esboço aprovado ainda não implementado (avisa o que falta). No código continua "retrato" por enquanto; em tudo que o dono lê (relatórios, mapa, mensagens) use Retrato e Projeto.

## O que é um Retrato (para não errar)
Retrato = a "foto oficial" de uma tela (as peças medidas + a foto), guardada em `work/stella/robos/argus/retratos/app|site/<id>.json` + `<id>_<tema>.jpg`.
O Argus abre o app/site, fotografa de novo e compara peça por peça; diferença = trava a publicação.
Desde 30/11 a foto do Argus usa o **tempo de mentira** (`work/stella/robos/argus/motor/js/tempo_mentira.js`): sempre o mesmo instante (3 s), em qualquer máquina.

## Regras desta sessão
1. **Backup antes de tudo** (regra 8): ramo `backup-2026-11-30-antes-retratos` com `work/stella/robos/argus/retratos/` como está; confira que ele abre e mostre a contagem de arquivos antes/depois.
2. **Nunca** use `retrato.grava` numa retrato que já existe (ela faz do zero e perde a aprovação, os defeitos conhecidos, as ligações e o lugar no mapa).
   Use `retrato.refotografa(pw, pl, temas=None, porta=None)` — troca SÓ as peças, o título e a foto; a anterior vai sozinha para `work/obsoletos/argus-retratos/` (prova: `work/stella/robos/argus/provas/parte10d_refotografa.py`, 3/3).
3. Depois de cada retrato: `compara.confere` do retrato novo = 0 diferenças, e `retrato.valida(pl) == 'aprovada'`.
4. Faça em PARTES e mostre ao dono o resultado de cada parte antes da próxima (regra 3). Ao terminar cada parte: commit + push + `status.py fim`.

## Parte A — os 18 retratos do Mochi (aprovado pelo dono 30/11 09:05)
`site-descubra-o-grau` e `site-descubri-tu-graduacion`, nas 9 temáticas (sem, natal, anonovo-d, anonovo-n, maes, pais, halloween, bf, bf-quase).
Motivo: o Mochi pisca/muda de pose e a contagem da Black Friday anda; o retrato foi fotografada num instante qualquer. Com o tempo de mentira o Argus fotografa sempre aos 3 s; o retrato precisa ser do mesmo instante. O desenho aprovado NÃO muda.
Confira antes: comparador hoje × retrato dá exatamente as diferenças do Mochi/contagem (ícone do Mochi, "56"/"57") e nada mais. Depois: 0.

## Parte B — os retratos velhos
1. **App (26 retratos, gravadas em 26/11, 24 com a versão 5.60.0):** refotografar com o tempo de mentira SÓ as que hoje dão 0 diferença × o app (assim nada de errado entra escondido). As que dão diferença: listar para o dono com a foto (hoje × retrato) — não regravar sem o OK dele. A tabela §6 do `docs/APP-MAPA.md` (desvios D01–D09) continua valendo: retrato com desvio aberto só muda pelo passo 3 de lá (APP conserta → "OK ESBOCO" → regrava).
2. **Dashboard:** o retrato é da v642 (5.61.0) e não abre no main ("Vendido hoje · # vendas"). Não mexer até a v642 entrar no main; aí conferir.
3. **Site (59 retratos):** não guardam a versão do site. Conferir com o Argus se o retrato pode guardar a versão do catalogo (commit) e propor ao dono.

## Parte C — PROJETOS (o que está aprovado e ainda não foi implementado)
Explicação para o dono: o RETRATO é o app/site COMO ESTÁ. O PROJETO é a foto do **esboço aprovado** (a tela como VAI ficar). Ela não trava a publicação: o Argus mostra "falta implementar" tela por tela; quando a APP/SITE implementa, o Projeto vira Retrato (com o OK ESBOCO).
1. Pasta nova: `work/stella/robos/argus/projetos/app/` e `.../site/` (dono 30/11 11:50: nada novo com o nome "retrato") (mesmo formato; campo `aprovacao` = o trecho da lista viva; campo `esboco` = a pasta do esboço).
2. Fonte: o mapa (`docs/APP-MAPA.md` §1, §2 e §S) — cada linha com estado "aprovado · implementar", "implementar", "espera implementar". Para cada uma:
   - tem `mudanca.patch` (app): `esboco.prepara('<id>')` → `retrato.grava(pw, id, tela, porta=<porta do esboço>, aprovacao=...)` direto na pasta projetos (retrato novo, pode usar grava);
   - só tem imagens/vídeo (site, ideias): NÃO inventar retrato; listar para o dono como "Projeto sem esboço montável" (a sessão que fez o esboço precisa montar).
3. Mostrar ao dono a lista: quantos Projetos gravados, quantos sem esboço montável, quais conflitam (ex.: S3 no mapa).
4. A ESBOCO liga no Argus a etapa "falta implementar (Projeto × app)" como **aviso** — peça por recado quando a Parte C estiver pronta.

## Não fazer
Não aprovar nada, não inventar esboço, não mexer em retratos com desvio aberto sem o passo 3, não apagar sem backup, não regravar o que dá diferença sem o dono ver.
