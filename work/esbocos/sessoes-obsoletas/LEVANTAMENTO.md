# LEVANTAMENTO (só leitura, 20/12) — o que ainda serve às sessões obsoletas
O dono: "Essas sessões estão todas obsoletas, só ficou o claudinho" · "Os olhos continuam valendo". Nada foi mexido. Nada sai sem o "sai" dele
e sem o ramo de cópia (regra 8).

No código, os OLHOS do Argus e as SESSÕES usam os mesmos nomes (`casa.OLHOS_NOMES`: TRACO/Traço, OBRA, VITRINE, COFRE, OFICINA, RETRATOS,
ARAUTO, ATALHO). O que continua: os olhos como FERRAMENTAS do Argus (o olho–PC: `central/trabalho.py`, `vigia.chama_olho`, as câmeras e as
cadeiras da Reunião). O que é das sessões de antes (as conversas separadas do Claude):

| # | O quê | Onde | Estado |
|---|---|---|---|
| 1 | CHAMAR UM OLHO PELO NOME no chat ("APP, …", "Esboço, …", "Obra e Vitrine, …", "Esboço, vem na minha tela") — o mesmo comando por palavra que saiu dos robôs | app: `chatPara` (a parte das sessões), `chatSessoes`, `chatSessaoPC`, `chatAcompanha`, `chatPedeTela`, `chatQuerTela`; PC: `trabalho.chamadas`, em `ponte_stella._conversa` o ramo "vários nomes" e o `olho_` | em uso só se o dono escrever o nome; o Argus já chama o olho certo sozinho (`chama`) |
| 2 | O STATUS por sessão: OBRA, VITRINE, COFRE, ESBOCO, OFICINA, RETRATOS, ARAUTO (os recados entre sessões, a Fila por papel, `pede-pc` por sessão) | `tools/status.py`, `docs/status/sessoes/*.json` | paradas desde 16/12; só a TRACO (o Claudinho) se mexe |
| 3 | A MESA das sessões: entrar com a chave, "Cofre da Mesa — <SESSÃO>", a Fênix por sessão | `tools/mesa.py`, `SESSOES_MESA` em `tools/status.py`, `work/esbocos/FENIX*.md` | só o Claudinho usa |
| 4 | AS REGRAS: papéis (S436 o app, S429 o site, COFRE a nuvem), "OK TRACO", a ordem por sessão | `CLAUDE.md` 1, 1b, 1d, 1e, 1f, 3c, 6, 18, 20b, 21 | do dono — eu não mexo |
| 5 | A porta da sala e as regras da nuvem que listam os nomes | `casa.SALA`, `firestore.rules` (`chama`), `functions/nomes.json` (gerado) | servem aos OLHOS na Reunião: ficam |

Proposta: começar pelo 1 (é a continuação do "sem comando por palavra": o dono fala com o Argus; o Argus escolhe o olho). Os itens 2–4 são
regras de trabalho do dono: ele decide.

## Item 1 — FEITO em 20/12 (dono: "Explique" → "Sim"), com cópia antes (`backup-2026-12-20-antes-tirar-olho-pelo-nome`, `backup-app-2026-12-20-antes-tirar-olho-pelo-nome`)
**Saiu do PC:** `trabalho.chamadas` (+ `_SEP`); em `ponte_stella._conversa`, a leitura dos nomes, o ramo dos vários nomes (22 linhas) e o `olho_`
(as mãos e o trabalho do olho chamado pelo nome); em `_pendente`/`fecha_pendentes`, os parâmetros `argus` e `ja` e a resposta por sessão
(`falas`). A prova desse comportamento foi para `work/obsoletos/prova_chat_pc-20-12-o-olho-pelo-nome.py`.
**Saiu do app (v756):** `chatSessaoPC`, `chatAcompanha`, `m.pc`/`m.aguarda`. Contagem do arquivo: 417 → 375 linhas (src/nucleo/chat-unico.js, v755 → v756).
**MUDOU do que eu tinha dito ao dono — ficaram 3 das 5 funções do app:** `chatSessoes`, `chatPedeTela` e `chatQuerTela` (e a parte dos nomes
em `chatPara`) servem à MESA: "<nome>, vem na minha tela" é a ÚNICA porta que abre a Reunião (é assim que o dono abre a mesa com o
Claudinho), e com a mesa aberta o nome manda a mensagem à sala (é assim que o Claudinho escuta: tools/mesa.py). Tirá-las fecharia a mesa.
**Não rodado:** só compilado e construído. O dono testa.

