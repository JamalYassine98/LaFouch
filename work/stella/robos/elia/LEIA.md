# Elia

Robô da Stella, só do dono: a professora da Bíblia (esboço aprovado em 25/12/2026 05:11; o plano: `work/esbocos/elia/PLANO.md`; o caminho dela: o circuito, quadro ELIA).
Ela usa o circuito de todos — a mesma leitura, a mesma montagem, a mesma cabeça. O que é só dela:

- `identidade/PERSONALIDADE-ELIA.md` — a ficha: o jeito, as orações, o que ela diz sem motor. Na mesma pasta, o retrato e a cena dela lendo.
- `biblia/` — o texto (a Bíblia Livre, e o que mudamos nele), como o povo diz, quem escreveu a Bíblia e cada livro dela, e `explica.txt`: Romanos explicada versículo por versículo (433). Nos outros livros, a explicação de um versículo é a parte da aula que fala dele; com
  as duas, os 31.101 têm explicação pronta. Do capítulo inteiro ("me explica Romanos 11") ela diz do que fala e oferece as partes, que são as aulas; ele escolhe ("a terceira", "a do irmão"): enquanto elas são a última fala dela, a leitura leva a lista (`biblia.leitura`, o campo `a_parte`) e o Intelecto diz qual. Quem foi, o que é e onde fica (Golias, a graça, Belém: mais de 380 nomes) são as linhas das aulas que a Stella tem (`escola/intelecto/base/biblia` 12, 13, 17, 22, 23 e 24), lidas de lá: faltou um nome, escreve-se ali. Quem lê é a fonte dela, uma só: `cerebro/fonte/biblia.py` (o endereço, a busca, a mesa, a trava do versículo).
- `aulas/<livro>.json` — as aulas do dono, a Bíblia inteira (66 livros, 2.156 aulas), só com os endereços; `para_o_app.py` junta o texto e grava o arquivo do app (`www/elia/`). Cada aula: `trecho` · `titulo` · `hoje` (o
  versículo do dia) · `explica` (as partes) · `palavras` · `pergunta`, `boa` e `resposta` (como o dono pode acertar, e o que ela mostra) · `ajuda` · `liga` e `depois` (o versículo que acolhe) · `amanha` · `mais` (as dúvidas que
  ela já espera) · `cuidado` (só para ela ler). A que não tem resposta certa não traz `boa` nem `resposta`.

Quem a separa dos outros é a casa (`casa.SO_DO_DONO`): só responde ao dono, não tem mãos nem as ferramentas da loja, e o que ele lhe diz não vira aula, exemplo nem vai a outro robô.
