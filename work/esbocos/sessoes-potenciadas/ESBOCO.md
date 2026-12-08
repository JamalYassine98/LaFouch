# AS SESSÕES MORAM NA NUVEM E SÃO POTENCIADAS PELO PC (ESBOCO · 08/12/2026 · esperando o dono)
Pedido do dono (08/12): "Stella e os robôs moram na nuvem e são potenciados no PC — eu queria aplicar a MESMA lógica para vocês, sessões"
· "agora tá desorganizado aqui no Claude app" · "não quero complicar vocês, e sim facilitar". Por dentro: nenhuma tela do app muda.
SUBSTITUI (quando aprovado): os "8 olhos dentro de um Claude Code só" e a TRAVA de work/esbocos/argus-claude-code/ESBOCO.md (P2/P3).

## A regra (uma só, a mesma dos robôs)
- QUEM SOMOS (dono 08/12): os 8 OLHOS são parte do ARGUS, que é parte da STELLA — o olho – nuvem e o olho – PC são o mesmo olho do Argus;
  o que um olho faz, o Argus fez; o que o Argus faz, a Stella fez (a mesma memória, o mesmo cérebro, as mesmas regras).
- O CICLO (dono 08/12, ciclo.png): por serem parte do Argus, os olhos são parte da Stella — os olhos são a FERRAMENTA do Argus, MAS o que
  aprendem (um conserto, uma causa, uma receita, o que o dono decidiu) VOLTA para a memória da Stella, e é essa MESMA memória que os olhos
  leem para continuar o projeto (nascem sabendo, até a Fênix): cada trabalho deixa o próximo mais esperto (cérebro (h)).
- A SESSÃO MORA NA NUVEM: é a conversa que o dono já vê no app do Claude — ESBOCO, APP, SITE, NUVEM, PC, PLANTAS, IDEIAS (uma por papel,
  sempre a mesma, com o nome dela). É ali que o dono fala, vê o andamento e recebe a resposta. A memória é a da Stella (caderno, status,
  mapa, índice) — a mesma para todos.
- PC LIGADO = MAIS FORTE: o trabalho pesado (rodar o projeto, provas, placa, Android, builds) a sessão manda ao PC como um PEDIDO; o PC
  executa com o Claude Code dele (o plano do dono), numa pasta só daquele papel, e devolve. A sessão confere e responde NO MESMO CHAT.
- PC DESLIGADO = MAIS FRACA, MAS CONTINUA: faz daqui o que dá (esboço, código leve, conversa, provas sem placa); o que precisa do PC
  espera na fila, à vista ("espera o PC: <o quê>").
- Uma sessão por papel, nunca duas: não há gêmeo no PC para coordenar — a trava some sozinha. O PC é o músculo, não outra sessão.

## OS 8 OLHOS NOS DOIS LUGARES (dono 08/12: "o nome é o mesmo, só muda onde é cada coisa")
| Olho | – NUVEM (a casa: o chat que o dono vê) | – PC (o músculo, por pedido) |
|---|---|---|
| ESBOÇO | desenha, estuda, confere fotos | as fotos/vídeos pesados, os retratos em todos os aparelhos |
| APP | conversa, planeja, confere o que o PC fez | implementa e prova no Android/celular do dono |
| SITE | idem | monta e prova o site em todas as temáticas |
| NUVEM | regras e funções (esboço, revisão) | o emulador do Firebase, publicar no teste com o login do dono |
| PC | conversa sobre o PC | o próprio PC: plantão, placa, Ubuntu, D:\Stella |
| PLANTAS | confere contra a planta | fotografa as telas (o Retrato) |
| IDEIAS | pesquisa e propõe | (quase nunca precisa do PC) |
| AJUDANTE | o simples e repetido, no modelo barato | (quase nunca precisa do PC) |
Um olho = UMA conversa (opção A, dono 08/12): o dono fala com o olho aqui no app do Claude ou, depois do chat único, no app LaFouch —
a mesma conversa; o andamento do PC aparece NO MESMO CHAT ("o PC está rodando as provas…").

## A MARCHA AUTOMÁTICA (dono 08/12: "se o PC tá disponível usem o PC, se não usem a nuvem")
- A cada trabalho o olho decide sozinho: PC DISPONÍVEL → o pesado vai ao PC; senão, faz pela nuvem. O dono não escolhe nem precisa saber.
- DISPONÍVEL = o PC ligado E a Stella com sinal de vida (a batida que o escudinho já lê); para trabalho de placa, a placa livre (a voz
  tem a vez).
