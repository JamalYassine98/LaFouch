# Item 8 · ENCAMINHAR O LUGAR (ESBOCO 06/12 19:3x — dono 19:10 escolheu "1. Encaminhar o lugar, mais fácil")
Falha: na mesa, a sessão não vê a tela que o dono aponta (aprovado 05/12 17:26: "Estou aqui, já vejo a sua tela" — não funciona).
Decisão de 05/12 15:27 mantida: ninguém olha os pixels do celular do dono; cada um usa o MESMO app no aparelho dele.

## O que muda (esboco.jpg: Hoje × Proposta, LaFouch Teste v655 do ramo da APP)
1. A SUA FALA LEVA O LUGAR: cada mensagem do dono na mesa guarda onde ele estava ao enviar (a tela, o que estava aberto nela — peça,
   janela de baixo — e a rolagem). Na conversa, embaixo da fala, uma linha pequena "em Peças · Inventário". Nenhum botão novo.
2. A SESSÃO VAI LÁ: a sessão chamada abre o mesmo lugar no aparelho DELA (o mesmo app de teste, os mesmos dados) e olha.
3. VOCÊ CONFERE: a câmera dela na Reunião passa a mostrar o mesmo lugar ("ESBOÇO · Peças").

## Como fazer (jeito natural, regra 12) — o montável vem com o ok da direção
- APP: uma função só lfOnde() (lê o lugar) e lfVai(onde) (volta a ele) — servem também ao Argus e às provas; a fala do dono grava `onde`.
- NUVEM: a regra de salas/<c>/mensagens aceita o campo `onde` (só do dono, ≤ 200 caracteres).
- PC/sessões: o aparelho da sessão (aparelho.na_mesa) faz lfVai(onde) da fala para ele e a câmera manda a foto; a sessão lê a foto.
