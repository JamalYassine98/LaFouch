# ESCRITÓRIO DO ARGUS — um Argus só na tela (dono 07/12 04:32 "Sim esboço"; pedido 04:22 "a sala está toda bugada… não tem olhos")
Base: app/atualiza-ao-vivo 0236a38f9 (v667). Montável: `mudanca.patch`. Fotos: `esboco_escritorio.jpg` (Hoje × Proposta: na Reunião · no PC · fora do ar).

## Causas (achadas no código, 04:32)
- "fora do ar" na Mesa da Stella: o app NUNCA preenchia S.stellaPres (ninguém lia presenca/<robô>/<pc|nuvem>, que o PC e a nuvem escrevem
  no banco ao vivo do teste) → o Argus aparecia sempre fora do ar.
- "Em repouso" e olhos vazios no escritório: renderSalaArgus só olha a RODADA de conferência (S.argusRodada); o trabalho dele na Reunião
  não chegava lá.
- Os 8 pontinhos NÃO são defeito (os 8 olhos aprovados; o carrossel mostra 3).

## Proposta (o jeito natural, um lugar só)
- A presença de verdade: `stLePresenca()` lê presenca.json com o login do dono (a regra já deixa) → S.stellaPres {argus:'pc'|'nuvem'|''};
  roda com o escritório aberto (15 s) e junto da leitura das pendências da Stella (Mesa, Central…).
- O estado do escritório: Conferindo / Selo dado (como hoje, quando há rodada) → senão **Na Reunião** (ele está na mesa) → **No PC** /
  **Na nuvem** (presença) → **Fora do ar** (apagado: borda da linha, letra apagada).
- Na Reunião, o olho da vez mostra a CÂMERA dele (reuImagem — o mesmo lugar da Reunião: vídeo ao vivo, senão a foto) e a linha diz
  "Na Reunião · <tela>"; tocar nele = ir à Reunião (lugar ›).
- As telas que mostram as câmeras da mesa viram UM lugar só: `reuCamVista()` (Reunião, câmera ampliada e escritório) — usado pela leitura
  das câmeras, pelo vídeo e pelo redesenho (antes eram 3 cópias de `S.view === 'reuniao' || S.view === 'reucam'`).
- Fica para conferir no celular: a tela encolhida e a resposta cobrindo as Pendências (vistas com o teclado aberto) e o topo ao rolar.
