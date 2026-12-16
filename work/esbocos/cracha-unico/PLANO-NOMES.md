# Plano: os nomes dos olhos por dentro (dono 15/12 22:42–22:44 "sim"; ordem das obras 23:34)

## A tabela (um lugar só: work/stella/casa.py OLHOS_NOMES; o resto passa a LER dela)
| de dentro, hoje | de dentro, novo | o que o dono vê |
|---|---|---|
| ESBOCO | TRACO | Traço |
| APP | OBRA | Obra |
| SITE | VITRINE | Vitrine |
| NUVEM | COFRE | Cofre |
| PC | OFICINA | Oficina |
| RETRATOS | RETRATOS | Retratos |
| IDEIAS | ARAUTO | Arauto |
| AJUDANTE | ATALHO | Atalho |
O nome de dentro é o de fora em maiúsculas e sem acento (identificador de arquivo, ramo e regra não leva "ç").
PC e NUVEM como LUGAR do Argus (onde ele roda: `onde: pc|nuvem`, `presenca/argus/pc`) NÃO mudam.

## O que está vivo (medido 15/12 23:36 — INVENTARIO-NOMES.md)
- main: 411 linhas em 96 arquivos (183 são provas da Stella; 63 código da Stella/Argus; 42 provas da nuvem; 18 regras; 15 ferramentas).
- app (ramo app/atualiza-ao-vivo): 9 linhas em 7 arquivos.
- A LISTA está escrita à mão em pelo menos: casa.py (2), tools/regras-teste.py (3), functions/sala.js, functions/mesa.js (DIGITAIS),
  firestore.rules — a OFICIAL — (2), o app, .claude/agents (7 fichas), CLAUDE.md, e as provas que a repetem.
- Pastas e arquivos com o nome: docs/status/recados/para-<NOME>, docs/status/sessoes/<NOME>.json, work/esbocos/FENIX-<NOME>.md,
  os ramos pc/<papel>/<id>, as tarefas agendadas "Cofre da Mesa — <NOME>" e "Fênix — <NOME>".
- Dados guardados no banco do Teste com o nome: os documentos dos olhos (um por olho), `chama` dos pedidos, `sessoes` das salas.

## Como (uma vez só, num ramo à parte; nada muda no main até a hora)
1. Ramo de backup `backup-2026-12-16-antes-nomes-dos-olhos` + a contagem de antes.
2. Num ramo `nomes-dos-olhos`: a lista passa a existir UMA vez (casa.py) e os outros lugares a leem ou são gerados dela
   (regras: o gerador; funções e app: um arquivo gerado, com trava de prova "igual à casa"). Depois troca-se a tabela.
3. Arquivos e pastas renomeados (git mv); as provas trocadas junto; reler até a contagem dar ZERO nome antigo no que está vivo.
4. As mesmas provas de antes passam depois (mesmo número).
5. A HORA DA TROCA (com as sessões paradas, avisadas por recado): entra no main; o PC publica as regras do Teste e o app; o DONO roda
   as funções do Teste; os dados do banco do Teste com nome antigo são passados para o novo (com cópia antes).
6. As regras OFICIAIS (firestore.rules) mudam no arquivo, mas só vão à loja com o "PUBLICAR" do dono.
7. Registros antigos (status, recados, fila, esboços, planos) ficam como estão; a tabela acima é a chave de leitura deles.
8. Teste no celular do dono: a mesa com um olho chamado pelo nome novo, eu como Claudinho, o status de cada sessão.

## Precisa do dono
- As outras sessões paradas na hora do passo 5 · uma rodada das funções do Teste · o teste da mesa · o "PUBLICAR" das regras oficiais quando quiser.

