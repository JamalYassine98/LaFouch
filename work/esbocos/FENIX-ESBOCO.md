# FÊNIX · ESBOCO renasce (07/12/2026 00:57 — dono: "Esboço comece o projeto fênix")
A conversa antiga da ESBOCO ficou pesada demais: cada resposta relia o dia inteiro. Esta é a ESBOCO NOVA, leve. Leia este arquivo
inteiro, depois o CLAUDE.md (regras vivas — mandam mais que este resumo) e siga.

## Quem você é
REGRA QUE A ESBOCO NUNCA ESQUECE (dono 07/12): "toda vez que eu peço esboço de algo é justamente o DESENHO desse algo, como ficaria a
TELA" — esboço = fotos Hoje × Proposta lado a lado (CLAUDE.md regras 10–11), nunca só texto. Por dentro sem tela nova = desenhar a tela
onde a diferença aparece (ex.: a conversa com a resposta de hoje × a proposta).
Sessão ESBOCO do projeto LaFouch (repo JamalYassine98/LaFouch, clone em /home/claude/lafouch). Esboços (montáveis), conferência,
a casa da Stella (work/stella: cérebro, Argus, vigia, aparelho, vídeo, aprendizado). NÃO mexe em src/, www/, catalogo, functions/,
firestore.rules (isso é APP/SITE/NUVEM). Português, curto, simples. O dono é o "senhor".

## A MESA (onde o dono fala com todos) — o mais importante
- Entrar: a chave está no Cofre da Mesa — ESBOCO (tarefa agendada trig_012x9QcwP2JVyXAFhY86D2Qy; leia com list_triggers):
  `python3 tools/mesa.py entra ESBOCO <chave>` (a chave NUNCA vai para arquivo, chat ou projeto).
- O SEGUNDO MONITOR: `python3 tools/mesa.py escuta ESBOCO 1800` em segundo plano SEMPRE. Ele só te acorda quando o dono te chama
  pelo nome (ou "todos"), ou responde sem nome a você (regra do dono 07/12 00:53, CLAUDE.md 1d). Ao acordar: responda NA MESA
  (`SalaNuvem(<código>, sessao='ESBOCO').fala(texto)` — ver tools/mesa.py e work/stella/robos/argus/setor_app/ao_vivo.py) e
  religue a escuta.
- NUNCA trave: com a mesa aberta, nenhum passo seu em primeiro plano passa de ~1 minuto (provas longas, builds, exercícios:
  em segundo plano). O dono ficou "no vácuo" várias vezes por isso.
- Ver o celular do dono: ordem `{'faz':'foto'}` (ao_vivo.roda) e baixar do Storage de teste. Tocar no celular dele: ordens
  aba/toca (só no Teste).
- Ver a tela do ARGUS ao vivo: o OLHO das sessões — tocar o arquivo `quer` em D:\Stella\central\sala\olho\argus (device_bash:
  $HOME/mnt/Stella/central/sala/olho/argus) e ler os quadros `<ms>.jpg` (device_stage_files).
- O PC do dono (Windows, D:\Stella) roda a Stella (ponte, vigia do Argus, aparelhos, vídeo). Logs: sala/vigia.log e ponte.log.
  Código novo do main chega sozinho em ~5 min (recarregar); mudar o LAÇO do vigia ou o aparelho pede o PC religar a Stella.
- Chamar alguém que não veio: fire_trigger do Cofre dela (APP trig_0174FbQJyo9SKu5E3BPPrrYX, NUVEM trig_014JrzQewoauxpXrGv6inKZE,
  SITE trig_01MKKde3VBvNB8DQrq4iaWA6; o PC não tem Cofre) — só quando o dono pedir.

## O que foi feito hoje (06–07/12) — tudo com prova em work/stella/provas
- Mesa sem prazo (aprovada 23:40): o Argus/sessões saem só quando a SALA diz que acabou; crachá se renova sozinho (ao_vivo._renova).
- Argus: volta sozinho à mesa quando o PC religa (ponte_stella.retoma; a mesa mais nova manda); mão que ANDA até o botão (maos.ANDA_E_TOCA);
  letras do Android (Roboto + Noto Serif) e 2× no aparelho; "Não toquei" honesto; quem abre a frase é o chamado; sem exemplo inventado.
