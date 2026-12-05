# Motor de voz quente (esboço ESBOCO, dono 04/12 02:23 "sim")

## Medido ao vivo (Buen dia, pedido voz1796361373240791146, horário do PC)
- 02:18:36 ponte pega o pedido
- 02:18:40 → 02:19:49 geração: ~70 s (Windows abre o python, carrega torch + Qwen Base, faz o clone da voz, grava 8 tomadas uma por vez)
- 02:19:49 → 02:21:04 régua: ~75 s (outro python, que carrega de novo Whisper, UTMOS e as medidas)
- 02:21:11 resposta na nuvem. **Total: 2,5 min. A maior parte é CARREGAR, não gerar.**

## Causa
Cada pedido abre dois programas novos (`plantao.faz_voz` → `porta.py` no venv do Windows), que carregam os modelos do zero e os jogam fora no fim. A voz do robô também é clonada de novo a cada pedido (`create_voice_clone_prompt`).

## Jeito natural (sem remendo)
1. **Um motor só, sempre ligado**: `setor_voz/motor.py`, um processo do venv-voz que o plantão liga uma vez e mantém vivo. Ele carrega o Qwen Base, o Whisper e o UTMOS **uma vez** e recebe os pedidos por uma pasta (`caixa/voz/motor/entra` → `sai`), no mesmo formato de hoje.
2. **A voz de cada robô fica guardada**: o clone (`voice_clone_prompt`) de cada robô é feito uma vez e reaproveitado. Muda só quando a voz do robô muda.
3. **8 tomadas de uma vez**: gerar as tomadas em lote na placa (uma chamada com 8 frases), em vez de 8 seguidas, **se** o Qwen aceitar lote. Medir primeiro; se não aceitar, ficam em sequência.
4. **`faz_voz` passa a entregar o pedido ao motor** e cai no caminho de hoje, sem perder o pedido, se o motor estiver desligado. O código que abre o python a cada pedido sai no mesmo passo, quando o motor estiver provado (regra 12d).
5. **Sinal de vida**: o motor escreve "pronto/ocupado" no estado do plantão, e a ponte manda isso para `stellaMaquinas/pc`. Isso também conserta o aviso errado de "PC desligado" no app.

## O que não muda
Nenhuma tela, a régua, o banco de erros e o resultado entregue ao app. É um conserto **por dentro** (regra 6b).

## Meta e trava (Argus)
- Meta: menos de 1 min do pedido à resposta, com o motor quente. O primeiro pedido depois de ligar o PC continua lento, porque ainda carrega os modelos.
- Prova: o mesmo pedido pelo motor e pelo caminho antigo dá a mesma escolha da régua (com semente fixa), e o tempo do segundo pedido fica abaixo de 60 s.

## Onde os modelos moram (dono 04/12 02:24–02:25: "pq não usam processador e memória RAM?" · PC com 64 GB de RAM)
- Parados: na **RAM**, já carregados (cerca de 8 GB dos 64).
- Durante o pedido: passam para a **placa** (1 a 2 s), geram e voltam para a RAM. A placa fica livre para o dono entre os pedidos.
- Um ponto só faz isso, `setor_voz/cache.py` (`modelo(nome, fabrica)`), e vale para o Qwen, o Whisper e o UTMOS.
- Dois venvs (Qwen e voz) → dois motores, um em cada venv, com o mesmo `motor.py`. O motor roda a `porta.py` de hoje dentro dele mesmo, sem programa novo por pedido.

## Partes
1. `cache.py` + `motor.py`, com o `faz_voz` entregando ao motor e caindo no caminho de hoje se o motor não responder. Prova: tempo do segundo pedido abaixo de 60 s.
2. A voz de cada robô guardada e as tomadas em lote (medir antes).
3. Sinal de vida → `stellaMaquinas/pc`. Sai o caminho velho quando o motor estiver provado.

## Quem manda no motor (conserto 05/12 13:08, dono: "vamos consertar esse problema do motor quente")
- **O defeito:** um motor ligado em 04/12 seguiu vivo depois da mudança da casa (05/12), rodando por um caminho que já não existia e segurando a RAM e as pastas do Qwen. O motor só conferia o próprio código quando chegava um pedido; o plantão aceitava qualquer motor "vivo"; um plantão religado deixava o motor do anterior solto.
- **A regra, num lugar só:** `ferramentas/voz/motor_codigo.py` dá a identidade do código da voz (impressão dos .py; vazio se a pasta sumiu). O motor e o plantão usam a mesma.
- **O motor** (`motor.py`): bate `{em, pid, codigo, so}` a cada 5 s e sai SOZINHO, mesmo parado, quando o código dele muda ou some, ou quando o plantão pede (`para`). Nunca no meio de um pedido; o pedido na fila fica para o motor novo.
- **O plantão** (`central/plantao.py`): só aceita o motor do código de hoje (`motor`); um de outro código é aposentado (`aposenta`: pede que saia, espera 15 s, senão o desliga). A cada volta de 5 min, `confere_motores` faz o mesmo sem esperar pedido de voz.
- **Trava:** `work/stella/provas/prova_motor.py` (10 casos, processos de verdade; o caso 7 é o defeito de 05/12 e falha no código antigo).
