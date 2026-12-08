# O CÉREBRO DA STELLA MORA NA NUVEM (dono 07/12 04:47: "Stella é a colmeia, ela mora na nuvem, e os 6 robôs são potenciados com o meu
# PC — a Stella fica mais forte no meu PC"; 04:45 "o cérebro é dela, o Argus é só um pedaço"). Não é ideia nova: é a regra dele (a escada).
ESBOCO · 07/12 04:50 · por dentro (não muda tela; regra 6b) · com a NUVEM (regras de acesso).

## O erro de hoje
O que a Stella APRENDE e LEMBRA mora no disco do PC (D:\Stella\central\aprendizado: casos.jsonl, licoes.jsonl · memoria\<robô>.jsonl).
PC desligado → o Argus que roda pela nuvem (central/lugar.py, B8) nasce sem lições e sem memória = um segundo Argus.
(Já existe na nuvem `stellaAprendizado` (D3), mas o aprende.py nunca o usou: são dois lugares para a mesma coisa.)

## O jeito natural (um lugar só)
1. UMA porta de guardar do cérebro: `cerebro/guarda.py` — `le(nome)`, `grava(nome, linhas)`, `acrescenta(nome, linha)` — e o aprende.py e o
   memoria.py usam SÓ ela (saem os _le/_grava de arquivo de cada um, regra 12d).
2. A guarda fala com a NUVEM de teste com o crachá do robô (stellaPasse — o mesmo do PC e da nuvem): a Stella MORA na nuvem (dono 04:48:
   "ela mora na nuvem e fica mais forte com o pc, se o pc desligar ela enfraquece mas continua trabalhando"). O PC guarda uma
   CÓPIA para ficar rápido e para não perder nada se a internet cair (escreve aqui e manda quando voltar) — o PC potencializa, não é a casa.
3. A primeira vez: o que já está no disco do PC sobe para a nuvem (nada se perde).
4. NUVEM: as regras de `stellaAprendizado` (casos, lições, pendentes, vereditos) e de uma `stellaMemoria` (falas: {em, robo, lugar, de,
   texto ≤ 500}) — cada robô lê e escreve só o próprio, o dono lê tudo e apaga; emulador.
5. Trava (Argus): prova com uma nuvem de mentira — o que o "PC" aprende o "corpo da nuvem" sabe; sem internet, nada se perde.
