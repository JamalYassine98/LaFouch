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
