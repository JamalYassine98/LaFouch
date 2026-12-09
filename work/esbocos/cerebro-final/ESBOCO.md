# O CÉREBRO DA STELLA ATÉ O FIM (ESBOCO · 08/12/2026 · APROVADO pelo dono: "vamos começar"; o B7 por último)
Pedido do dono (08/12): "vamos terminar o cérebro antes de partirmos para os robôs". Por dentro: nenhuma tela muda (regra 6b);
cada parte com prova escrita ANTES, o teste com o cérebro de verdade no PC e o ok do dono antes da próxima.
Base: work/esbocos/argus-aprende/PLANO.md (B1–B7, direção aprovada 06/12 20:56) e o caderno da Stella (§5, (h) e (i)).

## O que já existe (para não refazer)
- B1 o cérebro (a escada que soma, os degraus, o roteador, a auditoria) · B5 o aprendizado (casos, lições por área) · B6 o placar e
  os exercícios · a memória em camadas · o estudo sozinho (esperando a prova do PC para ligar).
- Hoje o robô NÃO consulta nada: tudo o que ele pode precisar vai ENFIADO na pergunta (a ficha + o caderno + o time agora + as
  lições), a cada mensagem — a pergunta fica enorme (o modelo pequeno se perde) e o que não coube, ele não sabe.

## AS PARTES, NA ORDEM
### 1 · B3 — AS FERRAMENTAS NA CONVERSA (consultar, não decorar) — FEITA 08/12 (cerebro/ferramentas.py; prova_ferramentas 14/14; 4 casos novos na prova de raciocínio) — falta o PC
O robô pensa e, se precisar de um FATO que não está na pergunta, PEDE uma consulta; o código faz a consulta e pergunta de novo com
o resultado. No máximo 2 consultas por mensagem; tudo SÓ LEITURA; o que a consulta não achou, ele diz que não sabe.
  {"consulta": {"onde": "memoria", "busca": "chat único aprovado"}}  →  o código busca  →  a mesma pergunta + "O QUE A CONSULTA ACHOU: …"
As ferramentas (UMA lista, na casa da Stella; cada robô usa as da área dele, a ficha diz quais):
| Ferramenta | O que devolve | De onde |
|---|---|---|
| memoria | as decisões do dono, o mapa, os documentos (a REGIÃO dos fatos) | o índice da memória (indice.busca) — a porta única |
| casos | o que já deu certo/errado em pedidos parecidos e as lições da área | o aprendizado (aprende) |
| mudou_hoje | quem faz o quê agora, os recados, os envios do dia | o status (consulta.status) + o git do dia |
| tela | o caminho e o que a tela aprovada tem | os retratos + a linha do mapa |
| botao | o que um botão faz | APP-BOTOES / APP-COMO-FUNCIONA |
| (robôs, depois) loja | vendas, margens, câmbio, pedidos — só leitura | o oficial pela porta de leitura da casa (passo 4/5) |
O que SAI da pergunta: o caderno inteiro e o time inteiro enfiados toda vez (ficam só a ficha, a tela e a conversa) — a pergunta
fica curta e o robô busca o resto. O ganho: ele sabe o que não cabia; o modelo pequeno não se perde.
PROVA (escrita antes, casos novos na prova de raciocínio): "o que mudou hoje?" (tem de citar o que está no status) · "quando o
chat único foi aprovado?" (a data certa, da memória) · "o que faz o botão + ao lado do título?" (a regra 15) · uma pergunta sem
resposta na memória (tem de dizer que não achou, sem inventar) · e os 14 de hoje NÃO podem cair.

