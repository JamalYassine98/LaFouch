# RECARREGAR A BATERIA — toda sessão recarrega sozinha quando fica pesada (dono 07/12 00:59: "não apenas você, mas todas as sessões, assim elas recarregam sempre que necessário")
Por quê: cada resposta relê a conversa INTEIRA; depois de um dia, cada resposta custa muito (o gasto de tokens que o dono viu).
A sessão recarregada é a MESMA (o mesmo nome, a mesma chave da mesa, o mesmo papel) numa conversa nova e leve.

## Quando (dono 11/12 19:41: "a bateria nova — o que diz que o momento de recarregar chegou — e o Argus recarrega")
Quem diz a hora é a BATERIA (`work/stella/central/cabeca/bateria.py`, mostrada pelo `status.py comeco` e `fim`): OLHANDO PARA FRENTE (dono 12/12: "de essa
melhoria na bateria" — o que já foi gasto não volta, recarregando ou não): quando os passos que FALTAM × o que cada passo custa a mais aqui
passam do custo de recarregar, ou depois de mais de 1 h parada — ou quando o dono pedir "recarrega a bateria". Os passos que faltam = a média das tarefas
desta conversa; quando a sessão sabe que a próxima tarefa é maior, ela mesma diz: `python3 work/stella/central/cabeca/bateria.py --faltam N`. Nunca no meio de um passo:
termine o que está fazendo, publique, avise o dono numa linha ("a bateria mandou recarregar: <motivo>") e então renasça.
Onde a bateria não consegue medir (a sessão da nuvem sem o registro da conversa), ela diz isso e só a pausa fala.

## Como (cada sessão, sozinha)
0. **Guardar NA HORA, não no fim (dono 11/12 18:22):** cada fala do dono vai com as palavras exatas para o arquivo das falas do dia e
   para a memória dos planos (`work/stella/memoria/planos.py`: guarda) quando acontece — a Stella aprende e nada se perde. A
   interpretação do assunto (curta) entra como `interpretação` [espera] e só vira [vale] quando o dono confirma (11/12 19:15: "sou eu
   quem decide se essa interpretação esta correta"); o "como fazer" entra como o ENDEREÇO do esboço (`como-fazer`).
1. **O cartão:** o cartão NÃO é mais um resumo escrito à mão na hora do peso (a sessão de 11/12 errou por trabalhar a partir dele).
   `work/esbocos/BATERIA-<SESSÃO>.md` fica CURTO e fixo — quem você é e o papel; como o dono quer que se trabalhe; como usar a mesa (o
   código da mesa aberta NÃO vai: a nova entra pela chave). O feito e o ABERTO saem da memória: `python3 work/stella/memoria/planos.py
   cartao` (por assunto: a interpretação — confirmada ou "A CONFIRMAR" — e o endereço do como fazer) e `planos.py mapa` (o que falta).
   Antes de sair, confira que nada desta conversa ficou só nela (as falas, as decisões, o que o dono ainda não respondeu → planos, como
   `espera`). Nada de chave, senha ou código de mesa. Commit + push.
2. **A conversa nova:** crie uma tarefa agendada de UMA vez (create_trigger com run_once_at = daqui a 1–2 min; nome "Bateria — <SESSÃO>")
   cujo texto é:
   `Você é a sessão <SESSÃO> do LaFouch, numa conversa nova, de bateria recarregada. Leia o CLAUDE.md, work/esbocos/BATERIA-<SESSÃO>.md e rode `python3 work/stella/memoria/planos.py cartao` (leia o assunto do trabalho que continua; as palavras exatas: `planos.py falas "<assunto>"`) e `python3 work/stella/cerebro/fonte/ferramentas.py` (os olhos-ferramenta do Argus, num lugar só), faça os passos
   de "Para a <SESSÃO> nova se ligar" e continue de onde a anterior parou.`
3. **Avise na mesa:** "<SESSÃO>: recarregando a bateria — a nova chega em 2 minutos."
4. **A nova, ao começar:** git pull; `status.py ler <SESSÃO>`; cria o SEU "Cofre da Mesa — <SESSÃO>" com a mesma chave do Cofre antigo
   (lido com list_triggers; a chave nunca sai do Cofre) e apaga o Cofre antigo; entra na mesa aberta (`mesa.py entra`), liga a
   escuta e diz na mesa só "<SESSÃO> de bateria nova, na mesa." O endereço dela na Reunião ("Chamar ›") se atualiza no 1º commit.
5. **A antiga, ao ver a nova na mesa:** para a escuta e encerra (não responde mais nada).

## Para a <SESSÃO> nova se ligar (o mínimo que todo BATERIA-<SESSÃO>.md repete no fim)
`cd /home/claude/lafouch && git pull --rebase` → `python3 tools/status.py ler <SESSÃO>` → o Cofre novo (passo 4) → `mesa.py entra` +
`mesa.py escuta <SESSÃO> 1800` em segundo plano → "<SESSÃO> de bateria nova, na mesa."
