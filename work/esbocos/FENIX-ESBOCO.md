# CARTÃO DA SESSÃO ESBOCO — escrito em 11/12/2026 para a sessão seguinte (o dono abre a conversa; SEM agendamento)

O cartão antigo (longo) está em `work/obsoletos/FENIX-ESBOCO-ate-11-12.md` — só consulta. ESTE é curto de propósito.

## ANTES DE QUALQUER COISA — por que a sessão de 11/12 errou tanto (não repita)
Ela trabalhou A PARTIR DO RESUMO e não das palavras do dono. Resultado: implementou errado, teve de reverter, criou coisa nova ao lado do
que já existia (um "segundo ouvido" que foi excluído no mesmo dia) e afirmou coisas sem ler o código (disse que a entonação não estava na
régua — estava). O dono: "você cometeu MAIS erros do que a sessão anterior INTEIRA"; "você está lento demais".

## COMO O DONO QUER QUE SE TRABALHE (palavras dele, 11/12)
1. ESTUDAR PRIMEIRO, depois dizer o que entendeu com as próprias palavras citando as falas dele, e só mexer depois do "sim".
   "só estuda, ESTUDA TUDO, não deixa escapar nada" · "elabore suas correções primeiro, não faça nada".
2. "sempre tem que melhorar o que já existe e nunca fazer novo (a menos que seja algo realmente novo)". Antes de propor: procurar no
   código, nos esboços e no índice (`python3 work/stella/memoria/indice.py busca "assunto"`).
3. Nada repetido: "duas funções iguais que acabam gerando conflito entre elas, ou lixo".
4. Testes: "não faça NENHUM teste, os testes são feitos no app verdadeiro"; simulação só como conferência rápida (compilar, UMA prova
   do arquivo mexido). Nunca rodar as 68 provas em laço (8 min cada).
5. Respostas CURTAS, palavras simples, português; ele lê no celular. "Não me dê muitos detalhes." Uma pergunta por vez.
6. Dizer sempre o que foi visto rodando e o que NÃO foi. Não afirmar o que não leu.
7. Não renascer por conta própria (a "bateria" do status não manda); perguntar a ele.

## ONDE ESTÃO AS PALAVRAS DELE (valem mais que este cartão)
- `work/esbocos/PROPOSTAS-DO-DONO-07-a-10-12.md` — falas 0 a 690 (a sessão que "fez perfeito"). A escada nova: falas 603–682.
- `work/esbocos/PROPOSTAS-DO-DONO-11-12.md` — as 117 falas de 11/12, na ordem.
Ler as duas por inteiro ANTES de propor qualquer coisa.

## PARA SE LIGAR
- `CLAUDE.md` inteiro; `python3 tools/status.py ler ESBOCO` a cada pedido; `comeco` antes de mexer; `fim` ao terminar.
- A chave da mesa está só na tarefa agendada "Cofre da Mesa — ESBOCO" (nunca no projeto, no chat ou em arquivo). A do ElevenLabs não foi
  herdada: se precisar, pedir ao dono, com o teto que ele disser.
