RELATÓRIO — leitura de /home/claude/lafouch/docs/MEMORIA-PROJETO.md (dezembro/2026) + STATUS.md

Observações de localização
- O arquivo tem 4323 linhas (1,4 MB). Dezembro começa na linha 4026 (01/12/2026 06:3x). Entre 4061 e 4085 as entradas usam a data sem o ano ("02/12 00:01"). A PRIMEIRA entrada com a data 02/12 está na linha 4067 ("02/12 00:01"). A primeira escrita "02/12/2026" está na linha 4086. Li tudo, das linhas 4067 a 4323 (fim do arquivo).
- A MEMÓRIA TERMINA EM 09/12/2026 05:29 (linha 4323). NÃO há nenhuma entrada de 10/12 nem de 11/12 em MEMORIA-PROJETO.md. O STATUS cita decisões de 10/12 que estão na lista viva, /home/claude/lafouch/docs/FALTA-APROVAR-15-11.md, linhas 1880–1883 (resumidas no fim, na seção EXTRA, porque mudam a escada).
- Não existe no STATUS.md uma seção chamada "Fila de implementação". A seção se chama "## Fila" (linha 24). Os itens estão transcritos no fim.
- A expressão "7–10 de 14" não aparece em nenhum dos três arquivos. "12/12" aparece (linhas 4169 e 4258).

======================================================================
PARTE 1 — ENTRADAS, UMA A UMA (linha · data/hora)
======================================================================

4067 · 02/12 00:01 (dono) — Negando e Virando-direita são erros do Flow. É preciso REFAZER os dois no Flow "quando os créditos renovarem (28–29/12)". Receita: Negando = balanço curto para os dois lados, com Início = Fim = retrato aprovado; Virando-direita = primeiro uma imagem dele já virado para a direita como Fim. O Negando atual vai para os obsoletos.

4068 · 02/12 00:22 (dono) — CHAVES do Argus criadas na conta da LOJA (lafouch.eyewear) e guardadas SÓ no PC do dono como variáveis do Windows (setx):
- GROQ_API_KEY ("argus-lafouch-pc", ~6 meses);
- ANTHROPIC_API_KEY ("Argus-lafouch-pc", vence 03/12/2027).
Regras: "Nunca no projeto nem no chat (regra 22)". O Argus avisa 15 dias antes de uma chave vencer e guia a renovação. "Teto de gasto mensal: o dono define (regra 23)".

4069 · 02/12 00:26 (dono) — PENDÊNCIAS da Fase A do Argus novo:
- (1) O Argus roda no PC (IA local grátis, Ollama) e, com o PC desligado, numa reserva na NUVEM DO GOOGLE; retoma de onde parou.
- (2) Credenciais: Claude por federação de identidade; Groq no Secret Manager (regra 22).
- (3) A nuvem talvez não rode o Android emulado.
- (4) Onde ficam o código e o STATUS sem o GitHub: em aberto.
- (5) "o Argus avisa 15 dias antes de uma chave vencer e quando o crédito do Claude estiver baixo; sem crédito, segue com PC + Groq e avisa".
- (6) Esboço do laboratório.

4070 · 02/12 00:45 (dono) — PC preparado:
- Ollama em D:\Ollama, modelos em D:\ollama\models, com qwen3-vl:8b (6,2 GB, lê imagem e texto; RTX 4060 Ti 8 GB; 64 GB de RAM; Ryzen 7 5700X).
- Whisper (whisper-small), vozes Chatterbox (pt-br, es-mx-latam) e Kokoro em D:\huggingface.
- gcloud SDK 594.0.1.
- Não mexer em Claude-Data, Android e LaFouch.

4071 · 02/12 00:59 (dono) — APROVADO o Argus novo, Fase A (work/argus/esbocos/argus-novo-fase-a/ESBOCO.md):
- A1 mundo fixo · A2 olhos em paralelo (até 8) · A3 retomar após queda · A4 escolha inteligente · A5 roda no PC.
- "A6 escada de IA PC (qwen3-vl:8b) → Groq → Haiku → Sonnet → Opus, IA só nos suspeitos e NUNCA dá o selo, avisos de chave/crédito".
- D1: o Android emulado com o PC desligado ESPERA o PC.
- Ordem A → C (Sala + voz) → B (nuvem do Google por último).
- ARGUS DE PLANTÃO no PC. Meta: a completa em ≤ 30 min.
- Backup: backup-2026-12-02-antes-argus-novo.

4072 · 02/12 01:1x (ESBOCO) — Backup feito (73154b54a4): provas parte9_mapa 11/11 e parte9b 5/5; 149 arquivos, 4.133 linhas, 89 retratos.

4073 · 02/12 03:2x (ESBOCO) — Fase A construída:
- motor/mundo.py (parteA1 11/11); motor/fila.py (parteA2 10/10); motor/escolha.py; plantão em work/argus/plantao.
- "A6 escada de IA (motor/escada.py; parteA6 13/13 com servidores de mentira, nada gasto; preços Haiku 5.5 0,10/0,50 · Sonnet 5.5 2/10 · Opus 5.5 4/20 por milhão)".
- Regressões todas ok.
- NÃO testado: o instalador, o plantão no PC de verdade, o Android emulado, "a escada com as chaves reais".

4074 · 02/12 12:02 — Tela: "Ajustes sem Tema" (app só escuro; regra 18 "App: só escuro").

4075 · 02/12 12:16 — MODO VISITA dos robôs:
- Sem tela, só comportamento; "NA DÚVIDA É VISITA"; fala só do público.
- Não aceita ordem que mude algo ("Isso eu confirmo com o senhor").
- "Argus só frases fixas".
- Mudança só com a DIGITAL do dono, no "sim" final do que mexe na loja; 5 min livres depois dela.
- Entra com a 112b (robôs com IA).

4076 · 02/12 12:32 — Ficha de personalidade do Argus (PERSONALIDADE-ARGUS.md):
- Sério, leal, frases curtas, "senhor"; "Conferido.", "Selo dado.", "Sem selo.", "Encontrei isto:".
- Nunca dá selo por pedido, nunca muda nada, "não aprende lições dos colegas nem deixa mudarem a régua dele".
- Voz masculina 45–55. A ficha da Elia por último (dono: "ela é especial pra mim").

4077 · 02/12 12:4x (ESBOCO) — Limpeza das mesas (regra 7). Pastas obsoletas; esbocos 500 → 463.

4079 · 02/12 12:49 — DONO APROVOU a central da Stella na nuvem (work/nuvem/ESBOCO-STELLA-CENTRAL-02-12.md):
- D1: robôs com o login do dono; o Argus com crachá (stellaPasse).
- D2: madrugada = silêncio.
- D3: "sem etiquetas: o robô decide o urgente e o dono ensina no chat (lição em stella/aprendizado/{robo})".
- Pedido que mexe na loja só com a digital.

4081 · 02/12 13:18–13:22 (NUVEM) — B5: GROQ_KEY e ANTHROPIC_KEY no Secret Manager de lafouch-2f6bd. B4 aprovado: escada do Android = celular do dono → emulado no PC → Test Lab virtual (60 min/dia) → Test Lab físico (30 min/dia); trava do grátis.

4083 · 02/12 13:26 — Opção A: a central da Stella e o B4 só DEPOIS do LaFouch Teste instalado no celular.

4084 · 02/12 15:17 — Tela: "Esboços no celular" v3 (quadrado Esboços no Teste).

4085 · 02/12 15:38 — Exceção da regra 21 só para esta rodada e só no Teste: a v642 + o conserto do "12" vão sem selo. "O OFICIAL continua precisando da completa e do selo (regra 21)". A rodada stella-argus-xf6h2 foi cancelada ("a nuvem não trava, é lenta").

4086 · 02/12/2026 17:28 — Mapa das cenas do Argus aprovado. "Créditos de vídeo do Flow: 4 de 160 sobrando (renovam 28–29/12); imagens do Nano Banana custam 0."

4087 · 03/12 06:10–06:20 (ESBOCO) — SETOR VOZ do Argus (work/argus/setor_voz/): régua integrada, prova parteV1_voz 8/8; o plantão aceita pedido de voz e se atualiza sozinho. Achado: o sotaque caía porque as palavras eram geradas SEM o ponto final.

4088 · 03/12 07:43 — A Central do PC e a do app são a MESMA tela: uma fonte na nuvem, duas portas; o plantão fica separado do app.

4089, 4090, 4091 · 03/12 07:46–07:52 — Telas da Central Stella: o globo é a porta; Pendências | Máquinas; caixa de mensagens na Mesa.

4092 · 03/12 07:57 — APROVADO na Mesa da Stella: sem topo; o globo abre a CENTRAL STELLA (Pendências | Máquinas); caixa "Fale com a Stella…" ("funciona com a 112b"); Máquinas com retratos e bolinha (verde, amarela, vermelha).

4093, 4094 · 03/12 08:40–08:55 — Caixa de conversa ÚNICA para a Stella, os 6 robôs e a Sala do Argus. CONVERSA NA MESA DE REUNIÃO aprovada (balões, quem fala cresce). "A conversa funciona com a 112b (IA)".