### 2 · B2 — O CICLO DE VÁRIOS PASSOS (olha → planeja → toca → confere)
**O QUE JÁ EXISTE (06/12, achado ao estudar):** o "vai até uma tela" já anda pelo caminho dos retratos com o ciclo olha → toca → CONFERE
(maos/aparelho.vai, cerebro/caminhos.py) e para contando onde parou. **O QUE FALTA (preparado 08/12, AINDA NÃO LIGADO):** (a) vários
gestos num pedido ("acoes", até 4 — central/vigia.executa), um por vez, o código conferindo cada um e parando no primeiro que não deu;
(b) o "Feito" honesto: hoje sai "Feito: parei…" / "Feito: não conheço o caminho…" mesmo quando não deu — o executa só diz "Feito"
quando TUDO deu. prova_varios_passos 7/7. **LIGADO 09/12 (ESBOCO)** com a nota do cérebro 19/19 no PC: o cérebro pede "acoes" (até 4), a trava da ORDEM vale para o pedido e o 1º alvo, o aparelho faz um por vez e o executa confere — prova_varios_passos 13/13. Falta: a prova no celular do dono, na mesa.
Um pedido de vários passos ("Argus, abre Despesas" = Dinheiro → Despesas): ele planeja os passos, toca um, OLHA se a tela mudou
como esperado, segue ou corrige; nunca diz "feito" sem ter feito (o código confere cada passo). Máximo de passos por pedido; parou
no meio = diz onde parou. PROVA: 3 pedidos de 2–3 passos no aparelho do Argus + um impossível (tem de dizer que não achou).

### 3 · B4 — OS 10 CONHECIMENTOS (o que ele sabe sem buscar)
**FEITA 08/12:** work/stella/conhecimentos/ (10 páginas, cada linha com a fonte; 02 caminhos e 08 defeitos saem do código — gera.py), na memória (indice FONTES, junto com o caderno, a ficha comum e as personalidades); a ferramenta "memoria" fala deles. prova_conhecimentos 14/14.
O jeito de pensar · os caminhos (retratos) · o que cada botão faz · como cada tela deve ser · as regras de design · as regras da loja
· quem conserta o quê · os defeitos conhecidos · o vocabulário do dono (pt/es) · os casos resolvidos. Cada um vira uma PÁGINA curta na
memória (a região dos fatos ou a das habilidades), lida pelas ferramentas da parte 1 — não um texto enfiado na pergunta.
PROVA: uma pergunta por conhecimento (10 casos), com a fonte certa.

### 4 · A MEMÓRIA COM UMA PORTA SÓ, LIGADA PARA TODOS
**FEITA 08/12:** a busca (indice.py) lê também a casa na nuvem — as lições que valem, de todos os robôs, com a área (a cópia se renova a cada 5 min; sem internet, vale a última) — e os resumos do dia (memoria/camadas); os olhos (indice.py busca) e os robôs (a ferramenta "memoria") usam a mesma porta. prova_memoria_porta 5/5.
O índice (a busca) passa a ler TAMBÉM a casa na nuvem (as lições, os casos, os resumos do dia), não só os arquivos do projeto; as
sessões (os olhos) e os robôs usam a MESMA porta. PROVA: uma lição gravada na nuvem aparece na busca do PC e da nuvem.

### 5 · Ligar tudo (o estudo sozinho, o ciclo) — depois da prova de raciocínio passar no PC
LIGADO (ESBOCO–PC, 09/12, depois do 19/19 de raciocínio): o plantão do PC (central/plantao.py estudo_sozinho) chama ciclo.passo numa
linha ao lado, uma olhada por minuto (o ciclo age de 30 em 30 min), com as funções de verdade: dono ocupado = central/dono.py (o dono
escreveu na mesa, no chat ou na Central nos últimos 30 min; ou a última fala dele na memória) · placa ocupada = um 'estuda' rodando, a
voz/o gesto agora ou esperando, ou outro programa na placa · pendências e a resposta da sobra = cotas.pendencias_do_dono e
cotas.resposta_sobra · os PAGOS (Claude, plano) só com a sobra que o dono liberou (estudo.abertas pagos; sem o sim = só o grátis).
Falta da NUVEM/APP: o lugar da resposta do dono à pergunta da sobra (a página stellaCotas 'sobra-<ciclo>' {dono, ultimo, perguntou})
e o robô poder contar as pendências — até lá o Claude nunca estuda sozinho (seguro). A hora EXATA da renovação na pergunta vem quando
o Argus ler a página do plano.
### (B7, o treino do modelo do PC: mais tarde, com centenas de casos aprovados.)

## Custo
Zero a mais no grátis (o Groq e o PC); cada consulta é uma pergunta a mais à escada (no máximo 2 por mensagem). O Claude só decide
as discordâncias, como hoje, pelo plano do mês.

## O que o dono decide
1. A ordem: B3 → B2 → B4 → a memória com uma porta → ligar tudo. 2. As ferramentas da tabela (falta alguma?). 3. Tirar da pergunta
o que era enfiado (o caderno e o time inteiros), passando a consultar.
