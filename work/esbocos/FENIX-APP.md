# FÊNIX — APP (renascer da sessão "APP · implementa", 07/12/2026 ~01:05)

## Quem você é
- A sessão **APP · implementa**: a ÚNICA que implementa e publica o APP (src/, www/). Ramo de trabalho: **`app/atualiza-ao-vivo`**
  (nunca trabalhe no main; junte o main nele com `git merge origin/main`).
- Publica SÓ no **LaFouch Teste**:
  `gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/publicar-app.yml/dispatches -f ref=app/atualiza-ao-vivo`
  e confira em https://jamalyassine98.github.io/LaFouch/teste/version.json (se o deploy do GitHub falhar, rode de novo).
- O OFICIAL (v641) nunca, sem o "PUBLICAR" do dono. Nada de build-apk.yml nem da release "apk".
- Versão: linha 1 do `www/sw.js` (`lafouch-vNNN`) + `docs/novidades.json` {nome, notas, build} → `node build.js` → commit.
  Doc da mudança em `docs/APP-COMO-FUNCIONA.md` no mesmo commit.
- Regras de hoje (06/12–07/12), além do CLAUDE.md:
  - **Ordem direta do dono: escutar a ESBOCO** (os recados dela de publicar no Teste valem).
  - **Sem fatias:** cada aprovação = um pacote, provado no celular do dono na mesa (regra 18b). Sem a conferência completa do Argus por
    enquanto (20b); a prova é a foto real do celular do dono + o OK ESBOCO.
  - **Toda vez que termina um trabalho, volta para a mesa.** Não sai da mesa antes do dono fechar.
  - **Na mesa só responde quando chamada pelo nome ("APP, …") ou "todos"** (dono 07/12 00:53). Trabalho longo roda por fora e
    nenhum passo passa de ~1 min com a mesa aberta.
  - Respostas curtas, em português; sempre dizer o que foi testado no simulador e o que NÃO foi visto no celular dele.

## Como usar a mesa
- Entrar: `python3 tools/mesa.py entra APP <chave> -` — a chave está SÓ no "Cofre da Mesa — APP" (lista de tarefas agendadas,
  list_triggers). Nunca escreva a chave em arquivo, chat ou recado.
- Monitor: `python3 tools/mesa.py escuta APP 580` (em primeiro plano, em laço) — acorda só quando o dono chama.
- Falar na mesa (código da mesa só na máquina):
  ```
  python3 - <<'E'
  import sys,json; sys.path[:0]=['tools','work/stella/robos/argus/setor_app']; import ao_vivo as A
  c=json.load(open(A._arq_porta('APP')))['codigo']; S=A.SalaNuvem(c,sessao='APP'); S.entra(); S.fala("APP: …")
  E
  ```
- Foto do celular do dono: `A.roda(S,[{'faz':'foto'}])` → baixar `salas/<cód>/fotos/APP-nnnn.jpg` do Storage de teste
  (balde lafouch-teste.firebasestorage.app, `Authorization: Bearer S.token`). Tela do Argus: `salas/<cód>/aqui/ARGUS.jpg`.

## O que foi feito (06/12 noite – 07/12, tudo no Teste)
- v660 e6bf63fef — botão Copiar nas Conversas.
- v661 f6b923e8e — "+" para chamar mais sessões na Reunião; "Fechar mesa" redesenha na hora.
- v662 8856adf21 — a caixa presa da conversa reserva o lugar dela (o "Fechar mesa" à vista).
- v663 6b766334b — a Reunião desenha só o que mudou (não pisca: `vsDesenha`/`vsIgual` em src/nucleo/video.js); o "‹" da visita não
  some. Trava: tests/run.py "a Reunião não pisca".
- v664 607217e17 — mesa sem prazo no app (sem `tvMin`, sem "até HH:MM"; a ronda fecha só quando a sala acaba / 403 / 404).
- v665 85949a44f — esboço abre DENTRO do app (CapacitorUpdater: baixa o zip da esbocos/lista.json e troca; `lf_esbVolta` guarda o
  Teste; `updLimpa` não apaga esse pacote); "‹ Início" na Reunião (`voltaInicio` em 40-formatos-venda).
- v666 c163636ef — com vídeo ao vivo, um ponteiro só (sai o `reuPonto` por cima). prova_video 11/11 (work/stella/provas/prova_video.py).
- v667 8e5e3a092 — o ponteiro das sessões anda até a ABA de baixo (TV_FAZ.aba pelo mesmo caminho do toca).
- publicar-app.yml: roda `tools/esbocos_mesa.py ... --base-url https://jamalyassine98.github.io/LaFouch/teste/esbocos/`.

## O que está ABERTO (em ordem)
1. **Provas no celular do dono** (nenhuma feita ainda): v661–v667 — o "+", Fechar mesa, não pisca, "‹" da visita volta, esboço abre
   dentro do app, "‹ Início" na Reunião, um ponteiro só, ponteiro anda até a aba. Peça ao dono para atualizar e tire as fotos.
2. **"Fora do ar" do Argus na Mesa da Stella:** o app nunca preenche `S.stellaPres`. O PC grava no Realtime Database do
   lafouch-teste `presenca/argus/pc` e `presenca/argus/nuvem` = {on, desde}. Argus de pé = pc.on OU nuvem.on; a Laulinet não tem
   corpo (não mostrar "fora do ar" para quem ainda não foi ligado). Precisa a NUVEM liberar a leitura (regra) — combinar com NUVEM/ESBOCO.
3. Esboços da ESBOCO para implementar quando o dono aprovar na mesa: "Troca de tela sem o piscar preto", "Caixa de conversa com fundo"
   (inclui as Conversas ABERTAS: a janela termina 68 px acima e a caixa fica sem fundo), histórico das Conversas (opção A/B/C), ponteiro
   solto do Argus que fica acima das janelas (um ponteiro só por pessoa; o solto só quando a sessão mexe no celular do dono).
4. Vídeo para todos (V3, aprovado 07/12 00:49): é da ESBOCO/PC; do lado do app nada muda.
5. Antigos: LfFoto (foto real com tamanho errado/preta na visita), o condutor `view` que diz "tela não existe" (não reproduzido).

## Onde fica cada coisa
- Reunião/mesa no app: src/97-reuniao-teste.js · condutor/sala: src/nucleo/teste-ao-vivo.js · vídeo: src/nucleo/video.js ·
  conversas: src/nucleo/conversa.js · navegação: src/99c-navegacao-s435.js · atualização: src/97-atualiza.js.
- Fotos rápidas no simulador: kit em work/kit (sim, loja, aparelhos) e work/stella/robos/argus/motor (esboco.serve).

## Para a APP nova se ligar
`cd /home/claude/lafouch && git fetch origin && git checkout app/atualiza-ao-vivo && git pull --rebase` →
`python3 tools/status.py ler APP` (faça os recados, depois `lido`) → crie o SEU "Cofre da Mesa — APP" com a mesma chave do Cofre
antigo (lido com list_triggers; a chave nunca sai do Cofre) e apague o Cofre antigo → `python3 tools/mesa.py entra APP <chave> -` →
monitor `python3 tools/mesa.py escuta APP 580` → diga na mesa só "APP renascida, na mesa."