4095 a 4102 · 03/12 09:04–10:14 — Telas: assinatura com a trava da La Fouch azulada; 4 pontos; teclado opção A; holograma; 0,45 s; 16 px. Um item por linha, sem detalhe.

4103 · 03/12 10:16 — A janela própria da Central do Argus vai para obsoletos.

4104 · 03/12 10:21 — "a S.T.E.L.L.A é um espaço especial, diferente do app", sem a barra de baixo e sem o topo; o LaFouch Teste está pronto e libera a central da Stella. Ordem: montável → APP; Máquinas depois do plantão na nuvem; "conversa com a 112b".

4105 · 03/12 10:31 — "podemos partir para a implementação": Fila mesa-comando = IMPLEMENTAR, FATIA 1.

4106 · 03/12 10:33 (ESBOCO) — FATIA 2 (FATIA2-MAQUINAS.md): o plantão escreve stella/maquinas/{onde} e stella/estudos e lê stella/pedidos; crachá do Argus do PC pela stellaPasse; cabe no grátis.

4107 · 03/12 10:35 — DONO: "pense no meu PC como um potenciador — eles ficam mais fortes": cada robô também mora no PC quando estuda e tem o próprio crachá do PC (stellaPasse, robo: <nome>, onde: pc); o mesmo robô na nuvem tem onde: nuvem.

4108 · 03/12 10:39 — As outras sessões podem usar o PC dele à vontade (jamal-pc). Continuam valendo: "apagar só com o 'sim' dele, gasto só com autorização (regra 23), senha/chave nunca no projeto (regra 22)".

4109, 4110, 4111 · 03/12 11:31–12:00 — SETOR GESTO (LivePortrait, grátis, na placa do PC), instalado em D:\Argus\ferramentas\liveportrait. O 1º teste copiou sorriso, olhar e piscada (0,5 min por vídeo). Com regiao='pose' a deformação quase some.

4113 · 03/12 12:08 — O site continua na Cloudflare Pages, publicado direto do PC. Pedido para a porta do Argus retomar (a porta completa já caiu 4×).

4114, 4115 · 03/12 12:09–12:17 — Gesto ASSENTINDO repetido pelo Argus e pelo Semp; detalhe.py (fluxo óptico).

4116 · 03/12 12:36–12:40 — A ferramenta de gestos "é da casa" (os seis + o marketing do Semp). "As RÉGUAS (voz e gesto) todos usam para MEDIR ... o Argus é o DONO delas: só ele dá o selo e guarda a versão oficial, que só o dono altera ('assim a função real do Argus fica melhor definida')". Sugestão de nome: 'Estúdio da Stella'.

4117 · 03/12 12:43 — Vídeos e gestos:
- 1 PC ligado: tudo no PC.
- 2 PC desligado e sem pressa: espera o PC.
- 3 Com pressa: gesto de rosto na nuvem SEM placa (lento, grátis, com trava); cena com corpo no FLOW (créditos do dia).
- 4 Nuvem com placa paga: DESCARTADA.
- "A régua do Argus confere tudo".

4118 · 03/12 12:56 (ESBOCO) — Conceito do SEMP gerando no Google Flow pelo app ("o Semp diz o que vai gastar e pergunta"). Em aberto: "receita fixa + IA do Semp (Groq com visão, Claude nos casos difíceis, teto)".

4120 · 03/12 14:12 — FUNDAMENTO DA ORGANIZAÇÃO DA CASA ("avançamos muito mas é isso aí mesmo… guardar todas essas informações e partir para a implementação do primeiro robô, o Argus"), ESTUDO.md:
- (1) S.T.E.L.L.A = sala de reuniões; Central = diagnóstico, estudos e arquivo das pendências; botões = mesa de trabalho.
- (2) Quem cuida do quê: Titan = finanças; Semp = peça bonita e marketing; Luna = pessoas; Argus = segurança; cupom dividido; Laulinet e Elia depois.
- (3) Início opção B.
- (4) Sala de cada robô ("o trabalho É a cena").
- (5) Futuro: banco de gestos, corpo inteiro ("pro futuro, quando aprofundarmos o comportamento").
- Primeiro robô: ARGUS.

4121 · 03/12 14:17 — "quero implementar o Argus logo": Sala do Argus aprovada. Regras do dono: "FORA da Stella o dono trabalha e os robôs ajudam; NA Stella ele vê os robôs trabalhando sem ele fazer; o que precisa do sim do dono ... é AJUDA e mora na mesa de trabalho".

4122 · 03/12 14:35 — Tela: saem o 'escuro' e o '1×'.

4124 · 03/12 14:41 — O ARGUS NOVO fica pronto o mais rápido possível ("Droga! E é esse que eu quero que fique pronto o mais rápido possível antes de qualquer mudança"). A porta completa do site leva ~3 h na nuvem e caiu 4×. Nenhuma publicação até lá.

4125 · 03/12 15:19–15:21 — "'usem meu PC à vontade' (10:39) era para as SESSÕES trabalharem no PC ... NÃO para o Argus da Fase A rodar no PC" (queda de luz). Vale a Fase B: nuvem do Google primeiro, PC de reserva. Plantão pausado (D:\Argus\caixa\pausa.json); stella-argus no Cloud Run Job do lafouch-teste.

4126 · 03/12 15:36 — TIRAR a conferência do Argus agora ('a gente pode testar depois'): primeiro implementar a Sala e publicar no LaFouch Teste.

4128 · 03/12 17:39 — TESTE AO VIVO NO CELULAR = prioridade máxima ("isso permite que todo o resto flua"). Erro da ESBOCO: rodada sem pedido (stella-argus-8njnd). Regra: "nunca começar rodada sem o pedido dele".

4129 · 03/12 17:48 — Saem os botões "Conferir o app…" ("eu posso simplesmente escrever no chat"); o pedido de rodada vai pela caixa de mensagens. Bugs: r.selo.dado, 'AO VIVO'.

4130 · 03/12 19:35 — Estudar o espanhol do PARAGUAI para a voz do Argus (Govtube - Kuña Rembiasa, CC0; 10 frases do dono só para a RÉGUA).

4131 · 03/12 19:45 — A NUVEM publica a sala no lafouch-teste, "nunca a loja".

4132 · 03/12 21:30–21:32 — UTMOS na régua da voz ('o UTMOS tá certo, chiado não conta, tem que ser gravação limpa mesmo'). Mínimo 4,0 (es-6 4,04, es-5 3,94, es-8 3,85).

4133 · 03/12 21:59 — Tela: ícone de COPIAR na janela do código (src/97-janela.js).

4134 · 03/12 22:30 — FERRAMENTA DE VOZ nova (DESENHO-FERRAMENTA-VOZ.md): uma ferramenta com divisões; a verdade é a voz humana; 6 partes.

4135 · 03/12 22:43–22:45 — Princípio da voz: "A FERRAMENTA é a chave para gerar as vozes, NÃO as correções da sessão"; BANCO DE ERROS alimentado pelo OUVIDO do dono; "ninguém conserta a voz à mão".

4136 · 03/12 23:05 — O AJUDANTE DE VOZ mora na CENTRAL STELLA. Ponte hoje: D:\Argus\VOZ.bat + regua/aprende.py.

4137 · 03/12 23:13–23:20 — O Guardião 'ainda soa robótico'. O timbre de um paraguaio real (paraguaio-b0be) deu 0,88 contra 0,83 — 'surpreendente, eu gostei como ficou'.

4138 · 03/12 23:31 — Timbre do ARGUS = escolhe-7 ('essa voz eu gostei e fica pro argus'), guardado em verdade/vozes/argus.wav.

4139 · 03/12 23:31–23:52 — Qwen3-TTS clonando: naturalidade 4,0 (7 de 8 tomadas, até 4,23; semelhança 0,95–0,97). Tomada 04: 'esfuerXo, fraXe'. Tomada 07: 'melhorou, mas ainda soa robótico, extremamente sutil'. VOZ.bat gera pelo Qwen (8 tomadas).

4140 · 04/12 00:24 — Super patch da Stella partes 1 e 2 ('só me ajuda a terminar isto'): (1) MOUSE do Claude + FALE COM O CLAUDE; (2) "VOZES = ferramenta da STELLA para todos os robôs", em Central › Máquinas, pedidos stella/pedidos (voz_gera, voz_ensina). Fila 124.

4141 · 04/12 00:29 — OUVIDO QUE APRENDE (regua/ouvido.py, wav2vec2 + regressão logística): dorme até 20 ruins e 100 boas; "o corte nunca reprova palavra aprovada"; aprende-3: 5 ruins e 39 boas.

4142, 4143 · 04/12 00:33–00:34 — Só nesta rodada (Fila 124) publica no Teste sem selo; o oficial segue com o selo completo.

4144 · 04/12 01:12–01:14 — Laboratório para TODAS as sessões; "o código nunca no projeto" (sala-todas/COMO-FAZER.md).

4145 · 04/12 01:24–01:33 — LABORATÓRIO FUNCIONANDO (v652): a ESBOCO viu a tela do dono por foto, tocou com o mouse e conversou. Dono: 'QUE LEGAL!!!! A GENTE VAI AVANÇAR MUITO' · 'e tudo isso vai ser a mesa de trabalho do Argus'.

