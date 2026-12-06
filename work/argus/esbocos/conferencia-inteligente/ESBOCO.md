# CONFERÊNCIA INTELIGENTE DO ARGUS (ESBOCO 06/12 20:2x — dono 20:12–20:16: "assim não precisa dar conferência completa toda vez")
Hoje: todo selo exige a COMPLETA (a da v655 levou 246 min). O A4 aprovado em 02/12 já previa isto e ficou faltando
(motor/escolha.py: "Falta: as telas cujo CÓDIGO o commit mexeu, pela cobertura de cada tela").

## Prova de conceito (feita, mapa_poc.py sobre a v655 do ramo da APP, mapa_poc_v655.json)
O Chrome diz, LINHA por linha, o código que rodou em cada tela (e as regras de CSS usadas). Em 5 telas (Início, Peças, Ajustes,
Câmbio, Clientes): ~8.100 linhas de código rodam; ~4.200 rodam em TODAS (o núcleo) e cada tela tem as suas (Início 513 linhas só
dela, Ajustes 347, Câmbio 266, Clientes 189, Peças 30). Mexeu no núcleo = todas as telas; mexeu numa tela = só ela. Funciona.

## Como fica (em 4 partes; cada uma com prova e o ok do dono)
1. O MAPA: na completa, o Argus grava por tela as linhas de src/ que rodaram e as regras do style.css usadas (dados/mapa_telas_app.json,
   com o commit). Só grava; não muda selo nenhum.
2. A ESCOLHA: no commit novo, o git diff desde o último selo completo dá as LINHAS mexidas → as telas cujo mapa contém alguma delas
   + o grupo fixo (abertura, Início, navegação) + as que mais quebraram (o que a rápida já faz). Volta COMPLETA sozinha quando:
   não há selo completo antes · arquivo novo ou fora do mapa · build.js/index.html/sw.js de verdade (não só o número da versão) ·
   mais de N telas escolhidas (então a completa sai quase igual).
3. O SELO INTELIGENTE: a rodada escolhida passa em TUDO que a completa faz nessas telas (autoprova, versão, tests/run.py, comparador,
   toques, medidor) → selo "inteligente sobre <commit do selo completo>". O selo.py aceita; publicar segue igual (regras 20/21).
   PROVA antes: defeito plantado numa tela → a inteligente escolhe essa tela e TRAVA; defeito no núcleo → escolhe todas; CSS de uma
   tela só → só ela.
4. A COMPLETA DA NOITE: uma por dia sozinha, para o que escapou (rodada agendada = gasto de máquina: só com a autorização do dono, regra 23).
Ganho esperado: mudança de uma tela = minutos, não horas.
