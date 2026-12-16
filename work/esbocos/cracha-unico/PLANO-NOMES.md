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
