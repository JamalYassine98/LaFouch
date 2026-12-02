# O "12" do sino: o "lido" ao ABRIR a tela, não dentro do desenho (ESBOCO 02/12; aprovado pelo dono 15:24, opção 1, com o Câmbio junto)
É a única FALHA da completa de 01/12 (Android: Pendências mostrava 11 e o retrato 12). Base: a v642 (8a8d097). Mudança: `mudanca.patch`.

## A causa
O `renderNotif` marcava os avisos como lidos no FIM do desenho. Só que o `render()` desenha o sino antes da lista, então o sino
saía com o número velho até o próximo redesenho. O Android redesenha uma vez a mais ao abrir, e por isso o número trocava sozinho.
O defeito existe desde o primeiro sino (dono 15:21).

## O jeito natural (regra 12)
- **Um lugar só:** `AO_ABRIR` / `AO_SAIR` (em `src/40-formatos-venda.js`, junto da tabela das telas). O `setView` chama os dois ANTES de desenhar, só quando a tela muda.
  - `AO_ABRIR.notif` marca os avisos do histórico como lidos (em `89-notificacoes.js`). Sai a marcação de dentro do `renderNotif`: desenhar nunca muda nada.
  - `AO_SAIR.fx` esquece o "visto" do Câmbio (em `97-cambio-aba.js`). Sai o caso especial `if (v !== 'fx') S._fxVisto = 0` do meio do `setView`. O comportamento é o mesmo.
- **O que muda para o dono:** um aviso que chega enquanto ele olha Pendências conta +1 no sino até ele sair e voltar.
- **Retrato:** `retratos/app/app-pendencias-notif.json` passa de 12 para 11 no sino, nos dois temas. O 12 era o defeito.

## Prova (Argus) · `prova.py`
- Ao abrir Pendências, o número do sino no 1º desenho tem de ser igual ao de depois de redesenhar, no celular do dono e no PC 1440.
- O Câmbio tem de fazer visto → sai → volta = 1 → 0 → 1.
- Resultado: na v642 de hoje, 12 × 11 (FALHA); com o conserto, 11 × 11 nos dois aparelhos; o Câmbio, 1 · 0 · 1 nos dois.

## Vai também para
A Mesa de comando (`mesa-lab`) e os Esboços no celular (`esboco-no-celular`): o mesmo trecho do `renderNotif`. Os dois são remontados com o conserto.
