# O INTELECTO (cerebro/intelecto) — entende o que se diz, e escreve o que ela responde

É **um só** para todos os robôs: um modelo que lê uma página e preenche um formulário, rodando na placa de vídeo do PC do dono. Não guarda nada
(quem guarda é a memória) e não é treinado por cima (dono 17 e 30/12). Para cada trabalho ele abre **um livro** (`escola/intelecto/base/<matéria>`,
o mais novo da pasta): o que a escola aprova é o que ele usa na conversa. O desenho: o circuito, páginas "O INTELECTO · ele ouve" e "um modelo,
um livro para cada trabalho".

| arquivo | o que é | o livro |
|---|---|---|
| `ouvir.py` | **OUVIR A FALA**: a leitura, uma só (`gaveta`); com quem ele fala (`com_quem`); de quem é o fato (`de_quem`). E o que ele disse de cada fala: `entendeu` · `assunto` · `mandou` · `decidiu` · `anotou` · `hesitou` · `para_quem` · `ultima` | situacao · com-quem-fala · de-quem-e |
| `querer.py` | **QUERER E ESCOLHER**: a vontade, na conversa e no tempo livre (`quer`); saber ou imaginar (`sabe`); a dica que a leitura dá (`aprendi`); o relógio | tempo-livre · saber-ou-imaginar · na frente, sempre, o livro-mestre |
| `escrever.py` | **ESCREVER A FALA**: a forma, o livro curto dela, as linhas (`cola`), e a fala que aparece enquanto ele escreve (`ao_escrever`) | fala-em-conversa · fala-em-linhas |
| `montar.py` | **MONTAR COM FRASES PRONTAS**: a reserva, quando ninguém tem a vontade para responder (`monta`) | montar-frase |
| `curtos.py` | o que ainda vale numa ficha (`vale`) · ele respondeu ao que ela pediu? (`respondeu`) · escrever no caderno (`caderno`) · passar para o espanhol (`passa`) · olhar uma foto (`olha`) | o-que-ainda-vale · resposta-do-dono · tempo-livre, o do caderno |
| `o_que_leu.py` | ▤ cada leitura e cada montagem, inteiras, no cérebro do PC (`cerebro/maior/leituras.jsonl`) | |
| `modelo.py` | o programa: ligar, desligar, pedir uma leitura (`usa`), a certeza dele (`forca`) | |
| `livros.py` | abrir o livro de uma matéria (`aula`); a escola prova um livro pela conversa de verdade (`com_o_livro`) | |
| `de_pe.py` | o plantão o mantém ligado, inteiro na placa | |

Sem ele, só com o programa:

| arquivo | o que é |
|---|---|
| `porta.py` | as palavras de uma frase (`lista`, `palavras`, `chave`), por extenso (`por_extenso`), o erro de uma letra (`perto`), "dizem a mesma coisa" (`mesma_coisa`) e a **língua** (`lingua`) |
| `juncao.py` | a fala pronta, arrumada na saída: um tratamento, um cumprimento (o da hora), a mesma língua (`junta`) |
| `regua.py` | o peso de um pedido, para quem escolhe o motor |
| `formas.py` | as formas e os sentidos das palavras: a escola junta por eles as situações repetidas da colheita |

**A dúvida é dele** (dono 19/12): na própria leitura, ele compara o pedido com a situação e diz se bate; e a certeza com que escreveu o número é dele.
Abaixo da metade, pesou mais outra saída: é dúvida, a fala sobe, e as duas situações vão ao estudo.

**O dicionário de gírias e abreviações** (dono 17/12) é dado, e não programa: `escola/intelecto/palavras.jsonl`, uma linha por escrita. `escola/lingua_vocab.py`
o leva a `lingua.json`, com o peso de cada palavra nas duas línguas. Palavra nova: uma linha no arquivo, e rodar `lingua_vocab.py`.

O que não muda o sentido é que sai das palavras: não/nunca/nem, "para", "você" e o "no" do espanhol ficam.
