# Melhorias do Argus · PARTE 1 — terminar sempre e ser confiável (esboço ESBOCO 05/12/2026 — esperando o dono)

Ordem do dono (05/12 12:20): Stella essencial → o Argus na sala → AS MELHORIAS DO ARGUS. Parte 1 = confiança; parte 2 = velocidade;
parte 3 = liberdade. Base: DIAGNOSTICO.md (as 3 rodadas de verdade do PC, todas caídas, nenhum selo).

## O que os registros do PC mostram (lidos em D:\Stella\central\resultados, 05/12 14:10)
| rodada | o que aconteceu de verdade |
|---|---|
| 02/12 06:08 | a autoprova quebrou (StopIteration) e derrubou a rodada inteira |
| 02/12 09:30 · 03/12 15:00 | a autoprova deu FALHA, mas o registro só diz "(26)" — o número de linhas, não quais provas |
| as duas | a rodada morreu no FIM, no vídeo do relatório (sem ffmpeg); por isso o resultado.json ficou vazio (`porta: {}`) |

**A causa de "só a contagem"**: o resultado da rodada só é escrito no fim. A rodada caiu no último passo (o vídeo, um enfeite) e
levou junto a lista de tudo o que ela viu em 26 minutos. Não é falta de anotar: é anotar só no fim.

**A autoprova aqui na nuvem**: 26 de 26 vistas, 6,2 min (05/12). No PC: falhou nas duas, sem dizer quais. Agora ela roda sozinha e
diz quais (`python3 work/stella/robos/argus/motor/autoprova.py`) — a sessão PC roda depois da mudança D:\Stella e traz a lista.

## O jeito natural (regra 12)
1. **A rodada nunca cai no meio.** Cada etapa roda protegida: se quebra, vira FALHA com o motivo (a última linha do erro) e a rodada
   segue até o fim. Um lugar só: a função que registra a etapa (`_etapa`) — não um try espalhado em cada etapa.
2. **Anotar na hora, não no fim.** Cada etapa grava o resultado completo (a lista de cada achado, com tela, motivo e foto) no
   resultado da rodada assim que termina. Caiu? O que já foi visto está salvo, e a rodada seguinte continua daí (a fila já sabe retomar).
3. **O enfeite nunca derruba o trabalho.** O vídeo do relatório é aviso, não etapa: sem ffmpeg, a rodada termina e o relatório diz
   "vídeo não feito: falta o ffmpeg". E o ffmpeg passa a vir com o Argus no PC (o pacote imageio-ffmpeg no venv do plantão, como o
   mundo fixo já previa).
4. **Cada achado com veredito.** Na lista: verdadeiro / falso / não sei. O dono (ou a sessão) marca; o Argus guarda no caderno. É o
   começo do "Argus aprende" — sem isso, as 2935 falhas de 02/12 nunca vão virar lição.
5. **A autoprova explica.** Quando ela falha, a rodada mostra QUAIS provas não foram vistas e por quê, em vez de "(26)".

## O que NÃO muda
Nenhuma tela do app; nenhuma conferência sai da regra 18; o selo continua igual (só com tudo verde). É conserto por dentro do Argus.

## Trava (provas)
- Rodada com uma etapa que quebra de propósito → termina, a etapa vira FALHA com o motivo, as outras rodam.
- Rodada morta no meio (matar o processo) → o resultado tem tudo o que foi visto até ali; rodar de novo continua.
- Sem ffmpeg → a rodada termina; o relatório diz que o vídeo não foi feito.
- Autoprova com uma prova estragada → o resultado diz qual.

## Partes
1a. As três primeiras (nunca cai · anota na hora · enfeite não derruba) + as provas.
1b. O veredito em cada achado (lista + marcação) e a autoprova que explica.
Depois: rodar UMA rápida no PC de verdade e ver se termina com a lista inteira.