4146, 4147 · 04/12 01:45–01:52 — Ideias: ver os robôs trabalhando ao vivo; vídeo curto de 2–3 s.

4148, 4149 · 04/12 02:01–02:05 — Chat do laboratório refeito ('tá muito bugado'; aprovado 'por enquanto, porque estamos em emergência').

4150 · 05/12 06:39–06:47 — "vamos fazer a Stella": COLMEIA STELLA (work/argus/esbocos/colmeia-stella/ESBOCO.md):
- "a STELLA é o sistema (cérebro + escada PC→Groq→Haiku→Sonnet→Opus, caderno único, índice da memória, estudo diário com prova, fila da placa); os robôs NASCEM dela".
- Primeiro passo: tirar o gargalo da sala ao vivo (o Argus escuta, responde "recebido", lê a tela em texto).
- Conhecimento base = os arquivos que o Claude lê (CLAUDE.md, MEMORIA, mapa, provas, banco de erros).
- "Fontes de ensino sem hierarquia: dono, Claude, Opus do Argus". Partes 1–5.

4151 · 05/12 06:46 — DEFEITO GRAVE: no laboratório, Ajustes › Sincronização "apagou a base do app PRINCIPAL". "Primeiro caso do caderno da Stella".

4152 · 05/12 — Placa futura: RTX 5060 Ti 16 GB ("VRAM decide o tamanho do cérebro"; a partir de US$ 838).

4153 · 05/12 06:50–06:53 — Parte 1b, opção B ("é o longo prazo"): a sala avisa o PC pelo caminho da voz (sala_entra). "A STELLA é especial, precisa ser feita com todos os cuidados, não pode ter erros." O vazamento vira o PRIMEIRO CASO. As mãos na sala só depois do conserto.

4154 · 05/12 07:01 (ESBOCO) — 7 diferenças no começo da Stella (v653). Dono: "com isso estamos prontos".

4155 · 05/12 07:06 — O escritório do Argus fica para depois ("é um escritório, não o próprio Argus"); ver o trabalho ao vivo e conversar.

4156 · 05/12 07:09 — REAFIRMADO o PC = potenciador: "se meu PC está disponível, usa o PC (o potencializador); se não, usa a nuvem", para tudo (cérebro, Argus, voz). "Uma regra só, baseada no sinal de vida do PC".

4157 · 05/12 07:13 — "temos que anotar TUDO que estamos aprovando para o projeto Stella e elaborando corretamente". Registro único: seção "Anotado para não perder". Propostas P1–P4.

4158 · 05/12 07:16 — Caminho Stella → Argus em 7 passos. Faltas F1–F5 (F1 teto de gasto mensal, regra 23).

4159 · 05/12 07:19 — "F1 orçamento POR CONSERTO, dito pelo dono, com recarga pré-paga (sem teto mensal fixo)"; F2 consertos = exercícios; F4 depois; F5 o Argus e o Claude consertam.

4160 · 05/12 07:20 — A voz FICA PARA DEPOIS ("é enfeite, ajuda muito, mas não é o que precisamos agora").

4161 · 05/12 07:26–07:31 — "toma MUITO cuidado para não excluir semanas de progresso"; "Não adianta a Stella nascer perfeita se você cometer erros." Plano: limpar JUNTOS; nada se apaga.

4162 · 05/12 07:35 — A limpeza vira projeto próprio ("SUPER limpeza e um super patch de correção").

4163 · 05/12 07:37–07:45 — Passo 1 FEITO: o índice (prova_indice.py 7/7); regra 2 do CLAUDE.md: buscar no índice antes de propor.

4164 · 05/12 07:40–07:49 — "é Stella setor Argus": a Stella mora em work/stella/ e aponta para work/argus; o plantão recebe o pedido "stella"; a regra 2 aponta para work/stella/indice.py.

4165 · 05/12 08:01 — Pendente para o Argus: o conferidor "sufoca tanto que é ineficiente para os testes".

4166 · 05/12 08:30 — Erro da ESBOCO: commit c92de2c incompleto. "Lição: conferir o 'git show --stat'". prova_plantao.py, 10 regras.

4167 · 05/12 08:22 — "EU QUERO que você especificamente teste sempre, a Stella é especial pra mim" + "esse erro seu me preocupa...". Regra da Stella: nada está pronto sem os 5 sinais. Proposta tools/envia.py.

4168 · 05/12 08:30 — Casa da Stella: work/stella/ = CADERNO.md, central/, memoria/, provas/, ferramentas/ (voz e gesto), robos/ (os seis). Sem ramo de backup.

4169 · 05/12 08:37–09:08 — "a ferramenta sabe fazer, o robô sabe quem é". D:\Argus vira D:\Stella. Resultados "nunca apagados". "Envio sempre pelo tools/envia.py (prova 12/12)".

4170 · 05/12 09:28–09:29 — Passo 5: escudinho novo, que se atualiza sozinho e religa de longe; sinal de vida honesto; jogar fora as versões velhas.

4171 · 05/12 09:30–09:31 — A CENTRAL é uma só; o escudinho não tem tela própria.

4172 a 4176 · 05/12 10:36–11:09 — Telas: ordem dos seis raios (1 Semp, 2 Titan, 3 Elia, 4 Lulinet, 5 Laulinet, 6 Argus), escudinho (opção C, "a cruz nunca muda de cor", um clique), app do Windows depois. Em 4176: o escudinho "se atualizou SOZINHO no PC às 11:03".

4177 · 05/12 11:11–11:12 — SUPER LIMPEZA com o mesmo método (o histórico só cresce; nunca no meio da Fila). 'Assim TUDO funciona direitinho, e todo o lixo vai embora.'

4178 · 05/12 11:46 — A STELLA PASSA À FRENTE da Fila da APP.

4179 · 05/12 11:49–11:52 — CONECTAR SEM CÓDIGO. "Quem NUNCA dorme é o Argus no PC (vigia do passo 3)". 'Está tudo alinhando bonito, é assim que eu gosto: estruturado, devidamente planificado.'

4180 · 05/12 12:00 — PASSO 3 DA STELLA aprovado: 'Ligar laboratório' → sala_entra → o vigia entra como ARGUS; "só olha e fala até o vazamento fechar".

4181 · 05/12 12:20–12:23 — NOVA ORDEM ('se a gente não pegar o Argus o quanto antes, todos os outros consertos vão demorar demais'):
- (1) Stella no essencial (passos 1–3);
- (2) Argus na sala;
- (3) melhorias do Argus;
- (4) sessões conectadas;
- (5) time de construção.

4182 · 05/12 13:07 — STELLA ESSENCIAL PRONTA (v654, sala 265146): "o Argus entra em ~1 s".

4183 · 05/12 13:08 — Motor quente da voz consertado (motor_codigo.py; prova_motor 10/10).

4184 · 05/12 13:24–13:29 — D:\Argus → D:\Stella ANTES ('... é a STELLA, e a Stella tem que estar pronta antes do Argus').

4185 · 05/12 14:20 — PARTE 1 das melhorias do Argus (nunca cair no meio; anotar na hora; o enfeite não derruba; veredito verdadeira/falsa/não sei; autoprova).

4186 · 05/12 14:31–14:33 — UM CÉREBRO SÓ:
- "a Stella é a IA, o Argus é parte dela; os seis robôs pedem à Stella ... (uma escada, uma fila com cliente primeiro, um gasto, um caderno)".
- Princípio: "'se cada motor aprender com a IA ela deixa de errar, por regras, e acaba não dependendo tanto da IA' (a lição confirmada vira regra fixa)".
- ESBOCO-CEREBRO.md: C1 ligar a escada "que já existia desde 02/12 e nunca foi ligada, só degraus grátis"; C2 livro dos vereditos; C3 a tela.
- A escada mudou para work/stella/cerebro (motor/pede_stella.py).

4187 · 05/12 14:43–14:44 — O ARGUS 100% (cérebro + voz + rosto) ANTES da super limpeza: ele é o MOLDE.

4188 · 05/12 14:45–14:47 — O Argus tem MEMÓRIA das respostas e animações:
- várias versões e "várias respostas prontas ... sorteadas sem repetir a última";
- o que é novo ele gera e guarda;
- a madrugada prepara;
- nível 1 / nível 2 medido;
- fila da placa: cliente > dono > estudo.

4189 · 05/12 14:52 — 'Ao vivo' só onde está o cliente (Lulinet/Luna e Laulinet/Lana; Mochi controlada pela Lana; animações prontas). Os robôs internos usam a memória de respostas e animações "(parece ao vivo, não gasta)". "O atendimento ao cliente pensa no Groq (nuvem: não depende do PC ligado); o PC só potencializa."

4190 · 05/12 14:59 — C2 FEITO: CADERNO DA STELLA (work/stella/cerebro/caderno.py, caderno/<robô>.jsonl); veredito do DONO verdadeira | falsa | nao_sei; lições parecidas como exemplo; PLACAR. Prova do cérebro 29/29.

4191 · 05/12 15:10 — 'pode já ir preparando assim finalmente posso falar com meu primeiro robô' → o vigia responde pela STELLA no jeito do Argus (pede_stella.conversa); "só degraus grátis; prazo de 25 s por degrau"; "a Stella fora do ar = a resposta de sempre (a sala nunca fica sem resposta)".

