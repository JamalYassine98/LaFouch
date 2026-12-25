# A BIBLIOTECA COM O MATERIAL DE ESTUDO DENTRO (dono 24/12/2026 23:25: "Proponho juntar o material de estudo com a biblioteca de forma organizada")
ESBOÇO, esperando o dono. Nada no app.
- `1-hoje-e-proposta.jpg`: hoje dois lugares (Biblioteca e Material de estudo) × um lugar só. `2-dentro-de-cada-caderno.jpg`: tocar num caderno e numa aula. O app de verdade (v790) com os números do PC de 24/12 23:27.
## O que muda
- **Central Stella:** dois lugares, não três: Biblioteca ("19 cadernos · 155 aulas para estudar") e Boletim. O Material de estudo sai da lista.
- **Biblioteca:** cinco estantes com o nome na madeira (Línguas · A loja · O mundo · Números e máquinas · Dela). Embaixo de cada caderno: quanto ela já escreveu e quantas aulas há a estudar nele. A matéria que ela ainda não abriu já está lá, em branco. Em cima, o que ela estuda agora e o botão (Começar · Pausar · Continuar); o rascunho "para o senhor ler", quando há, fica logo abaixo.
- **Tocar num caderno:** a tela dele: o caderno aberto onde ela parou (tocar abre grande, como hoje) e, embaixo, "Para estudar", com as aulas dele. Caderno de várias matérias (Conversa, Palavras): cada matéria na sua dobra; as conversas da folha moram no caderno Conversa.
- **A aula:** a tela de hoje; o voltar leva ao caderno dela.
## FUNDAMENTO
- Uma biblioteca de verdade arruma por ASSUNTO, com o nome na estante; o que se lê e o que se escreve de um assunto ficam juntos.
- "Cada coisa existe uma vez só, e o lugar diz o que ela é" (dono 15/12): hoje Português mora em dois lugares, com o caderno num e as 16 aulas no outro.
- Regra 16: caderno = lugar (›, tela própria com o voltar); matéria dentro dele = ler (⌄, abre ali). Regra 15: um botão só para o estudo, o mesmo dos Controles.
- As 8 matérias novas não apareciam na Biblioteca: agora dá para ver a biblioteca crescer.
## O que se conserta junto
- A etiqueta "Interpretação" saía da capa · os cadernos novos repetiam a cor · títulos de aula compridos eram cortados (agora o nome numa linha e o que vem nela na outra) · "(espanhol)" repetido em cada aula do caderno de Espanhol.
- `caderno_de` não conhecia a matéria que ainda não nasceu (o caderno dela ficava com o nome da pasta): passa a ler por `diz_a_materia`, como o resto.
## COMO FAZER (mudanca.patch entra limpo no app v790)
- **PC:** um arquivo novo, `work/stella/escola/ESTANTES.txt` (uma linha por estante: "Línguas: Português · Espanhol · …"): o único lugar que diz qual estante, em que ordem. `aula_ao_vivo` o lê e conta em `escola/caderno/estantes`; caderno que não está nele entra na última. As aulas e as conversas do material levam o caderno (`c`).
- **Nuvem de teste:** a regra aceita `caderno/estantes` e o `c` do material.
- **App:** `renderStCad` (a tela do caderno) no lugar de `renderStMat`; `stcad` no lugar de `stmat` em tudo; a ordem que morava no app (`CD_ORDEM`) sai: quem diz é o PC.
- **Ordem de ir ao ar:** a regra → o PC → o app.
## Aprovados que estão aqui dentro
A biblioteca e o caderno grande (v781) · a pergunta espaçada (v787) · a página inteira (v788) · o material na folha · os Controles da Stella (v746) · a cena de escutar (v790).
