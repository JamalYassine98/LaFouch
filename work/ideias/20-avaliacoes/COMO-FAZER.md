# IDEIAS 20 · Avaliações — como fazer (regra 12) · 29/11/2026

Estado: Parte A (inventário) aprovada 14:13 sem a foto da cliente (estudo à parte). Parte B v5 (página da peça) APROVADA pelo dono 29/11 14:46 → entrar na Fila como "implementar" (SITE).
v2 (dono 14:23: "avaliações não tem que ser algo retrátil"): seção SEMPRE à vista logo depois das linhas da peça, antes do vídeo e das sugestões; título Fraunces 500 20 px (como "Você também pode gostar"), 48 px depois das linhas. A v1 (5ª linha ⌄) foi superada.
v3 (dono 14:28 "Sim"): SEM as barras 5★…1★ e sem o filtro (poucas avaliações por peça; luxo mostra só nota e número).
v4 (dono 14:32 "Sim"): SEM o selo "✓ Compra verificada · retirou na loja/delivery" em cada avaliação; o resumo "N avaliações de quem comprou" diz uma vez.
v5 (dono 14:36): ordem linhas → vídeo → Avaliações → Você também pode gostar (sem vídeo: logo depois das linhas).
Arquivos: inventario-avaliacoes.jpg · esboco-20a-peca-avaliacoes.jpg · esboco-20b-avaliacoes-estados.jpg.
Código do esboço: avaliacoes.js (sobre luxo/peca-v6.js = B1 v21), roda-aval.py <fechada|aberta|filtro|poucas|todas>, cap-hoje.py, monta.py, exemplo.json (EXEMPLO).

## Para a SITE (quando virar "implementar"), no jeito natural
1. Uma função só para as avaliações da peça (lf-site.js): pinta a seção "Avaliações" à vista depois do vídeo da peça (sem vídeo: depois das linhas) (família lx-av-), com a regra de estado dentro dela:
   0 avaliações → sem seção · 1–4 → título + "N avaliações de quem comprou", sem nota nem barras · 5+ → título, 4,8 + estrelas e "N avaliações de quem comprou".
   APAGA no mesmo passo: a seção #prv solta no fim, o botão "Escrever avaliação" e o embrulho `var _avP=avalPinta` (linha ~4968) — é remendo.
2. (v3) Sem barras nem filtro. As notas baixas aparecem normalmente na lista (ordem: mais recentes).
3. Lista na página: 3 mais recentes; "Ver todas as N ›" abre uma tela própria (título "Avaliações", "‹ <nome da peça>" alinhado sob o menu, esboço 122).
4. Cada avaliação: estrelas (tinta; vazia no tom da linha) + data dd/mm → nome · cidade → texto (sem selo nem jeito de entrega; a nuvem continua conferindo a compra).
   A nuvem precisa devolver a data (ts) em cada item da função `avaliacao` (GET) — conferir com a NUVEM; nada mais muda na nuvem.
5. Achado da v1 (vale para as linhas que abrem, como "A peça"): a seta aberta deve ser a MESMA ⌄ girada 180° — o ⌃ do texto fica mais alto e desalinha (regra 14 L2). Vai ao dono à parte.
6. Argus: provas de 0 / 3 / 23 avaliações, tela "Ver todas" com o voltar.
Não entra agora: foto da cliente (estudo à parte: Minha conta, política de privacidade, câmeras). Próxima parte: bloco de avaliações no Início.
