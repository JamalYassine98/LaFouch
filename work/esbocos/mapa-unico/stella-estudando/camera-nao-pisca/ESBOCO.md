# A câmera da Central Stella não pisca — esboço (TRACO, 16/12/2026 22:2x) · ESPERANDO O DONO

**O que o dono viu (v736, celular dele, 22:05–22:06):** "Aparece mas fica piscando" — foto com o quadro cinza de "tocar" no lugar da cena.

**Causa (lida no código, `src/familias/stella-agora.js`):**
1. `stDesenha` desfaz e refaz o `<video>` a cada troca de cena; até o novo carregar, o celular mostra o quadro cinza.
2. A cena troca DUAS vezes por pergunta (pergunta = anotando · correção = olhando) e a aula real faz uma pergunta a cada ~2,9 s, com a
   pergunta seguinte chegando ~0,1 s depois da correção (medido na aula das 20:05: 100 perguntas em 4 min 50 s).

**O que a Stella faz de verdade na aula (`escola/treina.py: aula`):** lê a pergunta com o livro aberto, escreve a resposta (na matéria
"situação" relê a própria escolha uma vez). Quem corrige é o programa; ela NÃO vê a correção. Dono 22:11: "O item 2. É algo que ela
realmente faz no momento?" → não.

**Proposta (o `mudanca.patch`, sobre a v736 — 37 linhas mexidas em stella-agora.js + 1 no style.css):**
- Em aula, UMA cena: anotando (calculadora nas contas), a aula inteira. "Olhando o painel" fica guardada para quando ela reler de verdade
  (o exercício de recuperação).
- O vídeo de cada cena nasce uma vez e fica; trocar de cena = mostrar o outro, e só depois de ele ter imagem. Escondido, o vídeo para.
- Não muda: o painel escrevendo, a linha da aula, a resposta com certo/errou, o robô da matéria.

**O filme (`camera-da-stella-hoje-x-proposta.mp4`, 2 voltas de 16 s):** as duas versões construídas de verdade (Hoje = a v736 publicada;
Proposta = a v736 + o patch), filmadas quadro a quadro no simulador no ritmo real, com linhas reais de uma aula. No "Hoje", o quadro cinza
é o RECORTE DA FOTO DO DONO posto depois de cada troca por 8 quadros (0,33 s): o simulador não mostra esse quadro, e a duração é ESTIMATIVA.

**Não testado:** nada no celular do dono; se o WebView dele respeita a troca só depois de carregado (é o que a proposta faz, mas só o
celular prova).

---

## OS TRÊS JEITOS DA ESCOLA (dono 16/12 22:26 e 22:28) — o combinado app × escola · ESPERANDO O "IMPLEMENTAR"

**Palavras do dono:** "tem TRÊS possibilidades: Aula: ela anota e recebe a correção na hora se errar. Prova: Ela faz uma prova longa, e
recebe as correções no final da prova. Recuperação: basicamente um reforço de onde ela tem dificuldade" · "Mas você ja pode preparar
tudo? Pq os três vão existir".

**O que a tela mostra em cada um (só com as cenas já aprovadas — nenhum vídeo novo, nenhum crédito):**

| jeito | ela escrevendo (anotando · calculadora) | ela olhando o painel (olhando) |
|---|---|---|
| Aula | a cada pergunta | só quando errou e a correção chegou; depois volta a escrever |
| Prova | a prova inteira, sem parar | só no fim, as correções uma a uma |
| Recuperação | quando refaz | quando o painel mostra a explicação do ponto difícil |

**A regra num lugar só (`stCena`):** a cena "olhando" aparece quando a escola diz que MOSTROU uma correção a ela — e nunca por outro
motivo. Assim os três jeitos saem da mesma regra, sem um caminho por jeito.

**O que a escola passa a contar em `escola/agora` (o mesmo lugar de hoje, `escola/ao_vivo.py`):**
1. `modo`: `aula` · `prova` · `recuperacao` (sem ele = prova, que é o que roda hoje).
2. um passo novo, `fase: 'correcao'`, no instante em que a correção é mostrada a ela: `f` (a pergunta) · `r` (o que ela escreveu) ·
   `g` (o certo) · `x` (a explicação, quando houver — é o que o painel escreve na Recuperação).
   Aula: logo depois da resposta errada. Prova: depois da última pergunta, uma por erro. Recuperação: antes de ela refazer.
Os passos de hoje (pergunta · resposta · fim) não mudam.

**No app (por cima do `mudanca.patch` desta pasta):** `stCena` devolve "olhando" na fase `correcao`; o painel escreve "O certo" (e a
explicação) nessa fase; a linha da tela diz o jeito ("Aula", "Prova", "Recuperação"). O vídeo que não pisca é o mesmo conserto.

**Depende de fora do app:** a escola fazer a Aula e a Recuperação e contar os dois sinais (sessão da escola); a regra da nuvem aceitar
os campos novos `modo` e `x` e a fase `correcao` (COFRE) — NÃO CONFERIDO se a regra de hoje os recusa.
