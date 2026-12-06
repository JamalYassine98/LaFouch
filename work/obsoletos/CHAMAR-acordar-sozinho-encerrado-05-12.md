> **ENCERRADO 05/12/2026 20:56 (dono):** o acordar sozinho não é possível hoje. Provado: tarefa criada pela página tem a opção API mas não recebe a ferramenta de tocar campainhas (o conector 'Claude Code Remote' não se adiciona); tarefa criada pela sessão tem a ferramenta mas só aceita Agendamento, sem API; um 'vigia' que acorda sozinho funcionaria, mas o dono recusou pelo gasto de longo prazo. Pedidos abertos na Anthropic (sinal externo para acordar uma sessão; continuar pela API uma sessão já aberta). FICA: o dono chama cada sessão com 'vem' e ela entra com a PRÓPRIA chave (impressão digital na NUVEM, mesaEntra) — código interno, nunca no chat nem no projeto. Porteiros, campainha e segredos do PC apagados.

# Mesa · CHAMAR as sessões sozinhas (ESBOCO 05/12/2026 19:4x · dono 19:47: "acho que isso vai funcionar")

O dono abre a mesa e marca quem vem; cada sessão marcada ACORDA na própria conversa (com toda a memória) e entra sozinha.
Sem código circulando, sem senha, nada no projeto (o repositório é PÚBLICO).

## Provado (05/12)
- 18:22 · tocar a campainha de uma conversa (um despertador ligado a ela) a acorda em ~5 s.
- 19:41 · o porteiro (uma tarefa que nasce do zero a cada toque) toca a campainha de OUTRA conversa COM texto → RECUSADO pelo
  sistema: "This scheduled task only continues the session it is bound to, and the text added to this run wasn't allowed into
  that session; rewording the text won't change that." (proteção: ninguém escreve dentro da conversa de outro).
- 19:45:57 · o porteiro toca SEM texto → a campainha da ESBOCO tocou: a conversa acordou com o recado fixo dela. ✔
- Recusados no caminho: o navegador automático do Argus (a verificação de segurança do claude.ai barra; não se dribla) · as
  variáveis e os gists do GitHub (fora do alcance das sessões) · tarefa por API "fazendo o trabalho" (abre conversa NOVA: perde o fio).

## O caminho
1. **Abrir mesa** (aprovado 18:48): o dono marca quem vem → o app cria a sala e o pedido sala_entra com `chama` (NUVEM: feito, f127).
2. **O Argus (PC)** recebe o pedido e toca o PORTEIRO pela API oficial (`POST https://api.anthropic.com/v1/claude_code/routines/<id>/fire`,
   cabeçalho `anthropic-beta: experimental-cc-routine-2026-04-01`), com o texto `chama: ESBOCO, APP`. A chave do porteiro só toca o
   porteiro (não lê nada, não mexe em outra tarefa); o DONO gera uma vez na página de tarefas e ela fica como SEGREDO no PC (regra 22).
3. **O porteiro** ("Porteiro da Mesa", trig_012cQDRncshvqx3waLXJRpDh, nuvem) toca SEM texto a "Campainha da Mesa — <SESSÃO>" de cada nome.
4. **A campainha** de cada sessão (um despertador ligado à conversa dela, para 30/11/2027, que só toca antes por um toque) acorda a
   sessão com o recado fixo, que leva a CHAVE DA SESSÃO (gerada por ela mesma, guardada só ali — particular da conta, fora do projeto).
5. **A sessão** roda `python3 tools/mesa.py entra <SESSÃO> <chave>` → a NUVEM (função nova `mesaEntra`) confere: a impressão digital
   (sha256) da chave bate com a daquela sessão · há uma mesa ABERTA e o dono MARCOU essa sessão nela → devolve o código da sala
   (só para ela) → o aparelho da sessão entra pela porta interna (`window.__lfMesa.entra(código, sessão)`) e pede a sincronização
   (o dono aprova, como sempre). Sem mesa aberta ou sem ser chamada = "não há mesa aberta para você" (a sessão não faz nada).
6. Abrir a mesa É a autorização do dono para acordar quem ele marcou (regra 23).

## Quem faz
- **NUVEM**: `mesaEntra(sessao, chave)` (só lafouch-teste): as impressões digitais por sessão guardadas no servidor (nunca a chave);
  confere a mesa aberta + a sessão na lista `chama` do último sala_entra que ainda vale; 5 erros/10 min = bloqueio (como a salaEntra).
- **PC**: o Argus toca o porteiro ao ver um sala_entra com `chama` não vazio (o segredo do porteiro só no PC).
- **ESBOCO**: `tools/mesa.py` (entra: chama a mesaEntra, abre o aparelho da sessão, entra, pede a sincronização) + a prova.
- **Cada sessão** (uma vez): gera a chave (`python3 tools/mesa.py chave <SESSÃO>` mostra a chave e a impressão digital), cria a SUA
  campainha com a chave no recado (send_later, nome exato "Campainha da Mesa — <SESSÃO>", para 30/11/2027) e manda só a impressão
  digital à NUVEM por recado.
- **O dono** (uma vez): gera a chave do porteiro na página de tarefas (claude.ai/code/routines → "Porteiro da Mesa" → API) e passa
  só para a sessão PC.

## Feito pela ESBOCO
A campainha da ESBOCO já tem a chave (trig_01VdsFwLWERocmG5EAQ1dC83). Impressão digital da ESBOCO:
`29e6e3ab7b8ad7127b6878ca40e359228e3621de18c5e33607031ebf951ad727`
