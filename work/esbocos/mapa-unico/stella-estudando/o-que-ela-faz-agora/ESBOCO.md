# Central Stella — a tela mostra o que ela FAZ AGORA (uma lógica só) · esboço (TRACO, 17/12/2026 15:1x) · ESPERANDO O DONO

**Palavras do dono (17/12):** "Ta e se você colocar uma única lógica que é literalmente mostrar o que ela ta fazendo agora?" (14:56) ·
"Ta mas lembra que vamos ter novas metodologias de ensino?" (14:55) · "1. Tem video sim · 2. Depois quero ver para conversar com ela" (14:57) ·
"Entendo, pode fazer" (14:59). Antes: "Aqui ela travou" (a tela presa numa aula parada, 17/12 00:2x) · "Aparece mas fica piscando" (16/12 22:06).

**Base:** o app REAL v736 (ramo app/atualiza-ao-vivo), a tela aprovada em 16/12 18:37 (`../tela/`), as dez cenas aprovadas, linhas reais de
uma aula (`../linhas-da-aula-real-16-12.json`). Este esboço fica no lugar do `../camera-nao-pisca/` (traz a parte do vídeo dele e NÃO tira
a cena "lendo a correção", que era o aprovado).

## A lógica
Quem faz diz o que faz (o campo `faz` de `escola/agora`); a tela só mostra, por UMA tabela (`ST_FAZ`: o que ela faz → a cena e a frase):
aula → anotando a aula · errou e a correção chegou → lendo a correção · prova → fazendo a prova · treino → treinando · recuperação →
revendo o que errou · contas → fazendo as contas · nada (acabou, parou, caiu: o plantão do PC diz) → tempo livre, sorteado · PC desligado → dormindo.
A metodologia nova só precisa dizer o nome do que faz: a tela não muda.

## Toda diferença Hoje × Proposta (só a Central Stella)
1. A frase "A Stella está …" vem do que ela faz (antes: da cena deduzida do passo da aula).
2. Na aula, "lendo a correção" só quando ERROU e a correção chegou (dono 16/12 22:26); acertou, segue anotando.
3. Prova e treino aparecem (hoje: "Tempo livre" enquanto ela treina): o nome, a barra e a conta ("37 de 92"); sem "certas" quando não há.
4. Acabou, parou ou caiu → tempo livre (hoje: presa no último passo). "Última aula: …" vira "Por último: …".
5. A câmera não pisca: o vídeo de cada cena nasce uma vez e fica; troca qual está à vista, só depois de ter imagem.
Não muda: as dez cenas, o painel e o lema, o robô de cada cena, o PC desligado = dormindo, o tamanho (cabe sem rolar no Xiaomi 13T).

## Como fazer (jeito natural, regra 12)
- App (`mudanca.patch`, sobre a v736: `src/familias/stella-agora.js` + 1 linha no `www/style.css`): `stFaz` + `ST_FAZ`; saem `stEmAula` e a dedução pela matéria.
- PC: `escola/ao_vivo.py` passa a contar o `faz` (a aula: 'aula' · 'correcao' quando errou; `lora.py`: 'treino' e 'prova' com o passo); o
  último passo fica também no PC, e `central/estuda._fecha` / `arruma` (todo estudo que termina, para ou cai) mandam o "fim".
- A regra da nuvem do `escola/agora` precisa aceitar o campo `faz` (conferir `database.teste.rules.json`).

**Fotos:** `central-stella-o-que-ela-faz-agora.jpg` (2 de Hoje × 6 da Proposta, no tamanho do celular do dono; `fotos.py`).
**Não testado:** nada no celular do dono; o não piscar só o celular prova. Conversar com a Stella: fica para depois (dono 14:57).

## Ajuste 17/12 15:28 — o quarto inteiro (dono: "E por alguma razão ela ta muito perto?" → "Sim")
A câmera mostra o quadro inteiro do vídeo (16:9), sem o recorte 930×640 de 16/12. Saem as três posições da câmera (mesa · janela · cama).
Consequência: ela e o texto do painel ficam ≈ 27% menores; a tela continua cabendo sem rolar (a câmera ficou mais baixa).
`mudanca-quarto-inteiro.patch` (sobre a v737) · foto do simulador `quarto-inteiro-v738.jpg` (correção · prova · tempo livre). NO TESTE: v738.
**Não testado:** no celular do dono.

