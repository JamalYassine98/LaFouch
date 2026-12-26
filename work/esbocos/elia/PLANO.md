# O PLANO DA ELIA — do esboço aprovado até ela falar (25/12/2026; "pode implementar tudo" 14:53)

O desenho: `ESBOCO.md`. O caminho em fluxograma: o circuito, quadro ELIA (`work/esbocos/sessoes-potenciadas/quadros.py`). Nada aqui cria peça ao lado de outra: cada
parte entra no lugar que já existe.

## Onde está (26/12, 7h)
- **Feitas, no LaFouch Teste (v798):** 1 a fonte (`cerebro/fonte/biblia.py`: a Bíblia Livre e, em espanhol, a Reina-Valera de 1909) · 2 a trava · 5 as aulas da **Bíblia inteira** (66 livros, 2.156 aulas; cada um dos
  31.102 versículos está em uma aula, e só em uma) · 6 as quatro telas, divididas em 25/12 (`divisao/`) · 7 ela na conversa, só para o dono.
- **Na conversa** ela já usa todas: conta qualquer história, diz o que quer dizer uma palavra, e responde sem motor a 49 dúvidas (o sofrimento, o batismo, quem escreveu…). **No app** só estão as 55 de Romanos: as outras
  entram com a tela dos capítulos, que o dono vai desenhar junto (25/12 20:27: "mais simples, e menos poluído").
- **A resposta à pergunta da aula** ela mesma acolhe: o Intelecto compara com a da aula (certa, só um pedaço, outra), e ela mostra o que está escrito. Só a pergunta sem resposta certa ("que dom o senhor vê em si?") vai à cabeça.
- **3 · A ficha** já vale (`robos/elia/identidade/PERSONALIDADE-ELIA.md`): falta o dono ler e mudar o que quiser (a página "As aulas da Elia", no fim).
- **4 · As conversas:** `escola/intelecto/folha/2026-12-25b`, `-25c`, `-25e`, `-25f` e `-26a`: na memória do PC.
- **8 · A hora:** no app (v795) e na nuvem de teste desde 25/12 19h15, com a permissão que o dono deu. Falta ele ver o aviso chegar.
- **Faltam:** 9 a voz, com o sistema de voz de todos · 10 a prova junto, no celular dele · a tela dos capítulos.

## O que já está pronto
- O texto inteiro: `work/stella/robos/elia/biblia/livre.txt` (Bíblia Livre, 31.100 versículos com texto; a origem, o crédito e as correções de tecla, uma a uma, no LEIA.md dali).
- As 50 aulas da Stella sobre a Bíblia, na folha dela desde 25/12 05:37: Conhecer a Bíblia (28) e O mapa da Bíblia (22: os 1.189 capítulos).
- O esboço das telas, com a mudança montável (entra limpa na v793).
- Para o dono ler: a ficha dela (`PERSONALIDADE-ELIA.md`) e as aulas prontas (`../../stella/robos/elia/aulas/romanos.json`, com as fontes em `FONTES.md`), juntos na página "As aulas da Elia" (`pagina.py`).

## O que já estava decidido, e onde entra
| Decidido | Entra |
|---|---|
| 29/11 · é IA, só do dono, para conversar; o versículo do dia no texto exato; o lembrete na hora dele; ela lembra o caminho dele, só na conta dele | 2, 6, 7 e 8 |
| 29/11 · mulher; serena, acolhedora, inspira; voz feminina, calma e baixa; a cor é o ouro claro | 3, 6 e 9 |
| 29/11 · as cenas dela: lendo (feita) · levanta os olhos para o dono · oração de olhos fechados · sorriso sereno ao ler o versículo · vira a página | 6: entra a de ler; as quatro que faltam se fazem com ele |
| 07/12 · ela lê e ajuda a entender; ensina desde o começo; Bíblia de 66 livros, em português; onde as tradições leem diferente, avisa e não empurra nenhuma | 5, e a aula "Que carta é esta?" antes da primeira |
| 08/12 · as duas línguas: a Almeida (a Bíblia Livre é ela, atualizada) e a Reina-Valera | 1 |
| 11/12 · ela entra depois dos outros, do jeito dela | a página e a aula são só dela; a conversa é a de todos |
| 25/12 · professora, e não só leitora; primeiro o ouvido, depois a voz, depois a voz dela | o esboço, e a ordem da parte 9 |

## As peças: o que já existe e o que muda
| Para | Já existe | Muda |
|---|---|---|
| Conversar com ela | o atendimento único (`vigia.atende`), a leitura que diz quem responde (`aprende.pela_mesa`), o fio, a montagem pela ficha (`bibliotecaria.quem_responde`) | ela entra na lista de quem conversa (`casa.mesa`, `firestore.rules` dados.com, `chat-unico.js` já a tem) |
| O texto exato | as consultas que trazem peças à mesa do Intelecto (`fonte/ferramentas.py`, `bibliotecaria.sabe`) | uma consulta a mais: `biblia` |
| O versículo no balão | a marca `ARQUIVO{…}` que a ponte troca pelo arquivo (`ponte_stella.a_fala`) | a marca `VERSICULO{Romanos 13:10}`, trocada pelo texto; o balão já sabe mostrar (mudanca.patch) |
| Chamar para a aula | a chamada com o app fechado (`stellaEntrada` → `avisarChamada`, desde a v793) | marcar o próximo aviso na hora que ele escolheu |
| O que ela lembra dele | o caderno das conversas (`memoria/conversa.lembra`, `stellaMemoria/<robô>`: só a conta do dono e o PC dele leem) | nada |
| A voz | o banco de falas e o estúdio do PC | a voz dela (a última parte) |
| O PC desligado | a conversa que espera e responde depois (`fecha_pendentes`) | nada: a aula inteira mora no app e abre sem o PC |

