# Dar vida ao Semp — esboço (ESBOCO 29/11 19:18; APROVADO pelo dono 19:20, com as camadas abaixo)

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

## Camadas de naturalidade (aprovadas 19:20, sem crédito)
1. Ritmo irregular: pausa variável (1–4 s) no quadro neutro entre cenas; cada cena toca 0,95–1,05× da velocidade.
2. Reação aos colegas: quando outro robô fala na Mesa, o Semp toca "ouvindo".
3. Respiração na fala: pausas, "hmm" e respiro na voz (parte da voz, no PC do dono).
4. Jeito próprio de falar: ficha de personalidade decide as palavras; lembra a conversa; cumprimenta conforme a hora (parte da personalidade).
5. Transição suave: esmaecimento curto entre cenas.
6. "Reduzir movimento" ligado → retrato parado (regra 17).
