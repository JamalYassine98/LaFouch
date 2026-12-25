# A BIBLIOTECA COM O MATERIAL DE ESTUDO DENTRO (dono 24/12/2026 23:25: "Proponho juntar o material de estudo com a biblioteca de forma organizada")
**APROVADO 24/12 23:56**, com um botão de estudar só (dono 23:52: "gostei da sua proposta mas por que temos dois botões de estudar?" · 23:55: "Por que o botão de estudar fica na biblioteca e não nos controles?"). No Teste: v791.
- `1-hoje-e-proposta.jpg`: hoje dois lugares (Biblioteca e Material de estudo) × um lugar só. `2-dentro-de-cada-caderno.jpg`: tocar num caderno e numa aula. `3-um-botao-de-estudar.jpg`: o botão na Biblioteca, e os Controles sem ele. O app de verdade com os números do PC de 24/12 23:27.
## O que muda
- **Central Stella:** dois lugares, não três: Biblioteca ("19 cadernos · 155 aulas para estudar") e Boletim. O Material de estudo sai da lista.
- **Biblioteca:** cinco estantes com o nome na madeira (Línguas · A loja · O mundo · Números e máquinas · Dela). Embaixo de cada caderno: quanto ela já escreveu e quantas aulas há a estudar nele. A matéria que ela ainda não abriu já está lá, em branco. O rascunho "para o senhor ler", quando há, fica em cima das estantes.
- **O estudo, em cima da Biblioteca, e só ali:** o que ela estuda agora e o botão: Começar · Pausar · Continuar. Pausado, aparece também "Cancelar estudo" (pergunta antes, como sempre). O PC desligado: o botão apagado, com o motivo. Quem espera o PC diz que espera ("Pausando…").
- **Controles da Stella:** ficam as Animações, as Vozes e o Religar. O bloco Estudo sai.
- **Tocar num caderno:** a tela dele: o caderno aberto onde ela parou (tocar abre grande, como hoje) e, embaixo, "Para estudar", com as aulas dele. Caderno de várias matérias (Conversa, Palavras): cada matéria na sua dobra; as conversas da folha moram no caderno Conversa.
- **A aula:** a tela de hoje; o voltar leva ao caderno dela.
## FUNDAMENTO
- Uma biblioteca de verdade arruma por ASSUNTO, com o nome na estante; o que se lê e o que se escreve de um assunto ficam juntos.
- "Cada coisa existe uma vez só, e o lugar diz o que ela é" (dono 15/12): Português morava em dois lugares, com o caderno num e as 16 aulas no outro.
- **Um botão só, junto do que ele muda.** O guia da Apple (Settings) deixa nos ajustes o que vale para o app inteiro e quase não muda, e põe a opção de uma tarefa na tela dela; o do Android (Settings) diz o mesmo da ação usada com frequência. Controles = como ela funciona; Biblioteca = o que ela estuda. O botão nasceu nos Controles (19/12) quando a Biblioteca não existia; o "Começar" foi para o Material em 22/12 e o "Pausar" ficou nos dois.
- Cancelar só com o estudo pausado: o que se desfaz fica longe do dedo, e a linha não muda de altura (era a do nome da aula).
- Regra 16: caderno = lugar (›, tela própria com o voltar); matéria dentro dele = ler (⌄, abre ali).
- As 8 matérias novas não apareciam na Biblioteca: agora dá para ver a biblioteca crescer.
## O que se conserta junto
- A etiqueta "Interpretação" saía da capa · os cadernos novos repetiam a cor · títulos de aula compridos eram cortados (agora o nome numa linha e o que vem nela na outra) · "(espanhol)" repetido em cada aula do caderno de Espanhol.
- `caderno_de` não conhecia a matéria que ainda não nasceu (o caderno dela ficava com o nome da pasta): passa a ler por `diz_a_materia`, como o resto.
## COMO FOI FEITO (mudanca.patch = a mudança da v790 para a v791)
- **PC:** `work/stella/escola/ESTANTES.txt` (uma linha por estante: "Línguas: Português · Espanhol · …"): o único lugar que diz qual estante, em que ordem. `aula_ao_vivo.estantes` o lê; caderno que não está nele entra na última. As estantes vão junto com o material (`escola/material/estantes`), numa escrita só: a tela nunca tem a aula sem o caderno dela. As aulas e as conversas levam o caderno (`c`).
- **Nuvem de teste:** a regra aceita `material/estantes` e o `c` das aulas e das conversas; sai `controles/folha` (quantas coisas esperam: ninguém mais lia).
- **App:** `renderStCad` (a tela do caderno) no lugar de `renderStMat`; `stcad` no lugar de `stmat` em tudo; `bbEstudo` = o botão, um só; a ordem que morava no app (`CD_ORDEM`) sai: quem diz é o PC.
- **Ordem de ir ao ar:** a regra → o PC → o app.
## Aprovados que estão aqui dentro
A biblioteca e o caderno grande (v781, v782) · a pergunta espaçada (v787) · a página inteira (v788) · o material na folha (v785) · os Controles da Stella (v746) · a cena de escutar (v790).