## Ajuste 17/12 17:27 — a resposta dela no quadro e o boletim embaixo (esboço pronto — esperando o dono)
Palavras do dono: "o que são esses numeros e o que é o de baixo e o de cima?" (17:17) · "ela tinha a pergunta em cima e a resposta dela embaixo no quadro" (17:20) ·
"concorda que não faz sentido uma linha de respostas que desaparece?" (17:25) · "Proponho embaixo ter o boletim dela" (17:26) · "Sim" (17:27, à leitura abaixo).
1. NO QUADRO: a pergunta (a frase do cliente) · a resposta dela embaixo ("Ela respondeu · certo ✓" em verde / "· errou" em amarelo) · se errou, "O certo" em verde.
2. EMBAIXO DA CÂMERA (3ª versão — dono 17:40: "ela faz uma prova de uma materia e vai justamente anotando os erros e acertos, ai no final de todo o estudo o boletim" · 17:42: "Também não bolinhas, um boletim normal"; a 2ª versão, com uma bolinha por pergunta, foi recusada):
   DURANTE a aula ou a prova — o que ela faz, a aula e "N de T" · o BOLETIM DA PROVA, uma tabela normal anotada a cada resposta: Acertos · Erros · Faltam · Nota até agora;
   QUANDO O ESTUDO ACABA (tempo livre, PC desligado) — o BOLETIM de todas as matérias: a última nota de cada uma (8 matérias em duas colunas). A mesma tabela nos dois momentos (`stBoletim`).
3. SAEM as duas linhas de resposta que desciam e sumiam (a da vez e a anterior) e o que só existia para elas (`stLinha`, `.stL`, `.stLst`, o campo `antes` do canal).
4. Na matéria "qual é a situação" a resposta é o NOME do livro (o assunto da candidata), não o número; 0 = "nenhum livro serve" (só o que o PC manda).
Cabe sem rolar (simulador 407×832: o conteúdo acaba em 593 px durante a prova e em 647 px no boletim; a caixa da conversa começa em 768). Quadro cheio (pergunta + resposta + certo com mais de 90 letras): a letra do quadro diminui.
`central-stella-quadro-e-boletim-hoje-x-proposta.jpg` (3 momentos + o quadro de perto) · `mudanca-quadro-e-boletim.patch` (sobre a v738) · `fotos-quadro-e-boletim.py`.
**Como fazer (falta):** o boletim da prova sai do que o canal já conta (feitas, certas, total) · o boletim das matérias precisa de UM lugar — a escola junta a última nota de cada matéria (hoje espalhadas: `escola/intelecto/candidatos/<modelo>/aula-*.json` no PC e as notas do LoRA) e conta ao app (canal ao vivo, com a regra da nuvem); as notas do esboço são as reais de 15–16/12 (Português 99 · Espanhol 99 · Língua certa 95 · Língua real 74 · Contexto 85 · Montar a frase 99 · Limites 93 · Situação 79).
**Não testado:** no celular do dono; a letra do quadro com o quarto inteiro é pequena (≈ 9 px na resposta) — só o celular diz se dá para ler.

