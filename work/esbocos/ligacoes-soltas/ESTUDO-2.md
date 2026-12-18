# O RESTO DO CÉREBRO — estudo 2 (TRACO 18/12, só leitura, nada mudado)

Pedido do dono: "você disse que estava pendente outras coisas. Quero que estude o cérebro dela."
O estudo 1 (ESTUDO.md) cobriu o caminho da frase: intelecto, memória, escada, Estuda. Este cobre as peças que faltavam.
**Como foi lido:** quatro ajudantes leram os arquivos por inteiro (o que cada um NÃO leu está no fim). **A TRACO ainda NÃO conferiu
estas linhas uma a uma** — antes de consertar qualquer item, conferir no código. Nada foi rodado; o PC e a nuvem de verdade não foram vistos.

## ESCOLA (escola/*.py, central/estuda.py, ciclo 'intelecto')
- **E1 · O Intelecto MAIOR não aprende com a conversa.** O único treino que roda sozinho (ciclo.py:110–136 → treina.py:719 estudo_curto)
  treina o MENOR (o e5, que só põe as candidatas na mesa). O Gemma, que decide, não é treinado por nada: das aulas da conversa só lhe chegam
  os 'nomes' (no catálogo e no texto da candidata, aprende.py:527); o 'nao_e' ("parece mas não é") só é lido pelo treino do menor (treina.py:53, 82).
- **E2 · As matérias (os livros) não têm treino nem gatilho.** 8 em escola/intelecto/base; na conversa só 'situacao' e 'montar-frase';
  'limites' só por maior.interpreta (sem chamador); portugues, espanhol, contexto, lingua-certa, lingua-real: nenhuma leitura na conversa.
- **E3 · "Só entra se não esqueceu"** (treina.py:616) compara a nota nas gavetas da COLHEITA (até 4.000 frases), não no catálogo que a conversa usa (suspeita B).
- **E4 · Pedido de estudo perdido:** ciclo.py:126–129 devolve None se já há estudo, e :177 marca o motivo como visto; só volta com mais 30 aulas.
- **E5 · Treino barrado/entregue fica em teste-<data> no PC e ninguém lê** (~1,1 GB cada, suspeita D); registro.jsonl sem leitor.
- **E6 · Nomes em formatos diferentes** (treina.py:692 × :28/:201; micro.py:36, lado.py:27): a régua da dúvida pode estar sendo gravada sem sentido (suspeita A: precisa rodar no PC).
- E7 · placar 'voz' sem leitor; placar 'prova' só escrito à mão; o exercício do bug não ensina nada (exercicio.py:129–145).
- E8 · Três treinos do menor com a mesma trava escrita três vezes (treina :221, :504, :564); só o último tem gatilho.
- E9 · LoRA ainda vivo: plantao.py:498–527, maior.py:81/107/113/127, mede_dentro.py:91 (a parte 2 de tirar-o-lora).

## FONTE e MÃOS (cerebro/fonte, cerebro/maos)
- **M1 · "Feito, senhor" com gesto que falhou** (pede_stella.py:207 só barra 4 começos; _maos devolve "o aparelho não abriu", "o gesto falhou"…).
- **M2 · O toque pela FERRAMENTA pula a trava "mãos só com ordem do dono"** (toque_pedido/mandou_mexer só roda no caminho do motor, vigia.py:325).
- **M3 · A ferramenta "maos" oferecida ao motor nunca funciona** (ferramentas.py:139 `if not quem: return ''`; pede_stella.py:335 sem quem).
- M4 · `quem` vindo no pedido quebra as outras ferramentas (ferramentas.py:229 → TypeError → "FALHOU").
- M5 · O gesto pela ferramenta não fica no caso (pede_stella.py:202 'acao': None).
- M6 · _maos usa só o mapa dos retratos (ferramentas.py:143), não o mapa vivo; não distingue "aparelho não respondeu" de "tela sem botões" (:146).
- M7 · Sem chamador: Maos.voltar/rola/digita/ler/foto; Maos.ir/onde só em prova. Dados sem leitor: Maos.passos, tocaveis, feito.
- M8 · Duplicados: sem_fonte × confere.tem_fonte; três limpadores de palavras; dois "achar a tela"; o "vai" escrito duas vezes (aparelho :139 × :265).

