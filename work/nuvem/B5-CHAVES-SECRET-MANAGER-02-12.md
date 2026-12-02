# B5 · As chaves das IAs no Secret Manager — comandos para o DONO (parte 2) · 02/12/2026 · FEITO pelo dono 02/12 13:18 (GROQ_KEY e ANTHROPIC_KEY, versão 1, em lafouch-2f6bd; 6 segredos no total)

Regra 22: a chave nunca passa pelo chat, nunca fica no projeto e nunca aparece na tela. Quem cola é o dono, no Cloud Shell
(o terminal do Google no navegador, já com o login dele). Projeto: **lafouch-2f6bd**, onde a Stella vai morar (aprovado 12:49).

## Os segredos
| Nome | O que é | Quem usa |
|---|---|---|
| `GROQ_KEY` | chave do Groq (o cérebro ativo, 1º da escada) | a Stella e os robôs na nuvem |
| `ANTHROPIC_KEY` | chave do Claude (Haiku → Sonnet → Opus, só quando muito necessário) | idem, com o teto de US$ 10/mês |

As funções leem a chave pelo nome, na hora de rodar (`defineSecret`); o Firebase dá a permissão sozinho ao publicar.

## Passo a passo (cada comando num bloco; colar no Cloud Shell)
1. Abrir o Cloud Shell já no projeto:
   ```
   https://shell.cloud.google.com/?project=lafouch-2f6bd
   ```
2. Conferir o projeto:
   ```
   gcloud config set project lafouch-2f6bd
   ```
3. Ver quais segredos já existem. Mostra só os nomes, nunca o conteúdo:
   ```
   gcloud secrets list --format="value(name)"
   ```
4. Groq: o comando pede a chave, e o que você colar **não aparece na tela** nem fica no histórico:
   ```
   read -rsp "Cole a chave do Groq e aperte Enter: " K && echo && printf %s "$K" | gcloud secrets create GROQ_KEY --replication-policy=automatic --data-file=- && unset K
   ```
5. Claude (Anthropic), do mesmo jeito:
   ```
   read -rsp "Cole a chave do Claude e aperte Enter: " K && echo && printf %s "$K" | gcloud secrets create ANTHROPIC_KEY --replication-policy=automatic --data-file=- && unset K
   ```
6. Conferir que entraram (só os nomes):
   ```
   gcloud secrets list --format="value(name)"
   ```
- Se o segredo já existir (trocar uma chave vencida), use `versions add` no lugar de `create`:
  `... | gcloud secrets versions add GROQ_KEY --data-file=-`. Depois a versão velha é destruída: só o dono, e só depois de a nova funcionar.

## Custo
Secret Manager, grátis por mês e por conta de cobrança: 6 versões ativas e 10 mil leituras. Cada versão a mais custa
US$ 0,06 por mês. A loja já usa alguns segredos (o passo 3 mostra quantos). Se passar de 6, o custo é de centavos por mês.
Fonte: https://cloud.google.com/secret-manager/pricing

## Depois (NUVEM, quando a Stella for implementada)
- As funções declaram `GROQ_KEY`/`ANTHROPIC_KEY`. Nenhuma chave vai para o app, o site, o PC ou o repositório.
- O livro de gastos e os avisos (80% do teto, chave vencendo) entram como entregas do Argus na Stella.
- Nada é publicado sem o PUBLICAR do dono.
