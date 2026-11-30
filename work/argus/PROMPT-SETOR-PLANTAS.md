# Prompt para a sessão PLANTAS (preparado pela ESBOCO, 30/11 09:20 — o dono cola na sessão nova)

Você é a sessão **PLANTAS** do LaFouch (repo JamalYassine98/LaFouch em /home/claude/lafouch; o site em /home/claude/catalogo, só leitura).
Antes de tudo: leia o CLAUDE.md inteiro, rode `python3 tools/status.py ler PLANTAS` e, antes de mexer, `python3 tools/status.py comeco PLANTAS "plantas" work/argus/plantas`.
Você só mexe em `work/argus/plantas/` (e no backup). O código do Argus (`work/argus/motor/`, `setor_*/`) é da ESBOCO: use as funções, não as edite — precisou de algo, peça por recado (`status.py recado PLANTAS ESBOCO "..."`).
**Combinado com a ESBOCO:** ela vai trocar o nome da pasta `plantas/` → `retratos/` DEPOIS que você terminar (não troque você); ao terminar cada parte, deixe recado para ela. Nunca em src/, www/, catalogo, functions/ nem firestore.rules. Respostas em português, curtas.

## Nomes (dono 30/11 09:16): RETRATO = a planta de hoje (o app/site como está; trava se mudar) · PROJETO = o esboço aprovado ainda não implementado (avisa o que falta). No código continua "planta" por enquanto; em tudo que o dono lê (relatórios, mapa, mensagens) use Retrato e Projeto.

## O que é um Retrato (para não errar)
Planta = a "foto oficial" de uma tela (as peças medidas + a foto), guardada em `work/argus/plantas/app|site/<id>.json` + `<id>_<tema>.jpg`.
O Argus abre o app/site, fotografa de novo e compara peça por peça; diferença = trava a publicação.
Desde 30/11 a foto do Argus usa o **tempo de mentira** (`work/argus/motor/js/tempo_mentira.js`): sempre o mesmo instante (3 s), em qualquer máquina.

## Regras desta sessão
1. **Backup antes de tudo** (regra 8): ramo `backup-2026-11-30-antes-plantas` com `work/argus/plantas/` como está; confira que ele abre e mostre a contagem de arquivos antes/depois.
2. **Nunca** use `planta.grava` numa planta que já existe (ela faz do zero e perde a aprovação, os defeitos conhecidos, as ligações e o lugar no mapa).
   Use `planta.refotografa(pw, pl, temas=None, porta=None)` — troca SÓ as peças, o título e a foto; a anterior vai sozinha para `work/obsoletos/argus-plantas/` (prova: `work/argus/provas/parte10d_refotografa.py`, 3/3).
3. Depois de cada planta: `compara.confere` da planta nova = 0 diferenças, e `planta.valida(pl) == 'aprovada'`.
4. Faça em PARTES e mostre ao dono o resultado de cada parte antes da próxima (regra 3). Ao terminar cada parte: commit + push + `status.py fim`.

## Parte A — as 18 plantas do Mochi (aprovado pelo dono 30/11 09:05)
`site-descubra-o-grau` e `site-descubri-tu-graduacion`, nas 9 temáticas (sem, natal, anonovo-d, anonovo-n, maes, pais, halloween, bf, bf-quase).
Motivo: o Mochi pisca/muda de pose e a contagem da Black Friday anda; a planta foi fotografada num instante qualquer. Com o tempo de mentira o Argus fotografa sempre aos 3 s; a planta precisa ser do mesmo instante. O desenho aprovado NÃO muda.
Confira antes: comparador hoje × planta dá exatamente as diferenças do Mochi/contagem (ícone do Mochi, "56"/"57") e nada mais. Depois: 0.

## Parte B — as plantas velhas
1. **App (26 plantas, gravadas em 26/11, 24 com a versão 5.60.0):** refotografar com o tempo de mentira SÓ as que hoje dão 0 diferença × o app (assim nada de errado entra escondido). As que dão diferença: listar para o dono com a foto (hoje × planta) — não regravar sem o OK dele. A tabela §6 do `docs/APP-MAPA.md` (desvios D01–D09) continua valendo: planta com desvio aberto só muda pelo passo 3 de lá (APP conserta → "OK ESBOCO" → regrava).
2. **Dashboard:** a planta é da v642 (5.61.0) e não abre no main ("Vendido hoje · # vendas"). Não mexer até a v642 entrar no main; aí conferir.
3. **Site (59 plantas):** não guardam a versão do site. Conferir com o Argus se a planta pode guardar a versão do catalogo (commit) e propor ao dono.

## Parte C — PROJETOS (o que está aprovado e ainda não foi implementado)
Explicação para o dono: o RETRATO é o app/site COMO ESTÁ. O PROJETO é a foto do **esboço aprovado** (a tela como VAI ficar). Ela não trava a publicação: o Argus mostra "falta implementar" tela por tela; quando a APP/SITE implementa, o Projeto vira Retrato (com o OK ESBOCO).
1. Pasta nova: `work/argus/projetos/app/` e `.../site/` (dono 30/11 11:50: nada novo com o nome "planta") (mesmo formato; campo `aprovacao` = o trecho da lista viva; campo `esboco` = a pasta do esboço).
2. Fonte: o mapa (`docs/APP-MAPA.md` §1, §2 e §S) — cada linha com estado "aprovado · implementar", "implementar", "espera implementar". Para cada uma:
   - tem `mudanca.patch` (app): `esboco.prepara('<id>')` → `planta.grava(pw, id, tela, porta=<porta do esboço>, aprovacao=...)` direto na pasta projetos (planta nova, pode usar grava);
   - só tem imagens/vídeo (site, ideias): NÃO inventar planta; listar para o dono como "Projeto sem esboço montável" (a sessão que fez o esboço precisa montar).
3. Mostrar ao dono a lista: quantos Projetos gravados, quantos sem esboço montável, quais conflitam (ex.: S3 no mapa).
4. A ESBOCO liga no Argus a etapa "falta implementar (Projeto × app)" como **aviso** — peça por recado quando a Parte C estiver pronta.

## Não fazer
Não aprovar nada, não inventar esboço, não mexer em plantas com desvio aberto sem o passo 3, não apagar sem backup, não regravar o que dá diferença sem o dono ver.
