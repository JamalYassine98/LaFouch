# A ELIA: OS LIVROS E OS CAPÍTULOS (aprovado 26/12/2026 12:49; no Teste desde a v799)

No lugar de `../capitulos` (25/12), que ele achou poluído: "podia ser mais simples, e menos poluído" (25/12 20:27). Agora com os 66 livros. Hoje × Proposta: `1`; mais telas: `2`.
Montável: `mudanca.patch`, sobre a v798 (src/familias/elia.js e www/style.css); `mudanca-stella.patch` (robos/elia/para_o_app.py grava também a lista dos livros, `livros.json`).

1. **A tela do livro só tem os números dos capítulos.** O anel dourado é onde ele está; o número dourado é o capítulo feito. Saem a fila de 55 aulas, as linhas e o texto do crédito.
2. **Tocar num capítulo** abre embaixo as aulas dele (três ou quatro). Capítulo de uma aula só vai direto para ela.
3. **Tocar no nome do livro** (com o ⌄) abre os 66, Antigo e Novo Testamento, em três colunas, de cima para baixo. O livro escolhido passa a ser o da página dela e o da aula de hoje.
4. **No fim de um livro**, a página dela pergunta qual é o próximo, e o botão abre a lista.
5. **O caderno** guarda, junto com cada resposta, a pergunta e o trecho: vale para qualquer livro.
6. O crédito da Bíblia Livre (a licença pede) fica no pé da lista de livros.

De onde veio: uma coisa por tela (a divisão que ele aprovou em 25/12 19:51); a regra 16 (⌄ abre no lugar; escolher é janela de baixo; › vai para outra tela); a regra 14 (duas margens, espaços iguais); a ordem
de cima para baixo é a do índice de uma Bíblia. Nenhuma peça nova: a janela, as abas e as linhas são as do app; só os números são desenhados aqui.

Os 66 arquivos vão com o app (12 MB; 3,8 MB no pacote que o celular baixa): abre sem internet e com o PC desligado. Visto no simulador em 360, 407 e 820 de largura; não visto em aparelho.
Quando entrar: a ficha `aula-outro-livro` da Elia (hoje diz que no app só há Romanos) muda junto.
