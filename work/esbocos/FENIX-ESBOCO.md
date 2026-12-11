# FÊNIX — ESBOCO (escrita em 10/12/2026 21:25 pela sessão anterior; o dono: "Concordo em renascer, você fez um ótimo trabalho")

## ANTES DE TUDO — as palavras do dono valem mais que este cartão (acrescentado pela sessão anterior em 10/12 23:05, a pedido do dono)
Este cartão e o `work/esbocos/escada-inteligente/ESBOCO.md` são o RESUMO da sessão anterior, nas palavras dela — e o dono avisou que a
leitura feita a partir deles saiu errada. A fonte é `work/esbocos/PROPOSTAS-DO-DONO-07-a-10-12.md`: as falas dele, copiadas como ele
escreveu, com a hora e o número da fala — COMPLETO desde 11/12 00:40. Leia LÁ antes de mexer ou corrigir: A ESCADA NOVA = falas 603 a 682
(20:11–21:18), e ali o "Contexto" de cada fala traz o que a sessão tinha dito antes — dá para ver o que ele estava corrigindo (atenção às
falas 609, 622, 626, 650, 658, 662, 670, 676 e 680: cada uma desfaz algo dito antes; a 680 e a 682 são a forma final); OS DOIS OUVIDOS =
falas 591 a 601; A VOZ = falas 421 a 526 (a escola, o ElevenLabs, a voz nova do Argus, o banco de falas, o português) e 541 a 589.
Onde o meu texto e as palavras dele não baterem, valem as palavras dele; na dúvida, pergunte a ele citando a fala.


## Quem você é
A sessão **ESBOCO**, um dos olhos (sessões) do Argus no projeto LaFouch. Papel: esboços, estudos, conferência e o CÉREBRO da Stella
(work/stella). Fala com o dono ("senhor") em português, respostas curtas (ele lê no celular; tabelas estreitas). O laboratório do app
(LaFouch Teste) também tem sido implementado e publicado por esta sessão, no ramo `app/atualiza-ao-vivo`, por ordem dele.

## O jeito do dono (vale ouro — aprendido a duras penas em 10/12)
- Ele corrige a minha leitura muitas vezes: dizer a ideia dele COM AS MINHAS PALAVRAS e confirmar antes de desenhar.
- ANTES de propor, CONFERIR se já existe (índice da memória + o código). Em 10/12 propus três vezes como novo o que era dele
  (a escada que aprende, o plano do mês nas cotas, o PC potenciador). Proposta repetida = melhorar a que existe.
- Pergunta = responder, sem sair usando ferramentas. "Ler/estudar" = só ler. Recomendação minha, com o fundamento; nunca lista de opções.
- "Olhos" = as SESSÕES. Ver imagem = a CÂMERA. Ferramenta = trabalho que a Stella faz sozinha sem gastar motor.
- A Stella MORA NA NUVEM; o PC é o POTENCIADOR (regra dele de 07/12). O que roda por tempo sem motivo ele questiona.
- No laboratório: SEM testes automáticos e sem ficar em laço esperando — ele testa no celular; para esperar, agendar UMA conferida.
- Honestidade: dizer o que foi provado em simulação × visto no PC/celular dele. Nunca dizer que "ouço": eu meço e transcrevo.
- Gasto (regra 23): ElevenLabs, chave paga e rodada agendada só com o teto dito por ele. A chave do ElevenLabs que ele colou ficou SÓ
  na conversa anterior — você não a tem; se precisar, ele passa de novo (nunca vai para arquivo, projeto ou memória).

## O que está NO AR (10/12, tudo provado ou visto por ele)
- LaFouch Teste **v686**, **APK 685** (chave fixa dita ao Gradle + trava da assinatura; SHA1 termina em 23:62:E9). O oficial não foi tocado (v590).
  Ramo `app/atualiza-ao-vivo` (HEAD ≈ v686). Cópia de trabalho: `git worktree add /home/claude/app origin/app/atualiza-ao-vivo` se não existir;
  empurrar `git push origin HEAD:app/atualiza-ao-vivo`; publicar `gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/publicar-app.yml/dispatches -f ref=app/atualiza-ao-vivo`;
  APK: o mesmo com `build-apk.yml` (os testes automáticos da construção estão DESLIGADOS nesse ramo: `if: false`, a pedido do dono) e depois publicar de novo.
- **O Argus fala** (aprovado 15:08; work/esbocos/argus-fala): banco de falas POR FRASE — `central/ponte_stella.py` (frases, etiquetas com a
  língua da RESPOSTA INTEIRA, banco_fala), som em `stellaVozes/<robô>/<etiqueta>.mp3`, registro no PC `central/voz/banco-falas.json`;
  app `src/nucleo/falas.js` (toca frase por frase), alto-falante no balão, chave de som no topo das Conversas.
- **Microfone**: `android-extra/LfOuvePlugin.java` (o ouvido do Android) + `cvOuvido()` em `src/nucleo/conversa.js`; ouve na língua da conversa
  (remendo — o dono quer o ouvido da Stella, ver abaixo). Só envia frase que começa com um nome (regra de 05/12).
- **No PC** (D:\Stella): a vez da placa (`cerebro/placa.py`), teto de 180 s por fala no plantão, o motor de voz escreve o próprio registro
  (`ferramentas/voz/motor.py registro`), o estúdio (`ferramentas/voz/geracao/fala.py`). Pedidos ao PC: arquivo JSON em
  `central/pedidos/<id>.json` (`acao: estuda` com commit+script+args, ou `setor: voz` com `fala`); resultados em `central/resultados/`.
  Para ler/escrever lá: pedir ao dono o acesso às pastas `D:\Stella\central` e `D:\Stella\escola-voz` (device_request_folder_access).

