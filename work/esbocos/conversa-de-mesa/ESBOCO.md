# ESBOÇO — a conversa de mesa: quem responde (dono 20/12) — esperando o dono
O dono: "às vezes tô falando com a Stella e o Argus responde, precisamos elaborar bem, pq quando os 6 robôs estiverem prontos [é] para justamente
ter uma conversa organizada" · "já existe o sistema de conversa, só temos que melhorar como eles recebem" · "esse ler tudo também é complicado" ·
"imagina uma reunião de mesa, ou uma conversa de whatsapp em grupo" · "Exato, isso vai reduzir MASSIVAMENTE o custo".

## A ideia (a mesa)
Todos estão na sala e a conversa é UMA. A frase é ouvida UMA vez (o Intelecto, que já lê toda frase). Quem responde sai, nesta ordem, de:
**o nome → a fala arrastada → o assunto (a ficha que bateu diz de quem é) → quem estava falando.** Quem não é chamado fica calado e não gasta.
O que não é de ninguém, a Stella pega (ela conduz a mesa). "Todos, …" = um de cada vez, cada um vendo o que o anterior disse.
O custo não cresce com a mesa: uma leitura por frase, com 2 ou com 7.

## O que o código tem hoje (estudado 20/12)
- **O app decide para quem é** (`chatPara`, src/nucleo/chat-unico.js): os nomes no começo, vários nomes, a fala arrastada (`cit`) e "sem nome: quem
  estava falando" — mas esta última só conhece os robôs da mesa (`CHAT_ROBOS`): a Stella cai no Argus. E o app NÃO conta ao PC: todo pedido vai
  "para argus".
- **O PC decide de novo, pelo texto** (`trabalho.com_a_stella`: o nome dela abre a frase). A mesma decisão em dois lugares — e os dois esquecem a Stella.
- **O caderno é um por robô** (`memoria/conversa.py`: `<caixa>/memoria/<robô>.jsonl`; cada linha já diz `robo`, `de`, `em`, `texto`). O fio
  (`bibliotecaria.fio(robo)`: 4 falas, 10 min) lê só o caderno daquele robô: o Argus não vê o que a Stella acabou de dizer.
- **Toda ficha tem dono** (`oficio`: argus · stella · semp · … · todos). A bibliotecária traz só as do robô que responde + as de todos
  (`bibliotecaria.py`: o filtro por `oficio`); chamada com "todos", ela não filtra.
- Só o Argus e a Stella conversam hoje (a regra da nuvem, o app e `ponte_stella._conversa`).

## As partes (uma de cada vez, cada uma testada com o dono)
**1 — Para quem é: decidido UMA vez e DITO ao PC.** O app decide (a regra dele, agora com a Stella no "quem estava falando") e o pedido leva
escrito para quem é; o PC obedece. Sai a decisão repetida do PC pelo texto (`com_a_stella` fica só para quem não manda o campo: a Reunião por voz).
Mexe: app (`chatPara`, `chatPede`), a regra da nuvem de teste (o campo novo no pedido de conversa), `ponte_stella._conversa`. Conserta já o defeito da foto.
**2 — O fio é da CONVERSA, com os nomes.** `bibliotecaria.fio` passa a ler as últimas falas da conversa (os cadernos juntos pela hora — nada
muda de lugar, nada é copiado), cada uma com quem disse: "o dono: … | a Stella: … | o Argus: …". O mesmo tamanho de hoje (4 falas, 10 min).
A aula do fio (situacao/03, montar-frase/04) ganha a linha "quem disse o quê". Mexe: `bibliotecaria.fio`, `maior.a_conversa`, as 2 aulas.
**3 — O assunto diz quem responde.** Sem nome e sem fala arrastada: o Intelecto lê a frase UMA vez com as fichas de quem está na mesa; a ficha que
bate diz o dono. É de todos (ou de quem estava falando) → responde quem estava falando. É de outro → responde o dono do assunto (o balão é dele).
Nenhuma bate → a Stella. Mexe: `aprende.pronta`/`vigia.atende` (quem responde sai da ficha), o app (o balão troca de dono quando a resposta chega).
**4 — "Todos, …".** Um de cada vez, na ordem da mesa (S.T.E.L.L.A), cada um com o fio que já inclui o que o anterior disse.
**5 — Os outros robôs entram na conversa** (Semp, Titan, Elia, Lulinet, Laulinet): quando cada um nascer — a regra já estará pronta para eles.

## O que o dono decide
a) Na parte 3, quando o assunto é de OUTRO: ele responde direto (como numa mesa), ou quem estava falando avisa antes ("Isso é com o Semp, senhor")?
b) Quando nenhuma ficha bate e não há nome: a Stella pega (proposto) — hoje é o Argus.
c) A ordem do "Todos": a da mesa (S.T.E.L.L.A)?

## Não conferido
Nada foi rodado: é leitura do código. A regra da nuvem para o campo novo e o tamanho do fio com 7 na mesa só se veem ao fazer.
