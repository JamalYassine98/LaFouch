# A VISITA — como fazer (APP) · montável: visita.patch sobre origin/app/atualiza-ao-vivo (f8a3c422d) · aprovado 06/12 19:41
Fotos do código real com o patch: esboco_visita_montavel.jpg (fotos_visita2.py). Jeito natural (regra 12), um lugar só:
1. 40-formatos-venda: `emVisita(v)` — a lista única das telas que são visita (reucam, argcam), ao lado de semBarra.
2. 90-navegacao: o setView põe `html.visita` (como põe html.semBarra).
3. CSS (bloco "A VISITA" no fim do style.css): a câmera (.saCam) ocupa a tela inteira; saem topo, barra, faixa e o cabeçalho da tela;
   o "‹ voltar" da navegação (.nvVs) vira a pílula; --chao sobe a conversa redonda e o balão acima da barra da pessoa.
   SAI no mesmo passo: a medida do quadro pequeno (#v-reucam .saCam 236×480) e o espaço da conversa presa na câmera aberta.
4. 97-reuniao-teste: a conversa fica presa só na Reunião (doca); na visita é o botão redondo; a resposta de quem você visita vem em
   balão (.vsBal) — reuFala vale também na reucam para a pessoa visitada; o renderReuCam perde o cabeçalho (vira a pílula).
5. Escritório do Argus (argcam): o aviso dele vira o mesmo balão; a lista da rodada fica na Sala (não tampa a visita).
Trava (Argus): reucam e argcam com html.visita = .saCam do tamanho da tela, sem #mainnav/.logo-top/#canalFaixa visíveis, .nvVs à vista.
Testado só no simulador (celular do dono); falta aparelho real.
