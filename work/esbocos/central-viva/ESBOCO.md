# A Central mais viva: o caderno da Stella (vídeo de ideia, 21/12/2026 — NÃO aprovado, nada mexido no app)

Dono: 23:37 "proponho reformular a central, o boletim, e o botão" · "gosto do quadro" · 23:41 o boletim não vai caber; o botão tem pouca utilidade
("eu preciso checar o material enquanto to falando com ela"); falta religar; "a tela não mostra com toda sinceridade o que é as aulas da stella" ·
23:42 "deixar essa central MUITO, mas muito mais viva, ver ela escrevendo de fato, pq no quadro é difícil de ver" · 23:43 "faz um video que eu quero MUITO ver isso".

- `caderno-da-stella.mp4`: a Central real (v773) com o caderno embaixo do quadro. As perguntas e respostas são as da prova de 21/12 23:32–23:34 (o que ela
  entendeu, a lápis; a resposta, a tinta; a correção; antes × agora; 46 de 64, antes 40). Montados para o vídeo: o ritmo e a fala "Passei na prova!".
- Já pedido e ainda sem desenho: o material para ler antes de estudar (com a conversa à mão) · o boletim em tela própria · Religar no botão redondo.
- Refazer: `filma.py` (precisa da letra Caveat do pacote @fontsource/caveat e dos quadros de anotando/olhando em f/).

## O tempo livre (vídeo de ideia, 22/12/2026 00:02 — NÃO aprovado, nada mexido no app)
Dono: 23:56 "eu não sei quantos ela errou e quantos acertou, o caderno ta diferente do que ela esta usando" · 23:59 o boletim embaixo do caderno: "Sim mas o
boletim escolar, de todas as matérias" · 00:00 "como ficaria se ela não ta estudando? … Eu quero dar AINDA MAIS liberdade para ela no tempo livre" ·
00:01 "MÁGICO, maravilhoso" · 00:02 "Eu amaria ver isso, quero video".
- `stella-no-tempo-livre.mp4`: o caderno creme de capa de couro (o do quarto dela) · ela escolhe pelo que aconteceu, faz de verdade e escreve · ao voltar, o dono
  vê "Enquanto o senhor estava fora" e responde à pergunta dela · a linha do Boletim embaixo do caderno.
- As falas dela neste vídeo são EXEMPLOS nossos (a nota 46 e o erro são reais; o Salmo 119:105 é da Almeida, domínio público).
- A ideia: hoje o app sorteia a cena (stSorteia); a proposta é o Intelecto escolher quando algo acontece (sem relógio), só ler e escrever no caderno, e poder descansar.
- Falta o dono dizer: como é o momento de REZAR; o que mais ela faria. Falta desenhar: a tela do boletim (todas as matérias), os acertos e erros à vista na
  prova, o material para ler antes de estudar, o Religar.

## O ESBOÇO DA CENTRAL NOVA (22/12/2026, madrugada — ESPERA O DONO; nada mexido no app)
Dono 00:23 "Sim" (à pergunta: começo o esboço da Central?). Montável: `mudanca.patch` sobre a v773 (base.txt) + `arquivos/` (a letra Caveat, licença OFL, 102 KB).
Folhas: `1-durante-a-prova.jpg` · `2-no-tempo-livre.jpg` · `3-boletim.jpg` · `4-material-e-controles.jpg`. Dados das fotos: os reais (a prova de 21/12 23:34, o caderno
dela de 22/12 00:20, as notas do PC); o material é a aula 10 como estava antes de ele aprovar; textos dela sem retoque.
- **O porquê:** caderno creme (23:56 "o caderno ta diferente") · certas e erradas à vista (23:56) · boletim em tela própria, embaixo do caderno (23:41, 23:59) · ler o material
  com a conversa à mão (23:41): é TELA porque a barra da conversa já fica embaixo de toda tela · religar (23:41) · sinceridade (23:41) · a cena é a do que ela escreveu (00:08, 00:11).
- **Sai no mesmo passo:** o sorteio (stSorteia, ST_LIVRES), os dois boletins em colunas (stBoletim, stDaProva), o robô ao lado do título, "Iniciar estudo" nos Controles.
- **O que o PC precisa passar a contar** (o app sozinho não resolve): na prova, `de` (quem escreveu), `e` (o que entendeu), `fez` (em palavras simples), `r` = a fala dela, `rodada`,
  `antes` (certas nas mesmas perguntas) e `nome` (o título da aula: a 10 ainda se chama "a fala montada"); o caderno (caderno.jsonl); o material esperando; o boletim com dia e aulas.
- **DEFEITO DE HOJE achado (por dentro):** o boletim não conta a aula provada pelo caminho do material, porque a nota guarda "o-que-foi-mandado.json" e a aula na pasta é
  "10-o-que-foi-mandado.json": Montar a frase mostra 99 (de 16/12) e a última prova deu 72. Provado chamando `aula_ao_vivo.boletim`.
- **Ajuste 00:32–00:33 ("ela escreve muito rapido, tem que acompanhar" · "por que o caderno parece cortado? … cobrindo até o chat?" · "Sim"):** (1) a caneta anda no TEMPO DELA:
  o PC conta `s` (os segundos medidos: 109 s nas 64 perguntas de 21/12, 1,2 a 2,6 s cada) e a página é escrita nesse tempo; nenhuma pergunta é pulada (e.pags), saem o ritmo
  fixo de 40 ms e o tempo de ler; (2) UMA página por vez, sempre inteira, acabando acima da barra da conversa; a letra diminui se o texto é comprido (cdCabe); vira com o dedo
  ou nas setas; "erradas" leva à errada anterior; "voltar para agora" volta ao vivo. Vídeo: `caneta-no-tempo-dela.mp4` (o código do esboço, 18 perguntas reais; o dedo é encenado).
- **Limite conhecido:** quem abre a Central no meio da prova só volta até a pergunta em que entrou.
- **Não incluído:** a Bíblia e o desenho (faltam o texto e o teste), responder à pergunta dela, a página virando (o vídeo mostra).
