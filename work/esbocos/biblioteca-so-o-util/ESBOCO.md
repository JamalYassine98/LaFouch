# A BIBLIOTECA SÓ COM O QUE É ÚTIL (dono 30/12/2026 06:36: "o caderno era para ser os livros dela, não essa goroba" · 06:40: "pode ter também as anotações dela" · 06:41: "a LIMPEZA é para ter somente coisas úteis")
**ESBOÇO PRONTO — esperando o dono.** Parte 3 da limpeza da Stella (Fila 151).
- `1-hoje-e-proposta.jpg`: o app de verdade (LaFouch Teste v815), mudando só o que o PC conta. `gera.py` refaz a imagem.
## O que muda
- **Estante "Os livros dela":** um livro para cada matéria que ela lê na conversa, com as páginas do TEXTO do livro (uma a cada 1.200 letras). Tocar abre o livro e o dono lê o que ela lê.
- **Estante "A Bíblia, com a Elia":** os dois livros da Elia, com as aulas de cada um.
- **Estante "Dela":** Voz e ouvido, Desenhos e Diário (o diário, as perguntas, os pedidos ao senhor e o que ela anotou das respostas).
- **Saem:** as páginas de prova (170 mil no PC), os "estudou a aula tal" e as estantes das 30 matérias retiradas em 30/12.
- **Texto de tela a acertar na implementação:** o subtítulo "os cadernos da Stella" → "os livros que ela lê e o que é dela".
## FUNDAMENTO
- As palavras do dono acima. "Cada coisa existe uma vez só, e o lugar diz o que ela é" (15/12): o livro que ela lê passa a ter um lugar na tela; a prova não é livro.
- Uma estante por DONO do que está nela (os livros dela · os da Elia · o que ela mesma fez): é a mesma regra das estantes de 24/12 (por assunto, com o nome na madeira).
- Nenhuma peça nova de tela: a mesma estante, o mesmo caderno e a mesma página de leitura de aula que já existem (aprovados 24/12).
## COMO FAZER (o jeito natural)
- **PC:** `escola/ESTANTES.txt` com as três estantes; `aula_ao_vivo.caderno` deixa de ler as provas feitas (`feitas`, `_na_pagina`) e passa a contar as páginas do livro de cada matéria com a peça que já mostra uma aula (`_regras`); cada matéria ganha o nome dela no `MATERIA.txt`. O que sai é apagado no mesmo passo.
- **App:** só o subtítulo. **Nuvem:** nada.
- No mesmo passo, com a palavra do dono: apagar do PC as provas antigas (157 MB).
## Hoje, um defeito que a limpeza de 30/12 deixou à vista
As matérias retiradas perderam o arquivo do nome: os cadernos delas aparecem sem acento ("Portugues", "Lingua real") e caem na estante "Dela", seguros pelas provas antigas. Some com esta proposta.
## O LIVRO ABERTO, COMO CADERNO (30/12 09:10; dono 08:44: "Não era mais fácil reaproveitar o esboço dos cadernos?" · 08:46 "Sim") — `2-o-livro-aberto.jpg`, `gera2.py`, `mudanca.patch` (o app, da v815)
A 1ª tentativa (o livro na tela de ler aula, uma folha de rolar) saiu: o livro abre no CADERNO aprovado (22–24/12: o caderno grande, a página inteira, virar com o dedo, "Ir para").
- **PC** (`aula_ao_vivo.livros`, `livro`, `caderno`): cada livro que ela lê é uma PARTE do caderno dele (id `b-…`), antes do que ela escreveu, em páginas de até 400 letras (o que a página do caderno leva), acabando no fim de uma frase. Conferido: o texto das páginas é o do arquivo, letra por letra. Nas matérias da Bíblia, cada lição é uma parte (a Elia lê todas); nas outras, a aula mais nova (a que `maior.aula` abre). Os livros sempre cabem no índice.
- **Nuvem de teste:** o id de uma parte e de uma página aceita `b` além de `l` e `p` (tools/regras-teste.py).
- **App:** a página de livro leva em cima o título da parte; o caderno que só tem livro abre na 1ª página e o "Ir para" dele vai na ordem de ler; o subtítulo da Biblioteca.
- **Ordem de ir ao ar:** a regra → o PC → o app.
- **Falta acertar na implementação:** as quebras de linha do livro dentro da página (hoje a página junta as linhas).
## LETRA E FORMATO DE LIVRO (30/12 09:20; dono 08:55: "1. Livro como letra e formato de livro. 2. Caderno que são as anotações da Stella (se isso for útil)" · 08:57: "os desenhos… e o videogame podem ir embora… o diário pode sim ser útil" · 09:11 "Aprovado")
- A página de livro é IMPRESSA: sem pauta, letra de livro (a Fraunces que o app já tem), o título da parte como cabeça de página, cada linha do livro no parágrafo dela. A letra de mão fica só no que ela escreve.
- A estante "Dela" fica com Voz e ouvido e o Diário; Desenhos e o livro Artes saem (Fila 152, junto com o videogame).
- A decidir: a página do livro fica pela metade porque a nuvem aceita 400 letras por página (a medida da página escrita à mão); a de livro cabe ~900.
