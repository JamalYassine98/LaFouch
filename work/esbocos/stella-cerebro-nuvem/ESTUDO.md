# ESTUDO — a Stella como ela é HOJE (ESBOCO 07/12 04:55, pedido do dono 04:49: "só estuda a Stella antes de emendar ou cometer erros graves")
Só leitura, nada mudado. Fontes com arquivo:linha.

## O que o dono decidiu que ela é
- 28/11 21:51 o PC é "o 3º motor"; 03/12 10:35 "o PC é um potenciador — eles ficam mais fortes"; 05/12 07:09 "se o PC está disponível, usa o PC;
  se não, a nuvem" (para o PENSAR) · 05/12 06:39 a colmeia (cérebro + escada PC→Groq→Haiku→Sonnet→Opus, caderno único) · 05/12 14:31 "UM
  CÉREBRO SÓ — a Stella é a IA, o Argus é parte dela" · 05/12 23:54 B8: PC fora → a nuvem liga a mesa com o Groq grátis, "um Argus só" ·
  07/12 04:21 "é um Argus só" · 04:45 "o cérebro é dela" · 04:47–04:48 "ela MORA na nuvem e fica mais forte com o PC; se o PC desligar ela
  enfraquece mas continua trabalhando".

## Onde cada parte mora hoje (PC = D:\Stella\central, casa.pc_central)
| Parte | Onde | Fonte |
|---|---|---|
| Pensar (escada) | PC: Ollama qwen3-vl:8b (só no PC) · Groq (chave SÓ no PC) · pagos | cerebro/escada.py:8,15-21 |
| Caderno (BASE.md) | no projeto (git); a nuvem leva cópia congelada da imagem | cerebro/caderno.py:7,15 |
| Aprendizado (casos, lições) | **disco do PC** | cerebro/aprende.py:3,17-18 |
| Memória das conversas | **disco do PC** | cerebro/memoria.py:5,13 |
| Presença | nuvem (RTDB presenca/<robô>/pc|nuvem) | central/ponte_stella.py:166-205; lugar.py:76 |
| Máquinas, cotas, pendências | nuvem (Firestore) | ponte_stella.py:102-156; cerebro/cotas.py:2-6 |
| Pedidos (conversa do escritório) | nuvem, mas só a ponte do PC atende | ponte_stella.py:354-377; functions/teste-stellamesa.js:36 |

## Onde o desenho de hoje contradiz a regra ("mora na nuvem; PC desligado = mais fraca, mas trabalhando")
1. Aprendizado e memória no disco do PC → o corpo da nuvem (B8, lugar.py:19 CX=/tmp/stella-mesa) nasce sem lições e sem memória e perde o que aprende.
2. As chaves (Groq) só no PC (escada.py:8); o trabalho stella-mesa não recebe o Groq (sobe.sh:19) → na nuvem talvez nem o Groq pense
   (cairia no "Recebido… o Claude responde", vigia.py:204). A CONFIRMAR com a NUVEM (Secret Manager B5 do argus-nuvem/ESBOCO.md:35,67).
3. O escritório só é atendido pela ponte do PC: PC desligado = o escritório não responde (deveria responder mais fraco).
4. O caderno de vereditos grava no checkout de quem roda (caderno.py:15,79): na nuvem se perde.
5. A imagem da nuvem não leva docs/ nem os retratos: sem STATUS, APP-MAPA e caminhos (Dockerfile:10; sobe.sh:12-14).
6. stellaAprendizado (D3, aprovada 02/12 12:49) existe na nuvem e nunca foi usada; as regras só cabem {robo, licao, quando} (firestore.teste.rules:186-194).
7. Comentários que dizem o contrário da regra: aprende.py:3 e memoria.py:5 ("mora no PC").

## O que isso pede (para o dono decidir a ordem)
A. O cérebro (aprendizado + memória + vereditos) mora na nuvem — uma porta de guardar só; o PC guarda cópia (rápido, e sem internet não perde).
B. A escada na nuvem: o Groq com a chave no cofre da nuvem (B5), para a Stella pensar com o PC desligado.
C. O escritório atendido também pela nuvem quando o PC está fora (como a mesa no B8).
D. A imagem da nuvem com o que o Argus precisa saber (STATUS, APP-MAPA, caminhos) — ou ler isso da nuvem.
