# Os robôs conversam na tela: esboço montável

Dono 30/12 04:32: "Aprovado pode implementar". Base: LaFouch Teste v819 (app/atualiza-ao-vivo, 64d2114c0).
Só preparado: nada publicado, o main e a nuvem não foram mexidos. No main não aplica (lá é o app oficial).

## O que muda
- Quando um robô pergunta a um colega, a conversa mostra a troca em dois balões menores e recuados, presos por uma linha fina: "Stella → Titan" e "Titan → Stella". Sem resposta ainda, o balão do colega mostra os três pontinhos.
- Enquanto quem perguntou ainda pensa, a troca fica aberta. Depois que ele responde ao dono, ela dobra numa linha "Stella perguntou ao Titan ⌄" (44 px), que abre no lugar. Com dois colegas: "Stella perguntou ao Titan e ao Semp".
- Conserto que veio junto (o mesmo lugar do código): no dia "Antes" aberto, os balões ficavam colados e a hora da fala do dono saía do balão. Agora têm 8 px e a hora fica dentro.

### Os 6 consertos sobre a primeira versão
1. Fala pronta sem a resposta do colega diz "não respondeu" (antes: pontinhos para sempre).
2. A troca ao vivo é guardada por pedido: um não apaga nem sobrescreve o outro.
3. O campo ao vivo diz quem pergunta (`de`): a troca fica no balão dele, esteja na frente ou não.
4. Ninguém pergunta a si mesmo (ao vivo e na fala pronta).
5. Um balão só (`balao()`), para a fala ao dono e para a troca.
6. A dobra é a padrão do app (`.dbS` + `dobraSeta()`), para a troca e para os dias de "Antes".

Junto do 6: a lista tem 8 px de folga de cada lado (a ponta da seta saía cortada e a lista rolava 5 px para o lado) e o balão recuado termina na mesma borda direita dos grandes (passava 2 a 3 px). O conteúdo não sai do lugar.

## De onde veio cada escolha
| Escolha | Fundamento |
|---|---|
| Balões menores, recuados, linha fina | a ideia aprovada (index.html desta pasta) |
| A mesma peça de balão e rosto do app | regras 13 e 15: nada de família nova |
| Os pontinhos | os mesmos do "pensando…" (CV_PTS) |
| Dobra com a seta | regra 16 e regra 13: a dobra padrão do app |
| Recuo 16, vãos 8 | regra 14 |
| Letra 13, rosto 24 | tamanho que a conversa já usa (13); rosto menor para a hierarquia |
| "ao" / "à" | o artigo que já está em RB_NOME |

## Como fazer
1. No ramo app/atualiza-ao-vivo: `git apply work/esbocos/robos-conversam/mudanca.patch`
2. `node build.js` (o patch não leva o www/app.js).
3. Versão no www/sw.js junto com docs/novidades.json.

Muda: src/nucleo/conversa.js (desenho), src/nucleo/chat-unico.js (dado), www/style.css (bloco da conversa), tests/run.py e tests/conversa_colegas.py (a trava).

## O formato que a ponte do PC precisa mandar (a ponte NÃO foi mudada)
Na fala pronta (a resposta, cada item de `mais` e o campo `ja`):

    "colegas": [ {"com": "titan", "pergunta": "…", "resposta": "…"} ]

No campo ao vivo do pedido, `colegas` (texto com o JSON da lista), com `de` obrigatório e sem `resposta` enquanto o colega pensa:

    [ {"de": "stella", "com": "titan", "pergunta": "…"} ]

- Na fala pronta quem pergunta é o `de` da própria fala; `de` no item é dispensável e, se vier, tem de ser o mesmo.
- `com` = argus, titan, semp, elia, lulinet, laulinet ou stella, diferente de `de`. Até 6; pergunta até 500 letras, resposta até 1.000.
- Os colegas vão já na primeira vez que a fala sai (se saiu pelo `ja`, ela não é atualizada depois).
- A ponte esvazia o campo ao vivo ("[]", não apagar o campo) antes de mandar a fala de quem perguntou.

O que falta fora do app para a troca aparecer:
- Na ponte (work/stella/central/ponte_stella.py): pôr `colegas` na fala (ela monta campo a campo); em andamento(), aceitar o campo `colegas` sem cortar em 200 letras.
- Na nuvem (firestore.rules, match /stellaPedidos): uma regra nova para o campo ao vivo `colegas`, no molde de `quem`/`ja`. Sem ela a troca ao vivo é recusada; a troca dobrada, que vai dentro da resposta, não precisa de regra.
- O `ja` grande demais é cortado sem aviso na ponte: a troca conta nesse tamanho.
- A ferramenta perguntar_ao_colega ainda não existe.

## Comparador: diferenças Hoje × Proposta
O comparador do projeto (work/s430/comparador) é do site; a comparação foi feita por código (retratos.py).

| Diferença | Motivo |
|---|---|
| Entram a pergunta e a resposta em balões recuados; a fala ao dono desce | é a troca pedida |
| Entra a linha "Stella perguntou ao Titan" com a seta | a dobra pedida |
| Nos dias de "Antes", a seta passa a ser a padrão do app: maior, centrada na linha, e gira ao abrir (também em conversa sem colegas) | regra 13 |
| Dia "Antes" aberto: vão de 0 para 8 px, hora dentro do balão, a fala do dono à direita e o balão do robô na largura normal | o conserto acima |
| Conversa sem colegas, "Antes" fechado | só a seta |

Contra a ideia feita à mão (o dono decide): a linha diz "Stella perguntou ao Titan" (o pedido), não "A Stella consultou o Titan"; a dobra abre sem animação (a seta gira), como as dobras do app; o nome e o fundo dos balões pequenos são os do balão do app.

## Prova-trava (regra 12e)
tests/conversa_colegas.py, dentro do tests/run.py: 16/16. As 4 verificações de borda direita, rolagem lateral e seta inteira falharam antes do conserto (12/16: rolava 5 px, seta 4,5 px para fora, bordas 348 × 345,4).

## Retratos
`retratos/`, em 390×844 e 360×740, falas inventadas: 1a e 1b (aberta), 2a e 2b (dobrada, fechada e tocada), 3a e 3b (dois colegas), 4 (três colegas), 5 e 5b (sem colegas), 6 (o conserto do "Antes"), 7 (não respondeu). Todos Hoje × Proposta, tirados pelo retratos.py.

Em 360×740, com dois colegas abertos (3b e 7), a fala final fica embaixo e precisa rolar (59 e 62 px).

## O que NÃO foi conferido
- O celular do dono (a prova é na mesa); a conversa de hoje não saiu legível na foto do cômodo.
- A troca chegando ao vivo pela nuvem (a ponte e a ferramenta ainda não mandam nada).
- A animação e o teclado aberto.
- A conferência completa do Argus e o selo.

## Conferência de 30/12 (pedido argus-1230-142940-118): resolvida
Os apontamentos foram resolvidos: "não respondeu", troca por pedido, `de` no campo ao vivo, pergunta a si mesmo, balão único, dobra padrão, prova-trava e os casos 4 e 6 lado a lado.
Segue aberto: o que está fora do app (ponte, regra da nuvem, ferramenta), o celular do dono, e 3b/7 em 360×740 precisarem rolar.