## VISÃO e OUVIDO
- V1 · Visão: um chamador só (aparelho.py:260, gesto ve_video, com a sala aberta); "travou" nunca é detectado ao vivo (visao.py:58 só com toques).
- O1 · Ouvido: não está no caminho da conversa; escuta a voz GERADA, não o dono (o microfone é do app).

## VOZ (desligada por ordem do dono: ponte_stella.py:421 VOZ_VERSAO = {})
- **Z1 · O Intelecto não julga a fala do chat** (geracao/fala.py:89 só confere letras e língua) e **o que o dono ensina sobre a voz não chega à
  fala do chat** (limites_humanos/aprendido só lidos em confere.py:127/141, que o estúdio não chama).
- Z2 · O "ruim" do chat nunca dá exemplo ruim (aprende.py:294 sem 'palavras'); a régua do português feita com medição de paraguaios (voz/aprende.py:19, 64).
- Z3 · Sílaba forte medida e não usada (dito.py:74 × :112); pior pedaço nunca reprova (confere.py:50 None).
- Z4 · Suspeita: o app não tem código para tocar a voz (grep stellaVozes em src/ e www/: nada).

## CENTRAL e o RESTO DA MEMÓRIA (ponte_stella, lugar, conversa, caderno, camadas, ata, planos, guarda, casa)
- **C1 · Dono × cliente não é decidido em lugar nenhum** (vigia.atende sem o argumento; casa.VE sem quem use). Cliente hoje nem entra por aqui (a regra só deixa o dono ou uma sessão criar pedido).
- **C2 · Mensagem juntada:** a anterior continua pensando e grava CASO de uma resposta que o dono nunca viu (ponte 570/656 × vigia.py:356) — e conta para o aprender com o uso.
- **C3 · Dois gravando o mesmo caderno: ganha o último, sem aviso** (guarda._TRAVA é de um processo só; aprende.py:33 lê e grava fora da trava; `acrescenta` só usada pelo placar). O reenvio do "por-mandar" manda a cópia local POR CIMA da nuvem (guarda.py:211–214, 248).
- C4 · Espera de motor grava o pedido duas vezes; na nuvem a conversa que espera motor nunca é respondida (usa o gcloud do Windows).
- C5 · A ata é escrita e nunca lida (ata.py:5 × grep src/: zero); as camadas "assunto/onde estamos" não têm código e os dia-*.md não saem do PC; planos.guarda/muda sem chamador.
- C6 · Pedidos que a ponte ignora calada: 12 ações aceitas pela regra ficam 'novo' para sempre (ponte 68 × firestore.teste.rules:110).
- C7 · Três regras parecidas para "quem foi chamado" (quem.py:15, trabalho.py:182, ponte 306).
- **C8 · Com o PC desligado quase nada do aprender roda:** na nuvem só o caso e a lista; sem livros, colheita, catálogo, resumo do dia, estudo do Intelecto e estudo da fila.
- Suspeita p: apagão do caderno (corpo sem cópia + leitura que falha → grava 1 linha → o próximo le() esvazia as outras páginas).

## O QUE OS AJUDANTES NÃO LERAM
escola: supergerar, lora, juiz, mede_dentro, ao_vivo (só cabeçalho); escola/voz. Voz: geracao/desenho·fonemas·melodia·prosodia·troca, verdade/*, intelecto/voz/estudo·medidas·ritmo (só funções).
Central: plantao.py, trabalho.py, functions/, o app (src/). Os dados do PC e da nuvem. Nenhuma prova foi rodada.
