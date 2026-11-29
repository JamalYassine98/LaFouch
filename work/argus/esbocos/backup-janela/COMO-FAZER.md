# Janela "Arquivo de backup" em linhas (ESBOCO 29/11, ponto 3a; desvio D06) — esperando o dono
Esboço: `esboco.jpg` (Hoje v641 × Proposta, escuro e claro). Mudança: `mudanca.patch`.
Aprovados incluídos: 86 v2 (linha), 84 (ícones traço 1,6), 83 (sem texto explicativo), regra 15/16 (tarefa = janela, sem ›), 101.
Comparador (os dois temas iguais): SAI "Voltar no tempo" (e a frase dele e o "›" solto), o título "Backup", "Nenhum backup feito ainda.", os 2 botões grandes · ENTRA as linhas "Exportar · nenhum backup ainda" e "Importar · trocar os dados pelos de um arquivo". Importar continua pedindo "Importar um backup?" (testado).
Como fazer (regra 12):
1. `src/59-seguranca.js` `backupHtml()` passa a desenhar as duas linhas da família (`.nvLista .nvL`, sem `›`), com o estado do último backup na frase do Exportar (`nDias`).
2. `src/97z-voltar-tempo.js`: SAI o embrulho `var _bhVT = backupHtml; backupHtml = function(){…h.replace(…)}` (remendo proibido pela regra 12: embrulho de função + troca de texto do HTML de outra família). "Voltar no tempo" já é uma linha da dobra Cópias e nuvem.
3. Os dois ícones (exportar/importar) entram no conjunto único de ícones (84), não escritos soltos como no esboço.
Prova nova no Argus: a trava dos remendos acusa `var _x = x; x = function` e `.replace('<section` sobre HTML de outra família.
