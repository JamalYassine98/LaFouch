# A câmera do PC no balão, sem ligação pendente (v820) — conserto por dentro, nenhuma tela muda

Dono 31/12 11:27 e 15:35: "a câmera não funciona porque tem uma ligação pendente que não foi fechada corretamente".

- CAUSA (app, src/89b-sala-argus-vivo.js): a ligação do vídeo que caía (`failed`/`closed`) só saía da lista `SA_VS` — continuava aberta no celular, e o pedido de filme ficava em `stellaVideoPede/<OLHO>` com a oferta viva; e `saVsBalao` reaproveitava a ligação que sobrou de outro balão (o balão novo ficava em "ligando a câmera…").
- CONSERTO (jeito natural, um lugar só): quem fecha é sempre `saVsFecha` (fecha neste celular e avisa o PC com a oferta vazia); a ligação é do balão que a abriu (`saVsBalao(id, balao)`), a de outro balão é fechada e nasce outra.
- `mudanca.patch`: aplica sobre o ramo app/atualiza-ao-vivo (v819 → v820): src/89b-sala-argus-vivo.js, src/nucleo/comodos.js, docs (APP-COMO-FUNCIONA, novidades), www/sw.js e www/version.json. Depois de aplicar: `node build.js` (monta o www/app.js) e `node build.js --check`.
- No PC sai junto o remendo de 1831d9589 (pesquisa.Camera marcava o pedido pendente como já visto): com a ligação fechada de verdade ele não tem o que tapar.
