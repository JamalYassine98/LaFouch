# Os robôs conversam na tela: esboço montável

Dono 30/12 04:32: "Aprovado pode implementar". Base: LaFouch Teste v817 (ramo app/atualiza-ao-vivo, 6a12fb038).
Só preparado: nada publicado, o main e a nuvem não foram mexidos.

## O que muda
- Quando um robô pergunta a um colega, a conversa mostra a troca em dois balões menores e recuados, presos por uma linha fina: "Stella → Titan" e "Titan → Stella". Sem resposta ainda, o balão do colega mostra os três pontinhos.
- Enquanto quem perguntou ainda pensa, a troca fica aberta. Depois que ele responde ao dono, ela dobra numa linha "Stella perguntou ao Titan ⌄" (44 px), que abre no lugar. Com dois colegas: "Stella perguntou ao Titan e ao Semp".
- Conserto que veio junto (o mesmo lugar do código): no dia "Antes" aberto, os balões ficavam colados e a hora da fala do dono saía do balão. Agora têm 8 px e a hora fica dentro.

## De onde veio cada escolha
| Escolha | Fundamento |
|---|---|
| Balões menores, recuados, linha fina | a ideia aprovada (index.html desta pasta) |
| A mesma peça de balão e rosto do app (.cvL, .tvB, cvRostoHtml) | regras 13 e 15: nada de família nova |
| Os pontinhos | os mesmos do "pensando…" (CV_PTS) |
| Dobra com ⌄ | regra 16; é a mesma dobra dos dias de "Antes" (uma regra de CSS para as duas) |
| Recuo 16, vãos 8 | regra 14 |
| Letra 13, rosto 24 | tamanhos que a conversa já usa (13); rosto menor para a hierarquia |
| "ao" / "à" | o artigo que já está em RB_NOME |

## Como fazer
1. No ramo app/atualiza-ao-vivo: `git apply work/esbocos/robos-conversam/mudanca.patch`
2. `node build.js` (o patch não leva o www/app.js).
3. Versão no www/sw.js junto com docs/novidades.json.

Muda: src/nucleo/conversa.js (desenho), src/nucleo/chat-unico.js (dado), www/style.css (bloco da conversa).

## O formato que a ponte do PC precisa mandar (a ponte NÃO foi mudada)
Em cada fala (a resposta, cada item de `mais`, e o campo `ja`):

    "colegas": [ {"com": "titan", "pergunta": "…", "resposta": "…"} ]

- Quem pergunta é o `de` da própria fala. `com` = argus, titan, semp, elia, lulinet, laulinet ou stella. Até 6; pergunta até 500 letras, resposta até 1.000.
- Os colegas vão já na primeira vez que a fala sai (se saiu pelo `ja`, ela não é atualizada depois).
- Ao vivo (a troca acontecendo): campo novo do pedido, `colegas`, texto JSON com a mesma lista, sem `resposta` enquanto o colega pensa. A ponte esvazia o campo ("[]") antes de mandar a fala de quem perguntou.

O que falta fora do app para a troca aparecer:
- Na ponte (work/stella/central/ponte_stella.py): pôr `colegas` na fala (ela monta campo a campo); em andamento(), aceitar o campo `colegas` sem cortar em 200 letras.
- Na nuvem (firestore.rules, match /stellaPedidos): uma regra nova para o campo ao vivo `colegas`, no molde de `quem`/`ja`. Sem ela a troca ao vivo é recusada; a troca dobrada, que vai dentro da resposta, não precisa de regra.
- O `ja` grande demais é cortado sem aviso na ponte: a troca conta nesse tamanho.
- A ferramenta perguntar_ao_colega ainda não existe.

## Comparador: diferenças Hoje × Proposta
O comparador do projeto (work/s430/comparador) é do site; a comparação foi feita por código.

| Diferença | Motivo |
|---|---|
| Entram a pergunta e a resposta em balões recuados; a fala ao dono desce | é a troca pedida |
| Entra a linha "Stella perguntou ao Titan ⌄" | a dobra pedida |
| Dia "Antes" aberto: vão de 8 px e hora dentro do balão | o conserto acima |
| Conversa sem colegas, "Antes" fechado | 0 pixel de diferença |

Contra a ideia feita à mão (o dono decide): a linha diz "Stella perguntou ao Titan" (o pedido), não "A Stella consultou o Titan"; o ⌄ não gira e a dobra abre sem animação, como a dobra que o app já tem; o nome e o fundo dos balões pequenos são os do balão do app.

## Retratos
`retratos/`, em 390×844 e 360×740, falas inventadas: 1a e 1b (aberta), 2a e 2b (dobrada, fechada e tocada), 3a e 3b (dois colegas), 4 (três colegas), 5 e 5b (sem colegas). Os `6-correcao-*` são o antes e depois do conserto da dobra. retratos.py e prova_correcao.py são os programas que os tiraram.

Em 360×740, com dois colegas abertos, a fala final fica embaixo e precisa rolar.

## O que NÃO foi conferido
- O celular do dono (a prova é na mesa).
- A troca chegando ao vivo pela nuvem (a ponte e a ferramenta ainda não mandam nada).
- A animação e o teclado aberto.
- A conferência completa do Argus e o selo.

## Conferência de 30/12 (pedido argus-1230-142940-118)
- O patch aplica limpo no Teste v819 (app/atualiza-ao-vivo, 64d2114c0); os três arquivos são iguais aos da v817. No main não aplica: lá é o app oficial.
- Falta corrigir antes de implementar (lido no código, não rodado):
  1. Colega sem resposta numa fala já pronta fica com os três pontinhos para sempre: precisa de um texto ("não respondeu").
  2. Balão com vários pedidos: `delete b.colegas` apaga a troca de outro pedido que ainda corre, e um pedido sobrescreve o outro: guardar por pedido, como `b.passos[id]`.
- Riscos: o campo ao vivo não diz quem pergunta (pôr `de`); nada impede `com` igual a quem pergunta.
- Regras: `balaoCol` remonta o balão que `fala` já monta (regra 12c); a dobra da conversa usa um "⌄" próprio, fora da `.dbS`/`dobraSeta()` do app (regra 13, o dono decide); falta a prova-trava (12e).
- Regra 11: os casos 4 (três colegas) e 6 (correção) não têm Hoje × Proposta lado a lado.
- Visto nos retratos: em 360×740 com dois colegas abertos (3b) a fala final fica cortada até rolar.
- Celular: a conversa de hoje não saiu legível na foto do cômodo (a janela Conversas não sobe na foto). O "Hoje" não foi conferido nele.
