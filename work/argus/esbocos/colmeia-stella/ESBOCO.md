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

## Ordem e cuidados (dono 05/12 06:51–06:53)
- "A STELLA é especial, precisa ser feita com todos os cuidados, não pode ter erros, porque se vier com erros vai nos atrapalhar." Jeito de trabalhar só para ela: a prova escrita antes do código (o que é certo e o que nunca pode acontecer) · um conferidor de fora (sessão nova, juiz interno) · teste no PC de verdade, no laboratório (teste na nuvem não conta como prova) · uma parte por vez, com o ok do dono · backup antes de tocar dados (regra 8) · parar sempre num ponto seguro se os créditos acabarem, nunca pela metade e ligado.
- O dono DISCORDOU de uma "parte 0 só de segurança": "com a Stella podemos fechar esse vazamento, e é justamente o treinamento perfeito para ela". Ordem:
  1. Olhos e ouvidos do Argus na sala (índice ✔ 1a, vigia, pacote, tela em texto): só lê e escuta.
  2. O VAZAMENTO laboratório → produção (defeito de 05/12 06:46) é o PRIMEIRO CASO da Stella e a primeira aula do caderno: o Argus o REPRODUZ no mundo fixo dele (emulador + duas nuvens de mentira, "laboratório" e "produção"), sem tocar no celular do dono nem na base real; a Stella acha na memória como a sincronização foi feita; o Claude e o Opus da Stella acham a causa; o conserto passa pelo APP/NUVEM + juiz + travas; caso inteiro no caderno.
  3. As mãos do Argus na SALA (o celular do dono) só depois do conserto provado. Até lá: na sala ele olha, lê e escuta; os toques continuam com o Claude.
- O Argus JÁ TEM MÃOS no mundo fixo (aprovado 02/12, A1: rede só da cópia, resposta de fora invalida); elas continuam como estão. A trava é só para as mãos na sala ao vivo.

## O que não pode ser esquecido (dono 06:51 "não estamos esquecendo nenhum detalhe?")
1. Segurança antes das mãos na sala (acima).
2. O Claude só lê o pacote quando está acordado. Numa sessão ele fica numa espera longa que volta quando o dono escreve; a conversa sozinha, sem o Claude, só vem com o cérebro da Stella (parte 3).
3. PC desligado: o pedido da sala espera; o app mostra "Argus ausente"; o caminho de hoje (o Claude direto) continua.
4. Quem responde: o Argus só confirma ("recebido") e monta o pacote; uma sessão só responde.
5. A tela em texto pode ter preços e nomes de clientes: só passa pela nuvem de testes, pelo PC e pelo Claude; nunca vai para o projeto.
6. A sala vence (55 min): o vigia sai sozinho e entra de novo com o código novo.
7. A trava do Argus (regra 12e): o vigia ganha provas (escuta, recebido, pacote, saída).

## Pendências que seguem em paralelo (não esquecer)
- Voz: motor quente parte 1 no PC (Qwen fica na placa); falta medir duas frases seguidas (meta < 1 min no app).
- APP: tela Vozes não mostra a voz pronta se o dono sai e volta (ler da nuvem ao abrir); "PC desligado" com o PC ligado (a ponte deve escrever stellaMaquinas/pc); o "Deu erro" de 05/12 05:31 (o pedido nem chegou ao PC); view {id}; aba n → Resultados; saída da Mesa; o + redondo do Estúdio.
- Ideias registradas: vídeo curto no laboratório; robôs vistos ao vivo; acordar as sessões sozinho; troca RAM↔placa provada antes de voltar.

