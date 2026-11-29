# CONTINUAR AQUI — sessão PLANTAS (guardado 29/11 13:25 para a troca de conta)

## Aprovado
- 28/11 08:31: Fase 1 liberada — PLANTAS grava as plantas do SITE como está hoje.
- 28/11 16:55 (lista viva, linha "DONO APROVOU todas as recomendações dos recados da Fase 1"): as 59 plantas do site aprovadas; Fase 1 fechada.
  O achado do Ano Novo noite (ícone da conta some do topo) virou conserto na Fila do SITE (não é desta sessão).

## Feito (tudo no main)
- 59 plantas do site de hoje (catalogo 7be4697, versão 1795685498) em work/argus/plantas/site/ — uma por lugar do mapa da porta
  (56 páginas .html + carrinho, conta, peça AC1050 valendo para "p/<peça>"), celular do dono nas 9 temáticas + ligações. Mapa coberto.
- Folhas para o dono: work/argus/plantas/lotes/site/folhas/ (uma por planta, 9 temáticas). Script: work/argus/plantas/lotes/site/grava_site.py
- 26/11: provas dos consertos do site no Argus (work/argus/setor_site/consertos.py + estragos; prova 7c 26/26). Ver work/argus/LEIA.md.

## Em andamento / próximo passo exato
1. As 59 plantas ainda estão com 'aprovacao' vazia (pendente), embora o dono tenha aprovado em 28/11 16:55. Em 29/11 a máquina
   bloqueou a gravação automática desse campo. Próximo passo: com o OK do dono nesta conta nova, pôr em cada work/argus/plantas/site/*.json
   o campo "aprovacao": "28/11 16:55 — DONO APROVOU todas as recomendações dos recados da Fase 1" (trecho que está na lista viva),
   conferir com motor/planta.py (valida → 'aprovada' nas 59), commit + push.
2. Se o SITE publicar mudança de tela (ícone da conta no menu, conserto do Ano Novo noite), regravar só as plantas mexidas:
   apagar o .json/.jpg da tela e rodar `python3 work/argus/plantas/lotes/site/grava_site.py 0 1`, depois `grava_site.py folhas`, e levar ao dono.
3. Travas do setor do site ('uma regra só por assunto', .ulin 3× no loja.html): são da ESBOCO (recado de 28/11); só escrever em setor_site/ se ela pedir.
