# Conversar com o Argus sem código — na Sala dele e na Mesa de reunião (ESBOCO 05/12/2026)

Pedido do dono (15:39–15:41): "eu não deveria poder falar com o Argus lá na sala dele, em vez de ter que te conectar toda vez?" ·
"prepare tudo que falta para eu poder interagir com ele na mesa de reunião e no escritório dele, dali eu falo com a app".

## Já aprovado (não muda nenhuma tela)
- **Sala do Argus no celular** — APROVADA 03/12 14:17 (`work/esbocos/salas-celular/esboco_sala_argus_final.png`; Fila: sala-argus-1 e
  sala-argus-2, montáveis prontos): o trabalho como cena, a fila do dia, Pendências ⌄ | Mesa de trabalho ›, **a conversa embaixo**
  ("Fale com o Argus…", 03/12 14:17).
- **Mesa da S.T.E.L.L.A** — ajuste aprovado 03/12 07:57, com a caixa "Fale com a Stella…" (03/12 08:40). Na Mesa de reunião, quem
  responde hoje é o Argus (o primeiro robô; os outros entram quando nascerem).
- A conversa usa o MESMO caminho que o "Ligar laboratório" já usa (stellaPedidos com o crachá do dono) — nada de código de sala.

## O caminho (um só, para os seis robôs)
1. **APP** — o dono escreve na caixa da Sala do Argus (lugar `sala`) ou da Mesa (lugar `mesa`) → o app cria
   `stellaPedidos {para: 'argus', de: 'dono', acao: 'conversa', ordem, estado: 'novo', dados: {texto (1–500), lugar: 'sala' | 'mesa'}}`
   e mostra a mensagem do dono na hora; espera o pedido mudar para `feito` (o mesmo jeito que a tela Vozes espera a voz) e mostra a
   resposta (`resposta` = JSON `{texto, degrau}`) como fala do Argus. `falhou` = "O Argus não respondeu agora." · PC desligado = o
   pedido espera e a caixa diz "o Argus está fora (PC desligado)" pelo sinal de vida que a Central já tem (stellaMaquinas/pc).
2. **NUVEM** — a ação `conversa` entra na lista fechada: só `para: 'argus'` por enquanto (depois cada robô que nascer), `dados` exatamente
  `{texto: string 1–500, lugar: 'sala' | 'mesa'}`, quem cria é só o dono (e a sessão com passe, como as outras), não mexe na loja
  (fora da lista MEXE); quem responde é o crachá do PC (estado `recebido` → `feito` | `falhou`, `resposta` ≤ 2000).
3. **ESBOCO (FEITO, PC)** — a ponte atende `conversa`: a Stella pensa no jeito do Argus (a ficha dele, ONDE ele está — escritório ou
   Mesa —, a conversa recente daquele lugar guardada no PC), só os degraus grátis (o PC, o Groq); fora do ar = "Senhor, não consegui
   pensar agora…" (nunca fica mudo). Com conversa acontecendo a ponte olha a cada 3 s (por 2 min), senão a cada 15 s.
   Prova: work/stella/provas/prova_plantao.py casos 21 (105/105).

## O que NÃO muda
Nenhuma tela além das já aprovadas; o Argus só olha e conta (não muda app nem dá selo); só o mundo de teste (lafouch-teste).

## Depois (com o dono)
A voz do Argus nas respostas (Argus 100%) · o laboratório compartilhado (as mãos dele no aparelho dele) · os outros robôs na Mesa.