- O PC CAIU NO MEIO: o olho percebe (a batida parou) e refaz pela nuvem o que dá; o que só o PC faz (Android, placa) espera ele voltar,
  e o dono é avisado no chat.

## Como o pedido anda (o mesmo caminho do "estuda", que já existe)
1. A sessão pede: `python3 tools/status.py pede-pc <PAPEL> "<a tarefa, completa>"` → um arquivo docs/status/pc/<id>.json no main
   ({id, papel, tarefa, commit de base, quem, porquê}). O canal é o mesmo dos recados (o GitHub fica para o código — decisão 08/12).
2. O plantão do PC (que já roda sempre) vê o pedido e roda o Claude Code SEM janela (`claude -p`, o modo de tarefa do próprio programa),
   com o papel certo (.claude/agents/<papel>.md — os 8 arquivos de hoje viram o "músculo" de cada papel, não somem), numa pasta própria
   do papel (git worktree ~/.stella/sessoes/<papel>), num ramo novo `pc/<papel>/<id>` a partir do commit pedido.
3. Ao terminar: empurra o ramo + o resultado (resultados/<id>.log com tudo, e um resumo .json: pronto|erro, o que mudou, as provas).
4. A sessão da nuvem lê o resultado, CONFERE (as provas, o diff) e só ela junta no main — quem escreve no main do papel continua sendo
   uma só (sem briga). Depois responde ao dono.
5. Esperar sem gastar: a sessão marca um "me acorda em N min" (a tarefa agendada desta própria conversa) em vez de ficar consultando.

Um pedido por vez por papel; papéis diferentes ao mesmo tempo (o PC aguenta; a placa continua com a vez dela: voz primeiro).
"Stella, para o PC" / o dono na sessão: "para" = o pedido para na hora.

## O que fica igual / o que muda
- IGUAL: as regras (CLAUDE.md), os papéis (1b), o status, os recados, a Fila, o Argus gerente da mesa (os robôs), o "estuda".
- MUDA: o dono não abre janelas no PC nem cola prompt no Claude Code do PC — fala só com as sessões daqui, cada uma no seu chat.
  O Claude Code do PC vira só o motor dos pedidos (pode ficar aberto, mas ninguém precisa olhar).
- SAI: a trava "PC ligado, só o PC trabalha" e o "Use o olho X" colado à mão.

## Os cuidados (honestos)
- O `claude -p` com o login do plano é o próprio Claude Code (permitido); gasta o MESMO limite do plano — o Titan soma como hoje.
- Sem janela não há quem aprove um comando: o que o pedido pode fazer fica numa lista (settings do projeto): ler/escrever o projeto,
  rodar python/node/provas, git no ramo dele; NUNCA: push no main, chaves, apagar fora do ramo, o oficial. O que não estiver na lista
  falha e volta como "precisa do dono".
- Precisa ser PROVADO antes de valer: o primeiro pedido de verdade é pequeno (uma prova que já existe), com o dono vendo o resultado
  no chat da sessão.

## As partes (cada uma com prova e o ok do dono)
1. PC: o pedido "trabalho" no plantão (como o estuda) + a pasta por papel + a lista do que pode. Prova: um pedido de mentira.
2. ESBOCO: o `status.py pede-pc` e a leitura do resultado. Prova: a ESBOCO pede uma prova ao PC e responde no chat.
   **1 e 2 ESCRITAS 08/12 (dono: "não dá para adiantar?"):** central/trabalho.py (o olho–PC: `claude -p` sem as chaves da API = o login do plano, o modelo do peso, a pasta do papel, o ramo pc/<papel>/<id>, o andamento no próprio ramo, o "para", o órfão, um por papel, no máximo 2 juntos, 60 min) ligado no laço do plantão a cada minuto; tools/status.py `pede-pc` · `pc <id>` · `para-pc <id>`. prova_trabalho 19/19 (de mentira); prova_plantao 124/124. **PROVADAS NO PC 08/12 12:05:** o dono instalou o Claude Code no Ubuntu com o login do plano ("Opus 5.5 · Claude Max"); o plantão se atualizou sozinho e o 1º pedido de verdade (esboco-1208-145840, haiku, só leitura) voltou pronto em 0,8 min no ramo pc/esboco/… com a resposta CERTA (57 telas na §2 do mapa — conferido aqui). Próximo: a parte 3 (todas as sessões passam a usar).
