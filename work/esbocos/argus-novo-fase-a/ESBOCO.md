# Argus novo · Fase A — esboço (ESBOCO 02/12 00:5x, pedido do dono 00:48/00:50) · APROVADO pelo dono 02/12 00:59 ("aprovado tudo")
APROVADO: D1 (a), ordem A → C → B, Argus de plantão no PC. Base: o Argus de hoje (work/stella/robos/argus, Partes 0–10) + o aprovado de 01/12 19:47/19:57 e 02/12 00:26.
Meta: a porta COMPLETA do app em ≤ 30 min no PC (a da v642 levou 401 min) e os 3 erros da v642 nunca mais.

## As 6 partes (cada uma com as suas provas; uma de cada vez)
A1 · MUNDO FIXO — um módulo só (`motor/mundo.py` + `js/mundo.js`) usado por TODA abertura (simulador, Android emulado, site):
   · rede: só o endereço da cópia responde; pedido de fora é recusado e anotado; resposta de fora = rodada INVÁLIDA (a trava do
     Android de 01/12 vira a regra única para todos);
   · cada abertura começa LIMPA (armazenamento apagado, a loja do cenário posta de novo) — acaba o vazamento da loja cheia;
   · relógio e sorteio parados (já existem; passam a morar aqui);
   · a letra grande entra ANTES do lfCabe medir (site; no app só 1×).
   Provas: os 3 casos da v642 plantados numa cópia (dado de rede, loja cheia vazando, letra depois do lfCabe) — os 3 têm de ser vistos.
A2 · OLHOS EM PARALELO — o trabalho vira FILAS (tela × modo); até 8 olhos ao mesmo tempo (no PC: 8 navegadores + 1–2 Android).
   Cada item grava o resultado sozinho; o comparador e o selo leem os itens. São as mesmas filas que a Sala vai mostrar.
A3 · RETOMAR APÓS QUEDA — cada item feito fica gravado com (commit, tela, modo, resultado). Rodar de novo no MESMO commit pula o feito;
   commit diferente = recomeça do zero. Selo só com todos os itens do mesmo commit.
A4 · ESCOLHA INTELIGENTE — rápida: só as telas que o commit mexeu (arquivo → telas, pela cobertura que o explorador já mede) + uma
   amostra fixa; completa: TUDO, mas começando pelo que mais quebra, para a falha aparecer nos primeiros minutos.
A5 · ONDE RODA — no PC do dono (Ubuntu do WSL; Android emulado no Windows, com a aceleração, comandado pelo Ubuntu). Mesmo código e
   mesmo selo em qualquer lugar; a rodada anota onde rodou. ARGUS DE PLANTÃO (aprovado 00:59): liga com o Windows e espera PEDIDOS numa
   caixa de entrada na nuvem de TESTES (lafouch-teste; a loja real recusa o Argus); qualquer sessão (e depois a Sala) deixa o pedido
   "confere o commit X", o PC pega, confere e devolve o resultado na mesma caixa; PC desligado = o pedido espera. Ícone ao lado do relógio:
   Pausar · Pausar por 1 hora · Continuar (retoma de onde parou, A3). Instalação: `instalar-argus.bat` na pasta Downloads do dono (dois
   cliques + "Permitir?" do Windows + login Google da conta PRINCIPAL, dona do Firebase, uma vez). O Ollama é ferramenta dele, não a casa.
A6 · ESCADA DE IA + AVISOS — o programa mede tudo; a IA só olha os SUSPEITOS (regra 18). Ordem: PC (qwen3-vl:8b) → Groq → Haiku →
   Sonnet → Opus; sobe só quando o degrau de baixo não resolve. Chaves lidas do PC (nunca no projeto). Avisos: chave vence em ≤ 15
   dias · crédito do Claude baixo · sem crédito = segue com PC + Groq e avisa. A IA NUNCA dá o selo (só o programa).

## Prova própria do Argus novo (aprovada 01/12 19:57)
Defeitos plantados numa cópia do app (todos vistos) · os 3 casos da v642 · Argus velho × novo no MESMO commit: o novo acha tudo o que o
velho acha (ou explica por que era falso) e acaba em ≤ 30 min. Antes de começar: backup `backup-2026-12-02-antes-argus-novo` conferido.

## Depois da Fase A (ordem aprovada 00:54–00:59: A → C → B)
v642 roda no Argus novo → selo → publica. Fase C: a Sala (aprovada 01/12) com a voz (Whisper ouve; Kokoro/Chatterbox falam, grátis no D)
ligada às filas e à caixa de entrada. Fase B por ÚLTIMO: reserva na nuvem do Google (custo aprovado antes; depois da saída do GitHub).

## Decisões do dono (minha recomendação primeiro)
D1 · Android emulado com o PC desligado: ESPERA o PC ligar (APROVADO).
D2 · Reserva na nuvem do Google: Fase B, a ÚLTIMA (APROVADO: A → C → B).
D3 · Onde ficam o código e o STATUS sem o GitHub: fica com a sessão do PC; a Fase A não depende disso.
