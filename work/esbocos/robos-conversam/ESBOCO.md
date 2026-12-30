# Os robôs conversam na tela: cada um fala no seu balão

Dono 30/12 15:12: "não é mais fácil que os próprios robôs falem? Em vez de abrir um chat dentro do chat?"
Base: LaFouch Teste v819 (app/atualiza-ao-vivo, 64d2114c0). Só preparado: nada publicado.
O desenho anterior (balão recuado e dobra) saiu; está no histórico do ramo (365ebfb62) e os retratos em `anterior/`.

## Como fica
1. A Stella pergunta num balão normal dela: "Titan, …".
2. Enquanto o colega pensa, o "pensando…" de sempre, no nome dele.
3. O colega responde num balão normal dele.
4. A Stella volta a pensar e responde ao senhor num balão normal.
Colega que não responde: a Stella diz isso na fala dela. Sem colega: tudo igual a hoje.

## O que o app muda (`mudanca.patch`)
Sem CSS, sem função nova. Só `src/nucleo/chat-unico.js`, mais a trava em `tests/colegas.py` (ligada no `tests/run.py`):
- `passa()` (dentro de `chatOuveRobo`): quem já falou pode voltar a pensar (hoje a Stella some depois de perguntar e, com o app reaberto nesse ponto, a resposta final se perdia).
- A voz sozinha toca a primeira fala que traz `falas`: a resposta ao senhor, não a pergunta ao colega.

Depois de `git apply`: `node build.js`; na publicação, versão no `www/sw.js` e `docs/novidades.json`.

## O que a ponte precisa mandar (NÃO foi mudada)
Um campo por escrita, como já faz. `ja` e `resposta` = `{de, texto, mais:[{de, texto}]}`, sempre a lista inteira, em ordem (`de` pode repetir).

| Momento | `quem` | `ja` |
|---|---|---|
| Stella pensa | stella | — |
| Perguntou | titan | [Stella: "Titan, …"] |
| Titan respondeu | stella | [Stella, Titan] |
| Fim (`estado=feito`, em `resposta`) | — | [Stella, Titan, Stella] |

`falas` (a voz) só na resposta ao senhor. Segundo colega: repete o par.

Na lista (código do `origin/main`):
- `work/stella/central/ponte_stella.py`: `ouve()` (~671) avisar a cada fala pronta (`ja`) e trocar `quem` por `conta()` (~593), limpando `escrevendo`; `_fala_de` (808) e `_com_mais` (815) já montam a ordem; `a_fala()` (719) tem de ser a pergunta e a final a última de `mais`; `fecha_pendentes` (1219) não pode pôr a resposta final na frente.
- `work/stella/casa.py` (102, `CONVERSAM`): o Titan ainda não conversa. Hoje a troca só serve entre Stella e Argus.
- Ferramenta de perguntar ao colega (não existe): `cerebro/fonte/ferramentas.py` (`FERRAMENTAS`) e o laço de `cerebro/livre.py` (`responde`), sem repetir a pergunta na fala final.
- `firestore.rules`: nenhuma regra nova (`quem` e `ja` já aceitam regravar).

## Retratos
`retratos/`, Hoje × Proposta em 390×844 e 360×740, falas inventadas, pela sequência real dos campos.

| Caso | Diferença |
|---|---|
| 1 e 1b (um colega), 2 (dois), 3 (sem resposta) | 0 pixel: o app de hoje já mostra |
| 1a (a Stella volta a pensar) | Hoje some o "pensando" e parece que acabou; a Proposta mostra |
| 4 (sem colega) | 0 pixel |

Em 360×740 o caso 2 precisa rolar (57 px), igual nos dois.

## Provas e o que falta
- `tests/colegas.py` falha no código de hoje e passa com a mudança (rodada sozinha).
- `tests/run.py` inteiro não chega lá: para na linha 1354 (`[data-id=lotes]`), também no v819 sem a mudança.
- Não conferido: celular do dono, som de verdade, a troca vinda da nuvem, porta completa e selo.
- Fora deste esboço (defeito à parte, continua no app): no dia "Antes" aberto os balões ficam colados.