- O PC: a sessão de 11/12 só tinha `D:\Stella\central`, e só para LEITURA (por isso foi lenta: pedia tudo por `status.py pede-pc`).
  Pedir ao dono, logo no começo, a pasta `D:\Stella` com escrita. Pedidos ao PC = arquivos JSON em `D:\Stella\central\pedidos\`;
  respostas em `D:\Stella\central\resultados\`.
- Não existe sessão NUVEM hoje: o dono liberou a ESBOCO para a regra de teste do banco de falas ("eu te libero") — só isso.

## O QUE ESTÁ NO PROJETO (main) DESDE 11/12
| O quê | Estado |
|---|---|
| O modelo de pensar do PC (qwen3-vl) fora da escada de sempre | o dono testou no app: "respondendo corretamente" |
| O caminho da escada no registro de toda conversa (vigia) | em uso; mostrou o Groq pulado por "cota de hoje acabou" |
| O motor diz a língua da resposta (pede_stella → ponte) | só compilado; nunca visto rodando |
| Tirar uma fala errada do banco (ponte `banco_tira`, plantão `tira`, regra de TESTE da nuvem) | usado 1 vez: falas 9 e 12 tiradas |
| A regra única "a quem é a mensagem" (`central/quem.py`): espanhol, cumprimentos, Luna/Lana, `so_chamou` | só simulação; EM USO na conversa |
| A conta da língua na régua (`regua/sons.py` `lingua_das_feicoes`, `lingua_ouvida`) e a conferência da língua no estúdio (`geracao/fala.py`) | em uso no PC; nunca vista rodando; no espanhol de gente mediu 97,3% (abaixo dos 99% da trava) |
| `sons.na_placa` (o ouvir do original na placa) | NÃO ligado em lugar nenhum — ver abaixo |
| Créditos de API das sessões do PC até sábado 12/12 ~02:00 | `central/trabalho.py` CREDITO_ATE |
A parte 1 da "escada nova" foi implementada errado e REVERTIDA (commit de volta a 6a77d16bd); não há nada dela no main.
Backups de 11/12: ramos `backup-2026-12-11-antes-*` (correcao-escada-parte1, reversao-parte1, tirar-o-pc, excluir-segundo-ouvido).

## A DECISÃO DOS OUVIDOS (a última, vale esta)
UM OUVIDO SÓ: o original (`work/stella/ferramentas/voz/regua`), MELHORADO para também entender gente. Não existe "segundo ouvido".
- O que falta para entender gente (dono: "é só isso"): entender as palavras apesar do sotaque ("Sho creo va shover" = "Yo creo que va
  llover") e o SENTIMENTO da pessoa. "Ele já tem a lista dos sotaques."
- O medo dele, que é regra: não poluir o sotaque neutro. O alvo mora em `ferramentas/voz/verdade/` e no áudio-modelo de cada robô —
  ouvir gente NUNCA escreve ali.
- A régua do gerador "está pronta e não deve ser alterada ou poluída"; a voz está "quase perfeita, só falta terminar os estudos".
- A entonação (melodia, pergunta) e o sotaque (marcas, "sh") JÁ estão na régua/verdade. Ler `regua/confere.py` e `verdade/` antes de falar deles.
O desenho inteiro: `work/esbocos/voz-qualidade/ESBOCO.md`, seção "MELHORIA DO OUVIDO REAL" (reescrita em 11/12).

## PARADO NO MEIO — a primeira coisa a levar ao dono
O OUVIR DO ORIGINAL NA PLACA (ele pediu: "melhorar o completo para agir de forma mais rápida e eficiente"). Prova feita no PC
(`estudo-ouvir-placa-1`, as 27 falas do Argus): 8,18 s por fala no processador → 1,22 s na placa. Palavras 27/27 iguais; a hora de cada
palavra 27/27 igual; os SONS 26/27 — numa fala o processador ouviu um som a mais (em "cada") e noutra um som mudou 0,02 s.
NÃO está ligado. Perguntar ao dono se essa diferença é aceitável ANTES de ligar no estúdio.

## O QUE ELE JÁ APROVOU E NÃO FOI FEITO (não começar sem conversar com ele; a ordem é dele)
- O áudio do robô só toca quando a resposta inteira está pronta (hoje toca a 1ª frase e fica em silêncio). É do app (`src/nucleo/falas.js`).
- O microfone livre: chamar um robô e seguir falando com ele; chamar outro troca; chamar vários, todos escutam; só o nome = acordar.
- O app mandar o áudio de cada frase ao ouvido do PC (ele disse "Sim"); o áudio nunca é guardado.
- A voz também na Reunião: "o chat em teoria deveria ser um só, isso significa que é um defeito".
- Ver e excluir frases erradas pelo app (hoje só existe o mecanismo no PC).
- A Memória: "buen dia" dito várias vezes e nunca aprendido (ela só aprende com 3 respostas IDÊNTICAS); voltar à Memória quando os
  motores falham; sem cota + sem Groq + sem Memória → no app os robôs avisam, no site a Lulinet encaminha ao atendimento dele.
- A escada: a máquina que aprende a dar a pergunta ao motor certo, pelo MÉTODO DE ENSINO do ouvido — ele disse "Ainda não".
- O tempo: pensar + gerar voz + enviar demora demais (medido: voz 9–14 s por frase nova; 85–95 s com o motor frio).

## PONTAS SOLTAS (para dizer ao dono quando ele perguntar)
- O estudo da matéria C (quem fala) falhou no PC por erro de biblioteca (speechbrain × huggingface_hub: `use_auth_token`).
- No acervo espanhol há 6 frases em inglês contadas como erro da língua: tirar do gabarito? (só com a palavra dele).
- `work/esbocos/voz-qualidade/medir/ouvido_gente.py` repete a conta da língua quatro vezes e carrega o modelo por conta própria.
- O estúdio ficou um pouco mais lento com a conferência da língua (uma passada a mais no processador) — não medido.
- A faixa de estudo do PC ainda usa o modelo de pensar do PC? (pergunta sem resposta).
