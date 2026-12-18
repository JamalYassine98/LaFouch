# ESBOÇO · A DÚVIDA DELA NÃO É MAIS JOGADA FORA (TRACO, 18/12/2026) — esperando o dono

Conserto por dentro: **nenhuma tela, botão ou texto do app muda.** Nada foi implementado.

## A ideia (do dono, 18/12)
A memória é EFICIÊNCIA — não gastar o motor caro no que é simples —, não uma prisão. O que prende o Argus é ela FORÇAR uma ficha.
Ela força porque a dúvida dela é jogada fora. Quem tem de responder a dúvida dela são as sessões que pensam; e a resposta volta para ela.

## HOJE — o caminho da dúvida existe e está desligado
O caminho inteiro foi feito em 14/12 e parou em 16/12, quando o Intelecto maior entrou no lugar do menor:

| Peça | Existe? | Como está |
|---|---|---|
| ela dizer "estou em dúvida" | NÃO, desde 16/12 | `intelecto/maior.gaveta` só lê o número e o "bate: sim/não"; `maior.hesitou()` devolve sempre "nada" ("por enquanto") |
| a certeza dela | existe e não é pedida | o servidor dá a força de cada pedaço escrito (`n_probs`), no mesmo pedido, sem tempo a mais (medido 18/12: 150 perguntas) |
| a conversa guardar a dúvida | sim | `aprende.hesitou` → o caso leva `hesitou` (`vigia.py`) — recebe sempre "nada" |
| a dúvida ir ao Estuda | sim | o item "é a X ou a Y?" (há 3.964 parados, de antes) |
| quem pensa responder a dúvida | sim | `estudo.faz_escolha`: o motor responde 3 vezes; só vale se as 3 concordam |
| a resposta voltar para ela | sim | `aprende.ensina_gaveta`: a frase vira mais um jeito da ficha certa e "parece mas não é" da outra |
| na dúvida, NÃO responder da memória | NÃO | `aprende._do_intelecto`: se ela diz "sim", a ficha responde, qualquer que seja a certeza |

As medidas de hoje (escola): quando nenhuma ficha serve ela força em 100 de 334; a certeza dela no número é 1,00 quando acerta e 0,22
quando força (o valor do meio, 150 perguntas); usada como régua, sem treino: 125 → 131 em 150.

## PROPOSTA — religar, não construir
1. **Ela diz a dúvida.** `maior.gaveta` pede a certeza junto com a resposta e devolve três resultados em vez de dois:
   esta ficha, com certeza · nenhuma · DÚVIDA (com as duas fichas entre as quais ficou — a escolhida e a segunda mais forte, que o servidor já dá).
2. **Na dúvida, a memória não responde: a frase sobe** para quem pensa (a escada), que responde ao dono. É o `None` que o caminho já entende.
3. **A dúvida vai ao Estuda** pelo caminho que já existe (`maior.hesitou` volta a devolver as duas fichas → o caso → o item "é a X ou a Y?").
4. **Quem pensa responde a dúvida e a resposta volta para ela** (`faz_escolha` → `ensina_gaveta`), como já está escrito.
   Na próxima vez, aquele jeito de dizer já é da ficha certa: ela não precisa mais subir.
5. **A régua da dúvida** (abaixo de que certeza é dúvida) mora num lugar só e é escolhida na escola; na incerteza, pende para SUBIR:
   subir à toa custa um pouco do plano; forçar custa o Argus preso.

## COMO FAZER (regra 12)
**Parte 1 — medir a régua na escola (nada na conversa).** Com as 1.000 perguntas da prova: pedir a certeza em todas (`escola/mede_dentro.py certeza`,
que já existe, com as 1.000 em vez de 150) e achar a régua: quantas forçadas viram dúvida, quantas certas viram dúvida à toa.
**Parte 2 — ela diz a dúvida.** `cerebro/intelecto/maior.py`: `usa()` passa a pedir a certeza; `gaveta` devolve a dúvida; `hesitou` devolve as
duas fichas (sai o "por enquanto None"). Um lugar só; o resto da conversa já lê daí.
**Parte 3 — na dúvida, sobe.** `memoria/aprende._do_intelecto`: dúvida = None (a frase segue para quem pensa). A trava no Argus: uma prova
com uma resposta de certeza baixa tem de subir, e uma de certeza alta tem de responder da memória.
**Parte 4 — as dúvidas respondidas.** Ligar a roda que já existe (`estudo.faz_escolha`) às dúvidas novas; decidir com o dono o que fazer
com as 3.964 paradas e quanto do plano o estudo pode gastar com isso (regra 23: sem gasto sem ele autorizar).

## O que NÃO muda
As telas · a memória e as fichas · o que ela responde quando tem certeza · o juiz e o B (ficam como reforço, para o que a régua não pegar).

## Não conferido
- A certeza foi medida em 150 perguntas, com a régua escolhida nelas mesmas (otimista). As 1.000 são a Parte 1.
- Não li `estudo.py` inteiro nem a tela do Estuda no app.
- O corpo da nuvem (PC desligado) não tem o maior: lá a memória continua pelas palavras; este esboço não muda isso.
- Nada disto foi testado: é esboço.
