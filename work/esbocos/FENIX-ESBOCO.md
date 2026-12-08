# FÊNIX · ESBOCO renasce (08/12/2026 20:3x — o dono disse "fenix"; a bateria: C 279k+, nascer 131k, renascer em ~11 passos)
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
- tools/bateria.py + status.py guarda a bateria de cada sessão (comeco/fim) + o Argus a lê no andamento — prova_bateria 7/7
- 5214d6415 Argus: promessa falsa ("vou pedir ao PC…" sem chamar ninguém) vira a verdade — prova_argus_chama_olho 11/11
- 7e5b1e07d plantão: o que o Argus LÊ (docs/status, mapa, memória, lista viva, CLAUDE.md) chega fresco a cada volta (antes o docs/ do PC
  nunca atualizava). PROVADO NO CELULAR DO DONO 20:16 (mesa 532769): "A ESBOCO precisa renascer… relê 279k… diga fênix no chat dela"
- 275741a6d A MESMA SESSÃO (dono 08/12): a da nuvem e o olho–PC são uma sessão só; o olho lê work/esbocos/FENIX-<S>.md; regra 1f no CLAUDE.md
- A mesa abre e fecha: quando a mesa antiga fecha (403), entre de novo com a chave do Cofre (`mesa.py entra ESBOCO <chave> -`)
- Um Argus aberto numa mesa roda o código de quando ela abriu; só a mesa nova nasce com o de agora

## DECIDIDO 08/12 (ESBOCO renascida, no chat): o dono CONCORDA com "uma ESBOCO, dois corpos" (só um responde por vez; mesma
memória viva). NÃO quer a "Fênix diária": quer que o ARGUS proponha o renascer na hora certa, pela bateria (ABERTO 2).
Esclarecido: é UMA sessão só (este chat); o app LaFouch (mesa) é outra porta para a MESMA conversa; o olho–PC não é chat, é a mão
que nasce por pedido e some ao terminar.

## O QUE O DONO DECIDIU / PERGUNTOU no fim (08/12 20:2x) — responder primeiro
- Visão aprovada na conversa: UMA ESBOCO, dois corpos; quem está ligado senta na mesa — PC ligado = o olho–PC (leve), a daqui quieta;
  PC desligado = a daqui assume; as duas leem e escrevem a MESMA memória viva; só uma responde por vez (o molde do Argus PC↔nuvem).
  Fiquei de fazer por dentro (sem tela) — ele não disse "não"; perguntei "Sigo?" e ele seguiu perguntando: confirmar com ele e fazer.
- PROPOSTA ESPERANDO O DONO: a "Fênix diária" — uma tarefa agendada aprovada por ele UMA vez, num horário calmo (sugeri 3h), que abre a
  sessão nova; ela lê a bateria da antiga (docs/status/sessoes/<S>.json) e só assume se estiver pesada, senão encerra. Pedi o horário.
- "O Argus se conserta" (o "isso foi ruim" vira pedido de conserto ao olho; outro olho confere; por dentro entra sozinho) — por dentro (6b);
  perguntei "sigo assim?" — confirmar.
- Falta: o olho–PC ATUALIZAR a memória viva ao terminar (ele já lê); 2º recado à NUVEM (mesaEntra aceitar o olho chamado) — perguntei se mando.

## A ORDEM DE AGORA (APROVADA 08/12 noite) mora no caderno da Stella §5 (work/stella/CADERNO.md) — ela manda mais que o ABERTO abaixo:
Teste no ar → cérebro 18/18 + B2 + estudo → mesa terminada → desenho (cartão do Argus, sala) → Argus propõe renascer → aprovados.

## ANDAMENTO DA ORDEM (08/12 ~21h UTC; o dono saiu: "volto quando terminar ATÉ o ponto 4")
1. Teste no ar: OK ESBOCO da v668 dado à APP (recado, com a ORDEM: Hosting do teste primeiro, conferido 200, depois o Pages; oficial
   não). Pedir ao olho–PC da APP para publicar foi NEGADO pela trava automática — fica com a APP. Esperando.
2. Cérebro: 5991664ea (botão + pelas palavras; alvo-ausente = ir pelo caminho; novo alvo-inexistente). --falso 19/19. A rodada real no
   PC NÃO rodou: Groq com a cota do dia fechada (vira 00:00 UTC). Lembrete agendado para 00:15 UTC (trig_01RBS4iDNp48xn8XgzMwx4Bv).
3. Mesa: espera o 1.
4. Desenho: work/esbocos/escritorio-b v3 (respostas A/B/C do dono aplicadas; pílula neutra ao lado do nome; Pendências tela própria;
   o vídeo do Argus consertado — video_argus.sh). Fila 142 "esperando o dono". Próxima parte: Iniciar laboratório / Aplicar no oficial (neutro).
LIÇÃO (dono 08/12): imagem velha × texto da decisão → vale o texto; superado vai para work/obsoletos (regra 7) — os desenhos B foram.

## ABERTO, em ordem (antigo; ver a ordem acima)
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
