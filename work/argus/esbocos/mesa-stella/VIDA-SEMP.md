# Dar vida ao Semp — esboço (ESBOCO 29/11 19:18, esperando o dono)

Objetivo: terminar o Semp inteiro e ver se fica bom antes dos outros 5. Créditos: ~178 nesta conta; cada cena 8 s 720p = 24.

## Regra das cenas (vale para todos)
- Toda cena começa e termina no MESMO quadro neutro (o retrato `retratos/169/semp.jpg`), para o app emendar qualquer cena em qualquer ordem sem pulo.
- Luz e fundo fixos (sem luz passando, sem brilho, sem mudar a cor). Só a pessoa se mexe.
- 16:9 com o retrato no centro (não corta); o app recorta o quadrado.

## Cenas do Semp
| cena | quando aparece | estado | créditos |
|---|---|---|---|
| parado 1 | sempre que nada acontece | FEITO 19:15 | 0 |
| parado 2 (de graça) | sorteio com o parado 1 | o parado 1 tocado ao contrário (vai e volta) | 0 |
| ouvindo | enquanto o dono fala ou digita | inclina a cabeça, olhar atento, acena de leve | 24 |
| pensando | enquanto a IA prepara a resposta | olhar para o lado, leve "hmm", volta | 24 |
| contente | boa notícia (venda, meta) | sorriso aberto, pequeno aceno de cabeça | 24 |
| falando | — | NÃO no Flow: gerado na hora no PC do dono, com a voz (boca certa) | 0 |

Total novo: 72 créditos → sobram ~106 para começar os outros.

## Como o app escolhe (para a implementação, depois)
Fila de cenas por estado; no fim de cada cena, se o estado não mudou, sorteia a próxima entre as do estado (sem repetir a mesma duas vezes); se mudou, toca a do novo estado. Troca sempre no quadro neutro.