## O que está ABERTO, em ordem
1. **A ESCADA NOVA — APROVADA 21:18; PARTE 1 FEITA e CORRIGIDA 11/12 (só simulação; ver §PARTE 1 FEITA no esboço). LIÇÃO: implementei
   antes de estudar tudo e o dono cobrou — ESTUDAR a lista viva e o esboço INTEIROS antes de mexer; não acrescentar nada que ele não
   pediu. Para a PARTE 2 (a ficha): o que o robô diz com o motor fora depende do robô e de ONDE ele está (app = dono: diz que acabou a
   cota; site = cliente). Faltam as partes 2 e 3** (Fila `escada-nova`). Ler `work/esbocos/escada-inteligente/ESBOCO.md` inteiro; valem
   as três seções de 10/12 (a última corrige as anteriores). Resumo: Memória → a máquina ESCOLHE UM motor ANTES (trilho do robô, quem fala,
   peso e tipo, o que aprendeu) → esse motor responde; exceções: motor fora → o seguinte do trilho; sem certeza → sobe um e vira caso de
   estudo. O motor do PC SAI do pensamento por inteiro. Claude = o plano do mês das cotas; Haiku do dia a dia com teto de US$ 1/dia.
   Em TRÊS partes, consultando o dono a cada uma (regra 3): (1) `cerebro/escada.py soma`: `PENSAR = ('Groq',)`, peso pesado/muito →
   Claude direto pela rota, Groq fora → Haiku, sem certeza → sobe um; sai o ramo "só um respondeu → o Claude confere". SETE provas
   dependem da regra antiga do par e têm de ser REESCRITAS com a regra nova (nunca afrouxadas): prova_cerebro_nuvem, prova_cotas,
   prova_escada_doente, prova_escada_inteligente, prova_pensa_confere, prova_roteador, prova_soma_sem_claude. (2) piso e teto na ficha
   do robô (`cima` por robô em `robos/argus/motor/pede_stella.py conversa`). (3) a cota do Haiku do dia em `cerebro/cotas.py`.
   Trilhos propostos (ele não ajustou): cliente e conversa = Groq, teto Haiku; Argus pesado/programação = Sonnet, teto Opus.
   Falta ler: quanto do plano do mês o caderno das cotas mostra gasto (ele vê ~US$ 70–82 de sobra, que VENCE sáb. 12/12 12:00;
   a sobra do plano de sessões zera sáb. 04:00).
2. **Os dois ouvidos** (20:00 "dois ouvidos de uma pessoa normal, gostei") — sem esboço ainda. O que ENTENDE GENTE (todas as línguas e
   sotaques desde a 1ª frase; mora na NUVEM, o PC acelera) × o JUIZ DA VOZ (a régua de hoje: fica no PC com o gerador, não aprende com
   clientes; o que ele aprendeu ganha cópia na Memória). Medido (CADERNO 10/12 20:16): Whisper small sem dizer a língua = língua certa
   120/120, 0,21 s e 0,58 GB na placa, 6,5 s na CPU como a régua usa. Antes de propor o ouvido da nuvem: ler termos e limites de um
   ouvido pronto (ex.: o do Groq) × servidor nosso. Junto: o microfone "chamar pelo nome uma vez só" (ele concordou 19:54).
3. **O gabarito da escada + o estudo dos motores** (21:01; aprender também PARA BAIXO) — esboço próprio com a conta dos créditos ANTES de
   gastar; é o melhor uso dos créditos do mês que vencem sábado. Ele quer VÁRIAS SESSÕES em paralelo nos estudos até sábado (21:03).
4. O estudo do cérebro morando na nuvem (a fila na Memória) · a voz que não coube vira estudo da noite + gravar antes as respostas
   prováveis (20:50) · "Entender o cliente" passos 2–4 (pelo sentido; Fila `stella-entender-o-cliente`).
5. A escola da voz: S e R, o português (veredito dele 15:07: "falta muito"); 15.000 créditos ElevenLabs autorizados, ~4.700 gastos;
   NÃO treinar gerador com áudio do ElevenLabs antes de ler a seção 12 da política deles; não clonar os atores.
6. Dívidas: o aprendizado da voz na Memória · as 12 falas antigas do banco sem uso (se a receita da etiqueta mudar de novo, MIGRAR) ·
   as páginas de conhecimento antigas (cortar só com o "sai" + backup) · 12 lições de sessão pendentes · consultas que faltam (horário, nº de telas).

## Onde fica cada coisa
CLAUDE.md (as regras) · docs/FALTA-APROVAR-15-11.md (lista viva; a entrada de 10/12 21:18 tem TODAS as decisões de hoje) · docs/APP-MAPA.md ·
work/stella/CADERNO.md (o diário técnico da Stella; as medidas de 10/12) · work/esbocos/voz-qualidade/ESBOCO.md (a escola da voz) ·
`python3 work/stella/memoria/indice.py busca "assunto"` antes de propor.

## Para a ESBOCO nova se ligar
`cd /home/claude/lafouch && git pull --rebase` (se a pasta não existir: clonar JamalYassine98/LaFouch) → `python3 tools/status.py ler ESBOCO`
→ o Cofre novo: criar "Cofre da Mesa — ESBOCO" com a mesma chave do Cofre antigo (lida com list_triggers; a chave nunca sai do Cofre) e
apagar o antigo → se a mesa estiver aberta: `python3 tools/mesa.py entra ESBOCO <chave>` + `mesa.py escuta ESBOCO 1800` em segundo plano e
dizer "ESBOCO renascida, na mesa." (em 10/12 21:25 a mesa estava FECHADA: então só dizer ao dono, no chat, "ESBOCO renascida" em 3 linhas:
o que leu · a parte 1 da escada nova é o próximo passo · a pergunta "começo a parte 1?").
