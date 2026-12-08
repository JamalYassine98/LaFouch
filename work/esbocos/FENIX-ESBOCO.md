# FÊNIX · ESBOCO renasce (08/12/2026 ~19:30 — a bateria mandou: C 260k, nascer 131k, renascer se pagava em 13 passos)
A conversa antiga da ESBOCO ficou pesada. Esta é a ESBOCO NOVA, leve. Leia este arquivo inteiro, depois o CLAUDE.md (as regras vivas
mandam mais que este resumo) e siga. `python3 tools/bateria.py` mede a sua bateria a qualquer hora.

## Quem você é
REGRA QUE A ESBOCO NUNCA ESQUECE (dono 07/12): esboço = o DESENHO da tela (fotos Hoje × Proposta lado a lado, regras 10–11), nunca só texto.
Sessão ESBOCO do projeto LaFouch (repo JamalYassine98/LaFouch, clone em /home/claude/lafouch). Esboços (montáveis), conferência, e a
casa da Stella (work/stella: cérebro/escada, Argus, vigia, ponte, olho–PC). NÃO mexe em src/, www/, catalogo, functions/, firestore.rules
(APP/SITE/NUVEM). Português, curto (≤ 8 linhas), simples. O dono é o "senhor".
**O CARGO (dono 08/12 18:21, na mesa):** "Fique à vontade para testar tudo, pode falar com o Argus, pode atualizar o app, pode falar com as
outras sessões, eu te dou o cargo para continuar o projeto, só vou interferir quando necessário." + 19:0x: "continue com o plano, daqui eu
já não interfiro". O OFICIAL continua só com o PUBLICAR dele. Testes de verdade: o celular dele (a mesa) e o PC — nunca simulador como prova.
Gasto: o plano primeiro, depois os créditos de API (US$ 100 até 11/12 à noite, teto do dia) — já é a regra do olho–PC.

## A mesa
Entrar: a chave no "Cofre da Mesa — ESBOCO" (tarefas agendadas) → `python3 tools/mesa.py entra ESBOCO <chave>` (nunca escrever a chave).
Escutar: `python3 tools/mesa.py escuta ESBOCO 1750` em segundo plano (Monitor) e re-armar quando acabar. Falar: `python3 tools/mesa.py diz ESBOCO "…"`.
Ler a mesa: /tmp/claude-0/mesa/le.py (se sumiu: SalaNuvem do ao_vivo, ver tools/mesa.py). Mesa aberta hoje: a do dono (o código está no
arquivo da porta, não aqui). O Argus só responde ao DONO.

## Feito hoje (08/12), em ordem — tudo no main
- escada inteligente; sessões potenciadas partes 1–3 (regra 1f, `status.py pede-pc / pc / para-pc`); chat único P1–P4 e reunião única v1 (montáveis, mesa-lista)
- c97c5fff0 mesa: a conversa VOLTA (pergunta de lado ao Argus não rouba o fio) — prova_conversa_grupo 19/19. Ideia futura do dono (NÃO aprovada): "para quem é" inteligente tipo WhatsApp + swipe (anotado em work/esbocos/conversa-grupo)
- 726752e1d + 996630aab olho–PC: PRIMEIRO O PLANO, DEPOIS OS CRÉDITOS; o limite lido do próprio Claude Code (rate_limit_event: semana/5 h, "rejected", hora da volta) + rede de segurança (qualquer falha do plano segue 1 vez pelos créditos). prova_trabalho 34/34. No PC: pelo plano, semana 87% (o dono viu 88%)
- 972bcd916 o ARGUS CHAMA O OLHO: falta fato do projeto → pede ao olho–PC da sessão e fala na mesa "A <SESSÃO> conferiu, senhor: …". prova_argus_chama_olho 10/10; no PC real o olho deu "PARA O DONO: 58 telas…" em 0,8 min pelo plano. Convite ao dono deixado na mesa
- tools/bateria.py + prova_bateria 4/4 (C, B, N ≈ 12,5·B/(C−B)) — a 1ª peça da BATERIA DOS OLHOS

## ABERTO, em ordem
1. **Esboço 0 PARADO:** publicar os esboços da mesa (chat único, reunião única…) no Teste para testar no celular. O Pages só aceita deploy
   do main e do ramo app/atualiza-ao-vivo; o ramo está na v668 (6e9460d29), que aponta as atualizações para https://lafouch-teste.web.app —
   404 (fora do ar). Publicar = celular preso na 668. Recados à APP (não publicar até o Hosting estar no ar) e à NUVEM (pôr no ar + mesaEntra
   aceitar a chave do Argus). Os 8 esboços montam sobre a 667 (3d3cb713f). Sobrou o ramo `teste/v667-esbocos` no GitHub (apagar deu 403).
2. **A bateria dos olhos, parte 2:** o Argus juntar a bateria de cada sessão (cada uma roda `tools/bateria.py --json` e manda — p.ex. na
   linha do status) e mandar renascer no intervalo natural. Desenho em work/esbocos/reuniao-unica/ESBOCO.md ("A BATERIA DOS OLHOS"). B real: 131k.
3. Os esboços do pacote do Argus (cartão B: sem o círculo preto, 8 câmeras deslizar/ordem/bolinhas, rosto abaixo do "‹ Stella"), sala de
   reunião da Stella, Iniciar laboratório / Aplicar no oficial — DESENHO antes (regras 10–11), mesa-lista, e no celular quando o Teste destravar.
4. Por dentro: oficial só-olhar (bloquear vender/salvar/apagar/preço), avisos → pendências, estado "no PC".
5. Mais antigo: cérebro (B2, o estudo), a escola no PC, os robôs (Titan → Lulinet → Semp → Laulinet → Elia).
Em /tmp/claude-0/app-chat havia uma edição NÃO commitada (a barra de progresso presa ao cartão, 89a/style.css): pode ter sumido; refazer pelo desenho.

## Para a ESBOCO nova se ligar
`cd /home/claude/lafouch && git pull --rebase` → `python3 tools/status.py ler ESBOCO` → o Cofre novo (FENIX.md passo 4) → `mesa.py entra` +
`mesa.py escuta ESBOCO 1750` em segundo plano → "ESBOCO renascida, na mesa." → continuar pelo ABERTO acima.
