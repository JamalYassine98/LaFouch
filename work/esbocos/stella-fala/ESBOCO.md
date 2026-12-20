# A Stella conversa, conhece a escola e ganha o botão (esboço da TRACO, 19/12/2026)

Proposta do dono (19/12 noite, "a proposta MAIS importante, e não podemos vacilar"):
1. "Eu tenho que poder falar com a Stella, e você tem que dar a ela TODOS os detalhes de como funciona a escola, os materiais, a forma de
   ensinar e aprender."
2. "Ter um botão que abre a janela onde dá três opções": ligar/desligar as animações · ligar/desligar as vozes (a confirmar com o dono: ele
   disse "vídeo" e depois "não tem vídeo") · iniciar / pausar / cancelar o estudo.
A ideia por trás: "a Stella tem o poder de se auto aprender, ela é Claude também" — ela escreve as próprias aulas (por exemplo, a de frases
elaboradas, que nunca foi ensinada) e a escola prova antes de entrar.

## O que existe hoje (lido no código, só leitura)
- Ninguém fala com a Stella: toda conversa do app vai `para: <robô>`; ela pensa por trás e o robô fala (`central/ponte_stella.py`).
- A Stella não tem ficha: `work/stella/robos/` tem os seis robôs; ela não tem "quem é, o que faz, as ferramentas, a personalidade".
- O saber da escola está espalhado (3 documentos de ~58 mil letras, o código, o LEIA, os fluxogramas) e não está na memória dela.
- A pausa do estudo existe no PC (`pausa-estuda.json`: só o Estuda) e o "parar os estudos" também; "iniciar" não tem cara nenhuma no app.

## As partes (uma de cada vez)
1. **O livro da escola** — `LIVRO-DA-ESCOLA-rascunho.md`, nesta pasta: o dono lê; o que ele aprovar vira livro na memória dela pelo caminho
   que já existe (`aprende.le_livros`), sem peça nova.
2. **A ficha da Stella e ela na conversa** — a ficha no formato da do Argus, com as palavras do dono (a TRACO junta o que ele já disse dela
   para ele confirmar); ela como destinatária da conversa, pelo mesmo caminho do Argus (a bibliotecária traz a ficha e o livro, o Intelecto monta).
3. **O botão da Central** — muda tela: esboço montável da TRACO, aprovação do dono, a Obra implementa. Antes, dizer o que cada opção liga no PC.

## O que o dono respondeu (19/12 noite)
- O botão abre uma janela com três opções: ligar/desligar as ANIMAÇÕES · ligar/desligar as VOZES ("Isso") · INICIAR / PAUSAR / CANCELAR o estudo.
- "Iniciar o estudo" = a escola estudar o que espera na FOLHA ("Ué, a folha, lembra?"): o dono dá a partida.
- Quem é a Stella: "eu já falei quem é a Stella" — as falas dele estão juntas em `FICHA-DA-STELLA.md`. A personalidade: "Ela é uma criança doce
  e neutra, não costuma mostrar muitas emoções."

## O que ainda falta saber
- As ferramentas da Stella; como ela chama o dono; o que ela nunca faz.
- No app: como se chama a Stella na conversa (o campo diz "Chame pelo nome…") — é da Obra; a TRACO ainda não leu esse código.

## 20/12 — A STELLA PREPARA A AULA NA CONVERSA (esboço das telas: `telas/`)
Dono 20/12: "você prepara as aulas da Stella agora, solicitado e ajustados por mim aqui, correto? Eu quero a mesma coisa mas lá na central" — e
confirmou: uma conversa com a Stella, onde ela prepara a aula, ele ajusta e aprova. As duas suposições que ele aceitou ("Sim"): a aula aprovada
entra DIRETO na memória, com o carimbo dele (o fio "entra NA HORA" do fluxograma da escola) · com o PC desligado ela não responde (só o plano da
semana; nada de crédito pago sem ele mandar).
- **Imagem:** `telas/1-a-stella-prepara-a-aula.jpg` (4 momentos: ele pede → o rascunho num cartão · tocar no cartão = a janela de ler e aprovar ·
  o ajuste pedido na conversa → rascunho novo · aprovada). Montável: `telas/mudanca.patch` (99 linhas sobre a v746, `telas/base.txt`), `telas/fotos.py`.
- **O que muda na tela:** "Stella, …" passa a ser respondido por ELA (hoje vai ao Argus: `chatPara`) · o balão dela pode trazer um CARTÃO da aula
  (`cvAula`, no componente da conversa) · tocar no cartão abre a janela de baixo "Aula da Stella" com UM botão, "Aprovar aula" (`chatAula`; a
  conversa sai enquanto a janela está aberta e volta ao mesmo ponto — uma ordem de camadas só) · mudar = pedir a ela na conversa.
- **Incluídos (aprovados):** o chat único (08/12), a janela de baixo (regra 15/16), o cartão no balão no jeito do bloco "Copiar".
- **Falta decidir/fazer (não está no esboço):** o retrato dela (hoje aparece a letra "S") · a aula tipo 2 (regra do Intelecto) no cartão · o lado
  do PC (ela responder pelo plano, com a ficha e o livro da escola; guardar a aula aprovada pela entrada única da frase) · a regra da nuvem para
  a ordem de aprovar · o comparador do Argus e os outros aparelhos (só o celular do dono foi fotografado; "hoje" não foi fotografado).
