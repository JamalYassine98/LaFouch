# Melhorias do Argus · O CÉREBRO (esboço ESBOCO 05/12/2026 — esperando o dono)

Pedido do dono (05/12 14:27–14:28): o cérebro ANTES do veredito ("sem o cérebro não sabemos como ele vai se comportar; o contrário
resolve na raiz"), em paralelo com o teste da parte 1a no PC.

## O que JÁ EXISTE (achado 05/12 14:30 — aprovado em 02/12, Fase A6, e nunca ligado)
- `work/stella/robos/argus/motor/escada.py`: a ESCADA DE IA — PC (Ollama, qwen3-vl:8b, grátis) → Groq (grátis) → Haiku → Sonnet →
  Opus (pagos, conta da loja). `olha(diferença, foto de hoje, foto aprovada)` → {veredito: defeito | igual | nao_sei, certeza, motivo
  em português simples, degrau, caminho}. Sobe de degrau só quando o de baixo não sabe; pula degrau sem chave, sem crédito ou fora do ar;
  soma o gasto e avisa chave vencendo e crédito acabando. **Nunca dá nem tira o selo.** Prova: provas/parteA6_escada.py (servidores de
  mentira, nada se gasta).
- **Ninguém chama a escada**: nenhuma rodada do app ou do site a usa. O cérebro está pronto e desconectado.
- As chaves moram só no PC (GROQ_API_KEY e ANTHROPIC_API_KEY, variáveis do Windows; regra 22). O Ollama está instalado no PC
  (liga com o Windows); o modelo qwen3-vl:8b ainda é preciso confirmar.

## O que falta (ligar, não construir)
**C1 · Ligar a escada na rodada.** Depois do comparador e dos toques, cada achado que é FALHA e tem foto (hoje × aprovado) passa pela
escada **só nos degraus grátis** (PC e Groq — regra 23: pago só com o dono autorizando). O achado ganha uma linha: "o cérebro: parece
defeito/igual (certeza 0,9, Groq): <motivo>". **A FALHA continua FALHA** — o cérebro só explica; quem decide é a regra e o dono.
Sem rede ou sem modelo = "o cérebro não olhou: <motivo>" (enfeite: nunca derruba a rodada — motor/rodada.py).

**C2 · O livro dos vereditos (o cérebro aprende).** Cada achado ganha um número; o dono (ou uma sessão) marca verdadeira / falsa /
não sei com uma frase. O livro mora na casa do Argus (`robos/argus/aprendizado/vereditos.jsonl`), com a foto, o que o cérebro disse e o
que o dono disse. Na próxima rodada, o cérebro recebe os vereditos parecidos como EXEMPLOS antes de olhar ("da última vez, uma
diferença assim o dono disse que era falsa porque…"). Assim ele aprende sem treinar modelo nenhum — e cada acerto/erro dele fica medido.

**C3 · A autoprova que explica e o veredito na tela** (a parte 1b de antes) — feitos já COM o cérebro: a Central mostra a lista, o
cérebro comenta, o dono marca. A tela é esboço próprio (regra 5), depois de C1 e C2.

## O que NUNCA muda
- O selo é só do programa (todas as conferências verdes, regra 18). A IA não aprova nem reprova nada sozinha.
- Nada pago sem o dono (regra 23). As chaves nunca no projeto (regra 22).
- Dados: só o mundo fixo (cópia com dados de mentira) e as fotos das telas de teste vão para o Groq — nada da loja real.

## Antes de ligar (no PC, de verdade — dono 14:26: "se caiu no PC, testa no PC")
1. O Ollama responde e tem o qwen3-vl:8b? (se não: baixar o modelo — download, pede o ok do dono).
2. O Groq responde com a chave do PC e o modelo de visão de hoje? (os nomes de modelo mudam; uma pergunta de teste, grátis).
3. Quanto tempo cada olhada leva no PC (para não deixar a rodada lenta — vai em paralelo com o resto).

## Trava (provas)
- Achado plantado → ganha o comentário do cérebro; a FALHA continua FALHA; o selo não muda.
- Cérebro fora do ar → a rodada termina; o achado diz "o cérebro não olhou".
- Degrau pago nunca é chamado sem a autorização do dono.
- Veredito do dono gravado → a próxima olhada recebe o exemplo.
