# ESBOÇO · QUEM FALA E QUEM É O DONO, NUM LUGAR SÓ (TRACO, 18/12/2026) — esperando o dono

Conserto por dentro: **nenhuma tela, botão ou texto do app muda.** Nada foi implementado.

## As palavras do dono (18/12)
- "ele trata dono como cliente" · "EU sou o dono" · "O site é puros clientes. O app este é um app meu de dono."
- "Você mesmo disse a resposta, ele não tem como saber quem eu sou pq não existe ficha disso ainda"
- "já existe o 'quem é o dono', ele já me fala como senhor, mas quando eu pergunto coisas, ou para fazer coisas é como se esse quem é o dono se perdesse"
- "Desorganização basicamente" · "Concordo com as 4 propostas, mas antes disso ESTUDE a memória, para não criar coisa repetida."

## HOJE — onde o "quem é o dono" mora e onde se perde
Uma mensagem do dono passa por três passos. Só o terceiro sabe com quem fala.

| Passo | Quem faz | Recebe "quem fala"? | Como é hoje (lido no código) |
|---|---|---|---|
| 1 · ler a frase | o Intelecto maior (`cerebro/intelecto/maior.py`) | NÃO | a conversa chega a ela escrita `cliente: <a frase>` (fixo em `_entende` e `_monta`), e o livro da aula fala em "o cliente" |
| 2 · a memória responde | `memoria/aprende.pronta` | pela metade | a memória aceita "quem fala", mas quem a chama (`central/vigia.py`, o corpo do Argus) não diz — vale o padrão |
| 3 · o motor pensa | a escada (Groq, Claude) | SIM | recebe a base (`memoria/caderno/BASE.md`), com o bloco "Sempre: quem é quem": "O DONO: dono da LaFouch (óticas). Trate por senhor." |

O "senhor" que o dono ouve nos passos 1 e 2 está escrito dentro das respostas prontas: é tratamento decorado, não é ela sabendo com quem fala.
O que se sabe do dono é UMA linha. Nada na memória pergunta a ele sobre ele, nem anota o que aprende dele.

## PROPOSTA — um lugar, e os três passos leem dele
Dois saberes, cada um com um lugar só (os dois já existem; nenhum arquivo novo de saber):
- **QUEM ESTÁ FALANDO** = a porta por onde a mensagem entrou. Este app = o dono. O site = cliente. A réplica futura = funcionário.
  Nasce na nuvem (o pedido já traz `de`, e as regras do banco garantem que só a conta do dono o cria) e viaja com a mensagem até os três passos.
  A regra do que cada um recebe já está num lugar: `casa.ve` (feito hoje).
- **QUEM O DONO É** = o bloco "Sempre: quem é quem" da base (`memoria/caderno/BASE.md`). Ele cresce; é o único lugar onde isso se escreve.

| Passo | Proposta |
|---|---|
| 1 · ler a frase | a conversa chega a ela com quem fala de verdade (`dono: <a frase>`) e com a linha de quem ele é, tirada do bloco |
| 2 · a memória responde | quem chama passa quem fala (a porta), sem padrão; a pergunta sobre o dono ("quem eu sou?") é respondida com o que o bloco diz, pelo mecanismo que a memória já tem para respostas que mudam (a "resposta viva", `{…}` na resposta pronta) |
| 3 · o motor pensa | igual a hoje (já lê o bloco) |

## COMO FAZER (regra 12: lógica, um lugar só, apaga o que substitui, trava)
Em partes, cada uma com a palavra do dono antes da seguinte.

**Parte 1 — quem fala chega à memória (sem risco para a conversa).**
- `central/vigia.py` (o corpo do Argus) passa à memória quem fala, vindo do pedido (`de`), em `ap.pronta` e `ap.hesitou`; o mesmo em `robos/argus/motor/pede_stella.py` (`aprende.lida`).
- O padrão `quem='dono'` SAI das funções da memória e do catálogo (`aprende.pronta`, `_achados`, `lida`, `hesitou`, `segue`; `modelo.notas`, `proximas`): quem chama é obrigado a dizer. Esquecer passa a ser erro na hora, não "virou dono".
- Trava: uma prova que falha se alguma chamada à memória não disser quem fala.
- A conferir antes: por onde o `de` do pedido chega ao corpo (`ponte_stella.conversa` → `vigia.atende`) — não li esse trecho inteiro.

**Parte 2 — ela lê a frase sabendo quem fala (MEDIR ANTES de ligar).**
- `maior._entende` e `maior._monta`: o `cliente:` fixo dá lugar a quem fala; a linha "quem ele é" vem do bloco da base (uma função só que lê o bloco).
- Isto muda o que ela lê em TODA frase. Antes de ir à conversa: a mesma prova das 1.000 perguntas na escola, com `dono:` no lugar de `cliente:`; só liga se a nota não cair (hoje 860).
- O livro da aula fala em "o cliente": mexer no livro é uma medida à parte, depois desta.

**Parte 3 — a pergunta sobre o dono é respondida do bloco.**
- Uma consulta viva nova, "quem é o dono", que lê o bloco "quem é quem" (o mesmo jeito das consultas que já existem em `cerebro/fonte/ferramentas.py`).
- As fichas "robô lembra do dono" e "robô conhece o dono" passam a responder com ela (`{quem é o dono}`), no lugar das frases gerais de hoje ("pode me dizer seu nome?").
- Trava: a prova pergunta "quem eu sou?" como dono e a resposta tem de vir do bloco.

**Parte 4 — o bloco cresce (as 4 alternativas que o dono aprovou; nenhuma cria lugar novo).**
- O livro do dono = o próprio bloco.
- A entrevista (nova): ela pergunta, ele responde na conversa; a resposta entra no bloco.
- A convivência (nova): ela anota o que aprende dele nas conversas já guardadas e mostra para ele corrigir; o aceito entra no bloco.
- "Argus, aprende: …" sobre o dono passa a gravar no bloco (hoje grava uma lição solta, só do Argus).
- Como ele confirma o que entra: a decidir com o dono (ele mandou tirar o "Argus, aprova / Argus, recusa").

## O que NÃO muda
As telas do app · o que o motor que pensa já recebe · a regra das fichas por público feita hoje (`casa.ve`) · o juiz e o B (o erro de ESCOLHER a ficha continua com eles).

## O que este esboço não resolve
- As mãos (abrir um site como o Google Flow): é o problema Dois, à parte.
- Ela escolher a ficha errada mesmo sabendo quem fala: o juiz e o B.

## Não conferido
- O trecho da ponte por onde o `de` do pedido chega ao corpo do Argus.
- `pede_stella.py` por inteiro (onde o motor recebe a base).
- O corpo da nuvem (quando o PC está desligado) usa o mesmo código, mas só recebe mudanças quando é publicado.
- Nada disto foi testado: é esboço.