4192 · 05/12 15:17 (ESBOCO) — A prova apagava a pausa.json; conserto com STELLA_PC.

4193 · 05/12 15:19 — GRANDE MOMENTO, 1ª tentativa: "a Stella não disse nada em 8 (4 fotos × PC/Groq)". Causas: Ollama com 4096 de contexto; Cloudflare do Groq barrava (403 1010). Consertos: 16 mil de contexto; LaFouch-Stella/1.0. Dono: o 12 × 11; os RETRATOS estão errados (a referência certa é o aprovado).

4194 · 05/12 15:27–15:32 — COMPARTILHAR O APP; "Compartilha TUDO do laboratório ('é pra isso que serve o laboratório, e tenho MUITAS melhorias em mente')", nunca a loja real; sem modo 'seguir o dono'.

4195 · 05/12 15:33 — 'o vazamento foi o que me deu essa idéia, podemos usar isso a nosso favor'.

4196 · 05/12 15:35–15:36 — 'não quero sua voz, quero as qualidades dela' (entonação, pausas…); a voz do Claude NÃO é copiada; sempre a identidade do Argus.

4197 · 05/12 15:39–15:41 — CONVERSAR SEM CÓDIGO (stella-conversa): stellaPedidos 'conversa' {texto, lugar sala|mesa}; prova_plantao 105/105.

4198 a 4204 · 05/12 15:44–16:05 — A MESA DE REUNIÃO:
- 4198: Esboços no celular = 'NOSSA MESA DE REUNIÃO'.
- 4199: câmeras.
- 4200: cada um abre a mesma tela no seu aparelho.
- 4201: a Mesa ANTES das melhorias ('é o mais lógico').
- 4202: PASSO 0, estruturar o laboratório.
- 4203: "TUDO o que está no app OFICIAL hoje é TESTE" (não repetir 'dados da loja').
- 4204: esboço do passo 0.

4205 · 05/12 15:34 — O GRANDE MOMENTO: "a Stella OLHOU as 4 fotos reais pelo Groq — 4/4 responderam em 1,3–3,2 s, 9 achados (7 'parece defeito', 2 'parece igual'); o PC (qwen3-vl:8b) 0/4: passou dos 3 min (... só 25 de 37 camadas na placa)". Consertos: think false, contexto 8 mil, teto de 500. Os vereditos viram as 1ªs lições.

4206 · 05/12 16:44–16:47 — O oficial está zerado na 5.17.0 (524). 'pode ser que eu errei ao instalar; deixar de lado...'.

4207 · 05/12 16:45 — O cano da sincronização já existe (05-sync.js etc.).

4208 a 4220 · 05/12 17:26–23:2x — Reunião v2/v3 e afins:
- 4208: Reunião v2, câmeras, CHAMAR ('é melhor do que eu tinha imaginado'), ponteiros.
- 4209: Abrir mesa = "autorização ... (regra 23)"; o Argus chama; "nunca a senha com o Argus, regra 22"; achado nvToken → apApagaTudo.
- 4210: implementar a Mesa.
- 4211: o nome Reunião fica; "os vereditos dos 9 achados da Stella ficam para o FINAL".
- 4212: sai o navegador; entra o porteiro.
- 4213: acordar sozinho ENCERRADO ("pelo menos tentamos"; "vigia recusado pelo gasto").
- 4214: 'Chamar ›'; a sessão 'fênix' "atualiza sozinha no 1º commit".
- 4215: regra 1d (prova_mesa 6/6).
- 4216: faxina por LÓGICA ("assim também NÃO é eficiente, precisamos de uma metodologia que envolva lógica").
- 4217, 4218, 4219: Conversas partes 1–3 ("Só o Argus responde de verdade até a Stella IA (112b)").
- 4220: retratos v655.

4221 · 05/12 23:43 — ESCADA OFICIAL (3 escadas):
- (1) CÉREBRO, um só para os 6: "PC/Ollama (grátis; na nuvem é pulado) → Groq (grátis) → Claude Haiku → Sonnet → Opus (pagos, crédito pré-pago da loja, só com o sim do dono / orçamento por conserto; avisa 80%); sobe só quando o de baixo não resolve; a IA nunca dá o selo".
- (2) TRABALHO DO ARGUS: "PC → Argus da nuvem (Cloud Run, liga AO VIVO quando o PC cai ...; NOVO: a mesa também roda lá) → espera o PC (cota acabou: avisa); cota do plano 02/12: ~60 rápidas ou ~7 completas/mês, medir na 1ª".
- (3) ANDROID.
- "NOVO: toda cota avisa em 80% e fecha o degrau em 100%".

4222 · 05/12 23:54 — B8, A MESA NO ARGUS DA NUVEM:
- PC ausente → stella-argus-mesa (1 vCPU/2 GiB, o MESMO vigia.py); "escada da nuvem Groq grátis, Claude só com o sim do dono".
- UM ARGUS SÓ: "Senhor, o PC está desligado. Sigo assim, um pouco mais lento."; "pensando…"; o PC volta → passagem por lógica ("O PC voltou.").
- "Cotas: 80% avisa, 100% 'Argus fora: PC desligado e a cota do mês acabou'". Ordem B2 → B8 → B1. Só grátis.

4223 · 06/12 00:12 — TRAVA DAS COTAS (work/esbocos/cotas/ESBOCO.md):
- UM CADERNO SÓ na nuvem de testes (Firestore stella/cotas/<mês> e <dia>), "SEM cópia no PC (dono 00:11: 'um único caderno, assim NUNCA erra'; sem internet não há o que gastar)"; o gasto.json sai.
- cerebro/cotas.py (pode/gastou).
- Limites: Claude US$10 (só com orçamento autorizado); Groq pelo x-ratelimit-remaining; Cloud Run 240 mil vCPU-s / 450 mil GiB-s por mês; Cloud Build 120 min/dia; Test Lab 30 + 60 por dia; 0,5 GB.
- 80% → Pendência na Central; 100% → urgente + o degrau fecha.

4224 · 06/12 00:23 — Autorizada a B2 (Realtime Database).

4225 · 06/12 00:32 — GRAVADOR DE BORDO:
- registro + leitura pelo Argus ("grátis primeiro, pago só com o sim do dono");
- nos dois canais, 20/hora;
- Central › Pendências › ARGUS;
- "Argus, o que houve com a venda?".
- Dono: "finalmente vamos ter todas as ferramentas para trabalhar à vontade".

4226 · 06/12 00:33 — O gravador entra antes do teste único.

4227 · 06/12 09:12 — Tela: sai o tema claro; limpeza grande da APP depois ("Recomendo depois, é um ótimo exercício para o Argus").

4228 · 06/12 (PC) — Lado PC da B2: presenca.mjs (onDisconnect). Provas: plantão 118/118, mesa_nuvem 12/12 etc.; prova_casa 16/19. Testado ao vivo.

4229 · 06/12 11:44 — O teste único só com a VOZ e as ANIMAÇÕES funcionando (o Argus é o molde); a mesa de trabalho fica para o futuro.

4230, 4231 · 06/12 19:28–19:41 — Telas: encaminhar o lugar; CÂMERA ABERTA VIRA VISITA ("Excelente"; "É esse mesmo princípio para o Argus no escritório dele").

4232 · 06/12 20:22 — CONFERÊNCIA INTELIGENTE em 3 partes (mapa; escolha pelo pedido; selo inteligente). SAIU a completa da noite.

4233 · 06/12 20:33 — TESTE DE VERDADE no celular do dono; "o simulador não vale mais como prova" (regra 18b). O item 8 muda: a sessão vê o celular do dono. Erros da v656.

4234 · 06/12 20:56 — ARGUS INTELIGENTE + REUNIÃO PERFEITA (argus-aprende/PLANO.md):
- "B1 cérebro = Groq pensa + PC enxerga/decide o simples/reserva (Claude pago só se ele ligar)".
- B2 ciclo; B3 ferramentas; B4 os 10 conhecimentos.
- "B5 aprendizado (... lições próprias com professor, tentativa e erro, o repetido vira regra)".
- "B6 ESTUDO PRÓPRIO (placar por habilidade ... só no horário que o dono ligar)"; B7 treino do modelo do PC.
- "Quanto antes chegarmos numa reunião perfeita + Argus inteligente, antes avançamos."

4235 · 06/12 20:57 — "é a STELLA": quem fica inteligente é a Stella; ela passa a cada robô pela ficha; o Argus é o 1º teste.

4236 · 06/12 21:13 — Pacote ("não se preocupe com os detalhes"): MESA COM VÍDEO (Transmissor WebRTC no PC; V1/V2/V3) + SUPER CONHECIMENTO = Stella inteligente (B1 feito). Teste real: "Aperta o botão de ajustes" → em 5 s tocou em Ajustes.

4237, 4238, 4239 · 06/12 21:50–21:53 — SEM FATIAS (regra 6). OFICINA NA MESA ("exatamente… agora sim somos um SUPER time"); o '+' (entrada duplicada em 4238/4239).

4240 · 06/12 22:00 — SEM a conferência do Argus até a CONFERÊNCIA INTELIGENTE (CLAUDE.md 20b).