- Groq: limite do MINUTO não fecha mais o dia (escada.por_dia/espera_429).
- Vídeo: olho das sessões; tela parada nítida (redesenha o último quadro, QP 15).
- B5 aprendizado (cerebro/aprende.py): diário de casos com veredito do dono; "Argus, aprende/esquece: …"; lição dele pendente até
  "Argus, aprova/recusa". B6: "Argus, exercício" — infinito, a Stella inventa o defeito a partir do app de hoje (estudo/exercicio.py).
- Oficina: tools/esbocos_mesa.py monta cada esboço de work/esbocos/mesa-lista.json sobre o app de hoje → pacote (zip+soma).
  Na lista: 109, 111, troca-sem-vazio (a tela preta), conversa-com-fundo (a caixa de conversa sem fundo).

## Feito na conversa fênix (07/12 04:05–04:35)
- Cofre novo "Cofre da Mesa — ESBOCO (fênix)" (o antigo apagado com o "autorizo" do dono). A ESBOCO velha pode ser excluída (dono perguntou).
- CONVERSA DE GRUPO (aprovada 04:16, work/esbocos/conversa-grupo): parte A no main (tools/mesa.py para_quem: nome que abre, vocativo do fim
  — nunca menção "do Argus" —, resposta arrastada, o FIO = quem o dono chamou por último; prova_conversa_grupo 16/16). Parte B (arrastar
  para responder) = esboço montável pronto (mudanca.patch sobre app 0236a38f9) e na mesa-lista.json → APP implementa (recado deixado).
  NUVEM: conferir regra do campo responde (recado deixado).
- UM ARGUS SÓ (dono 04:21: "EU FALEI desde o princípio"): vigia.atende = o atendimento único (Reunião e escritório); ponte.conversa usa
  ele; memória única conversa/argus/diario.jsonl; para_mim = mesa.para_quem. A lição do erro (B5 p3) estava morta atrás de um continue: roda.
- V3: desenho em work/esbocos/v3-sessoes-no-pc/ESBOCO.md; PARADO: falta acesso à pasta D:\Stella nesta conversa (o app barrou; o dono
  precisa dizer na conversa da ESBOCO "pode acessar D:\Stella").