## Itens 2 e 3 — O QUE SAIRIA, EXATAMENTE (só leitura, 20/12; dono: "Concordo plenamente" com "simplificar para uma sessão só, sem apagar a Fila, o diário, a chave nem a Fênix") — esperando o "sai"
### Item 2 — `tools/status.py` (224 linhas)
| | O quê | Onde | Para onde iria |
|---|---|---|---|
| SAI | os RECADOS entre sessões: os comandos `recado` e `lido`, a parte "Recados para X" do `ler`, a barreira do `fim` ("BARRADO: recado não lido"), a lista deles no STATUS.md | `tools/status.py` | apagado do programa |
| SAI | os 75 recados parados: 38 para COFRE (o mais novo de HOJE, 20/12 — eu ainda escrevia para uma sessão que não existe), 14 OBRA, 11 ESBOCO, 6 OFICINA, 2 VITRINE, 1 ARAUTO, 1 RETRATOS, 1 SEMP, 1 "todas" | `docs/status/recados/` | `work/obsoletos/` (guardados, não apagados) |
| SAI | a TRAVA DE ARQUIVO entre sessões: o "PARE: já marcado por outra sessão" do `comeco` (`cruza`, `marcados`) | `tools/status.py` | apagado; o `comeco` fica só anotando o assunto de agora |
| SAI | as 7 fichas paradas desde 16/12: OBRA, VITRINE, COFRE, ESBOCO, OFICINA, RETRATOS, ARAUTO | `docs/status/sessoes/*.json` | `work/obsoletos/` |
| SAI | a lista `SESSOES_MESA` (5 nomes) em `enderecos` | `tools/status.py` | fica só o endereço do Claudinho (`docs/status/sessoes.json` já só tem ele) |
| FICA | `ler` (o que está sendo feito + a Fila) · `comeco`/`fim` (o diário, o STATUS.md montado) · `fila` (308 itens) · `pede-pc`/`pc`/`para-pc`/`nota-pc`/`notas` (o trabalho dos OLHOS no PC) · as travas de segurança (juntar com o main sem perder, os textos que só crescem) · a bateria da Fênix | | |
### Item 3 — a mesa das sessões
| | O quê | Onde |
|---|---|---|
| SAI | a memória viva de uma sessão que acabou: `FENIX-OFICINA.md` | `work/esbocos/` → `work/obsoletos/` |
| SAI | uma tarefa agendada morta: "Continuar PROPOSTAS-DO-DONO" (da ESBOCO, desligada desde 11/12, a sessão dela não existe mais) | a conta do dono — só ele manda apagar |
| FICA | `tools/mesa.py` e `central/sala.py` (entrar, escutar, falar) · o "Cofre da Mesa — CLAUDINHO" (a única chave que existe; não há cofre de outra sessão) · a Fênix (`FENIX.md`, `FENIX-TRACO.md`) | |
| A VER | em `central/sala.py`, o trecho que acorda AS OUTRAS sessões pelo Cofre delas (`dormindo`): com uma sessão só, não acorda ninguém — preciso ler com calma antes de propor | |
### Perguntas ao dono
- O nome da minha ficha no status é TRACO; na Mesa eu sou o CLAUDINHO. Fica um nome só? Qual?
- As regras do `CLAUDE.md` que falam de várias sessões (1, 1b, 1d, 3c e o "OK TRACO") são do dono: mudam junto, ou ficam?

