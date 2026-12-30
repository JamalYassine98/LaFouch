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
## O LIVRO ABERTO (30/12 08:55) — `2-o-livro-aberto.jpg`, `gera2.py`, `mudanca.patch` (o app, da v815)
- **PC** (`aula_ao_vivo.livros`, `livro`): cada livro que ela lê vai junto do material com o estado `livro`, inteiro, em folhas de até 1.500 letras (conferido: o texto que sai é o do arquivo, letra por letra). Nas matérias da Bíblia, todas as aulas (a Elia lê todas); nas outras, a mais nova (a que `maior.aula` abre).
- **Nuvem de teste:** `material/aulas/estado` aceita também `livro`.
- **App:** o livro é para LER: não conta como "a estudar" nem acende o botão de estudo; embaixo da capa, as páginas do texto; no caderno, "O livro" (ou "Os livros"); aberto, "o livro que ela lê", sem as perguntas de prova.
- **Ordem de ir ao ar:** a regra → o PC → o app (o PC antes da regra faria a nuvem recusar o material inteiro).