## Retrato do começo: a Stella hoje × o aprovado (estudo ao vivo na v653, 05/12 06:56–07:01; dono: "com isso estamos prontos")
Base de comparação: super patch 04/12 (esboco_voz_central.jpg, que vence o central-pc de 02/12) e a linha da Mesa no APP-MAPA.
- IGUAL: estrutura da Central (título, contagem, abas Pendências|Máquinas em dois blocos, Ferramentas da Stella › Vozes, fila dos robôs, Últimos estudos); tela Vozes (voltar, título, robôs, frase, Gerar).
- DIFERENTE: (1) Pendências: "Titan · 3 urgentes" com 1 bolinha vermelha e 3 amarelas; total "4 urgentes" com 1 vermelha — contagem × cor. (2) "Margem da loja em 2,0%": 2ª linha cortada ("…14 di"), fere a L4. (3) "Conferir o caixa" e "Caixa de hoje não bate" com a mesma frase (fechamento de 04/12), e a "de hoje" fala de ontem. (4) "Natal" (Semp) sem ›. (5) Linha da pendência: aprovado = 1 linha + hora à direita; hoje = 2 linhas + ›, sem hora. (6) Máquinas/Vozes: "sem notícia / procurando o PC…" (a ponte não escreve stellaMaquinas/pc). (7) Vozes: o último resultado e o Ensinar somem ao voltar à tela.
- MÃOS DO CLAUDE NA SALA (casos para a Stella): "aba n" abre a tela errada; "view inicio" = "tela não existe"; a barra de baixo e o "‹ voltar" ficam fora dos tocáveis; "toca" só acha pelo texto INTEIRO e exato (incluindo o "›"); com a conversa aberta, a tela cai pela metade e a leitura mistura conversa e tela.
- NÃO ESTUDADO ainda: a Mesa da Stella, o escritório de cada robô (Sala do Argus), o Início com a cruz na luz.
- Achado bom: a "coleta retrato" do laboratório JÁ devolve a tela em texto (peças com texto, posição, cor, letra). É a base pronta da "tela em texto" da parte 1b.
- MESA (v653 × central-pc/app esboco_mesa_conversa + "sem topo" 03/12): IGUAL: sem topo e sem barra, título + "Señor, Tu Eres La Luz, Amén", globo com a cruz, os seis na mesa com o número, vermelho no urgente (Titan, Lulinet), "fora do ar". DIFERENTE: FALTA a CAIXA DE CONVERSA "Fale com a Stella…" com microfone (aprovada 03/12 08:40); o globo bem maior e mais alto, com órbitas inclinadas diferentes; Argus aparece "fora do ar" (é a falta do sinal do PC).
- SALA DO ARGUS (v653 em repouso × salas-celular/esboco_sala_argus_final.png, aprovado 03/12 14:17): IGUAL: título com "‹ STELLA", barra azul, as três escolhas (Conferir o app / o site / Caminho app → site), a cena com o rosto e a etiqueta de estado, "OLHO n" + estado, a parede de olhos em carrossel com bolinhas, a faixa Pendências ⌄ | Mesa de trabalho › Ajustes. DIFERENTE: FALTA a conversa embaixo "Fale com o Argus…"; no lugar dos números (telas, toques, avisos, tempo) aparece "entre na nuvem em Ajustes para ver o Argus" em 2 linhas, confuso no laboratório; Pendências "1 coisa" × aprovado "2 · 1 urgente". Os olhos em repouso são só o ícone (sem tela). Não visto: a sala trabalhando (precisa de uma rodada do Argus).
- O DONO VAI REFORMULAR O ESCRITÓRIO DO ARGUS (05/12 07:02): este retrato é a base.

## Ver o Argus trabalhando AO VIVO e conversar com ele (dono 05/12 07:06)
"Esse escritório, como é um escritório e não o próprio Argus, fica pra depois. Minha ideia é eu ver o trabalho dele AO VIVO, na tela mesmo, e ver ele trabalhando e conversar com ele do jeito que a gente está fazendo."
- Já é o fundamento aprovado em 03/12 14:12: "o trabalho é a cena (ele ao vivo + a tela real do trabalho)". Agora é com a tela de VERDADE: cada olho do Argus (Android emulado, simulador) manda a tela em que está, ao vivo, para o celular do dono, e o mouse do Argus aparece tocando, como o mouse do Claude no laboratório.
- Conversa igual à sala: o dono escreve, o Argus responde ali (cérebro da Stella com a escada; o difícil sobe até o Opus ou chama o Claude).
- Cuidados: quadros pequenos e só enquanto o dono está olhando (a nuvem de testes tem limite grátis, regra 23); nada de dados reais nos olhos (o mundo fixo já garante).
- Ordem: usa o mesmo canal da parte 1 (sala + vigia). Vem depois da parte 1 e antes da reforma do escritório.

## Princípio: o PC é o potencializador, a nuvem é a reserva (dono 03/12 10:35 "pense no meu PC como um potenciador — eles ficam mais fortes"; reafirmado 05/12 07:09)
"Pense como um bidirecional: se meu PC está disponível, usa o PC (o potencializador); se não, usa a nuvem."
- Uma regra só, num lugar só, para TUDO o que a Stella faz: antes de cada trabalho ela olha se o PC está vivo (o sinal do plantão). Se está, o trabalho vai ao PC; se não, à nuvem. Quando o PC volta, o trabalho volta para ele sozinho.
- Ver o Argus ao vivo: PC ligado → vídeo direto PC → celular (Wi-Fi de casa ou ligação direta tipo videochamada; a nuvem só apresenta os dois). PC desligado → quadros pequenos pela nuvem, só enquanto o dono olha, dentro da cota grátis.
- Vale também para o cérebro (PC local → Groq/Haiku/... na nuvem), o Argus (A5 no PC → B reserva na nuvem do Google, já aprovado 02/12), o estudo (só no PC; sem PC, espera) e a voz (PC; sem PC, o pedido espera, como hoje).
- Na nuvem há limites e custo (cota grátis; retransmissor de vídeo em redes fechadas): acima da cota, só com o sim do dono (regra 23).
- Depende do sinal de vida do PC (hoje a ponte ainda não escreve stellaMaquinas/pc), então esse sinal é peça da parte 1.

