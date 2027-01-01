# Publicar a nuvem pelo GitHub (item 22, aprovado pelo dono 20/11/2026 08:21)

**Para quê:** a sessão COFRE publica as funções e as regras sem o dono rodar o Cloud Shell a cada vez.

## Como é seguro (sem chave guardada)
- Não existe senha nem chave salva em lugar nenhum: o GitHub prova ao Google "sou o repositório JamalYassine98/LaFouch, ramo main" (OIDC / Workload Identity), e o Google só aceita essa prova para a conta `github-publica`.
- A conta `github-publica` só tem os papéis de publicar funções e regras (não lê os dados das clientes, não mexe em cobrança).
- O workflow `.github/workflows/publicar-nuvem.yml` só roda quando chamado, só no `main`, e **só depois de TODOS os testes da nuvem passarem**. Sem `--force`: se a publicação fosse apagar alguma função, ela para.
- Quem pode chamar: quem tem permissão de escrita no repositório (o dono e as sessões dele).

## Configuração (uma vez, pelo dono, no Cloud Shell)
```
cd ~/LaFouch && git pull && bash tools/configura-publicar-nuvem.sh
```
O script é seguro para rodar de novo; no fim ele escreve "PRONTO".

**Projeto de teste (Fase 3, 28/11):** o mesmo script com `teste` — cria também a conta `github-le` (só lê, para `tools/relatorios.py`),
os segredos de mentira (no teste nada sai para fora) e liga os serviços das funções. O número que ele mostra vai em `tools/teste-projeto.json`.
```
cd ~/LaFouch && git pull && bash tools/configura-publicar-nuvem.sh teste
```

## Como a COFRE publica depois
```
gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/publicar-nuvem.yml/dispatches -f ref=main -f inputs[o_que]=functions
```
(`o_que`: `functions`, `regras` ou `tudo`; `inputs[ramo]=<ramo>` só com onde=teste (a loja só publica o main); `inputs[onde]=teste` publica no lafouch-teste com `firebase.teste.json` — regras do Firestore e do Storage;
sem sonda e sem limpeza, que são só da loja). O Argus no PC roda sozinho só dois comandos deste robô, exatos e presos ao teste e ao main: o das regras (dono 14/12) e o das funções (dono 16/12 01:24) — `work/stella/central/cabeca/travas.py`, `PUBLICA_REGRAS_TESTE` e `PUBLICA_FUNCOES_TESTE`; a loja continua só com o dono. A COFRE acompanha a rodada e confere a nuvem depois, como antes.

## Desligar (se um dia quiser)
```
gcloud iam workload-identity-pools delete github --location=global --project lafouch-2f6bd
```
