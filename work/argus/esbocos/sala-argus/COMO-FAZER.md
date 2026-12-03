# Sala do Argus no celular · PARTE 1 (montável)

Aprovado pelo dono em 03/12 14:17 (`work/argus/esbocos/salas-celular/esboco_sala_argus_final.png`; vídeos `argus_camera_tocando.mp4` e `argus_camera_aviso.mp4`; fundamento da casa: docs/MEMORIA-PROJETO.md 03/12 14:12). Ajuste do dono 14:35: sem "escuro" e sem "1×".

Base: `base.txt` (ramo app/atualiza-ao-vivo, commit da Mesa fatia 1). Montar: `esboco.prepara('sala-argus')` = base + `mudanca.patch` + `node build.js`.

## O que entra (jeito natural, regra 12)
1. **Uma tela própria para a sala** (`argus`, "Sala do Argus") e outra para a **câmera ampliada** (`argcam`, "Olho"): registradas na lista única das telas (40-formatos-venda), uma `<div class="view">` cada (index.html), desenhadas no render único (99-render).
2. **Família nova num arquivo só**: `src/89a-sala-argus.js` (renderSalaArgus, renderArgCam) e um bloco só no CSS ("SALA DO ARGUS", classes `sa*`).
3. **Tocar no Argus na Mesa** (ACT.msVer) abre a sala; os outros robôs continuam no escritório até a sala de cada um chegar. `ACT.saOlho(n)` = câmera ampliada; `ACT.saPend` = Pendências abrem no lugar (⌄). Os voltar saem da pilha (‹ Stella, ‹ Sala do Argus).
4. **Stella sem topo e sem barra** também na sala e na câmera, e no azul da Stella: as duas telas entram nas MESMAS regras que já valem para mesa/central (nada de regra nova ao lado).
5. **Dados honestos**: a rodada ao vivo é `S.argusRodada` (parte 2, nuvem). Sem ela: "nenhuma conferência agora", "Em repouso", olhos livres; Pendências = as do Argus que o app já tem (itensMesa).
6. A **Mesa de trabalho** do Argus leva aos Ajustes (até o dono elaborar).

## Fica para depois
- Parte 2: o Argus avisa a nuvem a cada passo (telas, toques, avisos, olho da vez, fotos do aviso, selo) e a sala mostra ao vivo (o app real dentro do olho, o cursor tocando, amarelo parado, Fotos do aviso: uma de cada vez | comparar arrastando).
- Parte 3: a conversa com ele (112b).

## Conferido aqui (simulador, escuro, letra 1×, 407×832)
Mesa → Argus abre a sala (cabe na tela: 825 de 832) · Pendências abre e fecha · tocar no olho abre a câmera com "‹ Sala do Argus" · voltar volta à sala. Fotos: `foto_sala.png`, `foto_sala_pendencias.png`, `foto_camera.png`. Nada em aparelho real.
