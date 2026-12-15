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
| PC | conversa sobre o PC | o próprio PC: plantão, placa, Ubuntu, D:\LaFouch\Stella |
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

## PROPOSTA (ESBOCO 11/12 17:5x) — OS 8 OLHOS LIGADOS AO ARGUS POR UM CAMINHO SÓ · esperando o dono · nada implementado
As palavras do dono (PROPOSTAS-DO-DONO-11-12.md, falas 229–232): 17:42 "ja conectar os 8 olhos, se fizermos corretamente, a mesa ficaria
desnecessaria" · 17:43 "o caminho é o propio argus" · 17:44 "ainda não vamos desfazer da mesa por que não esta completo, primeiro temos que
implementar e deixar o Argus completamente funcional". E de manhã (fala 172): "o Argus teria 8 sessões (os olhos) ao dispor dele, já
que ele seria o próprio claude. Então os planos ficariam no app."
### O que o código faz hoje (lido 11/12 17:5x)
- CINCO ENTRADAS levam trabalho a um olho, e TODAS acabam na mesma porta (`trabalho.pede_local` → o olho–PC): (1) a sessão da nuvem pede
  pelo projeto (`status.py pede-pc`) · (2) o Argus precisa de um FATO e chama o olho (`vigia.chama_olho`, só leitura) · (3) o dono
  escreve "APP, …" no chat com a mesa fechada (`trabalho.chamadas`, pelo NOME no começo) · (4) o recado que o Argus leva a uma sessão
  · (5) a mesa aberta: um "ouvido" por sessão chamada, cada mensagem do dono vira um pedido (`ponte_stella.ouvido`). E uma sexta, por
  fora: a sessão da nuvem entra na mesa com a chave do cofre (`tools/mesa.py entra`).
- Cada entrada escreve a tarefa do SEU jeito (quatro textos diferentes) e devolve a resposta por um caminho próprio (fala na mesa · o
  chat "pendente" · o resumo no ramo).
- QUEM ESCOLHE O OLHO: o nome no começo da frase, ou o motor quando o Argus responde (os campos `chama` e `recado`). Não há um lugar
  que diga o que cada olho faz para o Argus escolher.
- A LISTA DOS OLHOS ESTÁ EM TRÊS LUGARES, E NÃO BATEM: `casa.OLHOS` (7: ESBOCO, APP, SITE, NUVEM, PC, RETRATOS, IDEIAS — veio da ponte da
  mesa) · `trabalho.PAPEIS` (8: … PC, PLANTAS, IDEIAS, AJUDANTE) e `trabalho.CHAMADA` (os nomes que o chat reconhece) · `docs/status/sessoes`
  (7, com RETRATOS). O circuito de 08/12 dizia PLANTAS; a ESBOCO trocou por RETRATOS em 11/12 sem ter certeza — O DONO DECIDE quais são os 8.
- AS MÃOS E A CÂMERA DO ARGUS no celular do dono só existem com a MESA aberta (a sala do Teste ao vivo). Um olho–PC não tem como
  pedir "abre a tela, toca, tira a foto" ao Argus: hoje só a sessão que entrou na mesa com a chave faz isso.
- Os limites: dois olhos–PC ao mesmo tempo, um por papel, 60 min cada; com o PC desligado o pedido espera.
### A proposta — quatro partes, uma por vez, cada uma testada pelo dono; a mesa FICA até o Argus fazer tudo
1. **UMA LISTA DOS OLHOS** (a mesma regra da divisão, feita hoje para os robôs): os 8 escritos uma vez em casa.py, com o que cada um
   faz em uma linha; a ponte, o trabalho e o chat leem de lá. Saem as três listas.
2. **UM CAMINHO SÓ: "o Argus passa o trabalho ao olho".** As cinco entradas chamam a mesma função: um texto de tarefa só (com de onde
   veio e para onde a resposta volta) e uma volta só (a resposta chega ao dono pelo Argus, no chat único). Saem os quatro textos.
3. **O ARGUS ESCOLHE O OLHO** pelo que o trabalho É (a linha de cada olho da parte 1), não só pelo nome no começo; o dono continua
   podendo chamar pelo nome. Quando o intelecto da frase existir, a escolha vem da ficha dele.
4. **AS MÃOS PARA OS OLHOS:** o olho pede ao Argus "abre esta tela, toca aqui, tira a foto" e recebe a foto de volta — o teste de
   verdade (regra 18b) pelo próprio Argus. Precisa que o app aceite as mãos do Argus sem a mesa aberta: é trabalho da sessão APP
   (src/), com esboço próprio. Só com esta parte pronta e provada a mesa pode sair — e só com a palavra do dono.
### O que NÃO muda
O olho–PC (a pasta, o ramo, o que pode e o que nunca pode) · o plano primeiro e os créditos depois · a mesa, as chaves e os cofres,
enquanto o dono não mandar tirar · o oficial fechado.
### Cuidado de ordem
As partes 1–3 mexem em `central/vigia.py`, `ponte_stella.py` e `trabalho.py` — os mesmos arquivos que a reestruturação (1b/1c, no
olho–PC agora) está ajustando. Para não colidir: implementar só DEPOIS de a reestruturação estar junta no main.
### O que ainda NÃO sei
- Quais são os 8 olhos de hoje (PLANTAS ou RETRATOS? o AJUDANTE existe como sessão?).
- Com o PC desligado, se o Argus da nuvem consegue acordar uma sessão do Claude sozinho (hoje não: o pedido espera).

## AS CONTAS MEDIDAS (ESBOCO 11/12 18:30–19:15) — em discussão com o dono · nada aprovado · nada implementado
A proposta acima (17:5x) ficou VELHA: foi escrita antes das falas 233–272 (PROPOSTAS-DO-DONO-11-12.md, Parte 15). Reescrever só com o "sim" do dono.