## Anotado para não perder (05/12 07:02–07:13) — aprovado × só proposta
APROVADO / decidido pelo dono:
- "Vamos fazer a Stella" (06:47); opção B da parte 1b (06:50); o vazamento como primeiro caso (06:52); ver o Argus ao vivo + conversar com ele, escritório depois (07:06); PC potenciador × nuvem reserva (03/12, reafirmado 07:09).
PROPOSTAS DA ESBOCO, ESPERANDO O DONO (nada feito):
- P1. Vocabulário de navegação da sala (mãos do Argus/Claude): "volta", "aba" pelo NOME, "toca" por PARTE do nome; a sala deixa de reaproveitar as mãos do conferidor (que excluem a navegação de propósito). Mexe no app → esboço montável. Só depois do vazamento fechado.
- P2. Regra 2 do CLAUDE.md, para TODAS as sessões: antes de propor, buscar o assunto no índice da memória (`python3 work/argus/stella/indice.py busca "…"`). Origem: o Claude propôs como novo o "PC potenciador" que o dono já tinha decidido em 03/12.
- P3. O índice: a linha do APP-MAPA vem primeiro em qualquer busca sobre uma tela; esboço que o mapa não cita aparece marcado "não está no mapa: provavelmente superado"; o mais novo antes.
- P4. Cumprir a regra 7 de vez: levantar os esboços superados ainda em work/argus/esbocos (nenhuma linha do mapa aponta), mostrar a lista ao dono, backup (regra 8), MOVER para work/obsoletos (nada se apaga) e trava no Argus (esboço novo que substitui outro move o velho no mesmo passo). Dono 07:12: "guardar esses esboços velhos é justamente o que nos atrasa".
IDEIAS (sem esboço):
- I1. Ligar a sala sem colar código: o app avisa o PC (parte 1b) E as sessões; o dono liga a sala e todos entram. Hoje as outras sessões não entram porque dormem entre os pedidos.
- I2. Lição para a Stella e o Claude: antes de propor, procurar na memória o que o dono já decidiu.

## O caminho em 7 passos (dono 05/12 07:15–07:16: "não falta nada? se faltar, vamos anotando no caderninho")
1. Arrumar a casa (P4 esboços velhos fora, P3 índice com o mapa primeiro, P2 índice antes de propor) · 2. Sinal de vida do PC · 3. Olhos e ouvidos do Argus na sala (app avisa o PC, tela em texto, vigia, pacote) · 4. Primeiro caso: o vazamento (reproduzir no mundo fixo, causa, conserto, primeira aula) · 5. Mãos na sala (P1) · 6. Ver o Argus ao vivo e conversar · 7. Cérebro que aprende (escada, caderno, estudo com prova). Depois: escritório do Argus, outros robôs, placa nova. Cuidados em todos.
FALTAVA (anotado 07:16):
- F1. TETO DE GASTO MENSAL da escada (Groq/Haiku/Sonnet/Opus e retransmissor de vídeo): o dono ainda não definiu o valor (regra 23). Precisa estar definido antes do passo 7 (e do vídeo fora de casa no passo 6).
- F2. Os consertos do retrato de hoje: contagem × cor das urgentes, texto cortado, frases repetidas, Natal sem ›, formato da linha da pendência, Vozes que perde o resultado, e FALTAM as caixas "Fale com a Stella…" (Mesa) e "Fale com o Argus…" (sala), aprovadas. Entram junto do passo 3 (o que é sala/conversa) ou como itens da Fila para a APP.
- F3. A voz também é ferramenta da Stella: o teste do motor quente (2 frases seguidas, meta < 1 min) e o "PC desligado" falso seguem em paralelo (o sinal do passo 2 conserta o segundo).
- F4. As sessões entrarem sozinhas na sala (ideia I1) junto do passo 3: o mesmo aviso que vai ao PC vai às sessões.
- F5. Proteção da base REAL antes do passo 4: conferir que a cópia automática da produção existe e está boa (no laboratório aparece "Nenhuma cópia"), para o caso de outro apagão.
RESPOSTAS DO DONO (07:19):
- F1 → "Eu vou falando quanto temos de orçamento para o conserto, e faço uma recarga": sem teto mensal fixo; orçamento por conserto, dito pelo dono, com recarga pré-paga. A Stella pergunta o orçamento antes de subir a escada paga e para no limite dito.
- F2 → "São os exercícios perfeitos para o Argus": os consertos do retrato viram os primeiros EXERCÍCIOS (casos de treino) do Argus/Stella.
- F3 → explicação pedida (voz em paralelo).
- F4 → "fica pra depois" (as sessões entrarem sozinhas).
- F5 → "o Argus e você consertam": a proteção da base real é trabalho conjunto Argus + Claude.
- F3 → a VOZ fica para depois (dono 07:20: "é enfeite, não é o que precisamos agora").
