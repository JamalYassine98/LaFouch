# Colmeia Stella: o sistema que aprende (esboço ESBOCO, dono 05/12 05:36–06:39)

Desenho para o dono: artefato "Colmeia Stella: o sistema que aprende" (https://claude.ai/artifact/Ci3ZTSFxDEPFdkYpcig2v1).

## Quem é quem (dono 05/12 06:41: "não é terminar o 'Argus' e sim a 'Stella': é da Stella que 'nasce' o Argus")
- **A Stella é o sistema**: a central, com cérebro e escada, caderno, índice da memória, estudo diário e fila da placa. Tudo o que é comum mora nela.
- **Os robôs nascem dela**: cada um é a Stella com uma área e um ajuste próprio (um LoRA por robô). O **Argus** é o robô de telas, testes e consertos; é ele que trabalha na sala ao vivo.
- Construir a Stella primeiro = todo robô novo já nasce sabendo o que a colmeia sabe.

## Por quê (palavras do dono)
- "Tirar esse gargalo, com novas melhorias ao sistema ao vivo, é o primeiro passo antes de tudo" (carro híbrido: motor melhor + híbrido = gasta menos e roda mais rápido).
- "Eu tenho a solução perfeita para isso, o Argus": ele mexe e faz tudo e passa tudo em texto, de uma vez, para o Claude analisar.
- "Lembre-se, todas as IAs precisam aprender, a colmeia Stella é o sistema." Estudo todo dia, o dia todo, com os ensinamentos do dono, do Claude e do Opus do Argus.
- "Quanto antes terminarmos o Argus, antes ele começa a aprender de nós."

## O gargalo hoje (medido 04–05/12)
Na sala ao vivo, o Claude só vê o app quando roda uma checagem (20 s a 1 min cada; foto, leitura e resposta são passos separados). Entre duas respostas, ninguém escuta o dono.

## Peças (em ordem de construção)
1. **Conhecimento base, dia 1**: o Argus lê o que o Claude lê no começo de cada sessão: CLAUDE.md, MEMORIA-PROJETO (4.149 linhas), APP-MAPA, COMO-FUNCIONA, ATLAS, FALTA-APROVAR, STATUS, os provas/ do Argus e o banco de erros (cerca de 2,9 MB). Um **índice** busca o trecho certo e lê só ele. Atualiza sozinho a cada commit.
2. **Argus (nascido da Stella) na sala, as mãos e os olhos**: escuta a sala na hora (sem créditos), responde "recebido", lê a TELA EM TEXTO (foto só para conferir visual), junta o erro do app e o log do PC, executa um roteiro (tocar, digitar, esperar, medir, comparar com o retrato aprovado) e **para e chama** diante de algo fora do roteiro. Entrega ao Claude **um pacote só, em texto**.
3. **Cérebro da Stella com escada** (já aprovada em 02/12, A6): PC (local) → Groq → Haiku → Sonnet → Opus. O simples fica no PC (grátis); o difícil sobe. Nunca dá o selo (juiz interno, aprovado 01/12). Acima do teto, só com o sim do dono (regra 23).
4. **Caderno da Stella**, um só para todos os robôs: cada caso = situação → o que foi feito → por quê → resultado → ok/não do dono. As fontes são o dono, o Claude e o Opus do Argus, sem hierarquia (dono 05/12 05:45). Os erros e lições do Claude ("ERRO MEU… LIÇÃO") entram desde o dia 1, junto com os manuais de tarefa (conferir esboço, achar a causa, montar o patch, julgar uma voz), escritos aos poucos.
5. **Estudo diário**: de dia trabalha e anota; com a placa livre, pratica (refaz casos antigos sem ver a resposta e confere); de madrugada treina (QLoRA, um ajuste leve por robô); de manhã faz a prova (só troca se melhorar, e caso ensinado pelo dono nunca pode piorar). **Pedido do dono pausa o estudo na hora.**
6. **Placa de vídeo dividida** (4060 Ti 8 GB + 64 GB de RAM): a voz e o cérebro revezam. Quem espera fica na RAM; uma fila da placa decide a vez. A troca RAM↔placa precisa ser provada (falhou na voz em 04/12: 32 min na CPU).

## O que muda para o dono
- A resposta na sala chega em segundos (o Argus), e o Claude entra só para pensar.
- O Argus fica útil no dia 1 (o Opus no difícil, o local no simples) e mais autônomo semana a semana.
- Placa futura recomendada: RTX 5060 Ti 16 GB (Compras Paraguai 04/12: a partir de US$ 838). Ela tira o revezamento da placa e permite um cérebro maior.

## Limites honestos
- O cérebro local (7–8B em 8 GB) fica bom no repetitivo e conhecido. Inédito e complexo sobe na escada.
- Conhecimento (a memória) não é habilidade. Consertar sozinho vem dos casos, da prática e do treino.
- Nada publica sem as travas de hoje: Argus, selo, OK ESBOCO e as regras 20 e 21.

## Partes (cada uma com consulta ao dono, regra 3)
1. Índice da memória + Argus na sala (escuta, "recebido", tela em texto, pacote ao Claude). Mexe no app (tela em texto e erro do app na sala): esboço montável à parte para a APP.
2. Roteiros executados pelo Argus, com a parada na surpresa.
3. Cérebro local + escada ligada à sala.
4. Caderno + manuais + estudo diário + prova.
5. Os outros robôs da colmeia entram no mesmo caderno.

## Parte 1b: o Argus entra na sala sozinho (dono 05/12 06:50: "B, porque é o longo prazo")
A sala avisa o PC pelo MESMO caminho que a voz já usa (stellaPedidos → ponte da Stella), sem caminho novo:
- **APP**: ao ligar a sala, o app cria `stellaPedidos {para:'argus', acao:'sala_entra', dados:{codigo, vence}}`. Ordem nova `texto`: devolve a tela em texto (título, botões e textos visíveis, campos, erros) em vez da foto. Os erros do app (console/exceções) vão para a sala junto com a resposta da ordem. Precisa de esboço montável antes (ESBOCO faz).
- **NUVEM**: o crachá do robô `argus` pode chamar `salaEntra` com o código recebido e escrever mensagens `de:'argus'`; o código nunca é gravado fora da sala nem vai para o projeto.
- **ESBOCO (work/argus)**: a ponte aceita `sala_entra` e liga o **vigia** (thread do plantão): lê a sala de 1 em 1 s; a cada mensagem do dono responde "recebido" e monta o PACOTE (mensagem + tela em texto + erros do app + log do PC + trechos do índice da memória sobre o assunto); quem lê o pacote é a sessão do Claude, numa chamada só (`espera` que volta no segundo em que chega algo). O vigia sai sozinho quando a sala vence ou para.
- Enquanto o app não publica: nenhum caminho paralelo (nada de colar o código à mão no PC). O vigia é provado com um pedido `sala_entra` de teste no lafouch-teste.