## Itens 2, 3 e 4 — FEITOS em 20/12 (dono: "1. Você é o claudinho · 2. Mudam · Pode tirar"), com cópia antes (`backup-2026-12-20-antes-uma-sessao-so`)
**O status (`tools/status.py`, 224 → 191 linhas):** saíram os comandos `recado` e `lido`, a parte dos recados do `ler`, a barreira do `fim`, a
trava "já marcado por outra sessão" (`cruza`, `marcados`, `_caminho`) e a lista fixa `SESSOES_MESA`. O `ler` já não suja o projeto (não há mais
o commit "leu os recados"). A ficha `TRACO.json` virou `CLAUDINHO.json`.
**Guardado, não apagado — `work/obsoletos/status-das-sessoes-20-12/`:** as 7 fichas paradas e a pasta dos recados. Contagem: fichas 8 → 1 (+ 7
em obsoletos) · arquivos de recado 101 → 0 (+ 101 em obsoletos: os 75 recados e as marcas de lido) · Fila 308 → 308.
**As regras (`CLAUDE.md`, a cópia de antes em `work/obsoletos/CLAUDE-antigo-20-12.md`):** 1 (o status, uma sessão), 1b (quem faz: o Claudinho
esboça, implementa e publica no Teste), 1c/1d/1e (os nomes: CLAUDINHO), 1f (o pedido ao PC é a um OLHO), 3b, 3c, 6, 11, 20b, 21 (o "OK TRACO"
virou "a conferência das telas (1b)"). `docs/status/cabecalho.md` e `.claude/agents/obra.md` acompanham.
**A tarefa agendada morta** "Continuar PROPOSTAS-DO-DONO" foi apagada da conta do dono.
**NÃO feito, e por quê (mudou do que eu tinha listado):**
- `FENIX-OFICINA.md` e `FENIX-TRACO.md` FICAM onde estão: são a memória que os OLHOS Oficina e Traço do Argus leem ao trabalhar no PC
  (`central/trabalho.py`: "FENIX-<papel>.md") — e os olhos continuam valendo. A minha memória viva continua no `FENIX-TRACO.md` (o mesmo arquivo).
- O trecho de `central/sala.py` que acorda outras sessões (`dormindo`): não li ainda com calma; não mexi.
**Fica para o dono dizer:** quem dá a conferência das telas antes de publicar (era o "OK TRACO" de outra sessão): escrevi na regra 1b que ele
ainda vai dizer e que, até lá, vale o teste de verdade no celular dele.

## A conferência das telas JÁ EXISTE (dono 20/12, quando perguntei "quem confere agora?": "Já existe: o olho do Argus já faz isso e também existem FERRAMENTAS, que fazem essa conferência. E também EU estou olhando pela câmera. Analize isto")
Lido no código (só leitura): 
- `cerebro/maos/olho.py <OLHO> confere "<tela>"` → `aparelho.confere`: abre a tela no aparelho do olho, a câmera dele a segue, o comparador do
  selo (`robos/argus/motor/compara.py`: peça por peça — posição, tamanho, cor, letra, ícone) aponta cada diferença e o olho fica parado na 1ª.
- A ferramenta `confere_tela` da Fonte (`cerebro/fonte/ferramentas.py`): a mesma conferência, pedida pela conversa ("confere a tela de Ajustes").
- `confere_app` (a rápida · a inteligente · a completa, com o selo), `confere_site`, `confere_parte` (obrigatória para o que um olho devolve).
- 35 retratos aprovados das telas do app (`robos/argus/retratos/app/`).
A pergunta era ideia repetida minha: o "OK TRACO" era um recado de sessão sobre uma conferência que a máquina já faz. A regra 1b do CLAUDE.md
foi corrigida com as palavras do dono.
**Não conferido:** como o retrato aprovado de uma tela passa a ser o da PROPOSTA quando um esboço novo é aprovado (a conferência compara com o
retrato; se ele ainda for o de antes, apontaria a mudança aprovada como diferença). E a regra 20b diz "até o Argus ter a conferência
inteligente" — a ferramenta `confere_app` já lista "a inteligente": a regra pode estar atrasada (é do dono).

## As duas dúvidas, respondidas pelo dono (20/12)
- "O sistema já atualiza o meu esboço aprovado, e o anterior vai para obsoletos." → a conferência compara com o aprovado mais novo; nada a fazer.
- "A regra 20b já está obsoleta, o Argus já possui essa ferramenta." → a regra 20b SAIU do CLAUDE.md (a de antes está em
  work/obsoletos/CLAUDE-antigo-20-12.md) e a regra 21 passou a citar a conferência inteligente (`porta.py inteligente --pedido <item>`).
  CONSEQUÊNCIA: publicar o app no Teste volta a pedir a conferência do Argus e o selo (regra 21). As versões v746–v756 de 19–20/12 saíram
  sem ela, pela 20b que valia.
