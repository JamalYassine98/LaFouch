# TIRAR O LoRA — o estudo, o backup e as partes (TRACO, 18/12/2026)

O dono: "vamos com esse juiz, tira o lora" (17/12 21:47) · "o lora não foi removido completamente" · "Pode tirar o lora enquanto isso" (18/12).
**BACKUP (regra 8):** o ramo `backup-2026-12-18-antes-tirar-lora` (no remoto), conferido: abre, compila e roda (prova_aprende 180/180;
prova_plantao com as mesmas 2 falhas que já existiam, de 148).

## Tudo o que o LoRA toca (lido no código em 18/12)
| Onde | O que faz | Parte |
|---|---|---|
| `cerebro/intelecto/maior.py` | `loras()` e `falta()` (o LoRA "que vale" no cérebro), `liga()` ligava o servidor da conversa com ele; `carregados()`; `anota(lora=, dose=)`; `liga(escola=)` | **1 (feita)**; o que serve só à escola: 2 |
| `central/plantao.py` | trocava o servidor da conversa para CARREGAR o LoRA; a mensagem "com o LoRA de…"; `PLACA_TODA` (o treino dele tira o maior da placa) | **1 (feita)**; `PLACA_TODA`: 2 |
| `escola/mede_lora_conversa.py` | a medida do LoRA dentro da conversa | **1 (feita): foi para `work/obsoletos/lora-18-12/`** |
| `escola/lora.py` (670 linhas) | o treino do LoRA (`treina`, `vigia`), a nota dele (`nota`), a experiência do "não é" (`nao_e`) — e também duas coisas que NÃO são LoRA e outros usam: a aula com correção (`rotula`: as lições do juiz) e a carga do modelo cheio (`carregar`, `espera_o_maior`, `GEMMA`: o estudo do B, `mede_dentro.py`) | 2 |
| `escola/mede_um_intelecto.py` | uma medida com a carga do "passo 2 do LoRA" | 2 |
| `escola/mede_dentro.py`, `escola/juiz.py` | usam a carga do modelo e os dados guardados em `escola/intelecto/lora/situacao/` (as lições e as provas) | 2: só os nomes e os endereços; não são LoRA |
| `escola/supergerar.py` | "a prova guardada do LoRA" (`_da_parte`): é a prova guardada da escola, que o juiz usa — fica; só o nome fala em LoRA | 2: o comentário |
| No PC | o arquivo `cerebro/intelecto/lora/lingua-real.gguf` (o LoRA que "valia") e a pasta `escola/intelecto/lora/` (treinos, notas e também as lições e provas que o juiz usa) | não apago nada no PC sem o dono |
| No app | a Central Stella mostra "Por último: Treino: qual é a situação" (o último treino foi o do LoRA) e a nota "Situação 79" (a da aula com correção de 17/12) | dados, não código: a decidir com o dono |

## PARTE 1 — FEITA em 18/12: a conversa não tem mais LoRA
- O Intelecto maior da conversa nasce PURO: `maior.liga()` não lê mais o LoRA do cérebro; saíram `maior.loras()` e `maior.falta()`.
- O plantão desliga e religa PURO o servidor que ainda estiver de pé carregando um LoRA — só com ninguém a usá-lo, nunca no meio de uma conversa.
  Enquanto isso não acontece, cada pedido continua mandando "dose zero" para o que estiver carregado (a guarda de 17/12 fica até a parte 2).
- A trava: 4 provas novas em `provas/prova_plantao.py` (30j–30m). 152 casos, as mesmas 2 falhas antigas.
- A contagem (linhas com a palavra LoRA · linhas do arquivo), antes → depois: `maior.py` 20 · 275 → 14 · 265; `plantao.py` 10 · 607 → 10 · 606
  (as que sobram são a regra nova "puro", o `PLACA_TODA` e comentários); `mede_lora_conversa.py` 26 · 110 → fora da escola (obsoletos).

## PARTE 2 — ESPERA O DONO (mexe na escola e precisa de um teste com a placa)
1. Separar do `lora.py` o que não é LoRA e ainda serve: a aula com correção (`rotula`) e a carga do modelo cheio — para um lugar com nome certo.
2. Levar para `work/obsoletos/lora-18-12/` o treino, a nota e o "não é" do LoRA, e o `mede_um_intelecto.py`.
3. Tirar do `maior.py` o que só eles usavam (`liga(escola=)`, `anota(lora=, dose=)`, a dose zero e o `carregados()` depois de o servidor estar puro) e do plantão o `lora.py` de `PLACA_TODA`.
4. Conferir com a placa que o estudo do B (`mede_dentro.py estado`) ainda carrega o modelo — ela sai da placa uns minutos.
5. No PC: o que fazer com `lingua-real.gguf` e com a pasta `escola/intelecto/lora/` (as lições e provas do juiz moram lá dentro).

## PARTE 2 — FEITA em 30/12 (CLAUDINHO; dono 07:03: "pode, e deve, é lixo")
- `escola/lora.py` foi inteiro para `work/obsoletos/escola/` (ninguém o importava mais: `mede_dentro.py`, `juiz.py` e `mede_um_intelecto.py` já tinham saído).
- Do `maior.py` saíram `anota(lora=, dose=)` com a dose zero, `carregados()`, `liga(escola=)`/`ligado(escola=)`, `SILENCIO`, `USADO` e `usado()`. Cada leitura deixa de perguntar ao servidor que LoRAs ele carrega.
- Do plantão saíram `PLACA_TODA`, `estudo_pede_a_placa` e `camadas_do_maior`: o Intelecto fica sempre inteiro na placa; de pé fora dela, é religado inteiro com ninguém a usá-lo.
- A trava: os casos 30a–30f de `provas/prova_plantao.py` (rodados sozinhos: 6 de 6).
- NÃO mexido: no PC, `cerebro/intelecto/lora/lingua-real.gguf` e a pasta `escola/intelecto/lora/` (só com o dono).