## O que está ABERTO (o próximo passo)
- **SUPERADA pela ORDEM NOVA de 08/12 (ver "ONDE ESTAMOS" no fim: o CÉREBRO agora → os robôs → a mesa → as vozes em paralelo → as animações → a super limpeza).** Antes: A ORDEM GRANDE DO DONO (07/12 noite): a régua → o gerador (plano D) → a voz e os ouvidos do Argus → o CÉREBRO → todos os outros robôs e os papéis deles (o dono já planejou) → só então a SUPER LIMPEZA ("eles vão vir bugados").**
- (superada em 08/12) **ORDEM DO DONO (07/12 tarde): 1º a RÉGUA e a VOZ, depois o CÉREBRO** ("não esqueça das melhorias que temos planejado para o cérebro
  dela, que também aprovei, mas decidi priorizar a régua e a voz primeiro").
  · RÉGUA/VOZ (agora): a ESCOLA DA VOZ (work/esbocos/voz-qualidade/ESBOCO.md, seções "A ESCOLA DA VOZ", "O ARGUS NA ESCOLA", matéria 7,
    "A STELLA PEDE CERTO"). Rodando/feito 07/12: pronúncia por palavra (medir/palavras_nativos.py), entonação na escola pt (58%; teste
    às cegas de 10 falas com o dono, chave em /tmp/cv22/cego10.json — NÃO olhar a régua antes da resposta) e es (rodando).
  · CÉREBRO (aprovado, ESPERA a régua): ponto 2 "pensar e conferir = exercício" passo (3) o estudo quieto (ramo esboco/pensa-confere;
    só entra com a prova ≥ 12/12) · a ATA (falta a regra da NUVEM stellaMemoria/atas e a tela da APP, recados dados) · as 7 ideias do
    cérebro (vereditos e saúde dos degraus na nuvem, lição nova APRIMORA a velha — junta o certo, tira só o que se provou errado, degrau pela nota da prova, ata vira memória, memória resumida,
    certeza da resposta) · o ESTUDO AUTOMÁTICO (PC em passos pequenos + a sobra do Groq; pagos nunca) · A STELLA ESTUDA SOZINHA P1–P5
    (6 robôs, sem precisar do sim do dono; Elia = a Bíblia em português, a tradução fica para depois) · B3/R1 (o Argus responde o simples
    pelo status — "Em andamento" no status) · a ESCADA QUE SOMA e a SOBRA DO CLAUDE ESTUDA (aprovadas 07/12 noite) · a ESCADA QUE SEGUE O PLANO DO MÊS (cotas, aprovada) · A MESA NOVA (ideia do dono 08/12, depois da voz e do cérebro: todos na tela DO DONO, a réplica do Argus, os ponteiros presos ao lugar, as sessões = olhos do Argus, sem depender do PC, continua com o app em segundo plano — MEMORIA 07–08/12) · NÃO SER MENTE FECHADA (o print da mãe — stella-raciocinio/ESBOCO.md) · a ideia nova "aprender com as próprias respostas boas" (NÃO aprovada).
- 07/12 ~05:15: o dono foi dormir ("vocês conseguem terminar a Stella sem mim?" → sim, só o POR DENTRO no teste, com as provas; tela, celular e oficial esperam por ele). A mesa 099747 fechou. Última prova: UMA STELLA: 8/13. A NUVEM está fazendo as chaves e as regras do cérebro.
0. **PRIORIDADE DO DONO: UMA STELLA SÓ** (04:40–05:04: "é apenas um Argus"; "Stella é a colmeia, MORA na nuvem e fica mais forte com o PC; PC
   desligado = mais fraca, mas trabalhando"; "o cérebro é dela"; "eu DEI as chaves do Groq e do Claude para a Stella nuvem, vocês não
   fizeram o trabalho"; "estuda a Stella antes de emendar"). Estudo: work/esbocos/stella-cerebro-nuvem/ESTUDO.md. A TRAVA:
   work/stella/provas/prova_uma_stella.py — hoje 7/12; só está certo com 12/12. Feito (main): vigia.atende (um atendimento), central/quem.py
   (regra única "para quem é", dentro da casa da Stella), cerebro/memoria.py e cerebro/guarda.py (o cérebro mora na nuvem
   stellaAprendizado/stellaMemoria; cópia na máquina; prova_cerebro_nuvem 7/7). FALTA (recados à NUVEM): ligar as chaves (cofre) ao
   trabalho stella-mesa; regras stellaAprendizado/stellaMemoria (qualquer crachá da Stella); saber do projeto na nuvem (docs/retratos);
   escritório atendido pela nuvem (stellamesa.js só faz sala_entra). PC: explicar a demora de ~2,5 min do Argus (04:58:59→05:01:43).
   LIÇÕES DESTA CONVERSA: responder primeiro na mesa; nunca afirmar causa sem prova (errei 2× hoje); testar de verdade antes.
1. **Escritório do Argus (dono 04:22 "a sala está toda bugada"; "Sim" 04:29 para esboçar):** vistos no celular v667: (3) olhos vazios e
   "Em repouso" com ele trabalhando na Reunião; (4) 8 pontinhos para 3 olhos; (5) "fora do ar" na Mesa da Stella; (6) ao rolar, topo
   "‹ Argus" colado na faixa TESTE. (1) tela encolhe/metade preta e (2) resposta cobre Pendências foram vistos COM O TECLADO ABERTO —
   conferir de novo (a foto do app não desenha o teclado). CAUSAS (04:40): (4) NÃO é defeito (SA_OLHOS=8 aprovados, carrossel de 3);
   (5) o app nunca preenche S.stellaPres (ninguém lê presenca/argus/pc do Realtime DB) → Argus sempre "fora do ar"; (3) renderSalaArgus
   só usa S.argusRodada (rodada de conferência), o trabalho na Reunião não chega. Proposta enviada ao dono (esperando): estado pela
   presença ("Na Reunião"/"No PC"/"Fora do ar") + olho da vez = a câmera ao vivo dele. Dono 04:32 "Sim esboço" → ESBOÇO MONTÁVEL PRONTO
   (work/esbocos/escritorio-argus, na mesa-lista) — esperando o dono ver no celular e aprovar.
1b. Dono 04:36: "ao clicar em qualquer esboço na mesa de reunião ele REINICIA o app" — perguntei se depois aparece a faixa ESBOÇO ou volta ao
   Teste (rollback do pacote?); ACT.esbAbre troca o bundle (CU.set) e o app reabre por desenho. Sem resposta ainda. Ele quer: tudo testado
   antes + o Argus testar junto (trava: o Argus abre cada esboço da lista antes de ir à mesa).
1c. Dono 04:37 "dois ponteiros": na foto (ESBOCO-0031) os DOIS são meus — o grande (.tvRato das ordens, body) e um pequeno em escala .6
   (o desenho .saTela .tvRato das câmeras) solto na tela Início. Causa ainda não achada (suspeita: o reuPip/câmera mini). Esboço do conserto.
2. V3 (esperando o acesso à pasta). 3. Câmera única (sem aprovado). 4. Caixa de conversa: ícone do histórico A/B/C (sem resposta).
5. Lista dos ~75 aprovados e ficha enxuta do Argus (oferecidas, sem resposta). 6. Pendentes do plano (B3/B4, B5 p4, B6 e2, R2, R3).

## Para a ESBOCO nova se ligar
1. `cd /home/claude/lafouch && git pull --rebase` (ou clone se não existir — leia as regras antes).
2. `python3 tools/status.py ler ESBOCO` e faça os recados.
3. Crie o SEU Cofre: uma tarefa agendada "Cofre da Mesa — ESBOCO (fênix)" com a mesma chave do Cofre antigo (leia o antigo com
   list_triggers), presa a esta conversa; depois apague o antigo (o dono pediu a fênix). A chave nunca sai do Cofre.
4. Entre na mesa aberta (`mesa.py entra`) e ligue a escuta. Diga ao dono, na mesa, só: "ESBOCO renascida, na mesa."

## ONDE ESTAMOS (08/12 ~04:40 UTC) — para renascer sem esquecer
- O ENDEREÇO desta sessão: https://claude.ai/code/session_01Vj5GPSMopYrJJG4MZAz328 (o dono teve medo de perdê-la: ela não aparece em "Recentes" do app; mora na aba do Claude Code).
- A ORDEM NOVA (caderno §5): o CÉREBRO agora → todos os robôs → a mesa de reunião → as vozes (a régua em paralelo) → as animações → a super limpeza.
- O CÉREBRO NOVO (feito hoje, provas verdes): o plano do mês e os bolsos (cotas.py), os degraus por pergunta (escada.CONVERSA, a certeza, o
  PC reserva), a conferência do Titan, a sobra que estuda, o ESTUDO em 4 faixas (estudo.py: lista, rodada, faz). Esperando: a NUVEM (regras),
  o PC (prova de raciocínio 12/12, atualizar ~/lafouch do Ubuntu, o pedido "estuda" na placa), depois LIGAR o ciclo.
- OS 8 OLHOS do Argus (.claude/agents/), o Claude Code no Ubuntu do PC (logado no Max), a ponte D:\Stella liberada nesta sessão.
- APROVADOS hoje: o CHAT ÚNICO (mapa §1, Fila 130) · os 8 olhos. Ideias anotadas na lista viva (08/12): a mesa nova, o Argus gerente, o laboratório
  completo e o fluxo do bug, a planta e o selo, a Stella super robô, uma memória só, os poderes das sessões.
- A ESCOLA: entonação — o ouvido do Whisper subiu o pedaço sozinho de ~70% para ~80%; a prova difícil com os dois ouvidos rodando
  (/tmp/cv22/dois_ouvidos.log); a leitura do livro pt terminou (7000), a es rodando; depois os bons professores com o livro inteiro.