## Andamento (16/12) — nos ramos `nomes-dos-olhos` (main) e `app/nomes-dos-olhos` (app); nada mudou no que roda
- `troca_nomes.py` (nesta pasta): a troca inteira, REPETÍVEL — `conta` / `troca` no main; `conta-app` / `troca-app` no ramo do app.
  No main de 16/12: **646 nomes em 92 arquivos vivos → 0**; 8 arquivos renomeados (6 fichas dos olhos, 2 memórias de renascer);
  o estado vivo do status passado (37 coisas: o andamento de cada sessão, as pastas de recados, quem leu os recados para todas);
  as regras do teste geradas de novo. No app: **43 nomes em 12 arquivos → 0**.
- **Os nomes antigos saíram de vez** (dono 15/12 23:54: "prefiro que tire os nomes antigos"): sem tabela de apelidos na casa, no
  "quem" nem no chat do app — o nome de dentro é o que se vê, sem acento. A tabela antigo→novo fica só neste plano (registro).
- O que NÃO é olho e ficou (lido linha a linha, lista `NAO` do programa): o selo "SITE" do cliente, o aparelho "PC", o degrau "PC" da
  escada, a etiqueta de LUGAR "PC | Nuvem" (trabalho.py, maquinas.js), a trava que vigia os nomes antigos na fala do Argus; e duas
  provas presas a um app antigo (diagnóstico e cômodos: a base guardada do esboço reuniao-nova).
- Provas, antes × depois: nuvem 6 de 6 iguais · status 2 de 2 · Stella 26 de 26 iguais (a dos olhos com o app trocado: 34 ok e as
  MESMAS 4 falhas de antes — a prova ainda espera "APP · 2 de 5" onde o app de hoje já mostra "Obra").
- FEITO 16/12 00:20, já no main e no app (com os nomes de hoje, por dentro): A LISTA EXISTE UMA VEZ — a casa define (OLHOS_NOMES e o que
  nasce dela), o gerador escreve as regras do teste e functions/nomes.json (a porta da sala lê), a conferência trava também os dois pontos
  das regras da loja; no app (v732, provada no celular do dono pela sala) as cadeiras e a lista da porta nascem de SA_NOMES. Com isso a
  troca ficou menor: main 595 nomes em 89 arquivos → 0; app 32 em 12 → 0; provas iguais.
- OS DADOS DO BANCO DO TESTE (estudo pelas regras e pelo código, 16/12 00:30 — o banco em si não foi lido):
  · `stellaMaquinas.olhos` (o que cada olho faz no PC): o Argus regrava o mapa inteiro a cada mudança → nasce com os nomes novos sozinho.
  · `stellaPendencias.quem` (quem conserta o caso; o botão da tela do caso chama esse nome): o caso só era reentregue se a contagem
    mudasse → FEITO no main: `casos.ja` não conta como entregue o caso guardado com outro "quem" (`QUEM_CONSERTA`); depois da virada cada
    caso antigo é entregue de novo, uma vez, com o nome novo.
  · `stellaVideoPede/<OLHO>` e `stellaVideoResp/<OLHO>`: ofertas de vídeo passageiras; os documentos com nome antigo ficam órfãos (até 16,
    minúsculos, sem uso) — ninguém os apaga pelas regras; se o dono quiser, apaga-se pelo console.
  · salas (sessoes, ordens, respostas, mensagens, fotos): vivem com a sala — na virada o dono abre uma mesa nova.
  · pedidos (`chama`), memória e conversas: registro.
- FALTA: (2) [estudado acima; nada a migrar à mão além do que o próprio Argus refaz]; (3) as menções em texto corrido que são o OLHO (e não o app, o site, a nuvem ou
  o PC), lidas uma a uma; (4) fora do projeto: as tarefas agendadas e as pastas do PC (~/.stella/sessoes/<papel>);
  (5) no dia: rodar o programa sobre o main e o app do dia, subir a versão do app, publicar regras e app no Teste, a rodada do
  dono (funções), e o teste da mesa no celular.