## Ajuste 18/12 13:4x — a resposta dela NÃO FICA no quadro (esboço — esperando o dono)
Palavras do dono (18/12 13:33, vendo a prova do topo na Central v739): "Se ela ta fazendo prova pq não aparece as respostas que ela da e a
pergunta/resposta que ela deu? Eu acho que ficaria massa também" · "Quero esboço".
**O que a TRACO achou (lido, nada mudado):** a tela JÁ desenha a resposta no quadro (o ajuste de 17/12 17:27, no Teste desde a v739: "Ela
respondeu · certo ✓ / errou" e, se errou, "O certo") — mas só enquanto o passo é `resposta` (`e.fase === 'resposta'`). O PC conta a resposta
e, NO MESMO INSTANTE, a pergunta seguinte (lora.py:253 e mede_dentro.treina_topo: `vivo.resposta(...)` e logo `vivo.pergunta(...)`): a resposta
fica na tela uma fração de segundo. O visual aprovado não muda; o que falta é TEMPO.
**A proposta (o mesmo desenho de `central-stella-quadro-e-boletim-hoje-x-proposta.jpg`):**
1. APP (um lugar só, vale para toda aula, prova e treino): o quadro SEGURA a resposta um tempo mínimo de leitura antes de começar a
   escrever a pergunta seguinte (a pergunta que chegou espera na fila da tela; nada se perde, a conta do boletim anda na hora).
   O tempo: a decidir com o dono (proposta: 1,5 s). O estudo no PC NÃO espera a tela (contar nunca atrasa o estudo).
2. PC: o treino do topo passa a contar a resposta como a prova conta (o NOME do livro, não o número — `lora._na_tela`), num lugar só.
**Não muda:** o desenho do quadro, o boletim, as cenas. **Não sei:** se 1,5 s basta com a letra pequena do quadro — só o celular do dono diz.
**Como fazer (falta o montável):** o código do app não está neste ramo; a TRACO monta o `mudanca.patch` sobre a v739 quando o dono aprovar a ideia.
**Dono 18/12 (sobre o tempo):** "Eu proponho ser a mesma sincronia do que o quadro já é" — a resposta entra no MESMO ritmo com que o quadro já
escreve a pergunta (letra a letra, o mesmo relógio), em vez de um tempo fixo de 1,5 s. E perguntou: "o que é a pergunta (imagino que seja o
que tá no quadro) e o que realmente ela responde?" — a TRACO explicou com uma lição real (a pergunta inteira = o livro da aula + a fala do
cliente + 6 situações candidatas; ela preenche 6 campos; o quadro mostra só a fala e o nome da situação escolhida).

### O esboço montável do ajuste de 18/12 — "o quadro escreve tudo no mesmo ritmo" (esperando o dono)
Dono 18/12: "Legal, Posso ver isso? E a animação dela escrevendo?"
**Base:** o app REAL v739 (ramo app/atualiza-ao-vivo), com as perguntas e respostas reais da matéria "qual é a situação" (aulas de 15–18/12).
**Hoje × Proposta:** `quadro-no-mesmo-ritmo-hoje-x-proposta.mp4` (17 s, lado a lado, o quadro de perto embaixo) · `quadro-no-mesmo-ritmo-quatro-momentos.jpg`.
Os passos entram no tempo de verdade do PC (3,0 s por pergunta; a pergunta seguinte chega 0,05 s depois da resposta) pela mesma porta do canal.
**Toda diferença (só o quadro):**
1. A resposta dela e "O certo" aparecem LETRA A LETRA, no mesmo relógio da pergunta (40 ms por letra) — hoje aparecem de uma vez e somem na hora.
2. A pergunta termina de ser escrita antes de a resposta entrar (hoje a resposta que chega completa a pergunta de um salto).
3. A resposta escrita fica o tempo de lê-la: o mesmo relógio, uma batida por letra da resposta (sem número novo).
4. A pergunta que chega com o quadro ocupado ESPERA (só a mais nova): o quadro fica um pouco atrás da conta ("64 de 300" com o quadro ainda na 63) e,
   se o PC for mais rápido que o quadro, pula perguntas. O boletim e a conta andam na hora, como hoje.
5. "Ela respondeu" ganha o "· certo ✓ / errou" quando a resposta termina de ser escrita.
**Não muda:** as cenas (ela anotando), o desenho e as cores do quadro, o boletim, a aula (a correção continua igual).
**Como fazer:** `mudanca-quadro-no-mesmo-ritmo.patch` (sobre a v739, só `src/familias/stella-agora.js`: `stEscreve` vira o único relógio do quadro;
`stAlvo`; `stChegou` põe a pergunta no quadro ou na vez). Inclui uma linha de teste (`__stellaChegou`, só com #test) usada para filmar.
No PC: o treino do topo passa a contar o NOME do livro (falta; `lora._na_tela`). `filma-quadro-ritmo.py` refaz o vídeo.
**Não testado:** no celular do dono; o comparador Hoje × Proposta do kit não foi rodado (a diferença é de tempo, não de desenho); aula e treino com a mudança.
