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