4241 · 06/12 22:27 — Lulinet na recepção e Laulinet na ATA, "no cérebro da Stella, grátis" — SUBSTITUÍDA em 4242.

4242 · 06/12 22:33 — "pensando melhor, o trabalho não devia ser da Laulinet e da Lulinet, devia ser do Argus"; as gêmeas ficam para os clientes.

4243 · 06/12 22:34 — ARGUS NA RECEPÇÃO (RECEPCAO.md): R1 responde o simples lendo status e recados; R2 a ata; R3 a campainha (45 s). "Ele só informa, organiza e chama."

4244 · 06/12 23:40–23:45 — MESA SEM PRAZO (fecha só pelo dono ou após 1 h sem atividade; "nenhuma sessão fecha a mesa").

4245, 4246 · 07/12 00:36–00:49 — Telas da mesa; V3 (vídeo com o PC; sem o PC, fotos; retransmissor pago depois, regra 23).

4247 · 07/12 04:16 — CONVERSA DE GRUPO ("Aprovado, chame a app também para trabalharem nisso").

4248 · 07/12 04:21–04:35 — "EU FALEI desde o princípio que é um Argus só": o escritório passa pelo mesmo vigia.atende; a MEMÓRIA é uma (diario.jsonl). Provas: plantão 124/124, argus_obedece 24/24, conversa_grupo 16/16, mesa_nuvem 18/18, aprende 21/21, exercicio 11/11, vigia_entra 12/12.

4249 · 07/12 04:45 — "se lembre da Stella, o cérebro é dela, o Argus é só um pedaço": a memória vai para work/stella/cerebro/memoria.py (D:\Stella\central\memoria\<robô>.jsonl). Proposta: memória e aprendizado na nuvem.

4250 · 07/12 04:47–04:48 — REGRA: "Stella é a colmeia, ela MORA na nuvem, e os 6 robôs são potenciados com o meu PC"; "ela mora na nuvem e fica mais forte com o pc, se o pc desligar ela enfraquece mas continua trabalhando". 04:49: "só estuda a Stella antes de emendar ou cometer erros graves" → ESTUDO.md com 7 contradições.

4251 · 07/12 manhã — "Vamos para o projeto voz"; "... a RÉGUA É DA STELLA e a VOZ É DE CADA ROBÔ". Esboço PRONÚNCIA aprovado.

4252 · 07/12 — Plano da voz A–D + 5 TRAVAS (T1 régua ≥99% · T2 piloto de 15–30 min · T3 · T4 "a voz de hoje nunca é apagada" · T5 o juiz final é o dono). "Concordo, assim eu acho que vai fluir perfeitamente".

4253 · 07/12 — REGRA: "eu falo Argus, mas esses conhecimentos são STELLA apontando para Argus; imagina que estou falando de finanças, então seria Stella apontando para Titan"; tudo vale para os 6.

4254 · 07/12 — (1) PENSAR E CONFERIR; (6) PROVA DE RACIOCÍNIO por área. "Sim, gostei".

4255 · 07/12 — APROVADO TUDO (B3/B4, ATA, bom-dia, vigília): bom-dia = pendências; vigília = o Argus passa ao robô da área; histórico "está numa posição horrível e não gosto disso".

4256 · 07/12 — Desenhos 1, 2 e 3 ("Aprovado").

4257 · 07/12 — "cada robô tem a sua voz": argus.wav para work/stella/robos/argus/voz (12098 = 12098 arquivos).

4258 · 07/12 — ESTUDO AUTOMÁTICO ("Excelente, isso vai ajudar ainda mais nos estudos e conhecimento da STELLA"):
- (1) no PC, em passos pequenos: um fato de cada vez, 3 vezes a mesma pergunta;
- (2) a SOBRA do Groq ("imagina que sobrou conversa do dia, a Stella aproveita para estudar");
- (3) "os pagos nunca entram";
- (4) o inventado vira rascunho de lição.
- "Depende de a prova de raciocínio dar ≥ 12/12 com o ramo esboco/pensa-confere."

4259 · 07/12 (ESBOCO) — Ideias (regra do dono: "a ideia precisa ser uma MELHORIA da anterior caso sejam iguais (mais completa, eficiente e detalhada), e se for nova aí adiciona"):
- aprender com as próprias respostas boas;
- busca pelo SENTIDO;
- "escola da noite" = o quando do estudo;
- já existiam: o modelo maior e a placa.

4260 · 07/12 (ESBOCO) — Sete ideias: (a) caderno na nuvem; (b) saúde dos degraus na nuvem; (c) lição nova substitui; (d) degrau pela nota da prova ("o que o PC acerta fica no PC"); (e) ATA vira memória; (f) memória resumida; (g) certeza ("sem certeza ela pergunta ao dono").

4261 · 07/12 — "Gostei de todas as suas propostas": as 7 aprovadas. "Mas tem uma coisa a mais que quero que ela tenha" (o que estudar e onde).

4262 · 07/12 — Estudo aprofundado (stella-estudo parte 2): "os estudos da Stella não são ruins, e NÃO PRECISA DO MEU SIM, assim todos os robôs ganham os conhecimentos que precisam para trabalhar melhor" — a lição que passa nas travas entra VALENDO; o dono pode desfazer. Áreas: LULINET atendimento · LAULINET consulta · ARGUS conferências e ajudar as sessões · TITAN finanças · SEMP marketing e distribuidoras.

4263, 4264, 4265 · 07/12 — ELIA: "Elia é especial, e única, ela vai me dar o que considero o mais importante..."; "... neste caso não sou eu quem ensina e sim quem APRENDE"; "não sigo igreja nenhuma, mas eu acho que a Bíblia é evangélica" (66 livros, versículo exato).

4266 · 07/12 — ESCOLA DA VOZ ("Aprovado, continue"; "a sua metodologia para ele acertar o sotaque foi perfeita..."); "alguns [perguntas] descem".

4267 · 07/12 — PERSONALIDADE como matéria 7 ("a forma que a pessoa fala reflete a personalidade dela...").

4268 · 07/12 — "a Stella aprender a solicitar corretamente a voz, para não ficar refazendo toda hora" (1 tomada em vez de 8); regra "não duplicar; acrescentar o novo e melhorar o que já existe".

4269 · 07/12 — ORDEM: 1º a RÉGUA e a VOZ, depois o CÉREBRO ("não esqueça das melhorias que temos planejado para o cérebro dela, que também aprovei, mas decidi priorizar a régua e a voz primeiro"). Lista do que espera em work/esbocos/FENIX-ESBOCO.md, "O que está ABERTO".

4270 · 07/12 — "lição nova substitui a antiga é APRIMORAR o conhecimento, e REMOVER informações incorretas"; nunca troca às cegas.

4271 · 07/12 — OUVIDO REAL: "é justamente uma ferramenta para os clientes terem a comodidade de falar com eles"; "sem gravações, elas só precisam aprender da forma correta, e atender corretamente" — NUNCA guarda o áudio.

4272 · 07/12 — ESCADA QUE SEGUE O PLANO DO MÊS ("Sim, isso é maravilhoso"):
- plano sem plano · Pro · Max · Ultra;
- "grátis (PC + Groq) → o plano (as sessões e o Argus programando pelo Claude Code) → os créditos de API do mês (Max US$ 100, Ultra US$ 200; o Argus e os robôs respondendo) → a RESERVA (créditos comprados, só emergência, com teto mensal e aviso; substitui o 'US$ 10 pré-pago'); clientes sempre pela API".
- Entra depois da régua e da voz.

4273 · 07/12 — "o Argus vai ser o PROGRAMADOR como as sessões, mas o CÉREBRO onde ele pega o plano do Claude, o Groq, o PC e as APIs é da STELLA" — nenhum robô tem chave, plano ou cota própria.

4274 · 07/12 — "Sim, gostei — podemos alcançar um NOVO NÍVEL, um super robô":
- (1) ESCADA QUE SOMA: PC e Groq trabalham para o Claude; a concordância vira certeza.
- (2) SOBRA DO CLAUDE ESTUDA: créditos e limite semanal que sobrarem vão ao estudo "SOB O PEDIDO DO DONO"; a reserva comprada nunca.

4275 · 07/12 — Print do Argus ("quero lhe apresentar a minha mãe"): "ele tem que entender as regras, sim, mas também não pode ser MENTE FECHADA igual uma porta". "Não inventar" vale para fatos, não para gentileza.

4276 · 07/12 — "Exatamente, tudo conforme planejado": a régua vira OUVIDO REAL ("Muito prazer! Com quem tenho a honra de falar?", sem gravação).

4277 · 07/12 — Voz e ouvidos do Argus primeiro; "por mais que a ferramenta é da Stella, cada robô tem o seu ouvido e a sua voz, como se estivéssemos falando com diferentes pessoas".

4278 · 07/12 — ORDEM GRANDE: régua → gerador (D, 5 travas) → voz e ouvidos do Argus → CÉREBRO → todos os robôs ("que já tenho tudo planejado") → SUPER LIMPEZA ("decidi fazer isso tudo antes da super limpeza, porque é certeza que eles vão vir bugados").

