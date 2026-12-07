# O PROJETO FÊNIX — toda sessão renasce sozinha quando fica pesada (dono 07/12 00:59: "não apenas você, mas todas as sessões, assim elas renascem sempre que necessário")
Por quê: cada resposta relê a conversa INTEIRA; depois de um dia, cada resposta custa muito (o gasto de tokens que o dono viu).
A fênix é a MESMA sessão (o mesmo nome, a mesma chave da mesa, o mesmo papel) numa conversa nova e leve.

## Quando
Quando a conversa ficar longa (muitas horas de trabalho, respostas lentas, o resumo automático já entrou) — ou quando o dono pedir
"fênix". Nunca no meio de um passo: termine o que está fazendo, publique, e então renasça.

## Como (cada sessão, sozinha)
1. **O renascer:** escreva `work/esbocos/FENIX-<SESSÃO>.md` (substitui o anterior) — quem você é e o papel; como usar a mesa
   (o código da mesa aberta NÃO vai: a nova entra pela chave); o que foi feito (com os commits); o que está ABERTO, em ordem, com o
   que o dono ainda não respondeu; onde fica cada coisa. Nada de chave, senha ou código de mesa. Commit + push.
2. **Nascer:** crie uma tarefa agendada de UMA vez (create_trigger com run_once_at = daqui a 1–2 min; nome "Fênix — <SESSÃO>")
   cujo texto é:
   `Você é a sessão <SESSÃO> do LaFouch, renascida (fênix). Leia work/esbocos/FENIX-<SESSÃO>.md inteiro e o CLAUDE.md, faça os passos
   de "Para a <SESSÃO> nova se ligar" e continue de onde a anterior parou.`
3. **Avise na mesa:** "<SESSÃO>: renascendo — a nova chega em 2 minutos."
4. **A nova, ao nascer:** git pull; `status.py ler <SESSÃO>`; cria o SEU "Cofre da Mesa — <SESSÃO>" com a mesma chave do Cofre antigo
   (lido com list_triggers; a chave nunca sai do Cofre) e apaga o Cofre antigo; entra na mesa aberta (`mesa.py entra`), liga a
   escuta e diz na mesa só "<SESSÃO> renascida, na mesa." O endereço dela na Reunião ("Chamar ›") se atualiza no 1º commit.
5. **A antiga, ao ver a nova na mesa:** para a escuta e encerra (não responde mais nada).

## Para a <SESSÃO> nova se ligar (o mínimo que todo FENIX-<SESSÃO>.md repete no fim)
`cd /home/claude/lafouch && git pull --rebase` → `python3 tools/status.py ler <SESSÃO>` → o Cofre novo (passo 4) → `mesa.py entra` +
`mesa.py escuta <SESSÃO> 1800` em segundo plano → "<SESSÃO> renascida, na mesa."