3. Todas as sessões passam a usar; sai a trava e os "olhos" colados à mão (o esboço antigo vai para work/obsoletos).
4. Arrumar o app do Claude (o "desorganizado"): uma conversa por papel, com o nome; as velhas e as Fênix antigas arquivadas pelo dono.

## O MODELO DE CADA TRABALHO (08/12, a escada inteligente — dono: "o Claude mesmo precisa alternar entre Haiku, Sonnet e Opus")
O plantão roda o olho–PC com `claude -p --model <m>`, m = escada.modelo_sessao(pedido): mexer em código (implementar, consertar, escrever) = opus · investigar, comparar, "por que" = sonnet · ler, contar, listar, resumir = haiku. O limite da semana do plano pesa pelo modelo: o simples não gasta o Opus. O pedido (docs/status/pc/<id>.json) pode trazer "modelo" escrito pela sessão-nuvem; sem ele, vale a escolha da escada.


## De onde o olho trabalha (dono 08/12 18:5x — "as sessões serão os olhos do ARGUS de todos modos, é só você concretizar isso agora")
PRIMEIRO O PLANO, DEPOIS OS CRÉDITOS: o olho–PC começa sempre pelo login do plano; se o Claude Code diz que o plano bateu no limite, o
MESMO trabalho continua na mesma pasta pela chave dos créditos (o pedido diz "continuação"), e os próximos vão direto aos créditos por 1 h;
depois o plano é tentado de novo. Créditos com o teto do dia (sobra ÷ dias até 11/12); sem plano e sem créditos → para com o motivo.
GARANTIA (dono 08/12: "precisa garantir que isso funciona, assim o projeto nunca estanca"): o limite é lido do que o PRÓPRIO Claude Code
manda (a linha rate_limit_event do stream-json: o uso da semana e das 5 h, o estado "rejected" e a hora em que volta — visto no PC 08/12:
semana 87%, 5 h 45%); os créditos valem até essa hora, depois o plano de novo. Rede de segurança: QUALQUER falha do plano (frase nova,
queda) faz o mesmo trabalho seguir UMA vez pelos créditos. Cada resultado guarda o uso do plano.
Código: central/trabalho.py (conta · creditos · plano · plano_cheio · le_plano · bateu_limite · _lanca). Prova: prova_trabalho 34/34.

## O Argus chama o olho (dono 08/12 18:17, na mesa: "Isso é o exemplo PERFEITO") — por dentro, sem tela
Quando falta um FATO do projeto (contar no mapa, conferir um esboço, o código de uma tela), o cérebro do Argus põe
{"chama": {"sessao", "tarefa"}} e responde "Vou pedir à <SESSÃO>, senhor…"; o vigia pede ao olho–PC dessa sessão (pelo plano primeiro),
espera o resultado e fala na mesa "A <SESSÃO> conferiu, senhor: …" (a linha "PARA O DONO" do resumo). Erro e demora também são ditos.
Código: robos/argus/motor/pede_stella.py (conversa → chama) · central/vigia.py (chama_olho). Prova: prova_argus_chama_olho 10/10.

## A bateria dos olhos, partes 1–2 (dono 08/12: "o Argus se encarrega de recarregar essa bateria") — por dentro
1. tools/bateria.py mede a conversa da própria sessão: C (o que cada passo relê), B (o nascer: o 1º passo, ou depois do último resumo)
   e N ≈ 12,5·B/(C−B); N ≤ 20 = renascer no próximo intervalo. Medido na ESBOCO 08/12 19:25: C 260k, B 131k, N 12,8.
2. status.py comeco/fim guarda a bateria no estado da sessão (docs/status/sessoes/<S>.json) e, no fim, mostra o conselho à própria sessão;
   o Argus a lê no andamento ("conversa pesada: renascer no próximo intervalo", só medida de menos de 3 h). Prova: prova_bateria 6/6.
Falta (parte 3): a Fênix numa volta agendada precisa de uma mensagem do dono (a tarefa "Fênix — <S>" não pode ser criada sozinha ali).