4279 a 4289 · 07–08/12 — Mesa nova:
- 4279: "primeiro a voz → depois o cérebro → e dali a gente vê para melhorar a mesa"; réplica; as sessões viram os OLHOS do Argus; "o PC potencia: o vídeo"; "se eu estiver em segundo plano a transmissão se mantém".
- 4280: Discord — transmite SÓ o LaFouch.
- 4281: a réplica é o laboratório ("um teste perfeito, sem atrapalhar as vendas do original").
- 4282: a réplica mora no PC ("ele não faz esse tipo de teste no laboratório, só na réplica do PC"); "o Argus vai fazer parte do plano do Claude — vocês sessões atuais seriam os olhos dele, e a FÊNIX é o olho renascendo para não pesar. Tudo conforme planejado."
- 4283: sem PC, sem réplica; consulta por notificação ("seria genial"); o Semp ("ele vai lá e grava pra mim").
- 4284: correção "EU mando onde ele tem que ir ... SEM ME PUXAREM".
- 4285: a geladeira.
- 4286: Semp e o giro.
- 4287: câmeras de fora.
- 4288: falar com os robôs SEMPRE, mesmo fora da Stella ("chamar eles do mesmo jeito que eu chamo vocês no laboratório").
- 4289: dois chats; fora da mesa não há como escrever.

4290 · 08/12 — CHAT ÚNICO aprovado (a Reunião vira o escritório do Argus).

4291 · 08/12 — CASA DA STELLA na nuvem: projeto lafouch-stella (nº 484074878739, Blaze); opção B (o código fica no GitHub; app e APK → Firebase Hosting).

4292 · 08/12 — "AS SESSÕES MORAM NA NUVEM E SÃO POTENCIADAS PELO PC" ("caramba que desenho LINDO, ficou PERFEITO, aprovado"):
- 8 olhos, nuvem = casa/chat; PC = "o músculo por pedido, claude -p numa pasta só do olho, ramo próprio";
- marcha automática; GitHub privado.
- 4 partes.

4293 · 08/12 — "os 8 OLHOS são parte do ARGUS, que é parte da STELLA".

4294 · 08/12 — TETO DA RESERVA = REGRA A ("se eu estou disponibilizando esses créditos é porque pode usar; eu falo no momento quanto é para usar, como no ElevenLabs"):
- teto = o SALDO lido pelo Argus no Console; o Titan aplica sozinho; "usa só X" vale por cima;
- o plano e o dia são lidos no claude.ai;
- "Hoje o dono gravou à mão: max · dia 12 · teto 10".

4295 · 08/12 — Sobra afinada:
- a renovação é o prazo final ("hoje o Max está em 79% da semana");
- só estuda quando o dono NÃO está trabalhando; o ARGUS avisa ("sobra X · renova em <dia e HORA> · posso estudar?"), "normalmente o dono manda usar";
- "Até a última gota" (sexta → sábado 4h); vale para créditos de API e limite semanal.

4296 · 08/12 — Conferência parte 2 liberada; ORDEM DOS ROBÔS: Titan → Lulinet → Semp → Laulinet → Elia; Elia com Almeida (pt) e Reina-Valera (es).

4297, 4298 · 08/12 (ESBOCO) — Conferência parte 2 (prova_escolha_pedido 13/13) e parte 3 (prova_selo_inteligente 13/13). Falta a prova de ponta a ponta no PC.

4299 · 08/12 — As portas da casa (passo 4) só vão ao oficial com a digital (passo 5).

4300 · 08/12 — "vamos começar": cerebro-final, o cérebro ANTES dos robôs (B3 → B2 → B4 → memória com uma porta → ligar; B7 por último e opcional). B3 FEITO: cerebro/ferramentas.py (memoria · casos · mudou_hoje · tela · botao; máximo 2 por mensagem; "não achei" = diz que não sabe); 18 casos; prova_ferramentas 14/14.

4301 · 08/12 — B3 feito · B2 preparado (não ligado) · B4 feito (work/stella/conhecimentos) · memória com uma porta feita. Falta a nota no PC.

4302 · 08/12 — PROVA NO PC (18 casos): "com o Claude 14/18 (antigos 11/12), sem 13/18 (antigos 10/12)". Causas consertadas:
- (1) JSON cortado (teto 1500);
- (2) "o Groq pausado pelo limite do MINUTO deixava o PC sozinho valer → com o Claude, ele confere o rascunho (o Groq fora pelo DIA continua: o PC é a reserva)";
- (3) cotas.
- prova_soma_sem_claude 7/7. Falta a NUVEM liberar placar/roteador/saude (403).

4303 · 08/12 — A REGRA DO DONO: "usa PC + Groq + Claude; se o Groq cair, continua normalmente usando PC + Claude, e vice-versa"; "só sem créditos o que sobrou vale sozinho". prova_soma_sem_claude 8/8, prova_cerebro 46/46.

4304 · 08/12 — SESSÕES NO CHAT ÚNICO: "Titan, …" = robô; "APP, …" = olho; fora da mesa, pedido ao olho–PC; "sem nome = o Argus; PC desligado = o chat avisa e a mensagem fica com a sessão". P1–P4.

4305 · 08/12 — UMA REUNIÃO SÓ + CADA OLHO É UMA SESSÃO (Esboço, APP, Site, Nuvem, PC, Plantas, Ideias, Ajudante); "o cérebro só quando há diferença, pela escada"; o selo é do Argus.

4306 · 08/12 18:21 — "Fique à vontade para testar tudo, pode falar com o Argus, pode atualizar o app, pode falar com as outras sessões, eu te dou o cargo para continuar o projeto, só vou interferir quando necessário." O oficial só com o PUBLICAR do dono. "Os créditos de API (US$ 100, até 11/12 à noite) podem ser usados pelos olhos–PC com o teto do dia que se ajusta."

4307 · 08/12 18:5x — "o certo é ele usar o plano de uso primeiro E DEPOIS os créditos" · "as sessões (vocês) serão os olhos do ARGUS de todos modos, é só você concretizar isso agora". Os olhos–PC começam SEMPRE pelo plano; plano no limite → créditos (teto do dia até 11/12), os próximos por 1 h.

4308 · 08/12 19:0x — "depois disso, continue com o plano, daqui eu já não interfiro"; as sessões terão acesso à MEMÓRIA do Argus. "o projeto nunca estanca" → rate_limit_event → créditos (996630aab; "plano, semana 87%").

4309 · 08/12 noite — Escritório do Argus (escritorio-b, Fila 142).

4310 · 08/12 23:1x — REUNIÃO NOVA ("Excelente, aprovado"), Fila 144.

4311 · 08/12 23:2x — "a casa e a geladeira foi só para te dar a minha ideia, para passar o CONCEITO".

4312 · 08/12 23:3x — "o CÉREBRO é da STELLA e os ESTUDOS são dela, referentes às ÁREAS do Argus" — "nunca 'o cérebro do Argus'".

4313 · 08/12 23:5x — Olhos e ponteiro ("... prefiro que seja olhos, mas ao INTERAGIR vocês tenham um PONTEIRO como o navegador do Claude"; "a ideia é VER VOCÊS TRABALHANDO COMO UM TIME ...").

4314, 4315, 4316 · 08/12 noite — Decisões A–D ("tira todo o propósito dos testes; a ideia é DESFAZER e REFAZER..."; "essa vai ser a ferramenta da Stella → Argus + sessões, para terem todos os detalhes e debugs e solucionar de forma limpa").

4317 · 08/12 noite — Olhos, ponteiro, câmera construindo ("Aprovado tudo"), Fila 145.

4318 · 09/12 00:1x — O limite da semana renova no SÁBADO; em 100% "o trabalho CONTINUA pelos créditos grátis da API ('por isso planejamos justamente tudo isso')"; não parar o trabalho.

4319 · 09/12 — LIGADO O ESTUDO SOZINHO DA STELLA (central/plantao.py estudo_sozinho → ciclo.passo):
- dono ocupado = central/dono.py (mesa/chat/Central nos últimos 30 min);
- placa ocupada;
- cotas.pendencias_do_dono e cotas.resposta_sobra;
- "os pagos só com o sim".
- prova_ciclo 14/14, prova_plantao 132/132.
- Falta NUVEM/APP (stellaCotas 'sobra-<ciclo>'): "até lá o Claude nunca estuda sozinho".

4320 · 09/12 ~05:15 — OLHOS NA NUVEM: "Sim! É a mesma lógica: tudo na nuvem e o PC é o potenciador" · "Sim use o github actions".

4321 · 09/12 05:1x — "Olho na nuvem ligado" (configura-olho-nuvem.sh, stella-anthropic, Cloud Shell do lafouch-stella).

4322 · 09/12 05:25 — "excelente, mas além disso tem muitos bugs que preciso consertar"; ideia: "uma funcionalidade que seria muito útil é eu COMPARTILHAR FOTOS com vocês".

4323 · 09/12 05:29 — "não estamos no mesmo cômodo… isso, PRECISAMOS ESTAR NO MESMO CÔMODO" → v670 pedida. Fim do arquivo.

======================================================================
PARTE 2 — EXTRA, FORA DA MEMÓRIA: decisões de 10–11/12 na lista viva
(docs/FALTA-APROVAR-15-11.md; o STATUS remete a elas)
======================================================================

