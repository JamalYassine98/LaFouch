# Mesa · parte 3 — A CÂMERA de cada um na Reunião (contrato fixado pela ESBOCO 05/12/2026 22:1x)

A Reunião (aprovada 17:26) mostra a TELA de cada um na mesa, com o PONTEIRO. Este é o cano, num lugar só, para o Argus e para as
sessões (todo aparelho que entrou na mesa pela porta __lfMesa.entra). Não muda tela nenhuma (o desenho já é o aprovado).

## Nuvem de teste (NUVEM — só no lafouch-teste)
- Firestore `salas/{código}/aqui/{SESSÃO}`: `{ sessao, tela (≤ 80), faz (≤ 80), x, y (números 0–100), foto ('' ou
  'salas/{código}/aqui/{SESSÃO}.jpg'), em (número, ms) }` — SÓ esses campos.
  · ESCREVE (cria/sobrescreve): só o crachá da equipe dessa sala (token.sala == código), da PRÓPRIA sessão (token.sessao == SESSÃO
    == campo sessao), com a sala viva. Nunca apaga.
  · LÊ: o dono da sala (o uid que criou) e a equipe dessa sala.
- Storage `salas/{código}/aqui/{SESSÃO}.jpg`: image/jpeg ≤ 200 KB; escreve a mesma pessoa da regra acima; lê o dono e a equipe.
- A faxina por lógica (aprovada 22:02) leva o `aqui` e as fotos junto com a sala anterior.

## App (APP — mudanca.patch da Reunião, src/nucleo/teste-ao-vivo.js + src/97-reuniao-teste.js)
- `window.__lfMesa.aqui({faz, x, y, jpg})` (tvAqui): com o crachá (S.nuvem.equipe) e a sala (TV.codigo), sobe a foto e grava o
  documento, com o login da sessão (nvToken). Fora da mesa: recusa.
- O aparelho do DONO lê `aqui` na mesma ronda de 2 s (tvLeAqui), só com a Reunião/câmera aberta; baixa a foto só quando `em` mudou
  (com o login do dono) e entrega a reuVe(sessão, {faz, tela, ponteiro, foto}) → REU.vistos → as câmeras de sempre.

## Argus (PC — work/stella/robos/argus/maos/camera.py)
- Depois de cada passo das mãos: foto (JPEG ≤ 200 KB) + ponteiro (onde tocou) + o passo, no máximo 1 por segundo, por __lfMesa.aqui.

## Provas
work/stella/provas/prova_camera.py (nuvem de mentira, dois aparelhos: o do Argus manda, o do dono vê a foto e o ponteiro na Reunião).
