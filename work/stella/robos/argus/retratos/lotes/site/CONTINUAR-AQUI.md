# CONTINUAR AQUI — sessão RETRATOS (guardado 29/11 13:25 para a troca de conta)

## Aprovado
- 28/11 08:31: Fase 1 liberada — RETRATOS grava os retratos do SITE como está hoje.
- 28/11 16:55 (lista viva, linha "DONO APROVOU todas as recomendações dos recados da Fase 1"): os 59 retratos do site aprovados; Fase 1 fechada.
  O achado do Ano Novo noite (ícone da conta some do topo) virou conserto na Fila do SITE (não é desta sessão).

## Feito (tudo no main)
- 59 retratos do site de hoje (catalogo 7be4697, versão 1795685498) em work/stella/robos/argus/retratos/site/ — uma por lugar do mapa da porta
  (56 páginas .html + carrinho, conta, peça AC1050 valendo para "p/<peça>"), celular do dono nas 9 temáticas + ligações. Mapa coberto.
- Folhas para o dono: work/stella/robos/argus/retratos/lotes/site/folhas/ (uma por retrato, 9 temáticas). Script: work/stella/robos/argus/retratos/lotes/site/grava_site.py
- 26/11: provas dos consertos do site no Argus (work/stella/robos/argus/setor_site/consertos.py + estragos; prova 7c 26/26). Ver work/stella/robos/argus/LEIA.md.

## Em andamento / próximo passo exato
1. As 59 retratos ainda estão com 'aprovacao' vazia (pendente), embora o dono tenha aprovado em 28/11 16:55. Em 29/11 a máquina
   bloqueou a gravação automática desse campo. Próximo passo: com o OK do dono nesta conta nova, pôr em cada work/stella/robos/argus/retratos/site/*.json
   o campo "aprovacao": "28/11 16:55 — DONO APROVOU todas as recomendações dos recados da Fase 1" (trecho que está na lista viva),
   conferir com motor/retrato.py (valida → 'aprovada' nas 59), commit + push.
2. Se o SITE publicar mudança de tela (ícone da conta no menu, conserto do Ano Novo noite), regravar só os retratos mexidos:
   apagar o .json/.jpg da tela e rodar `python3 work/stella/robos/argus/retratos/lotes/site/grava_site.py 0 1`, depois `grava_site.py folhas`, e levar ao dono.
3. Travas do setor do site ('uma regra só por assunto', .ulin 3× no loja.html): são da ESBOCO (recado de 28/11); só escrever em setor_site/ se ela pedir.