1880 · 10/12 11:05 — PLANO DOS SEIS ROBÔS ("Sim, agora sim… a gente consegue ir"):
- É da Stella: Memória, Entender, "a Escada (memória primeiro; IA só no que ela não souber)", Consultas, MÃOS e CÂMERA ("se os 6 têm, a Stella devia ter"), Livro das cotas.
- Fichas: Argus técnico, Semp marketing, Titan contador, Elia, Luna, Lana.
- 9 decisões. Entre elas: no site o cliente NUNCA muda a memória; "teto de gasto por robô, e por visitante"; todo robô pode PERGUNTAR ("PODEROSÍSSIMA").
- Ordem por causa dos créditos que vencem sábado 12/12.

1881 · 10/12 15:08 — O ARGUS FALA NO LABORATÓRIO com banco de falas ("Recomendo primeiro o laboratório..."; "Será que não tem um banco de voz?"). Veredito do português: "falta muito para melhorar… muita dificuldade no R e no S...". Defeito: "apertar [o microfone] fecha o app".

1882 · 10/12 21:18 — A ESCADA NOVA ("Sim"):
- (1) Memória; (2) a máquina ESCOLHE UM motor ANTES de gastar (Groq, Haiku, Sonnet ou Opus, por trilho com piso e teto); (3) esse motor responde, sem tentar um mais barato antes.
- Exceções: "o motor fora → o seguinte do trilho"; sem certeza → sobe UM ou pendência ao dono.
- "O MOTOR DO PC SAI DO PENSAMENTO por inteiro ('Tira o PC', 21:08): só potenciador (voz, os dois ouvidos, escola da voz, ver imagem)". "teto do Haiku do dia a dia: US$ 1 por dia".
- Trilhos propostos: Laulinet/Lulinet com cliente e conversa = Groq, teto Haiku; Argus pesado/programação = Sonnet, teto Opus; "nunca Groq em programação, nunca Sonnet/Opus com cliente".
- "MUDA a regra de 08/12 'PC + Groq + Claude juntos'". Também: os dois ouvidos; o estudo do cérebro vai para a nuvem.

1883 · 11/12 — Sobre a parte 1 da escada nova:
- (1) o motor fora "depende do robô e depende onde ele está — no app os robôs podem dizer simplesmente que acabou a cota";
- (2) "o Groq pode dar respostas simples em vez de responder pesado; para isso iremos futuramente elaborar as regras de cada robô";
- (3) "existem meios de contornar o limite de cota, que será elaborado mais pra frente";
- (4) tirar o PC do pensamento "é a proposta original, é para remover" (a faixa 'pc' do estudo não foi mexida).

======================================================================
PARTE 3 — SÍNTESES PEDIDAS
======================================================================

(1) REGRAS PERMANENTES DO DONO ("sempre", "nunca", "regra"), com a linha
- 4068: chaves "Nunca no projeto nem no chat (regra 22)"; teto de gasto: o dono define (regra 23).
- 4071, 4221: a IA "NUNCA dá o selo".
- 4076: o Argus nunca dá selo por pedido, nunca muda nada, não aprende lições dos colegas.
- 4085, 4142: o oficial sempre com a completa e o selo (regra 21).
- 4108: apagar só com o 'sim' dele; gasto só com autorização (regra 23); senha/chave nunca no projeto (regra 22).
- 4116: só o Argus dá o selo e guarda a versão oficial das réguas, "que só o dono altera".
- 4121: fora da Stella o dono trabalha e os robôs ajudam; na Stella ele os vê trabalhando; o que pede o sim mora na mesa de trabalho.
- 4128: "nunca começar rodada sem o pedido dele".
- 4131, 4194, 4280: só o projeto de teste, nunca a loja real; transmite só o LaFouch.
- 4135: ninguém conserta a voz à mão.
- 4141: o corte nunca reprova palavra aprovada.
- 4144, 4213: o código nunca no projeto.
- 4156: "Uma regra só": PC disponível → PC; senão a nuvem.
- 4161, 4169, 4177: nada se apaga; resultados nunca apagados; o histórico só cresce.
- 4167: "teste sempre"; regra da Stella dos 5 sinais.
- 4169: envio sempre pelo tools/envia.py.
- 4175: a cruz nunca muda de cor.
- 4191: a sala nunca fica sem resposta.
- 4196: a voz do Claude nunca copiada; sempre a identidade aprovada.
- 4203: tudo no oficial é teste.
- 4209: abrir a mesa = autorização (regra 23); nunca a senha com o Argus (regra 22); 'Argus:' nunca como ordem do dono.
- 4216: sala viva nunca é tocada.
- 4221: toda cota avisa em 80% e fecha em 100%.
- 4223: "um único caderno, assim NUNCA erra".
- 4233: regra 18b — teste no celular do dono; o simulador não vale.
- 4237: SEM FATIAS (regra 6).
- 4240: CLAUDE.md 20b.
- 4244: nenhuma sessão fecha a mesa.
- 4248: "é um Argus só".
- 4250: REGRA — "Stella é a colmeia, ela MORA na nuvem, e os 6 robôs são potenciados com o meu PC".
- 4252: T4 a voz de hoje nunca é apagada; T5 o juiz final é o dono.
- 4253: REGRA — tudo é "Stella apontando para" o robô.
- 4258: os pagos nunca entram (depois atenuado em 4274).
- 4259, 4268: regra "não duplicar; acrescentar o novo e melhorar o que já existe".
- 4270: nunca trocar a lição inteira às cegas.
- 4271: NUNCA guardar o áudio.
- 4272: clientes sempre pela API.
- 4273: nenhum robô tem chave, plano ou cota própria.
- 4274: a reserva comprada nunca estuda.
- 4288: falar com os robôs SEMPRE, mesmo fora da Stella.
- 4294: REGRA A do teto da reserva.
- 4303: A REGRA DO DONO PC+Groq+Claude (mudada em 10/12, lista viva 1882).
- 4306: o oficial nunca é tocado sem ele.
- 4307: os olhos–PC SEMPRE começam pelo plano.
- 4312: nunca "cérebro do Argus".
- 4318: não parar o trabalho por causa do limite da semana.

(2) O QUE O ROBÔ FAZ COM O MOTOR FORA OU SEM COTA
- 4069: sem crédito do Claude segue com PC + Groq e avisa.
- 4117: gesto com o PC desligado espera o PC; com pressa, nuvem sem placa / Flow.
- 4189: o atendimento ao cliente pensa no Groq, sem depender do PC.
- 4191: Stella fora do ar = "a resposta de sempre (a sala nunca fica sem resposta)".
- 4221: trabalho do Argus: PC → nuvem → espera o PC ("cota acabou: avisa"); 80% avisa, 100% fecha o degrau.
- 4222: "Senhor, o PC está desligado. Sigo assim, um pouco mais lento."; a 100%: "Argus fora: PC desligado e a cota do mês acabou".
- 4223: a 100%, urgente + o degrau fecha.
- 4250: sem o PC ela "enfraquece mas continua trabalhando".
- 4302, 4303: caiu Groq ou PC → o que sobrou + Claude; só sem créditos o que sobrou vale sozinho; Groq fora pelo dia → o PC é a reserva.
- 4304: PC desligado → o chat avisa e a mensagem fica com a sessão.
- 4307, 4308, 4318: plano no limite → créditos de API; "o projeto nunca estanca".
- Lista viva 1882: motor fora → o seguinte do trilho; sem certeza → sobe um ou pendência ao dono.
- Lista viva 1883: "depende do robô e depende onde ele está — no app os robôs podem dizer simplesmente que acabou a cota".
- STATUS 286: PC desligado = o Argus "continua normal".

(3) MEMÓRIA RESPONDENDO SEM IA
- 4186: "se cada motor aprender com a IA ela deixa de errar, por regras, e acaba não dependendo tanto da IA" (a lição confirmada vira regra fixa).
- 4188, 4189: memória de respostas e animações com variações sorteadas, sem repetir a última ("parece ao vivo, não gasta").
- 4234: B5, "o repetido vira regra".
- 4243: o Argus na recepção responde o simples lendo status e recados.
- 4260 (g): sem certeza pergunta ao dono.
- 4300: ferramentas — "não achei" = diz que não sabe.
- Lista viva 1880: "a Escada (memória primeiro; IA só no que ela não souber)".
- Lista viva 1882: "(1) Memória" é o primeiro degrau.
- Não há em MEMORIA-PROJETO.md uma decisão explícita com as palavras "a Memória responde sem IA" além dessas.

