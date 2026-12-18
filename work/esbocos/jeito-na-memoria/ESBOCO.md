# O jeito fica na memória — o Groq só alimenta (esboço da TRACO, 18/12)

Ideia do dono (18/12): a memória acerta e o Groq erra; então o Groq só ALIMENTA a memória, e o toque de personalidade fica
na memória e não passa pelo Groq. Não muda nenhuma tela (conserto por dentro).

## O que acontece hoje (lido no código e nos registros do PC, só leitura)
1. `aprende.pronta` acha a resposta certa. Se ela é COLHIDA de todos e o robô tem ficha de personalidade, volta como "crua" (`_crua`).
2. `vigia.no_jeito` manda a crua ao motor (a escada: quase sempre o Groq) com a ficha de personalidade inteira e pede "a mesma ideia no seu jeito".
3. `aprende.no_jeito` guarda o que voltou como lição do robô, `de: ficha`, estado `provada` — ninguém confere.
4. `_mapa_licoes` esconde a colhida original enquanto a reescrita valer.

No PC: 29 reescritas (28 valendo, 1 aposentada). As 29 originais continuam guardadas. Pelo menos 12 mudaram a ideia, a língua
ou inventaram ("Voy muy bien, señor. ¿Y usted?" → "Conferido. Podemos revisar el inventario y ajustar los precios, señor.";
"Cuéntelo, señor, lo escucho." → uma piada; "Às ordens." → "Entendido, senhor."; 4 trocaram português × espanhol).

## A raiz
A resposta já estava certa e passa por uma segunda mão que não precisa: o motor reescreve às cegas, a reescrita entra como
"provada" sem prova e esconde a original. O Intelecto, que já monta a fala com as respostas da ficha (16/12, `intelecto.monta`),
nunca vê as colhidas: elas são tiradas da mesa dele (`suas` deixa as cruas de fora).

## Onde o jeito já mora (o que confirma a ideia do dono)
- A aula de montar (`escola/intelecto/base/montar-frase`) não usa ficha de personalidade: o Intelecto monta SÓ com as palavras das peças.
  O jeito está nas próprias respostas guardadas.
- Medida nas 97.788 colhidas do PC: fichas "para dono" = 59.329 respostas, 44.031 já dizem "senhor/señor"; as 15.298 sem são neutras
  ("Bom dia. Pode começar quando quiser."). Fichas "para todos" = 12.326, 7.407 com "senhor"; as sem são neutras ("Aquí estoy. ¿Empezamos
  por lo más urgente?"). As 26.133 "para cliente" não chegam ao dono (`casa.ve`).
- NÃO medido: quantas respostas "para todos" têm palavra no feminino ou tom que não é do Argus; o espanhol.

## A proposta (uma mudança, um lugar)
1. A colhida deixa de ser "crua": é peça como as outras. Com o Intelecto ligado, ele monta a fala; sem ele, o sorteio de sempre.
2. Sai inteiro: `vigia.no_jeito` e a chamada dele, `aprende.no_jeito`, `aprende._crua`, o retorno `crua`/`texto_cru` da `pronta`,
   o `de_colhida` no `_mapa_licoes` e no `desaprende`, e a prova que os cobre. Nada novo entra no lugar.
3. O Groq continua ALIMENTANDO a memória só pelos caminhos que já existem e já conferem: aprender com o uso (3 respostas iguais +
   a trava do fato), a dúvida respondida por quem pensa (`escada.quem_ensina`) e o Estuda (3 concordam). Nenhum caminho novo.
4. Trava no Argus: nenhuma lição entra como `provada` sem prova escrita; e resposta colhida sai com as palavras dela.

## A limpeza (junto, com backup — regra 8)
As 29 lições `de: ficha` saem da memória (nuvem e cópia do PC); as originais voltam a valer sozinhas. A de "ensinar a programar"
(aposentada pela reclamação) fica como o dono decidir. Antes: ramo de backup + cópia de `licoes.jsonl`, contagem antes/depois.

## Para o dono decidir
A. Quando a memória NÃO sabe, o motor que pensa responde ao dono com a ficha de personalidade (`pede_stella._ficha`). Isso fica
   (alguém tem de falar quando a memória não sabe) ou a ideia "não passa pro Groq" vale aí também?
B. A lição de "ensinar a programar": volta só para clientes, ou fica aposentada?

## FEITO no código (TRACO 18/12, ordem do dono: "aplique as correções no código")
- Saíram `vigia.no_jeito`, `aprende.no_jeito`, `aprende._crua`, o retorno `crua`/`texto_cru` da `pronta` e o `de_colhida` do mapa: a colhida é
  peça como as outras (o Intelecto monta; sem ele, o sorteio). Backup: ramo `backup-2026-12-18-antes-ligacoes-soltas`.
- A reclamação desfaz a lição que o CASO guardou (`caso['licao']`, `aprende.desaprende(robo, caso)`), não a lembrança do programa.
- A limpeza das 29: `limpa_reescritas.py` (roda no PC, depois da cópia).
- A pergunta A (a personalidade no motor que pensa) continua do dono; a B saiu (dono: é o limite de antes; as regras ficam para depois).