## As partes, na ordem
**1 · A fonte da Bíblia** (por dentro). `cerebro/fonte/biblia.py`, uma função para cada pergunta: o texto de um endereço (aceita "Rm 3.31", "primeira Coríntios
treze"), o que vem antes e depois, procurar por palavras no texto, achar o capítulo pelo mapa. Lê o arquivo uma vez e fica na memória. Entra na lista única das
ferramentas, com o ensino dela (`ferramentas-ensino.json`). A Stella também ganha: ela já quis a Bíblia no tempo livre.
*Cuidado:* mexer nessa lista faz a Stella refazer a prova das ferramentas (hoje 203 de 226, esperando o sim do dono).

**2 · A trava do versículo** (por dentro). O Intelecto e a cabeça nunca escrevem versículo: escrevem o endereço, e o programa põe o texto. Endereço que não existe não sai.
Frase entre aspas que diz ser da Bíblia e não está no texto não sai. Prova: endereços inventados, trocados e certos.

**3 · A ficha dela** (com o dono): `robos/elia/identidade/PERSONALIDADE-ELIA.md`. É por ela que a Elia se guia em cada fala; ele risca e muda o que quiser.

**4 · As conversas dela.** Umas 40 situações, em português e espanhol, escritas pela ficha: abrir a aula, continuar de onde parou, "o que é graça?", "onde está isso?",
"as igrejas pensam igual?", um dia difícil, agradecer, "hoje não". Entram pela folha e pela prova, como as dos outros.

**5 · As aulas do dono.** `robos/elia/aulas/<livro>.json`, um livro por vez (a primeira semana já está em amostra). Cada aula: o trecho (de 5 a 12
versículos), as três partes, a palavra difícil, a pergunta, o que uma boa resposta tem, o versículo que liga e a ponte para a seguinte. O versículo do dia tem até umas
30 palavras: cabe na tela. Escreve o professor (o Claude, pelo plano da semana); antes de valer: o programa confere cada citação com o texto, e um segundo leitor, que não a
escreveu, confere o sentido e se há mais de um jeito de ler. Romanos inteiro dá umas 45 aulas.

**6 · O app** (as telas aprovadas). `src/familias/elia.js` + o bloco dela no CSS. O texto vai com o app, um arquivo por livro, feito do `livre.txt` na montagem (uma cópia só para
cuidar); abre sem internet depois da primeira vez. Onde ele está, a hora e o caderno ficam no estado do app, com o backup que já existe. Perdeu dias? Ela retoma, sem cobrar
e sem contar sequência. O retrato lendo já existe como cena (`identidade/videos/parado.mp4`).

**7 · Ela nasce na conversa.** A lista de quem conversa deixa de ser "quem tem corpo" (`casa.CORPOS`, lida hoje por `casa.mesa`, `ponte_stella`, `conversa`, `aprende` e
`entrada`): ela conversa e não tem mãos. A nuvem passa a aceitar `com: 'elia'` e o trecho aberto (`dados.trecho`), para "não entendi" no meio da aula saber de qual versículo se
fala. Só com o carimbo do dono; para outra pessoa, ela não responde.

**8 · A hora.** Escolheu a hora, ou terminou a aula: o app deixa marcado UM aviso, o próximo (Cloud Tasks: o primeiro milhão por mês é grátis). Nada olha de tempo em tempo, e
funciona com o PC desligado. Entre 22h e 8h chega sem som, como hoje: se a hora dele for antes das 8, esse aviso toca.

**9 · A voz** (a ordem é do dono: as aulas do ouvido → o sistema de voz → a voz da Elia). Três vozes para ele ouvir às cegas, falando o mesmo versículo; escolhida uma, o PC grava
as aulas prontas antes, e na hora ninguém espera. E dá para ouvir um capítulo inteiro, como um audiolivro.

**10 · A prova, juntos, no celular dele** (regra 18b): uma aula inteira, uma dúvida no meio, um versículo inventado de propósito, o aviso na hora marcada, o PC desligado.

## O que depende de quem
- Só do "implementar": 1, 2, 5, 6, 8. · Do dono, junto: 3 e 10. · Depois da ficha: 4 e 7. · Depois do ouvido e da voz: 9.
- Gasto novo: nenhum. A conversa é do Intelecto do PC; o que ele não souber vai à cabeça, pelo plano; o aviso cabe no grátis.

## Os cuidados
- **O texto é sagrado:** nunca de memória, nunca "parecido", sempre com o endereço e o nome da tradução.
- **Onde as igrejas leem diferente**, ela diz que há mais de um jeito, conta os dois e não empurra nenhum (07/12).
- **Num dia difícil** ela ouve antes, um versículo só, sem prometer que passa logo. Doença é com médico; perigo é com gente, na hora. Ela não toma o lugar de pessoas.
- **O que o dono escreve é só dele:** fica na conta dele e no PC dele; nunca no projeto, que é público, nem nos exemplos das aulas da Stella.
- **Espanhol:** se ele falar em espanhol, ela responde em espanhol; o texto é a Reina-Valera de 1909, de domínio público (decisão de 08/12).

## O que só o dono decide (com a recomendação)
1. Por onde começar: **pelo trecho do esboço, Romanos 3** (recomendado), ou pelo começo de um evangelho.
2. A ficha: ler e mudar o que quiser.
3. A hora do aviso, e a permissão para a nuvem de teste marcá-lo (uma vez só).
4. A Stella estuda a Bíblia assim que acabar as aulas que já estavam na frente; se ele quiser antes, é Pausar e Continuar.