(4) QUAL MOTOR RESPONDE O QUÊ
- 4071, 4073: escada PC (qwen3-vl:8b) → Groq → Haiku → Sonnet → Opus; IA só nos suspeitos. Preços: Haiku 0,10/0,50 · Sonnet 2/10 · Opus 4/20 por milhão.
- 4118: Semp com Groq com visão, Claude nos casos difíceis, teto.
- 4186, 4191: só degraus grátis; 25 s por degrau.
- 4189: cliente → Groq.
- 4205: medido — Groq 4/4 em 1,3–3,2 s; PC 0/4 (>3 min).
- 4221: escada oficial — sobe só quando o de baixo não resolve; pagos só com o sim / orçamento por conserto.
- 4222: na nuvem, Groq grátis; Claude só com o sim.
- 4234: B1 — Groq pensa + PC enxerga, decide o simples e é reserva; Claude pago só se o dono ligar.
- 4258: estudo no PC + sobra do Groq; pagos nunca.
- 4260 (d): o degrau escolhido pela nota da prova ("o que o PC acerta fica no PC").
- 4272: grátis → plano (programação pelo Claude Code) → créditos de API (robôs respondendo) → reserva; clientes sempre pela API.
- 4273: o cérebro e a escada são da Stella para os 6.
- 4274: escada que soma — PC e Groq rascunham, o Claude decide.
- 4303: PC + Groq + Claude juntos.
- 4305: na conferência, o cérebro só quando há diferença.
- 4307: olhos–PC: plano → créditos.
- Lista viva 1882 (10/12, SUBSTITUI 4303): memória → um motor escolhido antes por trilho; o PC fora do pensamento; Haiku até US$ 1/dia; cliente/conversa = Groq com teto Haiku; programação = Sonnet com teto Opus; nunca Groq em programação; nunca Sonnet/Opus com cliente.

======================================================================
PARTE 4 — STATUS.md, seção "## Fila" (as linhas exatas)
======================================================================

Itens "argus-":

215: - **argus-aprende** — esboço pronto — esperando o dono (carga inicial já feita, por dentro)

216: - **argus-completa-rapida** — FEITO (ESBOCO, Argus) — A·B·C·D aprovados 02/12 15:56–16:02; prova parteA7 10/10; falta a 1ª completa medida (no commit v642 + conserto do 12 + só escuro, pela APP)

217: - **argus-conferencia-inteligente** — partes 2 e 3 FEITAS 08/12 (provas 13/13 e 13/13) — falta a prova de ponta a ponta no PC (uma completa = o chão; depois uma inteligente com defeito plantado)

218: - **argus-fala** — FEITO no Teste v683 (10/12) — falta a prova no celular do dono (18b): ouvir a voz no chat

219: - **argus-inteligente** — IMPLEMENTAR — APROVADO 06/12 21:13 (pacote). B1 feito; B2 (o ciclo) em andamento (ESBOCO)

220: - **argus-novo** — Partes 0–8 PRONTAS 26/11 — falta só o que depende do dono

221: - **argus-nuvem-b2-presenca** — IMPLEMENTAR (NUVEM + PC) — aprovado 05/12 23:54 — presença ao vivo do PC (Realtime Database), 1º da ordem B2→B8→B1

222: - **argus-nuvem-b8-mesa** — IMPLEMENTAR — aprovado 05/12 23:54 — depois da B2: NUVEM liga o stella-argus-mesa; ESBOCO entrada.py mesa + provas; dono sobe a imagem

223: - **argus-nuvem** — Fase B APROVADA 02/12 07:16 — subindo o stella-argus para o Google (Cloud Shell do dono)

224: - **argus-porta-app** — SEM SELO · completa · 2026-12-06 16:22 · 7 falha(s) · 246.5 min · commit b5274e0a3 · passou do limite de 30 min

225: - **argus-porta-site** — rápida · rapida · 2026-11-30 02:33 · 1 falha(s) · 14.5 min · commit edc625321 · passou do limite de 10 min

226: - **argus-recepcao** — IMPLEMENTAR — APROVADO 22:34; R1 em andamento (ESBOCO, por dentro)

227: - **argus-regras-20-21** — APROVADO e feito 26/11 06:23

228: - **argus-repartido** — SUPERADO pelo Argus novo (Fase A aprovada 02/12 00:59; Fase B aprovada 02/12 07:16)

229: - **argus-retratos-app** — APROVADO 26/11 12:28 — lote 1 gravado como aprovado; as outras 17 telas do mapa (retrato = hoje) e o Início (= esboço) o ESBOCO grava em seguida

230: - **argus-retratos-site** — APROVADAS e gravadas nas 59 (30/11 03:08, OK do dono)

Itens "cotas" e "escada":

238: - **cotas-trava** — IMPLEMENTAR (ESBOCO + NUVEM) — aprovado 06/12 00:12 — um caderno só na nuvem; ESBOCO cotas.py + escada; NUVEM regra stella/cotas

240: - **escada-nova** — IMPLEMENTAR — APROVADO pelo dono 10/12 21:18 (por dentro; em 3 partes: soma sem o PC e escolhendo antes · piso e teto por robô · cota do Haiku do dia)

Itens "mesa-":

250: - **mesa-comando** — IMPLEMENTAR (APP) — dono 03/12 10:31 'podemos partir para a implementação' — montável PRONTO (work/esbocos/mesa-lab/mudanca.patch + arquivos/, base no base.txt): v15 + 112a + FATIA 1 de 03/12 (sem topo e sem barra na Stella, globo abre a Central Stella Pendências|Máquinas, globo mais alto); na ordem da APP: depois do app-so-escuro; publica primeiro no LaFouch Teste; OK ESBOCO antes de publicar

251: - **mesa-compartilhada** — implementado junto com a Mesa (dono 05/12 19:11: crachá = código da sala; porta interna __lfMesa) — as 2 perguntas respondidas

252: - **mesa-encaminhar-lugar** — SUBSTITUÍDO 06/12 20:33 por mesa-sessao-ve-celular (regra 7)

253: - **mesa-faxina** — IMPLEMENTAR (NUVEM) — aprovado 22:02, depois da publicação do f127

254: - **mesa-gemeas** — SUBSTITUÍDO 06/12 22:33 por argus-recepcao (regra 7)

255: - **mesa-mais-sessoes** — esboço a fazer (ESBOCO) — dono 21:53: adicionar sessões depois que a mesa já foi criada (o '+')

256: - **mesa-sem-prazo** — IMPLEMENTAR — aprovado pelo dono 06/12 23:40–23:45 (um pacote: NUVEM última atividade + regras + faxina · APP sem fim pelo vence + Fechar com confirmação + sai o 'até HH:MM' · ESBOCO/PC feito no main d697307be)

257: - **mesa-sessao-ve-celular** — APROVADO 06/12 20:33 — esboço refinado a fazer (ESBOCO), depois IMPLEMENTAR

258: - **mesa-video** — IMPLEMENTAR — APROVADO 06/12 21:13 (pacote com a Stella inteligente). V1 primeiro: ESBOCO faz o Transmissor + o montável do <video> e a regra; depois PC/NUVEM/APP

259: - **mesa-visita** — IMPLEMENTAR (APP) — APROVADO 06/12 19:41, montável pronto (fad97b47d): work/esbocos/reuniao-encaminhar/visita.patch + COMO-FAZER-VISITA.md; publicar só no Teste com selo + OK ESBOCO

Itens "stella-":

278: - **stella-central** — APROVADO 02/12 12:49 — ESPERA o LaFouch Teste instalado no celular do dono (dono 13:26, opção A: a mais segura); depois implementar em fatias, só no teste

279: - **stella-cerebro-nuvem** — FAZENDO (ESBOCO + NUVEM) — regra do dono 07/12 04:47 (a Stella mora na nuvem)

280: - **stella-conhecimento-organizado** — APROVADO (ESBOCO) — partes 1, 2 e 3 FEITAS e provadas em simulação (10/12); faltam 4 (a fonte do conhecimento de fora) e 5 (o estudo pesado); nada visto ainda com o Argus na mesa

281: - **stella-entender-o-cliente** — APROVADO (ESBOCO) — dono 10/12 09:05: a busca não pode depender de palavra escrita igual (o 'tá' do dono: 'exemplo PERFEITO de como o atendimento da Lulinet pode facilmente ser quebrado'); FAZENDO o passo 1

282: - **stella-limpeza-conhecimento** — FAZENDO (ESBOCO) — passo 1 feito; o livro dos vereditos FICA (dono 10/12 10:18: 'vai ser útil pro futuro, vai ser nossa ferramenta para construirmos o app; agora estamos construindo o Argus porque ele precisa dessa inteligência e eficiência')

283: - **stella-passo3-argus-na-sala** — IMPLEMENTAR — APROVADO pelo dono 05/12 12:00 — NA FRENTE da Fila da APP (dono 11:46)

284: - **stella-raciocinio** — FAZENDO (ESBOCO) — 1 prova ✓ · 2 pensar e conferir = exercício (ramo, esperando a nota da PC) · estudo automático APROVADO 07/12 (PC em passos pequenos + sobra do Groq) · 3 a ata ✓ no cérebro (tela na APP)

285: - **stella-seis-robos** — APROVADO (ESBOCO) — dono 10/12 11:05: o plano dos seis robôs; o texto inteiro está na lista viva (docs/FALTA-APROVAR-15-11.md, 10/12/2026 11:05)

286: - **stella-um-argus-so** — APROVADO (ESBOCO) — dono 10/12 08:51: UM Argus que vive no PC e na nuvem; PC ligado = mais forte, desligado = continua normal

Notas sobre o STATUS
- A decisão "stella-um-argus-so" de 10/12 08:51 e a "stella-entender-o-cliente" de 10/12 09:05 não têm entrada nem em MEMORIA-PROJETO.md nem nas linhas 1880–1883 da lista viva que li.
- Nenhuma memória do usuário foi usada.
- Não modifiquei nenhum arquivo.