**De onde vêm os números:** os registros dos olhos–PC (docs/status/pc/resultados/*.json e *.log; os de 11/12 estão nos ramos pc/esboco/esboco-1211-*). O custo é o valor equivalente (saiu do plano).
- 8 olhos em Opus que terminaram (08/12–11/12): média US$ 4,90 (2,64–8,51) · 14 min (8–23) · 93 voltas · ~US$ 0,05 por volta · ~9 s por volta. Nascer: 10–55 s (pedido → começo). Haiku: 1 olho, 2 voltas, US$ 0,0068.
- 5 registros com o detalhe (08–09/12), tarefa média US$ 6,00 · 114 voltas · 18 min: reler a própria conversa 46% · ler coisa nova 29% · escrever 25%. Preços que saem dos registros (Opus, por milhão): escrever 20 · ler novo 8 · reler 0,20 → ler novo = reler 40 vezes.
- Um olho nasce com ~20 mil e cresce ~1.750 por volta; a releitura cresce com o QUADRADO das voltas (a fórmula dá US$ 2,73; o medido é 2,75).
- Olho parado pelo limite fica com custo 0 no registro (as duas colheitas, 30 e 60 min): falha a consertar.
- O acerto NÃO tem número: nenhum registro diz se o olho acertou (falta a nota "certo ou corrigido").

**O que o dono decidiu ou aceitou nesta conversa (falas):** RETRATOS, não PLANTAS; AJUDANTE = sessão nova no Haiku, com o mapa e os planos da ESBOÇO (233, 234, 246) · IDEIAS + ESBOÇO = ESBOÇO (247) · quem implementa testa; a casa da Stella: NUVEM na nuvem, PC no PC (238) · chamar de olho, não de mão (249) · o Fênix guarda na memória (250) · o "como se faz" fica nos planos, com a ESBOÇO (256) · "1 argus com 8 sessoes e olhos de ferramentas é mais barato" (266) · ele fala com o Argus (planos, ideias, esboços, como fazer) e o Argus usa as ferramentas (262) · quem decide se a interpretação está certa é o dono, com o Argus, antes da implementação (272).

**As contas feitas (preços medidos; o resto é conta):**
- O repasse Argus → olho custa ~US$ 0,05 por tarefa (<1%); o que dobra o custo é a sessão que carrega a tarefa anterior (US$ 11–12,70 em vez de 6,00).
- Limpar/renascer tem um ponto certo: quando o gasto de reler o que cresceu iguala o custo de nascer (≈ cada volta custando o dobro da primeira). Com nascer a US$ 1 (125 mil): ~75 voltas; folga larga (50–110 voltas = +4%; 30 voltas +23%; 300 voltas +57%). Depois de pausa maior que a guarda do serviço (1 h nos registros do PC): renascer sempre.
- Nascer leve (regras fixas iguais em toda sessão, pelo preço de releitura — NÃO conferido nos nossos registros — + só o trecho do assunto): nascer ~US$ 0,05, ~US$ 0,011 por volta (≈5× menos), ponto ~17 voltas; preço: 6–35% mais lento.
- Riscos para o acerto do nascer leve: a IA só acha o que procura; a busca pode falhar; perde o fio. Proteções propostas: regras inteiras no começo fixo; a ferramenta (intelecto) busca os planos do assunto; conferência no fim; a nota em cada resultado.
- Guardar curto (ficha) com o endereço da fala exata por trás; repassar a interpretação que o dono confirmou (fala 272).

## O ARGUS DE HOJE, PEÇA POR PEÇA (estudo ESBOCO 11/12 19:3x–19:5x) — só leitura · nada mudou
Pedido do dono (19:31): analisar o Argus ATUAL como é construído, saber o que cada ferramenta faz, e ver como entram os 3 ajustes (o Argus são as
sessões · os olhos são ferramentas · renascer com eficiência) SEM duplicados, tirando o que ficar imprestável. Li o cabeçalho e as funções de cada
arquivo (≈8.200 linhas); NÃO li cada função por dentro.

**1 · O conferidor (robos/argus/motor + setores) — "ver, tocar, conferir" sem motor de IA**
- Mundo e abertura: mundo.py (rede cortada, relógio parado, abertura limpa, letra) · abrir.py (abre o app/site no simulador) · loja.py (loja de teste, cenários) · aparelhos.py · esboco.py (monta a cópia do app com o patch do esboço; `hoje`) · montagem.py (o Argus de hoje por cima de um commit) · js.py.
- Ver: retrato.py (grava/valida o retrato aprovado: peças + ligações) · explorador.py (toca em tudo, acha lugares, cobertura, código morto) · mapa.py (APP-MAPA × retratos, desvios D) · mapa_telas.py (linhas de código de cada tela) · relatorio.py (foto marcada hoje × retrato, vídeo do toque).
- Tocar: dedo.py (o dedo único do simulador e do Android emulado) · perigo.py (botões que nunca toca).
- Conferir: compara.py (app × retrato, ±1 px) · toques.py (ligações + regras 15–16 + gestos) · familia.py (medidor das regras 13–17) · tempo.py · migracao.py (dados antigos) · origem.py (em que versão a diferença nasceu) · autoprova.py (prova que ainda enxerga) · limpeza.py (travas: nada piora; fase 2 com backup) · conhecidos.py (defeitos conhecidos = aviso) · versao.py (o número em 4 lugares).
- A rodada: fila.py (até 8 olhos em paralelo — processos com navegador, NÃO sessões — e retomar após queda) · rodada.py (registra etapa na hora) · escolha.py (o que conferir primeiro; telas do pedido) · selo.py · anota.py (resultado no STATUS) · plantao.py (a pausa) · github.py (Android emulado e emulador do Firebase).
- Portas: setor_app/porta.py (rapida · completa · inteligente) + itens.py, modos.py, emulador.py, no_emulador/coleta.py, defeitos_conhecidos.py · setor_site/porta.py + etapas.py (busca, carrinho, cupom, compra, idioma, rede…), consertos.py, estragos.py, lfsite.py, nuvem.py, ponte.py (app × site), servidor.py · setor_nuvem/seguranca.py, login_anonimo.py · nuvem/entrada.py (a porta no Cloud Run).
- Com a Stella: pede_stella.py (olha um suspeito/uma foto; a conversa do Argus; `_andamento` já diz "CONVERSA PESADA… precisa renascer") · casos.py (lê os erros do gravador de bordo) · aovivo.py (ESCREVE a rodada na Sala do app).

**2 · As mãos e os aparelhos (três, cada um com o seu vocabulário)**
- dedo.py — simulador/Android emulado, para conferir.
- maos/maos.py + aparelho.py + camera.py — o aparelho DELE (LaFouch Teste publicado, servido no PC, navegador com cerca): ir, voltar, aba, toca, rola, digita, ler, foto (0,75 s por olhada); `aparelho.vai` usa cerebro/caminhos.py; `aparelho.na_mesa` serve ao Argus E às sessões (tools/mesa.py aparelho <SESSÃO>); a câmera mostra na Reunião. Só com a mesa aberta.
- setor_app/ao_vivo.py — o celular do DONO pela sala (vocabulário fechado: view, toca, rola, foto…); a sessão entra com o código.

**3 · A central (work/stella/central) — onde o trabalho corre**
- plantao.py (PC, sempre ligado: caixa de pedidos, conferências, voz, gesto, estudo, atualiza-se sozinho) · saude.py · ponte_stella.py (PC ↔ Central do app: pedidos, crachá, conversa, banco de falas, o OUVIDO da mesa = cada mensagem do dono acorda um olho novo e curto) · vigia.py (o Argus na mesa: responde, mãos só com ordem, `chama_olho`) · lugar.py (PC × nuvem: o molde) · nuvem/mesa.py (o corpo da nuvem nasce do main) · quem.py (para quem é a mensagem: chamar pelo nome) · dono.py (o dono está trabalhando?) · estuda.py (script na placa) · video.py (vídeo ao vivo do aparelho).
- trabalho.py — o olho com motor (`claude -p`): pede_local (as 5 entradas terminam aqui), valida, instrucao (o texto com que o olho NASCE: manda ler o CLAUDE.md inteiro + .claude/agents/<papel>.md + FENIX-<S>.md), conta plano×créditos, MAX_JUNTOS 2, TEMPO_MAX 60 min, PODE/NUNCA. olho_nuvem.py — o mesmo pedido no GitHub Actions pelos créditos (teto US$ 10/dia) quando o PC não pega em 6 min.
- tools/: status.py (ler/comeco/fim/fila/recado/pede-pc; guarda a bateria) · mesa.py (entra, escuta, novas, ultimas, diz, aparelho) · bateria.py (a conta do dono de 08/12: N = R/E, renascer se N ≤ 20) · esbocos_mesa.py.

**4 · O que da Stella já serve ao Argus:** memoria/ (indice.busca, planos, camadas.prova = "o resumo novo guarda todos os fatos do antigo", licoes) · cerebro/ferramentas.py (UMA lista de consultas só de leitura para os seis robôs: memoria, casos, mudou_hoje, tela, botao, onde_estou) · cerebro/caminhos.py · cerebro/escada.py (USO + modelo_sessao) · cerebro/consulta.py (o STATUS) · cotas.

**5 · Onde cada ajuste encosta (o que já existe · o que muda · o que fica candidato a sair — nada sai sem estudo e backup)**
- (A) O Argus são as sessões: já existe "você e ela são a MESMA sessão" (trabalho.instrucao) e "um Argus só" no PC×nuvem (lugar.py). Hoje cada sessão tem o SEU cartão (FENIX-<S>.md), o SEU nome no status, a SUA chave/Cofre da mesa e a lista de olhos em 3 lugares (casa.OLHOS · trabalho.PAPEIS · trabalho.CHAMADA, com PLANTAS). Muda: nascer da mesma memória (planos) e uma lista só. O papel continua valendo como "quem pode mexer em quê" (regra 1b + a marcação do status). Candidatos a sair: os cartões por sessão escritos à mão; PAPEIS/CHAMADA repetidos.
- (B) Os olhos são ferramentas: já existem (itens 1 e 2). Falta UM caminho: hoje a sessão chama cada uma por um comando diferente e as mãos têm 3 vocabulários. A lista única que já existe é cerebro/ferramentas.py (só leitura). Os olhos COM motor ficam para o trabalho mecânico/pesado (uma porta só: trabalho.pede_local). A mesa fica (fala 232).
- (C) Renascer: já existem bateria.py (limite fixo N ≤ 20, só aconselha), status.py (guarda e mostra), pede_stella._andamento (o Argus vê "conversa pesada"), FENIX.md (cartão à mão + tarefa agendada), camadas.prova, e o ouvido da mesa (olho novo por mensagem). Muda: a conta de 11/12 no lugar do N ≤ 20 (mesma função, não outra ao lado); o cartão montado da memória; guardar na hora; a instrução de nascer ler o cartão curto + busca em vez de tudo (mexe na regra 2 e 1e do CLAUDE.md → só com o dono).
- Suspeitos de imprestável, a conferir rodando: o degrau do PC (Ollama) e a parte dele em cerebro/placa.py (fora do pensamento desde 11/12) · os dois "ao vivo" de nome igual (aovivo.py × ao_vivo.py: funções diferentes, nome a acertar) · FENIX-PC.md.
- NÃO conferido: .claude/agents/<papel>.md (não está na minha cópia) · se as mãos/aparelho rodam na nuvem · se mapa.py/mapa_telas.py e caminhos.py repetem conta · o que cada função faz por dentro.

**6 · A conferência completa e a inteligente (pergunta do dono 19:36; li setor_app/porta.py, motor/escolha.py, selo.py e o item da Fila)**
- COMPLETA (`porta.py completa`): tudo — autoprova · lógica (tests/run.py) · retratos válidos · comparador · toques · medidor nos modos · tempo com a loja cheia · mapa, erros do passeio e código morto · segurança · Android emulado — com até 8 olhos-processo; só ela dá o SELO (vale para um commit) e grava o MAPA das telas (parte 1 da inteligente).
- INTELIGENTE (aprovada 06/12 20:22, 3 partes): (1) o mapa: por tela, as linhas de src/ e do CSS que rodam (só grava) · (2) `rapida --pedido <item>`: as telas vêm da linha "Telas: A, B" do item da Fila; o mapa só diz se o commit "mexeu além do pedido" · (3) `inteligente --pedido <item>`: a força da completa SÓ nessas telas → SELO INTELIGENTE, que só vale em cima do último selo completo. Vira a completa de verdade se: não há mapa · o pedido não diz as telas · arquivo novo · o build mudou · arquivo fora do mapa · as telas somam quase todas · o mapa não é do último selo completo. O Android não roda na inteligente.
- Estado (Fila argus-conferencia-inteligente): partes 2 e 3 FEITAS 08/12 (provas 13/13 e 13/13); FALTA a prova de ponta a ponta no PC (uma completa = o chão; depois uma inteligente com defeito plantado). A regra 20b do CLAUDE.md (06/12) ainda diz "sem a conferência do Argus por enquanto".
- Nos 3 ajustes: é um olho-ferramenta pronto (sem motor). A linha "Telas:" hoje vem do item da Fila; com o "como se faz" nos planos (fala 256) ela viria do plano aprovado. Pode dar a nota "certo ou corrigido" do trabalho de tela (o acerto que hoje não tem número).

**7 · As sessões na mesa pelos olhos do Argus (li tools/mesa.py e maos/aparelho.na_mesa)**
- `mesa.py entra <SESSÃO> <chave>`: a nuvem (mesaEntra) confere a chave, a mesa aberta e se o dono marcou a sessão → o código da sala só para ela → liga O APARELHO DA SESSÃO (o mesmo aparelho.na_mesa do Argus: o LaFouch Teste publicado num navegador, com a câmera na Reunião) → segue o ao_vivo.py --sessao (as ordens ao celular do dono) com o mesmo crachá. `escuta` (acorda quando o dono escreve), `dormindo` (a campainha: acorda pelo Cofre), `ultimas`, `diz`. Para os olhos–PC quem escuta é o plantão (ponte_stella.ouvido).
- Por nome de sessão hoje: a chave e o Cofre, o aparelho e a câmera, a escuta, a campainha, o chamar pelo nome (quem.py). A lista das sessões da mesa é a 4ª lista de olhos: mesa.SESSOES = APP, ESBOCO, NUVEM, SITE, PC (5) × casa.OLHOS (7) × trabalho.PAPEIS (8) × trabalho.CHAMADA.
- A mesa FICA (fala 232): nada disso sai agora. Visto por mim hoje na mesa: `toca` pelo nome não abriu nada e a `foto` não volta para a sessão (vai para a câmera).

**8 · O mapa de hoje, docs/APP-MAPA.md (pergunta do dono 19:41: "acho que ficou obsoleto (posso estar errado)") — só leitura**
- NÃO está abandonado: a última mudança é de 10/12 15:10 e as aprovações de 08–10/12 entraram nele. 280 linhas, 70 mil letras.
- O que continua certo e em uso: §1 (regras de todas as telas), §2 (tela por tela), §S (o site) e §6 (retratos × desvios — o Argus LÊ esta tabela, motor/mapa.py).
- O que ficou velho: §0 ainda diz "Hoje: Fase 2/3 (v642, APP) → Fase 4…" (a versão mais nova citada no mapa é a v654) · §5b aponta ferramentas antigas (work/s435/desvios/…, APP-BOTOES de 19/11) · §6 fala dos 26 retratos gravados em 26/11.
- O que hoje é de OUTRO lugar: §3 ("aprovado como caminho, sem tela"), §3b e §5 viraram uma lista de PLANOS do sistema (as sessões no PC, o Argus na colmeia, as cotas, a tomada inteligente, a conferência inteligente…) — não são telas. Com a memória dos planos (11/12), é lá que eles moram; no mapa viram duplicado.
- "Abrir as portas pelo mapa" (o AJUDANTE, fala 246): o caminho até cada tela NÃO vem do texto do APP-MAPA; vem dos retratos aprovados (cerebro/caminhos.py).
- Recomendação (nada feito): o mapa continua o lugar único das TELAS; §3/§3b/§5 passam para a memória dos planos com backup e contagem (regra 8), e as três linhas velhas são corrigidas. Só com o "sim" do dono.

**9 · O ESTUDO INTEIRO, POR DENTRO (dono 11/12 21:37: "ler tudo, por dentro… onde tá errado, onde tem duplicados, onde tem conflito, ponta solta, e assim podemos ESTRUTURAR DE FORMA LIMPA") — EM CURSO, cada achado escrito na hora**
Lido por inteiro até agora: casa.py · CADERNO.md · robos/argus/LEIA.md · cerebro/ (escada, aprende, ferramentas, guarda, memoria, caderno, caminhos, confere, consulta, placar, ata, ciclo) · central/trabalho.py · central/plantao.py · central/vigia.py inteiro · ponte_stella (ouvido, conversa, fecha_pendentes, laco) · lugar.py · quem.py · dono.py · olho_nuvem.py · estuda.py (até o para) · motor/pede_stella.conversa · robos/argus/motor: abrir, anota, aparelhos, conhecidos, dedo, js, perigo, plantao, tempo, esboco, montagem, mundo, selo, rodada, compara, escolha, loja, mapa, migracao, origem, github, retrato, fila, explorador, toques, familia, mapa_telas (inteiros) · limpeza, casos, aovivo, relatorio, autoprova (cabeçalho e funções) · tools/deadcode.py e remendos.py. FALTA POR DENTRO: ponte_stella (o resto: voz, banco de falas, presença, crachá) · saude.py · video.py · stella.pyw · central/nuvem/ · cerebro/estudo.py e cotas.py (o miolo) · memoria/indice.py, camadas.py, planos.py · robos/argus (motor, maos, setores app/site/nuvem, nuvem, estudo) · cerebro/voz e gesto · conhecimentos/gera.py · as provas · tools/ (mesa, status, bateria, esbocos_mesa, regras-teste…).
- D1 · A LISTA DOS OLHOS escrita à mão em 11 lugares: casa.OLHOS (a fonte, 6) · trabalho.PAPEIS (lê a casa + AJUDANTE) · trabalho.CHAMADA (apelido ideias→ESBOCO) · quem.NOMES/OUTROS (outro apelido ideias→ESBOCO; RETRATOS fora dos olhos) · tools/mesa.py SESSOES (5, sem RETRATOS) · pede_stella (a frase do prompt lista os olhos à mão) · .claude/agents (plantas.md e ideias.md; sem retratos.md; sem o olho que fala com o dono) · tools/regras-teste.py SESSOES (com IDEIAS) · functions/sala.js e functions/teste-sala.js (com IDEIAS) · firestore.rules e firestore.teste.rules (~10 linhas com IDEIAS) · setor_nuvem/regras.mjs (com IDEIAS). O dono: só ESBOÇO e RETRATOS — PLANTAS e IDEIAS não existem.
- D2 · "QUEM TEM CORPO" em dois lugares: ponte_stella.CORPO/ROBO_DA_MAQUINA e lugar.CORPOS.
- D3 · TRÊS jeitos de o código novo chegar ao PC: plantao.atualiza_argus (5 min + execv), plantao.ha_codigo_novo (30 s) e ponte_stella.recarrega (importlib.reload a cada volta) — o plano "um Argus só" parte 2c já dizia que o recarrega sai.
- D4 · A FUNÇÃO DE LIMPAR A FRASE ainda em várias cópias (o CADERNO §301 já anotava): aprende.palavras (a que vale) · confere.palavras · indice.palavras · ferramentas._palavras · vigia._palavras · pede_stella._palavras · caminhos._n (caderno._palavras já chama a aprende).
- D5 · VÁRIAS GAVETAS DE MEMÓRIA, cada uma com a sua porta: memoria.py (as conversas) · aprende (casos, lições, fichas) · caderno.py + caderno/BASE.md (o livro dos vereditos e a base) · ata.py (atas) · camadas.py (resumos do dia) · memoria/planos (os planos) · conhecimentos/*.md (livros que viram lições) · o índice (busca em tudo). BASE.md "Onde fica: …" repete o que caminhos.py tira dos retratos e o livro 02-caminhos.
- P1 · COMENTÁRIO VELHO que engana: plantao.estudo_sozinho diz "o ciclo só age de 30 em 30 min" (agora é por motivo) · escada linha 5 "pagos, conta da LOJA" (agora o plano é da conta pessoal; a loja é a reserva) · vigia (cabeçalho) "só os degraus grátis".
- D6 · QUATRO CAIXAS DE PEDIDO, cada uma com o seu laço: (1) a caixa do PC D:\LaFouch\Stella\central\pedidos (plantao.uma: conferir app/site, voz, gesto, stella, estuda, religar) · (2) docs/status/pc/<id>.json no main (trabalho.pedidos: o olho com motor) · (3) ~/.stella/sessoes/pedidos (trabalho.locais: o mesmo olho, vindo do chat/mesa) · (4) stellaPedidos na nuvem (ponte_stella: voz, máquina, conversa, estuda — e o 'estuda' da nuvem cai de novo na caixa 1).
- D7 · TRÊS JEITOS DE MONTAR UM COMMIT NUMA PASTA (git worktree), cada um com a sua limpeza: plantao.prepara (~/.argus/conferir, ficam 2) · estuda.copia (~/.stella/estudos, ficam 3) · trabalho.comeca (~/.stella/sessoes/<papel>, um por papel); e motor/montagem.py põe o Argus de hoje por cima.
- D8 · "A PLACA ESTÁ OCUPADA?" em dois lugares: plantao.placa_ocupada e estuda.ocupado/placa (o cerebro/placa.py saiu em 11/12).
- D9 · O CÓDIGO NOVO TAMBÉM se recarrega dentro do vigia: vigia.pensa_argus recarrega o pede_stella sozinho (o 4º jeito, além dos três do D3).
- P3 · "Argus, estuda" (vigia.EXERCICIO casa "estuda/estude") abre o EXERCÍCIO do bug, e "Stella, para os estudos" é outra regra (estuda.PARA_ORDEM): a palavra "estudo" tem dois sentidos no código — o exercício do Argus e o estudo da placa.
- P4 · o escritório pela NUVEM sai depois de 3 min sem conversa (lugar.ESPERA_ESCRITORIO, por tempo) e a mesa pela nuvem só sai quando a sala fecha.
- D10 · A PALAVRA "OLHO" NOMEIA QUATRO COISAS no código: as sessões/papéis (casa.OLHOS, .claude/agents) · os PROCESSOS da fila da conferência (motor/fila.py OLHOS = até 8 navegadores em paralelo, "os 8 olhos do aro") · as ferramentas (ferramentas.OLHOS_FERRAMENTA) · a foto ao vivo de cada processo (aovivo.olho_viu). Foi a causa das três leituras erradas de 11/12.
- D11 · A PALAVRA "MAPA" NOMEIA SEIS COISAS: docs/APP-MAPA.md (os aprovados; motor/mapa.py lê a §6) · motor/mapa_telas.py (as linhas de código que cada tela roda) · cerebro/caminhos.mapa (os passos até cada tela, dos retratos) · explorador.mapa (lugar × retrato) · memoria/planos.py mapa (os planos) · retratos/lotes/mapa_app.py (as folhas para o dono).
- D12 · MAIS UMA CÓPIA DE COMMIT: motor/esboco._monta (/tmp/argus_esboco_<id> e /tmp/argus_hoje_<commit>, com git archive + build) — a 4ª do D7; usada pela conferência, pela migração (porta 8837) e pela origem (8838).
- D13 · QUATRO CAÇADORES DE CÓDIGO MORTO E DE REMENDO: tools/deadcode.py (só src/*.js da raiz — não olha src/familias, nucleo…) · tools/remendos.py (função reescrita, ACT 2×, !important; também só a raiz de src/) · motor/limpeza.py (função 2×, !important, arquivo fora de família, cor solta, uma regra por assunto — a mesma conta do remendos.py e mais) · motor/explorador.morto e mapa_telas (pela cobertura, rodando: o único que segue a regra 12d).
- D14 · CINCO JEITOS DE PEGAR O CRACHÁ DA NUVEM: ponte_stella.cracha (o PC, pelo gcloud do Windows) · lugar.passe (o corpo da nuvem, pelo Google) · motor/aovivo.login (a rodada ao vivo) · setor_app/ao_vivo.SalaNuvem._renova (a sala, por código) · tools/mesa.py (a chave do Cofre) — guarda.Firestore escolhe entre os dois primeiros.
- P8 · COMENTÁRIOS VELHOS (mais): motor/casos.py "só os degraus grátis; pago só com o sim do dono" · motor/fila.py "os 8 olhos do aro".
- P5 · motor/aparelhos.MODOS['app']['tema'] ainda diz claro e escuro (o dono: app só escuro, 02/12); quem corrige é setor_app/modos.TEMAS (lê o CSS) — duas fontes para a mesma coisa.
- P6 · motor/github.sobe_versao usa `git push -f` (ramo argus-confere): o olho com motor tem push forçado em NUNCA — a completa com o Android não roda pelo olho.
- P7 · motor/perigo.py barra "salvar, enviar, confirmar, vender…" para TODA mão do Argus (maos.py usa): quando o Argus/Semp tiverem de trabalhar como as sessões (cadastrar um produto), a trava é a mesma da conferência.
- P2 · O ARGUS QUE CONVERSA NÃO É UMA SESSÃO: uma pergunta solta à escada por mensagem (6 falas cortadas em 200 letras, 3 frases, 2 consultas só de leitura); a sessão de verdade (trabalho.py, claude -p) ele só chama para buscar FATO ("NÃO mude nada") e ela nasce a cada pedido.

**11 · O RETRATO DE HOJE NA MESA, ANTES DE MEXER (dono 11/12 21:48: "você vai testar tudo, e quando você mexer para limpar algo, você vai testar o que acabou de mexer na mesa"; mesa 227672, app 686, a ESBOCO na tela do dono com a vez)**
- B1 · As 5 abas no cômodo e na tela do dono: abrem (Início, Vender, Peças e Dinheiro → "grp", Ajustes). A ordem `foto` volta "tela mesa", não a tela fotografada (a foto vai à câmera, não à sessão — já anotado no item 7).
- B2 · Ajustes › "Você está na versão mais nova": o toque busca de novo (Última busca 21:55 → 21:56); o dono: este botão atualiza o app e gera o APK novo.
- B3 · "Argus, onde você está?" (chat do Início): "Estou na nuvem, senhor: versão 5b6653c81, de pé desde 20:48" — com o PC do dono ligado, quem atendeu o escritório foi a nuvem.
- B4 · "Argus, bom dia": primeiro o app diz "O Argus está fora agora (o PC pode estar desligado). A mensagem fica com ele", depois chega "Bom dia, senhor." (~49 s). A voz: "preparando a voz" e, no recado, "sem voz agora".
- B5 · "Argus, quantas telas aprovadas tem o mapa?" → "59 telas aprovadas, senhor." (22 s, a pré-consulta da memória) ✓.
- B6 · "Argus, o que mudou hoje?" → fala do 07/12 (cartilhas, 22:53 e 20:11) e de "16:20–16:26" — ERRADO: hoje houve dezenas de commits. Causa provável (a conferir): o `ferramentas._mudou_hoje` lê `git log --since=midnight` da cópia onde o corpo roda; o plantão do PC só faz `git checkout origin/main -- <peças>` (a HEAD nunca anda), e o corpo da nuvem nasce raso (depth 1) — nos dois, o histórico de "hoje" não é o do projeto.
- B7 · "Argus, abre o Câmbio" (escritório) → "Não toquei, senhor: daqui do escritório eu não tenho as minhas mãos (elas ficam na Reunião)" — como foi feito; é o que o ramo esboco-1211-202713 (ver e tocar sem mesa) muda.
- B8 · "Argus, avisa a Esboço que o teste da mesa começou" → "Avisei a Esboço, senhor." — mas em 3 min NENHUM olho do PC nasceu (nenhum ramo pc/esboco novo depois das 20:44). Com o corpo da NUVEM atendendo (B3), o recado vira trabalho.pede_local NA MÁQUINA DA NUVEM (a pasta ~/.stella/sessoes/pedidos dela), que nenhum plantão olha: o recado se perde calado.
- B9 · CORREÇÃO depois de abrir o PC (o dono ligou a pasta às 22:11): o plantão do PC ESTÁ VIVO e em dia (D:\LaFouch\Stella\central\estado.json: "esperando pedidos", commit do main; ponte.log com as conversas desde 21:56). O "onde você está → na nuvem" (B3) foi antes das 21:56; o resto o PC respondeu (Groq; voz gravada no PC em 15–50 s; uma vez "o estúdio não respondeu"). A LaFouch-casa do Windows é OUTRA cópia, parada em 08/12 (sem trabalho.py, dono.py, olho_nuvem.py) — mais uma duplicata (D7); o plantão vivo mora no Ubuntu.
- B10 · A CAUSA do B8: a ponte não registrou "recado → pedido" — o motor devolveu o recado sem uma sessão que os OLHOS aceitassem (provável "Esboço" → "ESBOÇO", com cedilha) e a fala "Avisei a Esboço" passou, porque a trava PROMETE só pegava o futuro ("vou pedir"). CONSERTADO (d548fe626, backup-2026-12-11-antes-nome-da-sessao): o nome da sessão num lugar só, casa.olho() (sem acento + o apelido "Ideias"), usado pelo motor (chama e recado) e pelo trabalho.chamadas (saiu a tabela CHAMADA); a trava pega "avisei/chamei/enviei/mandei/foi enviado" sem recado. Fica para a parte 2: quem.NOMES ainda tem a sua própria lista (D1).
- B11 · O RECADO NÃO VOLTAVA: a ponte respondia "feito" já com o "Avisei" e, quando a sessão do PC terminava, a resposta dela batia na regra da nuvem (feito → feito = 403) e repetia a cada 16 s, para sempre. CONSERTADO (d3dc3cae6, backup-…-antes-resposta-do-recado): o recado segue o caminho do "APP, …" (a conversa fica "recebido" até a sessão responder); recusa 4xx não se repete. PROVADO no app do dono: 22:37 e 22:38 "conversa do PC respondida" (esboco-1211-223408 e 223447).
- B12 · "ESTOU NA NUVEM" COM O PC LIGADO: o lugar.py punha a marca STELLA_TRABALHO ao ser importado; o vigia do PC o importa (respondido_ate, a mesa aberta) e o PC passava a se achar a nuvem (o "onde estou" — e o cérebro: guarda e ata leem a mesma marca). CONSERTADO (87cdfd5e6, backup-…-antes-marca-da-nuvem): a marca nasce só no corpo da nuvem (nuvem/mesa.py).
- B13 · A VERSÃO E O "O QUE MUDOU HOJE" PARADOS: o PC atualiza por "checkout origin/main -- <peças>" e a HEAD dele ficou em 5b6653c81. CONSERTADO (c0883957e): casa.ref() — o código em uso é o origin/main (sem ele, a HEAD), usado pelo quem_sou e pelo _mudou_hoje. PROVADO no app do dono: 22:38 "Estou no PC (JAMAL-PC), senhor: versão c0883957e"; 22:41 "o que mudou hoje" fala dos commits de hoje.
- B14 · AINDA ABERTOS: a voz às vezes "o estúdio não respondeu" e grava em 15–60 s (o laço da ponte espera a gravação); o app mostra "O Argus está fora agora" antes da resposta quando o PC demora — e (12/12 09:37–09:51, provado pelo diagnóstico da mesa, que agora lê as conversas) quando o escritório da nuvem leva ~2 min para nascer, a resposta fica gravada na nuvem como "feito" mas NÃO aparece no app (só o "fora agora"); com o corpo já de pé (09:45) aparece. É do app (APP), não do cérebro; "abre o Câmbio" no escritório não toca (é o ramo 202713, não revisado); a coleta não lê o painel das Conversas (para provar a resposta da sessão usei o ponte.log do PC).

**12 · A ESCOLA ÚNICA — O ESTUDO POR DENTRO (dono 12/12 06:45 "Eu proponho ser uma única escola" → "Sim": ler antes de juntar)**
LIDO POR INTEIRO: cerebro/estudo.py · central/estuda.py · cerebro/intelecto/voz/ (estudo, aprende, ouvido, confere, natural, regua_forte, medidas,
ritmo, sons) · voz/lugares.py · esbocos/voz-qualidade/ESBOCO.md (a escola da voz, aprovada 07/12, e a melhoria do ouvido 10–11/12) ·
esbocos/stella-estudo/ESBOCO.md (partes 1, 2 e as três faixas) · os 56 estudos de esbocos/voz-qualidade/medir/ (≈3.000 linhas; do
ouvido_gente.py só até a medida do sotaque).
- S1 · HOJE SÃO TRÊS ESCOLAS: (a) cerebro/estudo.py — a lista do que ela não sabe (casos) → fontes de dentro → 3 respostas → o trecho tem de
  existir → a lição → o exame da área (só o Argus tem prova); e o item 'frase' (o colhido de 10.909, não julgado). (b) A ESCOLA DA VOZ
  (aprovada 07/12: "UMA escola; cada problema é uma MATÉRIA, a MESMA metodologia": nativos sem regra → pista medida → controle → prova em
  quem nunca ouviu, com "dúvida" → o ouvido do dono por último) — vive em 56 estudos avulsos (esbocos/.../medir), rodados no PC pelo pedido
  'estuda'; o que passa vira peça da régua (regua/). (c) A régua das frases / o intelecto (a fazer). O MÉTODO de (b) é o que o dono aprovou
  como "o jeito da escola" — e serve igual ao intelecto: a colheita = os livros, o gabarito com "dúvida", o dono julga.
- S2 · O MÉTODO DA ESCOLA DA VOZ ESTÁ REESCRITO EM CADA ESTUDO: o separador (StandardScaler + LogisticRegression) em ≥10 arquivos; a prova
  "pessoas nunca vistas" (5 grupos por pessoa) e o corte da "dúvida" refeitos em cada um; regua/ouvido.py tem OUTRA regressão, à mão, em
  numpy; o rótulo Brasil×Portugal (`lado`, as mesmas regex) em 3 (sotaque_lote2, sotaque_ouvidos, sotaque_frase); o "ouvir sons"
  (wav2vec2) em ~6; fonemas.py × fonemas_es.py quase iguais; brpt_juiz × brpt_juiz2 (a v1 superada, ficou ao lado). Alguns já se juntaram
  ("um lugar só": estudo_ouvidos_base, prova_extra, cartilha_escola_base, entonacao) — o resto não.
- S3 · NO CÓDIGO VIVO DA VOZ: o sem-acento em mais 3 (confere._norm, regua_forte.norm, medir/ouvido_gente.limpa — fora o sheismo_exame);
  as VOGAIS em 3 (sons.VOGAIS, regua_forte.VOG, medidas.VOG); a sílaba forte em 2 (regua_forte e medir/entonacao.silaba_forte — o próprio
  ESBOCO da voz já manda "fica UMA só"); sons.medir CALCULA a sílaba forte do jeito 1 e logo a TROCA pelo jeito 2 na linha seguinte (roda
  e é jogada fora — não sai sem o dono).
- S4 · "ESTUDO" DÁ NOME A QUATRO COISAS: cerebro/estudo.py (a escola do texto), central/estuda.py (o pedido que roda um script na placa),
  regua/estudo.py (a MEDIDA de uma frase da voz) e os medir/estudo_*.py. E o "onde estuda / quem paga" do estudo é mais um bolso
  (estudo.orcamento_claude + o 'sim' da sobra), ao lado dos três do item 10/ponta "quem paga".
- S5 · O DONO JULGA POR DOIS CAMINHOS: a voz pelo banco de erros (pedido 'ensina': bom/ruim, palavra) e o texto pelo veredito dos casos
  (aprende.py) — e o gabarito da entonação mora em esbocos/voz-qualidade/gabarito_entonacao.json, fora da casa.
- CUIDADO DE COORDENAÇÃO: a ESBOCO da colheita (a outra conversa) está mexendo AGORA no cerebro/estudo.py e no aprende.py (o peso, a
  variação, a junção). A escola única não toca nesses arquivos sem combinar com ela pela mesa.

**10 · A ORGANIZAÇÃO DE TODAS AS FUNÇÕES, PELO FLUXOGRAMA (dono 12/12 09:14: "agora elabore a sua organização de todas as funções") · ESBOÇO, esperando o dono · nada movido**
(substitui o desenho de 11/12 21:44, que separava a memória em casas — superado pelas falas 336–340 e pelo fluxograma de 12/12)
O MAPA é o circuito (sessoes-potenciadas/circuito.png, 12/12): cada CAIXA do desenho = UM lugar no código; cada FIO = UM caminho. O que está no
desenho e não existe = a fazer; o que existe e não está no desenho = lixo ou ponta solta; duas peças para uma caixa = o duplicado que se junta.
AS REGRAS (do dono): um Argus só — a nuvem é a casa, o PC faz o mesmo mais rápido (08:59) · melhorar o que existe, novo só o que é novo (09:02)
· estudar as funções e depois juntar, para não quebrar (fala 341) · a cada família: backup em ramo → ler as peças por dentro → fica a que
funciona melhor, com o que só a outra fazia → testar NO APP, na mesa → mostrar ao dono o que sai e por quê → só então sai.

**A · CAIXA POR CAIXA** (hoje → como fica · os achados dos itens 9, 11 e 12)
1. A CASA (casa.py) — o endereço e AS listas: ROBOS, OLHOS, APELIDOS, CORPOS, sem_acento, olho, ref (feito 11–12/12). FALTA (D1): as listas
   da NUVEM (functions/sala.js, teste-sala.js, mesa.js, firestore*.rules, tools/regras-teste.py, setor_nuvem/regras.mjs — ~10 linhas com
   IDEIAS) passarem a ser GERADAS da casa, nunca escritas à mão.
2. A CENTRAL (central/) — tudo passa por ela. Hoje: ponte_stella (conversa, presença, crachá, recado), lugar (o corpo da nuvem), plantao (o
   PC), saude, dono, quem, video, nuvem/mesa.py. Juntar: A CAIXA ÚNICA de pedidos (D6: 4 caixas → 1; onde mora: A ANALISAR) · O CRACHÁ (D14:
   5 jeitos → 1 função) · O CÓDIGO NOVO CHEGA (D3/D9: 4 caminhos — atualiza_argus, ha_codigo_novo, ponte.recarrega, o reload do vigia → 1) ·
   A PLACA OCUPADA (D8: 2 → 1). A régua do "um Argus só": tudo que hoje só o PC faz é listado e ganha o mesmo caminho na nuvem — hoje só
   chamar/avisar uma sessão (pede_local); a voz nova e o estudo de som são da placa (dono 09:11).
3. A MEMÓRIA (memoria/) — UMA memória, UM caderno, a porta da nuvem (guarda.py) e a busca (indice.py); o ofício é ETIQUETA; Sabe · Estuda ·
   Conversas · Ofícios = os nomes das partes. Hoje espalhada: cerebro/aprende (lições, fichas, fatos, casos, prontas), cerebro/memoria
   (conversas), cerebro/caderno (vereditos), cerebro/ata, memoria/camadas (o dia), memoria/planos (no git), conhecimentos/ (livros),
   BASE.md "Onde fica" (D5, repete caminhos.py e o livro 02). Fica: tudo em memoria/, refazendo a 1b POR CIMA do main de hoje (o ramo
   esboco-1211-173801 não junta mais); os planos pela porta da nuvem (regra liberada, fala 334). COM A OUTRA ESBOCO (ela mexe agora no
   aprende.py e no estudo.py).
4. O CÉREBRO (cerebro/) — escada (a ÚNICA: memória → Groq → Haiku → Sonnet → Opus, o teto do lugar, as regras do ofício antes), confere,
   ferramentas (as consultas), caminhos, placar, ciclo, consulta. Juntar: QUEM PAGA (cotas.bolso + trabalho.conta/teto_hoje/CREDITO_ATE +
   olho_nuvem.TETO_USD + estudo.orcamento_claude → um bolso; POR ÚLTIMO, dono 06:53) · o Groq sai do uso "dentro" · os comentários velhos
   (P1/P8: "30 em 30 min", "conta da LOJA", "só os degraus grátis", "8 olhos do aro").
5. O INTELECTO DA FRASE (a fazer, no cérebro) — absorve as 7 cópias de "ler as palavras" (D4: aprende.palavras, confere.palavras,
   indice.palavras, ferramentas._palavras, vigia._palavras, pede_stella._palavras, caminhos._n) e as palavras soltas da escada (_MEXE,
   _LEVE, peso). Não se juntam antes dele: juntar e depois trocar = fazer duas vezes. COM A OUTRA ESBOCO.
6. A ESCOLA ÚNICA — UM motor do método (livros → pista → controle → prova em quem nunca viu, com "dúvida" → o dono julga) e as matérias:
   ouvido/voz (regua/aprende, ouvido), intelecto, junção, escada. Hoje: cerebro/estudo.py (texto) + a régua da voz + 56 estudos avulsos em
   esbocos/voz-qualidade/medir que reescrevem o separador, a prova e a dúvida em cada arquivo (S2). Fica: o motor num lugar só; os estudos
   avulsos ficam como histórico. O "onde estuda" (central/estuda.py: o script na placa) fica na central. Os 4 "estudo" (S4) ganham nomes
   que não se confundem. O dono julga por UM caminho (S5: hoje dois).
7. OS SENTIDOS (da Stella, para os seis) — o ouvido e a voz (cerebro/voz), o gesto, as mãos (robos/argus/maos, motor/dedo,
   setor_app/ao_vivo — as três mãos NÃO são duplicado, item 2). Juntar na voz (S3): o sem-acento (confere._norm, regua_forte.norm →
   casa) · as VOGAIS (3 → 1) · a sílaba forte (2 → 1) · a conta que roda e é jogada fora (sons.medir, jeito 1) só com o dono. Testar com o
   PC ligado (a voz é da placa).
8. O ARGUS (robos/argus) — o corpo (vigia + pede_stella) e o OFÍCIO = a conferência (motor/, setor_app, setor_site, setor_nuvem,
   retratos, selo). Juntar: A GUARDA DA LIMPEZA ÚNICA (D13: deadcode.py, remendos.py, limpeza.py e a cobertura do explorador/mapa_telas →
   UMA guarda, a motor/limpeza.py, que passa a olhar também work/stella e tools/ — é ela que impede o lixo de voltar) · AS CÓPIAS DE
   TRABALHO (D7/D12: plantao.prepara, estuda.copia, trabalho.comeca, esboco._monta → 1) · P5 (aparelhos.MODOS ainda com o tema claro) ·
   P6 (github.sobe_versao com push -f, contra o NUNCA do olho) · P7 (perigo.py barra salvar/enviar para toda mão).
9. OS OLHOS (Claude Code) — central/trabalho.py vira olho.py (D10: "olho" quer dizer quatro coisas) e o olho_nuvem.py deixa de trocar peças
   por cima (só diz o que muda na nuvem). Se o olho é uma sessão por pedido ou a ferramenta usada direto: A ANALISAR (dono 09:11).
   .claude/agents: um por olho (sai plantas.md e ideias.md; entra retratos.md).
10. OS OUTROS ROBÔS — robos/semp/*.py (21 roteiros de tela: p1, p1b, p1c, hoje, hoje2… são esboços) → work/esbocos/semp/ (fora da casa).
11. AS PROVAS (provas/, ~110) — acompanham cada família (a prova da família mexida acertada no mesmo passo); a de cada robô vai para a pasta dele.

**B · A ORDEM DAS FAMÍLIAS** (uma por vez, cada uma testada no app antes da próxima)
1. Nomes e listas — feito em parte (nomes das sessões, quem tem corpo, sem-acento na conferência e nos caminhos); falta D1 (as da nuvem).
2. A caixa única e o olho único — primeiro a ANÁLISE dos dois pontos (dono 09:11); é a ponta solta do Argus com o PC desligado.
3. O código novo chega, o crachá e as cópias de trabalho (o corpo igual no PC e na nuvem).
4. A guarda da limpeza única — depois dela, o lixo não volta sem ser visto.
5. A memória: uma pasta, um caderno — com a outra ESBOCO.
6. Os sentidos (a voz) — com o PC ligado.
7. A escola única.
8. O intelecto da frase (absorve D4) — com a outra ESBOCO.
9. Quem paga — por último (dono 06:53).

**B2 · MUDAR DE LUGAR, DE UMA VEZ (dono 12/12 09:26: "Concordo, pode começar") — o andamento**
- FEITO (3a7377872, backup-2026-12-12-antes-pc-espelha-o-main): O PC ESPELHA O MAIN TAMBÉM NO QUE SAIU — antes de mudar qualquer arquivo de
  lugar: o plantão só trazia e trocava; o arquivo que saía do main ficava no PC e podia ser importado no lugar do novo (duas versões
  rodando). Agora sai do PC o que o git conhece e não existe mais no main; o que o PC gerou fica. Conferido num repositório de mentira
  (sai b.py, entra c.py, o gerado fica). FALTA ver no PC de verdade (está sem internet).
- FEITO (64729df5a, backup-2026-12-12-antes-memoria-numa-pasta): A MEMÓRIA NUMA PASTA SÓ — aprende, guarda, caderno (+ caderno/), ata,
  conversa (era cerebro/memoria.py) e conhecimentos/ em memoria/. Provado no app (09:56: "versão a1262d6"); o teste de 09:37–09:51
  mostrou o B14 (o app não mostra a resposta que chega depois do "fora agora"), não um defeito da mudança.
- FEITO (backup-2026-12-12-antes-escola-numa-pasta): A ESCOLA — cerebro/estudo.py → escola/estudo.py (casa.escola()). Quem o usa
  (ciclo, placar, aprende e 4 provas) ganhou o caminho da escola. Candidato da família da escola única (passo 7), NÃO mexido:
  robos/argus/estudo/exercicio.py (o exercício do bug) e central/estuda.py (o pedido de estudo da voz).
- O MAPA DA MUDANÇA (só caminhos; o que o código faz não muda; um nome muda só onde colide):
  memória: cerebro/aprende.py, guarda.py, caderno.py + caderno/, ata.py → memoria/ · cerebro/memoria.py → memoria/conversa.py (o nome
  colide com a pasta) · conhecimentos/ → memoria/conhecimentos/ (casa.stella('conhecimentos') em aprende e ciclo) ·
  escola: cerebro/estudo.py → escola/estudo.py · olhos: central/trabalho.py → central/olho.py · sentidos: ferramentas/ (voz, gesto),
  robos/argus/maos, motor/dedo.py → sentidos/ (ao_vivo.py fica onde está: o caminho dele está na regra 1c e em todas as sessões) ·
  robos/semp/*.py (os 21 roteiros de tela) → work/esbocos/semp/.
- COMO, SEM QUEBRAR: ~40 arquivos importam as peças da memória contando com a pasta do cérebro no caminho (escada, placar, estudo, ata,
  caderno, ciclo, ferramentas, vigia, pede_stella, camadas, indice, tira_licao e 15 provas). Cada um ganha o caminho da memória
  (casa.memoria()) — nunca um caminho global: há nomes iguais na voz (aprende, estudo, confere, ferramentas) e um caminho global faria a
  voz importar a peça errada. Ordem: a memória (com a outra ESBOCO avisada) → a escola → os olhos → os sentidos (com o PC ligado) → o Semp.
  Cada um num commit com backup, a conferência rápida (importar tudo) e o teste no app (a nuvem nasce do main).

**O ARGUS COM OS OLHOS COMO FERRAMENTAS — FEITO NA NUVEM (12/12 13:06–13:35; dono: "atualiza o olho da nuvem para o modelo novo")**
- trabalho.py: uma acordada = UM Argus com todos os pedidos da vez (comeca/instrucao/_conta/_fecha com o grupo); lê a memória uma vez,
  reparte e chama cada olho pela ficha (.claude/agents, ferramenta Agent/Task) EM PRIMEIRO PLANO; cada pedido volta com o seu resumo
  ("PEDIDO <id>: …") no ramo de sempre. Fichas: plantas → retratos; ideias entrou no esboco.
- Provado na nuvem (pelo plano): teste 1 = o Argus fez tudo sozinho (12 s, no Sonnet — contra o combinado); teste 2 = o olho em segundo
  plano e o Argus esperando num laço (12 min); teste 3 = os dois olhos chamados e respondidos ali (24 s, certo).
- PEÇA SOLTA (dono 12/12 13:11): o PC usa o mesmo código (um pedido por vez = um Argus com um olho) e é provado quando ele voltar.

**A CONFERÊNCIA DO ARGUS + A ESCADA ÚNICA DOS OLHOS — esboço, esperando o dono (12/12 13:40–13:55; dono: "a escada existe para isso",
"tem uma ferramenta de conferência do Argus", "o mesmo sistema de conferências pode pegar os diagnósticos")**
- O QUE O TESTE 4 MOSTROU: a escada mandou "leia o mapa e diga quantas telas" ao Haiku, que disse 26 (são 59), e o Argus repassou sem
  conferir. São duas falhas de CONFERÊNCIA: a escolha errada da escada só aparece quando alguém confere.
- A RAIZ (lido por inteiro: cerebro/escada.py): hoje há DUAS ESCADAS. A da conversa (rota/chance) é a inteligente: o palpite pelo peso,
  corrigido por cada conferência (stellaAprendizado/roteador; o tipo em que o Haiku erra passa a começar no Sonnet sozinho). A dos olhos
  (modelo_sessao) é uma lista de palavras ("conte", "leia" → Haiku) que não aprende. Duas para a mesma coisa = o duplicado.
- A PROPOSTA (melhorar o que existe; nada novo ao lado):
  1. UMA ESCADA: o motor de cada olho (e do Argus) sai da MESMA rota/chance da conversa, com o tipo = o olho + o peso do trabalho; a lista
     de palavras vira só o palpite inicial (o CHANCE que já existe). Sai o modelo_sessao como decisão.
  2. A CONFERÊNCIA OBRIGATÓRIA, POR CÓDIGO (não pelo modelo, que pode pular — pulou no teste 4): cada parte que um olho devolve passa pela
     ferramenta da parte, no trabalho.py (o Argus não tem como esquecer):
     a) mexeu no app/site → a porta do Argus (setor_app/porta.py rapida --telas …; o site: setor_site/porta.py);
     b) resposta/fato → a conferência da fonte (cerebro/confere.py), MELHORADA: o número afirmado tem de estar na fonte ou ser confirmado
        pelo degrau de cima (o _confere_degrau que a escada já tem); hoje ela deixa os números livres e o "26" passaria;
     c) publicou no Teste → o GRAVADOR DE BORDO (aprovado 06/12 00:32; o intelecto tools/relatorios.py pacote e a ordem 'diagnostico' da mesa):
        apareceu erro ou travada que não havia antes da mudança = não passou.
  3. NÃO PASSOU → a escada sobe um degrau e a MESMA parte volta ao olho no motor maior; e anota no caderno (o _anota_subida que já existe):
     é assim que a escada aprende a pesar os olhos, como já aprende a conversa.
- Fundamento: as falas do dono acima + 11/12 21:07 ("o todo é conferido pelas conferências do próprio Argus") + 10/12 20:56 (a máquina que
  escolhe o motor "é uma melhoria da máquina que já temos") + regra 12 (raiz, um lugar só, apaga o que substitui).
- Pendente à parte: o gravador ainda não está inteiro (STATUS: "gravador-de-bordo — IMPLEMENTAR"); o (c) usa o que existir dele.

**B14 · A RAIZ DO "FORA AGORA" (estudo 12/12 10:06–10:20, dono: "Concordo, continue") — esboço, esperando o dono**
- O QUE ACONTECE (medido 12/12 no celular do dono + o diagnóstico da mesa, que agora lê as conversas): o escritório da nuvem acorda em
  ~80 s (pedido 12:36:48 → de pé 12:38 · 12:50:58 → 12:52 · 13:00:42 → 13:02); acordado, responde em segundos. As três respostas
  ficaram "feito" na nuvem e NENHUMA apareceu no app; com o corpo já acordado (09:45, 09:56, 10:04) apareceram todas.
- A RAIZ (app, chatRobo → olha(), no montável argus-fala/chat-todo-lugar): o app consulta o pedido a cada 3 s e, passado CHAT_PRAZO
  = 60 s, ENCERRA a conversa com "<robô> está fora agora (o PC pode estar desligado)" e PARA de olhar. A resposta que chega aos 80 s
  nunca é lida. Ou seja: o app decide "fora" POR TEMPO, não pelo motivo — e o texto culpa o PC quando é a nuvem acordando.
- O QUE JÁ EXISTE E DÁ O MOTIVO (sem nada novo): o pedido já passa por estados — novo (ninguém pegou) → recebido (ponte_stella.pega:
  o corpo pegou, está pensando) → feito | falhou. O "falhou" já vem da nuvem com a razão quando não dá (a cota acabou: stellaMesa.recusa;
  erro no atendimento: lugar.no_escritorio responde 'falhou').
- A PROPOSTA (um passo só, por lógica — regra do dono 10/12 "por que por tempo e não por lógica?"):
  1. APP — olha() segue até o pedido dizer o fim: feito → a resposta · falhou → "<robô> não respondeu agora" + a razão que a nuvem deu.
     Enquanto espera, o balão diz o estado: novo = "acordando na nuvem…", recebido = "pensando…". SAI o CHAT_PRAZO e o texto
     "o PC pode estar desligado" (apaga o que substitui, 12d). A conversa que ficou esperando (o dono saiu da tela) volta a olhar
     quando a tela abre de novo (o pedido tem o id).
  2. NUVEM — o único buraco do "por motivo": se ligar o corpo falhar (stellaMesa → liga), hoje o pedido fica "novo" para sempre.
     Passa a responder 'falhou' com a razão ("não consegui acordar o Argus na nuvem"), pelo mesmo recusa() que já existe.
  Fundamento: as medidas acima (o corpo responde sempre; quem perde a resposta é o relógio do app) + a regra do dono (lógica, não tempo)
  + regra 12 (raiz, jeito natural, um lugar só, apaga o substituído). Quem implementa: APP (o 1) e NUVEM (o 2); ESBOCO faz o montável
  com o "aprovado". Fica de fora (outro assunto): deixar o corpo acordar mais rápido que 80 s.

**C · O INVENTÁRIO DE TODOS OS ARQUIVOS (12/12 09:2x, por programa; nada mexido)** — sessoes-potenciadas/inventario.tsv: os 3.508
arquivos de work/stella, tools, .github/workflows, functions, .claude/agents, docs e work/esbocos, cada um com a CAIXA do fluxograma e
quantos arquivos apontam para ele. 540 sem ninguém apontando (nem pelo nome nem por uma pasta que o código lê) = CANDIDATOS, não lixo
provado: a conta é grosseira (ex.: 34 retratos do app aparecem sem ninguém, mas o código os lê pela pasta) — cada um se confere por dentro na
família dele, e só sai com o dono. Os maiores grupos: docs/status 190 (o andamento antigo das sessões) · esbocos/argus-aro-banco 85 ·
argus-sala 45 · voz-fonemas 40 · voz-fala 24 · central-pc 22 · robos/argus 54 · work/stella/casa_antes.json (o mapa de antes da casa, 05/12).
O DONO (12/12 09:25): o que parece lixo FICA GUARDADO e vai sendo organizado aos poucos, família por família — é assim que se descobre o que é lixo de verdade.
Ainda SEM caixa decidida (a ler por dentro na família): tools/ (41), functions/ (72), os robôs do GitHub (25) e docs/ (58).

**C · O QUE AINDA NÃO LI POR DENTRO** (leio a família inteira antes de mexer nela): setor_app, setor_site e setor_nuvem por dentro · maos
por dentro · robos/semp · os 4 jeitos do crachá · as provas · functions/ e as regras · o corpo de tools/status.py e tools/bateria.py.

## FEITO 11/12 20:xx — O NOVO ARGUS, o que entrou (dono 19:41: "pode implementar tudo… NÃO faça conferências ou simulações") · backup: backup-2026-12-11-antes-novo-argus
- **A bateria nova** (tools/bateria.py, a mesma função `mede`, sem cópia): renascer quando G ≥ R (o que já gastou relendo o que cresceu ≥ o custo de nascer) ou parada > 1 h com acordar mais caro que nascer; preços medidos (LER 0,05 · ESCREVER 2); diz o MOTIVO. Saiu o limite fixo N ≤ 20. Sem o registro da conversa (esta sessão da nuvem: "não achei a conversa", visto 19:45), só a pausa fala (`sem_medida`). O `status.py` mostra o conselho também no `comeco`; o Argus lê o motivo (pede_stella._andamento).
- **O mapa dos planos, o como fazer e a interpretação** (memoria/planos.py): tipos novos `interpretação` ([espera] = a confirmar · [vale] = o dono confirmou) e `como-fazer` (o endereço do esboço); `planos.py mapa` · `cartao` (o que a sessão lê ao nascer) · `falas "assunto"` (as palavras exatas). Preenchidos os dois assuntos do Argus: 11 interpretações, TODAS [espera] (só o dono confirma), 2 como-fazer. Os outros 16 assuntos aparecem no mapa como FALTA.
- **Nascer:** trabalho.instrucao manda o olho ler `planos.py cartao` (o assunto do trabalho); FENIX.md e a regra 1e do CLAUDE.md reescritos (guardar na hora · cartão curto + memória · a bateria manda).
- **A lista dos olhos:** trabalho.PAPEIS e CHAMADA saem de casa.OLHOS + AJUDANTE (PLANTAS saiu; RETRATOS entra). NÃO mexi no casa.py (marcado pela NUVEM): o IDEIAS continua lá e a mesa tem a lista dela (mesa.SESSOES, as 5 com chave na nuvem).
- **Conferido:** só `py_compile` dos arquivos mexidos e o próprio comando rodando (`planos.py mapa/cartao`, `bateria.py`). NENHUMA prova rodada (prova_bateria e prova_trabalho foram acertadas à mão para a regra nova e NÃO rodaram). Nada visto no PC nem na mesa.
- **NÃO FEITO (dito ao dono):** o caminho único dos olhos-ferramenta e o vocabulário único das três mãos (preciso ler as três por dentro; mexe nos arquivos do ramo da reestruturação 1b, ainda não juntado) · tirar os cartões/chaves por sessão (a mesa fica) · passar §3/§5 do mapa para os planos · tirar o degrau do PC (Ollama) · a tarefa agendada da Fênix criada sozinha · a nota "certo ou corrigido" e o custo dos olhos parados · as interpretações dos outros 16 assuntos.

## FEITO 11/12 20:xx — O NOVO ARGUS, parte 2 (dono 19:52: "Te dou sim e total autorização… caso contrário termine")
- **IDEIAS saiu das listas dos olhos** (fala 247): casa.OLHOS (6: ESBOCO, APP, SITE, NUVEM, PC, RETRATOS) — o casa.py estava marcado pela NUVEM; mexi SÓ nessa linha, com a autorização do dono, e deixei recado · pede_stella.OLHOS agora É casa.OLHOS (era a 5ª lista) · "Ideias" dito no chat ou na mesa chama a ESBOCO (quem.py, trabalho.CHAMADA) · provas acertadas à mão (prova_trabalho, prova_chat_pc), não rodadas. Ficam fora do meu alcance: mesa.SESSOES (as 5 que têm chave na nuvem — é "quem tem chave", não a lista dos olhos), tools/regras-teste.py e as regras da nuvem (NUVEM), o chat do app em src/ (APP), docs/status/sessoes/IDEIAS.json (histórico).
- **Os olhos-ferramenta num lugar só** (cerebro/ferramentas.py, a lista única que já existia): a tabela OLHOS_FERRAMENTA (memória · status · ver e tocar · conferir o app · conferir o site · esboço montável · bateria · olho com motor), cada um com o comando; e a porta das consultas para as sessões (`ferramentas.py` · `ferramentas.py consulta <nome> "<o quê>"`). O olho nasce sabendo dela (trabalho.instrucao, FENIX.md).
- **As três mãos NÃO são duplicado** (li por dentro): dedo.py = o dedo de baixo nível da conferência (simulador/Android) · maos.py = os verbos sobre o aparelho próprio (PC) · ao_vivo.py = o vocabulário FECHADO do app (`src/nucleo/teste-ao-vivo.js`, da APP), com os dois lugares (o cômodo da sessão e a tela do dono por puxa/solta). Unir os nomes dos verbos exigiria mudar o contrato do app (src/): não é da ESBOCO e não ganha nada. Retiro o "três vocabulários a unir" do item 2.
- **A nota "certo ou corrigido"** (o acerto que não tinha número): `status.py nota-pc <id> certo|corrigido ["o quê"]` grava no pedido (docs/status/pc/<id>.json) e `status.py notas` mostra a taxa. Hoje: 50 pedidos, 0 com nota.
- **O gasto do olho parado:** trabalho._fecha guarda `tokens` (entrada, escrita e leitura da guarda, saída, falas) somados da saída — também quando o custo não vem (olho parado). Sem preço inventado.
- **As interpretações dos 18 assuntos** estão na memória (26 linhas, TODAS [espera]) e 11 assuntos têm como-fazer; 7 ficam sem (não há esboço deles).
- **O mapa (APP-MAPA):** saiu a linha velha da ordem (v642); a §3 ganhou o aviso "plano novo que não é tela mora na memória dos planos"; a §5b aponta a lista viva das ferramentas. As linhas da §3/§3b/§5 NÃO foram movidas (regra 8: com backup, contagem e o dono).
- **O cartão da ESBOCO** (FENIX-ESBOCO.md): aponta para a memória; a regra 7 dele agora é "renascer quando a bateria mandar".
- **Conferido:** só `py_compile` e os comandos novos respondendo (`ferramentas.py`, `planos.py mapa/cartao`, `status.py notas`). NENHUMA prova rodada. Nada visto no PC nem na mesa.
- **CONTINUA NÃO FEITO, e por quê:** (1) juntar a reestruturação 1b (ramo pc/esboco/esboco-1211-173801) — pede o comando de limpeza NO PC e o teste do dono; (2) tirar o degrau do PC (Ollama) e a parte dele na "vez da placa" — a regra 12d manda achar código morto com o sistema RODANDO, e o dono proibiu simulações hoje; a placa mexe com a voz, que está pausada; (3) trocar o nome de um dos dois "ao vivo" — o caminho do ao_vivo.py está na regra 1c do CLAUDE.md e em uso por todas as sessões; (4) a sessão da nuvem medir o próprio peso — o registro da conversa não existe aqui; (5) a tarefa "Fênix — <SESSÃO>" nasce da ferramenta da própria sessão (create_trigger), não de código; (6) tirar as chaves/cofres por sessão — a mesa fica (fala 232).

## FEITO 11/12 20:2x — O MOTOR DE PENSAR DO PC SAIU DE VEZ (dono 11/12: "pode remover"; 20:18: "EU SOLICITEI A REMOÇÃO DO PC na escada, o ARGUS NÃO TEM MAIS O MOTOR DO PC") · backup: backup-2026-12-11-antes-tirar-motor-do-pc
- Ele já não era usado (desde 11/12 só entrava para quem o nomeava); faltava tirar o código. cerebro/escada.py 458 → 435 linhas: saíram o degrau 'PC' (Ollama) do padrão, MANTEM_PC/CONTEXTO_PC/TETO_PC, conversa_qwen, o ramo 'ollama' da pergunta e PLACA_COM_A_VOZ; um degrau antigo que ainda esteja no ~/.argus/escada.json do PC não entra na escada. central/plantao.py 521 → 509: a voz não precisa mais tirar o motor da placa (o `_faz_voz` voltou a ser o `faz_voz`). cerebro/placa.py (56) e provas/prova_placa.py (47) → work/obsoletos/motor-do-pc-11-12/. provas/prova_cerebro.py 171 → 162 (saíram os casos do canal do PC), à mão.
- Conferido: só py_compile. NENHUMA prova rodada. NÃO visto: o Argus respondendo depois da mudança (o caminho do Groq não foi tocado, mas só o teste do dono prova). Fica por fazer: o chip "O MODELO DO PC (Ollama)" no circuito (circuito_gera.py) e o programa Ollama instalado no PC (é do dono desinstalar, se quiser).
- AS FALAS 284–292 (20:07–20:18) corrigem a leitura dos olhos: os olhos são PARTE do Argus, só ferramentas, não nascem; a sessão do Argus é como a sessão na mesa (a mesma conversa, usa os olhos direto); ele não precisa ficar na mesa; PC e nuvem = o mesmo Argus. O "fio que chama um olho que nasce" (proposta das 20:11) NÃO vale. O como fazer do Argus assim ainda NÃO foi proposto nem aprovado.

## ONDE PAROU — 11/12 21:10 (a sessão ESBOCO ficou pesada; o dono abre uma sessão nova para continuar)
- **O Argus ver e tocar a tela do dono sem mesa** — pronto no ramo `pc/esboco/esboco-1211-202713` (14 min, Opus; `python3 tools/status.py pc esboco-1211-202713` mostra o resumo): a fonte do LaFouch Teste de hoje é o ramo `app/atualiza-ao-vivo` (v686, commit 0f68e7046) — o main não tem `src/nucleo`; o como fazer está no fim deste arquivo NAQUELE ramo; mudou a Stella (maos/aparelho.py, setor_app/ao_vivo.py, central/vigia.py, central/ponte_stella.py, motor/pede_stella.py), as regras (firestore.rules → firestore.teste.rules) e o app por patch (work/esbocos/argus-tela-do-dono/mudanca.patch). A ESBOCO SÓ LEU O RESUMO: não conferiu linha por linha, não juntou, não publicou. Publicar: 1 o dono, as regras do TESTE pelo robô publicar-nuvem.yml · 2 a Stella no main · 3 o patch no app/atualiza-ao-vivo + publicar-app. Pendente do dono: com a mesa aberta, o escritório não abre outra sala.
- **A elaboração em curso (falas 296–305):** as sessões do jeito dos robôs — o Argus lê uma vez, reparte em partes e dá cada uma ao olho da função; os olhos não renascem; os benefícios das 8 sessões com as economias da proposta. NÃO há como fazer aprovado; o dono: "eu sinto que não estamos vendo tudo que precisa". Na memória: `planos.py cartao argus "o Argus lê uma vez e reparte entre os olhos (as sessões do jeito dos robôs)"`.
- **Pequeno conserto junto:** `planos.py mapa/cartao` não mostram mais a interpretação superada ou recusada.

## A BATERIA NO ARGUS NOVO (ESBOCO 12/12, falas 331–33x) — ESBOÇO, ESPERANDO O DONO · DEPENDE da elaboração "o Argus lê uma vez e reparte entre os olhos" (as interpretações ainda A CONFIRMAR)
O que já está feito (12/12, fala 331): a bateria OLHA PARA FRENTE — renascer quando os passos que faltam × o a mais de cada passo passam do
custo de nascer (`tools/bateria.py`, prova 15/15); o gráfico medido nesta conversa: `bateria-medida.png` (`bateria_gera.py`).
### O que o desenho novo muda (planos: "um Argus só, olhos como ferramentas…" e "o Argus lê uma vez e reparte…")
- Os olhos são ferramentas, não carregam conversa e NÃO renascem. Quem cresce é toda SESSÃO DO CLAUDE que conversa com o dono (o Argus
  quando for sessão, e a ESBOCO e as outras enquanto existirem): cada passo relê a conversa inteira. A bateria mede TODAS elas (corrigido
  na conversa de 12/12: "E se eu elaborar idéias com os outros robôs? E vocês?"). Os robôs não: ver "OS ROBÔS GUARDAM NA HORA", abaixo.
### As três melhorias
1. OS PASSOS QUE FALTAM VÊM DO PLANO: o Argus reparte o trabalho em partes (até 8); o que falta = as partes que faltam × o tamanho de uma
   parte, medido nas que ele já fez (cada parte começa num `status.py comeco` e acaba no `fim` — o que a bateria já conta). Some a média
   das tarefas, que hoje sai baixa (registrar uma decisão do dono conta como tarefa: média 5, quando a colheita vai passar de 60). Enquanto
   o plano não existir: a sessão diz `--faltam N`, e no `fim` a bateria compara o que ela disse com o que foi — a escola dela.
2. O PREÇO DE VERDADE: os preços (reler 0,05 · escrever 2 vezes a entrada) foram estimados em 08–09/12. Os registros dos olhos–PC trazem o
   CUSTO real de cada tarefa e os tokens por tipo (reler, escrever, novo); a bateria refaz os preços a partir deles, uma conta só, sempre
   que chega registro novo. O que o modelo escreve (a resposta) não entra: é o mesmo renascendo ou não. (Medido nesta conversa: 54 milhões
   relidos, 534 mil escritos no cache, 244 mil de resposta — reler é quase tudo.)
3. O ARGUS RENASCE SOZINHO: no intervalo entre duas partes, se a bateria dele disser "renascer", ele guarda tudo na memória (falas,
   decisões, o plano e a parte em que está — FENIX.md passo 0–1), cria a tarefa "Fênix — ARGUS" e avisa o dono numa linha. Nunca no meio
   de uma parte. O dono pode dizer "não renasce agora" (a bateria anota e pergunta de novo só no próximo intervalo).
### O que o dono decide
1. RESPONDIDA (12/12): a bateria mede toda sessão do Claude que conversa com o dono; os robôs ficam com os planos na hora.  2. O Argus renasce sozinho, avisando numa linha, ou pergunta antes?
### Como se confere
A prova da bateria (as três: o plano, o preço refeito, o renascer só no intervalo) e o gráfico refeito. O que vale: a próxima vez que a
conversa do Argus pesar, o dono vê o aviso e a nova chegando.

## OS ROBÔS GUARDAM NA HORA (ESBOCO 12/12 — o dono: "E o semp que eu elaborar idéias de marketing com ele?" · "Sim, é uma boa idéia") — ESBOÇO, ESPERANDO O DONO
### O que foi lido
- O robô (vigia → o motor) lê a cada mensagem só as ÚLTIMAS 12 falas com o dono (`cerebro/memoria.py recente`, n=12) + as lições. Não pesa
  (não precisa de bateria), mas numa elaboração longa a ideia da fala 1 sai da vista dele na fala 13 — fica no registro e ele não relê.
- Nenhum robô escreve na memória dos planos: lá só há `argus.md` e `elia.md`, escritos pelas sessões.
### A proposta — a memória dos planos (que já existe), usada pelos robôs; a mesma ideia da Fênix: guardar na hora
1. GUARDAR: quando o dono diz uma ideia, uma decisão ou uma correção, o motor do robô devolve, junto da resposta, `{"anota": {"assunto":
   "…", "tipo": "proposta|decisão|correção"}}` (o mesmo jeito do `recado` e do `chama` que já existem). O vigia guarda com
   `planos.guarda(<ofício do robô>, assunto, <a fala EXATA do dono>, …)` — as palavras dele, não as do motor.
2. LER: antes de responder, o robô recebe o cartão do assunto em que está (`planos.cartao(<ofício>, <assunto>)`) junto das 12 falas —
   o começo da elaboração volta à vista, sem reler a conversa inteira.
3. O ASSUNTO: hoje, o motor diz o assunto (a lista dos assuntos daquele ofício vai na ficha, para ele reusar o nome em vez de criar
   outro). Quando o INTELECTO DA FRASE existir, é ele quem diz — a mesma troca de uma linha da colheita na memória.
4. ONDE MORA (o ponto técnico): os planos hoje são um arquivo do projeto (as sessões leem pelo git); o robô que roda na nuvem não escreve
   no projeto. Proposta: os planos passam pela porta do cérebro (`guarda.py`, como as lições), e o arquivo do projeto vira a cópia que as
   sessões leem. Isso pede uma regra nova no firestore.rules (como o "colhido") — a ESBOCO só tem a autorização para a regra de teste do
   banco de falas; para esta, o dono libera ou a NUVEM faz.
5. Vale para os cinco robôs que conversam (Titan, Semp, Lulinet, Laulinet, Elia) e para o Argus robô.
### O que o dono decide
1. DECIDIDO (12/12, "Sim" à recomendação): o robô ANOTA SOZINHO, sem perguntar — as palavras exatas do dono, como "ideia"; só vira "decisão" quando o dono disser com todas as letras; "<robô>, esquece isso" tira a linha (como o "esquece" das lições); o dono confere pelo mapa dos planos de cada robô.  2. DECIDIDO (12/12, fala 334, "Sim"): o dono LIBERA a ESBOCO para a regra nova no firestore.rules SÓ para a coleção dos planos (4).
### Como se confere
Aqui: a prova do vigia com uma conversa de 20 falas com o Semp (a ideia da fala 1 aparece na resposta da fala 20). O que vale: o senhor
elaborando uma campanha com o Semp no app.

## ANÁLISE DO ARGUS — o que falta para ele ser usado como uma sessão (ESBOCO 12/12; só estudo, nada mexido)
O objetivo do dono (falas 307–308): "como posso ter os benefícios de uma SESSÃO do claude, sem ter que lidar com O PROBLEMA de peso" ·
"eu quero já poder utilizar ele do mesmo jeito que uso as sessões para me ajudarem no projeto"; e (310–311) juntar o código, limpar a
sujeira, a estrutura num lugar só. Lido: ponte_stella (conversa, ouvido da mesa), trabalho (instrucao, PAPEIS), vigia (atende, chama_olho),
escada (modelo_sessao), ferramentas.py, casa.py, o estudo "O ARGUS DE HOJE" acima, falas 293–311. NÃO lido por dentro: cada função dos ~8 mil
linhas do conferidor; os .claude/agents/*.md.
### O Argus hoje (três caminhos)
1. Chat do app → o ARGUS ROBÔ (vigia): a memória pronta → a escada (Groq/Haiku/Claude pela API), com as últimas 12 falas e as lições. Não lê
   código nem mexe: só consultas (ferramentas.py). Pode chamar um olho para um fato curto (`chama_olho`) ou passar um recado.
2. "APP, …" / recado → um OLHO–PC (`claude -p`) nasce para aquele pedido: lê CLAUDE.md, .claude/agents/<papel>.md, FENIX-<S>.md e o cartão dos
   planos; trabalha e publica no Teste; devolve um resumo.
3. Mesa → o OUVIDO: cada mensagem do dono acorda um olho NOVO (o mesmo de 2) com as últimas 12 falas; o modelo vem de `escada.modelo_sessao`
   (pelas palavras da mensagem: conversa = Haiku, normal = Sonnet, mexer em código = Opus). É a "opção 3" já funcionando.
### O que uma SESSÃO dá ao dono × o que o Argus tem
| O que a sessão faz | O Argus hoje | O que falta |
|---|---|---|
| elabora junto e LEMBRA o começo | 12 falas (robô e olho); ninguém escreve as falas do dono nos planos na hora (o olho nem o robô) | GUARDAR NA HORA — a mesma peça de "OS ROBÔS GUARDAM NA HORA" (vale para o Argus robô e para o olho da mesa) |
| estuda o código uma vez e usa o que estudou | o olho estuda, mas nasce de novo a cada mensagem e o estudo se perde | o ESTUDO TAMBÉM VIRA MEMÓRIA: o que o olho leu e entendeu fica por assunto ("ler uma vez", falas 298–299) |
| diz o que entendeu e espera o "sim" | as interpretações ficam [espera] nos planos; não há o passo no chat | o Argus diz o que entendeu no chat → o dono confirma → [vale] (proposta D, fala 309) |
| faz o trabalho inteiro | o olho faz; mas quem chama é o dono, pelo nome da sessão | o Argus REPARTE o pedido em partes e dá cada uma ao olho certo, com o como-fazer do plano (falas 298–299, 303) |
| confere antes de entregar | rápida/inteligente/completa existem; a inteligente nunca rodou de ponta a ponta; regra 20b desligada | a prova da inteligente no PC; a NOTA certo/corrigido (0 de 14 resultados têm nota: o acerto não tem número) |
### A sujeira e o que está fora do lugar (falas 310–311)
- `.claude/agents/` ainda tem `ideias.md` e `plantas.md` e NÃO tem `retratos.md` — mas casa.OLHOS tem RETRATOS e a instrução do olho manda
  ler `.claude/agents/retratos.md` (um arquivo que não existe).
- PLANTAS/IDEIAS ainda aparecem em 8 arquivos (casa, quem, trabalho, regras-teste, limpeza, conhecimentos/gera, retratos/lotes/regrava, prova_chat_pc)
  — a conferir um por um (alguns são o apelido "Ideias → ESBOCO", que fica).
- O ramo `pc/esboco/esboco-1211-202713` (o Argus vê e toca a tela do dono sem mesa: 13 arquivos, +445) está pronto e NÃO foi juntado nem conferido.
- A escolha do modelo é por palavras soltas (`_MEXE`, `_LEVE`): é o que o INTELECTO DA FRASE vai fazer direito.
### O peso, de novo (corrigido)
O olho do PC nasce com ~20 mil e cresce ~1.750 por volta (medido 11/12); o peso grande desta conversa (170 mil ao se ligar) é do app do
Claude. Então a "opção 3" do Argus NÃO é 30× mais cara (a conta de antes estava errada). O que pesa no Argus: (a) cada olho paga o "se ligar"
de novo (CLAUDE.md inteiro + papel + cartão) — o "ler uma vez" ataca isso; (b) um olho que trabalha muito numa tarefa grande (até 60 min,
a releitura cresce com o quadrado) — repartir em partes ataca isso.

## A MEMÓRIA JUNTA — ESQUECIDO PELO DONO (12/12, fala 340: "Esquece esse esboço, PARA de criar por enquanto, você não esta analizando o que existe para atualizar o que EXISTE"). Não vale; o que existe: Fila stella-conhecimento-organizado, stella-limpeza-conhecimento e a reestruturação (stella-ferramentas/ESBOCO.md)
### O que foi visto (só lendo)
| Parte | Código | Onde mora | Quem escreve | Quem lê |
|---|---|---|---|---|
| o que ela APRENDE (lições, fichas e fatos, casos, a fila do estudo) | cerebro/aprende.py, estudo.py | nuvem (guarda.py) | robôs, comandos do dono, o estudo | robôs, a cada mensagem |
| o que ela LEMBRA (cada fala com cada robô) | cerebro/memoria.py | nuvem | robôs | robôs (só as 12 últimas) |
| os PLANOS (as palavras do dono por ofício e assunto) | memoria/planos.py | projeto (git) | só as sessões | só sessões e olhos |
E mais seis lugares de "saber" fora das três: os 10 livros (conhecimentos/), o Caderno (vereditos, no projeto), os resumos do dia
(memoria/camadas/), as falas do dono (PROPOSTAS-DO-DONO-*.md, escritas à mão pelas sessões), os cartões FENIX-*.md, o índice da busca
(~/.stella, só na máquina).
Os problemas: (1) três casas que não se falam — o robô não escreve nos planos (git), a sessão não grava na nuvem (o 403 do "colhido");
(2) as falas do dono em três lugares (a conversa dos robôs na nuvem, a mesa no app, as PROPOSTAS); (3) o que ela sabe repetido (livros,
Caderno, lições); (4) os robôs não leem os planos; (5) a reestruturação 1b ("a memória numa pasta só", ramo pc/esboco/esboco-1211-173801:
aprende → memoria/licoes.py, memoria.py → memoria/conversa.py, guarda → memoria/) NÃO junta mais com o main (mexido hoje): precisa ser
refeita por cima do de hoje; (6) o molde do dono de 11/12 (falas 180–189) não foi feito; (7) a sessão separou a memória por LUGAR (casas,
arquivos) — errado: a Stella é uma só (falas 336–339).
### A CORREÇÃO DO DONO (12/12, falas 336–339): a Stella é UMA, então a memória é UMA — nada de casas nem de separar por lugar
- UM LUGAR SÓ: o que ela sabe, o que estuda, as conversas e os planos ficam no mesmo caderno (a porta da nuvem; o git é cópia de leitura).
- O OFÍCIO É UMA ETIQUETA, não uma casa: cada linha leva ofício · assunto · tipo · estado ("cada mensagem guardada pelo TIPO e pelo
  ASSUNTO, não pelo lugar" — 11/12). A Elia é só a etiqueta "elia", como o Semp é "semp" (fala 336: "ela só vai ter o oficio dela").
- QUEM LÊ FILTRA PELA ETIQUETA: cada robô lê o do ofício dele e o de "todos" — "assim cada robô sabe exatamente qual é seu trabalho".
- OS ROBÔS SE FALAM PELO SISTEMA DE COMUNICAÇÃO ÚNICO (fala 339: "o sistema de comunicação, que tem o fluxograma" — a faixa "O caminho de
  uma frase" do circuito, fala 326: "o sistema de comunicação é um só"): a mensagem de um robô a outro entra pelo MESMO caminho de uma
  frase do dono (o intelecto → a memória → a escada → a junção → a resposta), com a etiqueta de quem fala e para quem; o dono vê tudo (o
  "quem conversa com quem" do mapa, §3). Nada de ferramenta à parte.
- O molde de 11/12 (Sabe · Estuda · Raciocínio · Conversas · Ofícios, falas 181–189) fica como os NOMES das partes do mesmo caderno, com os
  nomes que já existem no código; os "três grupos" eram uma forma de olhar, não lugares separados.
### A proposta, em partes (cada uma: backup em ramo → mudar → a prova dos arquivos mexidos → o dono testa na mesa)
1. UMA PASTA: refazer a 1b por cima do main de hoje: a memória inteira em `work/stella/memoria/`, com uma porta só. Só os caminhos mudam.
2. UM CADERNO NA NUVEM: tudo pela porta da nuvem (guarda.py) — também os planos (regra liberada, fala 334) e as falas do dono (a conversa
   ganha o lugar "sessão"; as PROPOSTAS viram cópia gerada). O git fica com a cópia que as sessões leem. Quem leva o que a sessão escreveu
   no git para a nuvem: o plantão do PC ou um robô do GitHub (a decidir no estudo da parte).
3. A ETIQUETA EM TUDO: ofício · assunto · tipo · estado nas lições (já têm), nos planos (já têm) e nas conversas (falta o assunto e o tipo).
4. QUEM LÊ: os robôs, o Argus e as sessões leem pelo filtro da etiqueta (o cartão do assunto + as 12 falas + as lições do ofício).
5. A CONVERSA ENTRE ROBÔS pelo caminho de uma frase, com a etiqueta de quem fala e para quem (depende do intelecto da frase).
6. O QUE ELA SABE NUM LUGAR: os livros já viram lições; o Caderno FICA (dono 10/12); resumos do dia e cartões da Fênix = cópias geradas.
### O que o dono decide (uma de cada vez)
1. A ordem das partes (1 → 6)?  2. Quem leva o git à nuvem (o plantão do PC ou o robô do GitHub)?

## ESTUDO — A CONFERÊNCIA DO ARGUS POR DENTRO (dono 12/12 14:59: "analisar a ferramenta de conferência… depois melhorar para ele ter certas lógicas") — EM ANDAMENTO
Lido inteiro até aqui: cerebro/confere.py · cerebro/ferramentas.py · argus/setor_app/porta.py · argus/setor_site/porta.py · motor/selo.py · rodada.py · escolha.py · fila.py · conhecidos.py · anota.py · compara.py · retrato.py · toques.py · familia.py · mapa_telas.py · autoprova.py · pede_stella.py · limpeza.py · explorador.py · tempo.py · aparelhos.py · relatorio · abrir · dedo · js · origem · migracao · esboco · mundo · montagem · loja · github · plantao · setor_app/itens · versao · modos · emulador · defeitos_conhecidos · setor_nuvem/seguranca.
+ setor_site/etapas · lfsite · consertos · ponte · nuvem · estragos · servidor · setor_nuvem/login_anonimo · motor/aovivo (47 arquivos, a conferência inteira).
Não lido inteiro: setor_app/ao_vivo.py (a sala do laboratório — ferramenta da mesa, não da conferência).
Achados (só o que foi lido; nada mudado):
- A. DUAS conferências que não se falam: a das TELAS (as portas: rodada, fila, comparador, toques, medidor, selo — pesada, navegador, minutos) e a do TEXTO (confere.py: tem_fonte, números, parte — leve). A parte só chama a porta rápida quando o olho mexeu em src/www/catalogo.
- B. Os NÚMEROS da parte comparam TEXTO, nunca MEDEM: o número da resposta é procurado em qualquer lugar da fonte. Furo duplo: (1) passa errado — "26 telas" passaria se houvesse um 26 qualquer no APP-MAPA; (2) sobe à toa — a contagem certa ("11") não está escrita, então sobe ao degrau de cima (teste 6).
- C. As FONTES são passadas pelo próprio Argus (quem é conferido escolhe a prova); sem fonte, todo número sobe.
- D. O que o código JÁ SABE e a conferência não usa: as telas aprovadas estão nos retratos (argus/retratos/app/*.json, a consulta "tela" do ferramentas.py já lê) e no mapa das telas (dados/mapa_telas_app.json). "Quantas telas" é resposta de código, sem sessão.
- E. Duplicados na porta do app: as partes 2 e 3 da conferência inteligente repetem as mesmas 4 linhas (mapa_telas.le, telas_do_pedido, mexidas, pelo_pedido); "import limpeza" 2×, "import mapa_telas" 3×, playwright 2× dentro da mesma função; _r(…, vazio) com parâmetro que nunca é usado.
- F. Duplicados entre as duas portas (app × site): retratos_validos (a mesma função, só muda a pasta), e os blocos fotos → a Stella olha → vídeos → limpeza → segurança → selo copiados quase iguais. A rodada.py unificou só o _etapa.
- G. Ponta solta: o cabeçalho da escolha.py diz "falta: as telas cujo código o commit mexeu", mas isso já existe (escolha.mexidas, parte 2) — só não é usado pela rápida sem --pedido.
- H. Duas listas no ferramentas.py com papéis diferentes (FERRAMENTAS = consultas dos robôs; OLHOS_FERRAMENTA = comandos das sessões) — não é duplicado, mas a conferência do texto não tem nenhuma consulta própria.
- I. A conferência das TELAS se prova sozinha (autoprova: põe defeitos de propósito e exige que cada um seja visto, senão a rodada não vale). A conferência do TEXTO (confere.parte) não tem autoprova nenhuma — por isso o furo "um 26 qualquer passa" nunca foi pego.
- J. A regra "o que afirma tem de estar na fonte" está em DOIS lugares: confere.tem_fonte e pede_stella.sem_fonte, que refaz a mesma conta dos 60% em vez de chamar a de lá (o cabeçalho diz "um lugar só").
- K. "Número" está escrito QUATRO vezes, cada um do seu jeito: confere.NUM, conhecidos.chave, toques.NOME e pede_stella._mesma_resposta.
- L. A lista das telas JÁ EXISTE em código: cerebro/caminhos.telas() (usada pelo pede_stella, pelas mãos do Argus e pelos conhecimentos) e os retratos (ferramentas "tela"). Contar telas é uma linha de código sobre o que já existe.
- M. Palavra com dois sentidos: "olho" na fila.py = um processo de navegador (até 8, ARGUS_OLHOS); no resto da casa = uma sessão (ESBOCO, APP…). A mesma palavra para duas coisas.
- N. Retrato: grava() e refotografa() repetem o mesmo bloco da foto (screenshot → PIL → _foto).
- O. A LIMPEZA já é o modelo do que o dono pediu: lógica pura de código, de graça, com CATRACA (mede hoje × a foto guardada; piorou = trava; melhorou = a foto desce sozinha). A conferência do texto não tem nada parecido.
- P. Duplicados na limpeza e vizinhos: a expressão que acha "função definida" está escrita 2× (em mede() e em DEF); o caminho da lista viva (LISTA) está em limpeza.py e em retrato.py; a cobertura do código é colhida por DOIS coletores (explorador por função, mapa_telas por linha), e o explorador casa a tela pelo "titulo" enquanto o resto casa pela "tela".
- Q. A regra "o achado numa tela IGUAL ao retrato é do APROVADO (aviso); fora dela, FALHA" está escrita 3× (porta do app, porta do site, emulador.compara_tudo); a lista APARELHOS está 3× (as duas portas e defeitos_conhecidos); o jeito de achar um botão pelo nome e pela ordem ("Nome (2ª)") está 2× (toques.chaves e relatorio.botao).
- R. Trabalho feito duas vezes: o relatório reabre a tela e roda o comparador de novo para fazer a foto (relatorio.tela), depois de a porta já ter comparado a mesma tela.
- S. Furo para o GitHub privado: o emulador Android (argus-android.yml) e a nuvem do Argus (argus-nuvem.yml) rodam no GitHub — o cabeçalho do emulador diz "de graça: o repositório é público". Com o repositório privado, a completa passa a gastar os 2.000 minutos.
- T. A mecânica de abrir/tocar/fotografar está bem organizada em lugar único (abrir, dedo, mundo, js, loja, esboco, montagem, github): é a parte mais limpa do Argus.
- U. TRÊS vocabulários para o resultado de uma conferência: as portas usam ok · FALHA · aviso; as conferências do site usam ok · ACHADO · não conferido; a segurança usa ok · FALHA · não conferido. E a ponte.py escreve de novo os seus OK/ACH/NC em vez de importar os do etapas.py (o consertos.py importa).
- V. O formato do Firestore (python ↔ nuvem) está escrito à mão em vários lugares: para a nuvem em ponte._fs, aovivo._v, setor_app/ao_vivo e central/video.py; da nuvem em casos._valor, central/ponte_stella._v, setor_app/ao_vivo e cerebro/cotas.py. E o motor/aovivo tem o seu próprio pedido de crachá (login, gcloud print-identity-token), separado do central/lugar.passe.
RESUMO DO ESTUDO (para a proposta, que ainda NÃO foi feita): a conferência das TELAS é grande, provada por ela mesma (autoprova) e quase toda medida por código — o modelo certo. A conferência do TEXTO (confere.parte) é a fraca: compara texto em vez de medir, não tem autoprova, e não usa o que o código já sabe (caminhos.telas, retratos, mapa das telas). Os duplicados (B, E, F, J, K, N, P, Q, U, V) são de organização e não mudam o que se confere.


## JUNTAR A CASA NUVEM (dono 12/12 15:28: "É UM ÚNICO argus, uma única stella, e eles podem funcionar no pc mais fortes ou na nuvem"; "vamos juntar")
Lido inteiro: central/nuvem/{Dockerfile, sobe.sh, mesa.py} · robos/argus/nuvem/{Dockerfile, sobe.sh, entrada.py, acompanha.sh} · .github/workflows/{olho-nuvem, stella-argus, argus-android, argus-nuvem}.yml · central/{olho_nuvem, lugar}.py · functions/{stellamesa, ambiente}.js e o stellaMesa do index.js.
Hoje a casa nuvem tem QUATRO máquinas e DOIS projetos:
- stella-mesa (Google, lafouch-stella, 1 vCPU): a conversa e o escritório; acordada pelas funções stellaMesa/stellaRelatorio; nasce do main; SEM o programa dos olhos (sem Node, sem Claude Code) e SEM o plano no cofre ligado.
- stella-argus (Google, lafouch-teste, 4 vCPU, imagem do Playwright com Node): só a conferência (porta); ligada à mão pelo stella-argus.yml.
- olho-nuvem (GitHub): os olhos (claude -p, plano primeiro); acordado pelo push em docs/status/pc ou o relógio de 15 min.
- argus-android / argus-nuvem (GitHub): o Android emulado e o Firebase da completa.
- Os dados: o cérebro, a memória, as cotas e o cofre no lafouch-stella; a conversa (pedidos, salas, presença, funções) no lafouch-teste ("passo 5" nunca feito).
O furo de hoje: o Argus da mesa (stella-mesa) chama o olho pelo pede_local = uma pasta que só o PC lê; com o PC desligado, ninguém pega.
O PLANO (em partes, cada uma testada no app):
1. UMA máquina na nuvem: a stella-mesa vira o corpo inteiro — a imagem com Node + Claude Code (a do Playwright, que o stella-argus já usa), o plano do cofre ligado (plano primeiro, créditos depois), e o Argus chama o olho NA MESMA MÁQUINA (o olho_nuvem.roda que já existe), sem caixa. Teste: perguntar no celular e a resposta voltar.
2. Os pedidos das sessões (status.py pede-pc → docs/status/pc) acordam a MESMA máquina (o robô do GitHub só a acorda, segundos); saem o olho-nuvem.yml e o relógio de 15 min; a conferência (entrada.py) vira um papel da mesma máquina e sai o stella-argus separado.
3. UMA casa no Google: a conversa (pedidos, salas, presença, funções) passa do lafouch-teste para o lafouch-stella (o passo 5) — mexe no app; vai por último.
Limite que não muda: o Android emulado precisa de KVM, que o Cloud Run não tem — fica no PC (ou no GitHub quando o dono pedir a completa). O Firebase emulado cabe na máquina da nuvem.
- PARTE 1 — o teste no celular (12/12 16:53, a print do dono): o Argus chegou na MESA (máquina nova); a pergunta foi pelo CHAT, que acorda OUTRA máquina (o escritório, ligado às 16:53:57) — o app desistiu em 60 s (B14) e mostrou "O Argus está fora agora". Ainda dois Argus na nuvem (mesa × escritório) e a máquina maior acorda mais devagar.
  A FAZER (dono 17:00 "Concordo, e tem um extra: ver como fazer a máquina acordar antes"):
  a) UM ARGUS PARA MESA E CHAT: com a mesa aberta, o Argus da mesa atende também o chat (a mesma volta do escritório dentro da na_nuvem) e a função não liga o escritório quando a presença da nuvem (presenca/<robô>/nuvem.on, que a mesa já marca) está ligada.
  b) B14: o app espera pelo ESTADO do pedido (recebido → feito/falhou), não por 60 s (src/nucleo/chat-unico.js CHAT_PRAZO).
  c) ACORDAR ANTES: a máquina volta a ser leve (o Claude Code instalado só quando o 1º olho é chamado) e acorda POR MOTIVO mais cedo: quando o dono abre a Stella/as Conversas no app, não quando a mensagem chega.
- PARTE 1 PROVADA NO CELULAR (12/12 17:26): com o PC desligado, o Argus da nuvem chamou a ESBOÇO na própria máquina, ela contou 11 telas, a conferência por código passou e a resposta chegou no chat. Feitos também: um Argus para a mesa e o chat (função no teste), o B14 (app v688), a fala do olho no chat (vigia.fala_do_olho), a resposta "PARA O DONO" curta, o Argus sem commit e a máquina leve (o programa dos olhos baixado no 1º olho — acordou rápido de novo às 17:43).
- PARTES 2 e 3: ESPERAM (dono 12/12 18:23: "Recomendo esperar a parte 2 e 3, por que se quebrar eu não vou ter como chamar vocês, para consertar"). A parte 2 sem chave nova: o olho-nuvem fica só para os pedidos das sessões e sai o relógio de 15 min (com a chave de escrita no GitHub só quando o repositório ficar privado). A parte 3 (a conversa para o lafouch-stella) fica na gaveta até haver motivo de verdade.
- PARA O INTELECTO (a outra sessão): a escada escolhe o motor por listas de palavras — "NÃO mude nada no projeto" foi lido como "mudar" e o olho foi ao Opus (12/12 17:26); e "usou a memória?" depois de um bom dia é sobre a resposta anterior. Quando o intelecto estiver pronto, a escada.peso pergunta a ele no lugar das listas (um lugar só).

**13 · O ARGUS ATENDE SEM A REUNIÃO, E A MESA DENTRO DO ARGUS (dono 12/12 19:12–19:40: "se eu escrever ao Argus sem abrir a mesa de reunião ele fica pensando infinito" · "ela era para ser dentro do argus" · "Esboço disso por favor") · ESBOÇO, esperando o dono · nada mexido**

O QUE FOI VISTO (diagnóstico da nuvem, 19:15): presenca/argus/nuvem = {on: true, desde 18:52} com a mesa já fechada; a função
stellaMesa leu "on" → decide() = 'nuvem' → não liga o escritório → a conversa fica "novo" e o app espera até 75 min. E uma conversa
presa em "recebido": a máquina da mesa a pegou, virou pedido ao olho (_pendente, guardado SÓ no disco da máquina) e a máquina saiu.

AS RAÍZES (não o sintoma):
- R1 · a marca "na nuvem" só se apaga quando a mesa termina direito (lugar.na_nuvem, finally). Máquina derrubada (SIGTERM do Cloud Run,
  queda) = marca ligada para sempre. O PC não tem esse defeito porque grava pela conexão viva ("ao desconectar"); a nuvem grava por REST.
- R2 · a mesa fecha → o corpo sai, mesmo com um olho trabalhando para o chat: o trabalho pendente morre com o disco da máquina.
- R3 · nada no pedido diz QUAL corpo o pegou: uma conversa "recebido" de um corpo que morreu não tem quem a termine.

PARTE 1 — o conserto por dentro (nenhuma tela muda; regra 6b):
1. A MARCA VIVA, num lugar só (lugar.py): a mesma função que marca passa a gravar {on, desde, visto}; o laço do chat (que já roda a cada
   3 s) renova o "visto" a cada 30 s. A função (stellamesa.js decide, via ioMesa.nuvemOn) só aceita "na nuvem" se visto < 90 s;
   senão age como hoje sem a mesa: liga o escritório. Sai o "on" solto como prova de vida.
2. A SAÍDA LIMPA: o corpo apaga a marca também no SIGTERM (o Cloud Run avisa antes de derrubar) — o finally passa a rodar sempre.
3. UM CORPO SÓ ATÉ O FIM: a reunião fecha → se há olho trabalhando ou conversa pendente, o MESMO corpo continua como escritório
   (o laço do no_escritorio que já existe: sai depois de 3 min parado e sem trabalho) — em vez de duas saídas diferentes.
4. QUEM PEGOU: o pega() grava no pedido o corpo que o pegou (o id da execução). Ao nascer, o escritório devolve a "novo" as conversas
   "recebido" do robô cujo corpo não existe mais (e o PC fora) — elas são atendidas de novo, nunca duas vezes (o pega é atômico).
   A regra do stellaPedidos aceita esse campo e essa volta só do crachá do próprio robô (NUVEM: firestore.rules + regras-teste).
5. A TRAVA (Argus): a prova de vida velha → a função liga o escritório; o corpo derrubado → marca apagada; a conversa órfã → atendida.
FEITO 12/12 ~20:15 (aprovado 19:55): 1, 2 e 3 no main + função e regras publicadas no TESTE (stellamesa 30 ok, regras-teste ok, prova_argus_chama_olho 18/18, prova_mesa_nuvem 17/19 = as 2 de antes). FALTA o 4 (quem pegou) — precisa da regra nova no stellaPedidos; até lá a conversa órfã só acontece se a máquina cair no meio de um olho.
O que muda para o senhor: escrever ao Argus sem abrir nada → a máquina acorda (~80 s a primeira, hoje) e ele responde.

PARTE 2 — o BALCÃO (a conversa rápida; esboço próprio depois da parte 1): um serviço do Google na casa da Stella, sempre montado,
que acorda em segundos para a CONVERSA dos 6 robôs (Memória → Groq → Claude); o trabalho pesado continua indo à oficina (o escritório).
Decidido 19:11: todos os robôs no Google. Falta medir o cold start e o grátis (as 3 travas: PC primeiro, livro das cotas → modo recado,
máximo de máquinas).

PARTE 3 — A MESA DENTRO DO ARGUS (muda tela: Hoje × Proposta em work/esbocos/mesa-no-argus/ — 1-stella.jpg: o cartão Mesa sai da Stella; 2-argus.jpg: os "Esboços para aprovar" entram nas PENDÊNCIAS do Argus (dono 19:52: "tecnicamente é uma pendência a ser feita"), um grupo acima de "Para o senhor"; o montável vem antes de implementar; a mesa NÃO sai antes de o
Argus estar completo — dono 11/12 17:36): o senhor fala com o Argus; quando ele precisa da sua tela, ELE abre a sala (o mesmo
sala_entra de hoje, pedido por ele) e pergunta "Posso ir até a sua tela? · Pode ›" (o 'puxa' que já existe); os 8 olhos trabalham
nos cômodos deles (passo 2 do "ver os olhos trabalhando"); ao terminar ele devolve a tela e fecha a sala. O botão "Reunião" de hoje
vira só o lugar de ver as câmeras.

ORDEM: parte 1 (agora, se o senhor disser) → parte 2 (esboço) → parte 3 (esboço montável). Cada parte testada na mesa.