## Texto corrido (16/12, madrugada) — lido menção por menção
- O programa ganhou o passo PROSA (a sessão citada em frase: "a APP implementa", "(NUVEM; dono 23:17)", "recado à SITE", "(PC 08/12)"). 132 menções lidas uma a uma; com elas a troca passa a **726 nomes em 121 arquivos → 0** (app: 34 em 12 → 0).
- **Ficam de propósito** (não são o olho): PC e nuvem como LUGAR ("a troca PC ↔ nuvem", "no PC", "na nuvem", `onde: pc|nuvem`, o degrau "PC→Groq→Claude" da escada, o rótulo "PC|Nuvem" das máquinas); variáveis chamadas NUVEM; "setor NUVEM" do Argus; "SITE e APP" como produtos; as palavras do dono entre aspas; documentos chamados ESBOCO.md; e os registros datados (docs/status antigos, memória, work/pc, work/estudo-c*, work/remendos, docs/FALTA-PARA-LANCAR, INVENTARIO-*, MOCHI-*).
- Acerto novo: a linha de ajuda do `tools/status.py` (dizia cada nome duas vezes) é reescrita inteira.
- Provas depois = antes: nuvem 6/6, status 2/2, as 28 da Stella tocadas iguais (prova_casos 15/15 por causa do caso novo do main; prova_olhos 34 ok + 4 falhas velhas, com o app trocado).
- **Falta para a troca:** fora do projeto (nomes das tarefas agendadas; pastas `~/.stella/sessoes/<papel>` no PC) e o dia da troca (as outras sessões paradas; rodar o programa no main e no app do dia; versão do app; PC publica regras e app no Teste; a rodada do dono das funções no teste; mesa nova; teste no celular dele).

## Fora do projeto (conferido 16/12 01:25)
- **Tarefas agendadas** (lista lida): só UMA leva nome antigo — "Cofre da Mesa — ESBOCO". Não se renomeia: ela sai no item 2 (crachá único), com o ok do dono. "Cofre da Mesa — CLAUDINHO" fica. Não há cofre de outra sessão nesta conta.
- **Pastas das sessões no PC** (`~/.stella/sessoes/<papel>`, `central/trabalho.py` `_pasta`): o código cria a pasta do papel a cada pedido (worktree novo), então as de nome novo (obra, traco, vitrine, cofre, oficina, atalho) nascem sozinhas no primeiro pedido depois da troca; a `argus` não muda. Sobram as de nome antigo (esboco, app, site, nuvem, pc, ajudante e as vagas -2, -3…) — NÃO conferidas no PC (a pasta fica fora do que alcanço); tirar no dia da troca, pela Oficina, com o ok do dono (é apagar no PC dele).
- **Ramos** `pc/<papel antigo>/<id>` no GitHub: são registro de trabalhos feitos; ficam.

## FEITO — 16/12 01:50
- Backups: ramos `backup-2026-12-16-antes-troca-nomes-main` e `-app`. Main: commit `fd6d2615b` (726 nomes, 121 arquivos, 8 renomeados, 37 coisas do status vivo). App: v733 (34 nomes).
- O Argus no PC publicou regras e funções do teste (o dono autorizou 01:24 o comando exato das funções: `central/trabalho.py` `PUBLICA_FUNCOES_TESTE`) e o app no Teste.
- No celular do dono (mesa 630546, v733): ordens de TRACO, OBRA e COFRE obedecidas; ESBOCO barrado pelas regras; SITE barrado na porta.
- Falta: pastas de nome antigo em `~/.stella/sessoes` no PC (apagar com o ok do dono); `firestore.rules` oficial só com o PUBLICAR; o Argus chamar um olho pelo nome novo a pedido do dono (só ele pode pedir).
- Achado à parte (não é dos nomes): desde a v731 o diagnóstico vem com uma linha de texto antes do pacote e o `tools/relatorios.py guarda_pacote` não consegue guardá-lo (a ordem funciona; o arquivo do relatório não é gravado).
