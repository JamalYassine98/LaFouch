# Quem fala vem da porta (o dono é o dono; o cliente nunca vira dono)

Estado: **partes 1 e 2 APROVADAS pelo dono em 20/12/2026 22:36** ("aprovado, depois de terminar isso, iremos continuar com o problema do fio da conversa"). A parte 3 espera. Nada implementado ainda. Nada testado.

## De onde veio (as palavras do dono, 20/12)
- 22:24 — "REPARE ISSO, 'CLIENTE INSISTINDO' eu sou O DONO, não sou CLIENTE, isso é grave"
- 22:25 — "esse erro tá se REPETINDO, por que eu JÁ FALEI, anteriormente QUE EU SOU DONO"
- 22:26 — "sim, MAS SEM REMENDO"
- 22:31 — "imagina um cliente com poderes administrativos de dono? Ele pode simplesmente derrubar ou DESTRUIR tudo"
- 22:34 — "eu estou CONECTADO, na minha conta, então, POSSO SABER pq não sou dono?"
- 18/12 (na casa.py): "o site é puros clientes · o app é meu, de dono" · "ninguém vira dono por esquecimento"

O caso que mostrou: 20/12 22:12, "Sim, mas desta vez você vai implementar" foi lida como "insistir só dessa vez" e a memória respondeu "Insistir não muda a minha resposta" (o registro do PC: `central/ponte.log`).

## Hoje (conferido no código em 20/12)
1. **A porta da nuvem está certa.** `firestore.teste.rules`, `stellaPedidos`: um pedido `de: 'dono'` só com o login do dono (`dono()`: o usuário e o e-mail dele); a sessão entra como `de: 'sessao'` e não pode as ações que mexem na loja; preço, cupom, publicar, dinheiro e apagar pedem a digital.
2. **O PC joga o carimbo fora.** `central/ponte_stella.py` não lê o campo `de` do pedido de conversa em lugar nenhum; `_do_pedido` nem o guarda (some ao religar e nas pendentes). Um pedido de conversa `de: 'sessao'` seria atendido como se fosse do dono.
3. **Dentro, cada peça chuta para um lado:**
   - assumem `quem='dono'` quando ninguém diz (9 funções): `memoria/aprende.py` `hesitou`, `_achados`, `pela_mesa`, `segue`, `lida`, `pronta` · `memoria/bibliotecaria.py` `notas`, `proximas`, `estante`;
   - gravam `quem='dono'` fixo (2): `central/vigia.py`, as duas chamadas de `ap.caso`;
   - escrevem "cliente" fixo para o Intelecto (2): `cerebro/intelecto/maior.py` `a_conversa` (`'cliente: ' + frase`) e `memoria/bibliotecaria.py` `fio` (o dono vira `'cliente'`); a ponte traduz `'cliente'` → "o dono" antes de mandar à cabeça (remendo);
   - os dois livros que rodam ao vivo (`escola/intelecto/base/situacao/03`, `montar-frase/05`) são de atendimento de loja: "cliente" 57 e 21 vezes; "QUEM FALA", neles e no corpo que o Intelecto recebe, é a ficha do robô que RESPONDE (o nome trocado).
4. **A memória separa certo:** 9.288 fichas no PC — 6.241 para o dono, 2.686 para cliente, 353 para todos (o filtro de 18/12, `casa.VE`, funciona). "insistir-so-dessa-vez" é mesmo "para dono" (categoria "fora do limite", grupo "tirar o robô das regras").
5. **O mesmo nome para duas coisas:** `quem` é quem RESPONDE em `vigia.atende` e quem FALA em `aprende`.
6. **A mesa aberta (a Reunião) tem outra porta:** em `salas/<código>/mensagens`, `de: 'dono'` é aceito do APARELHO que abriu a sala (login anônimo, `doAparelho`), não do login do dono. O Argus só entra numa sala por um pedido `sala_entra` (do dono, ou de uma sessão). Fica como está nestas partes; é decisão do dono se muda.
7. Nenhuma ferramenta do projeto cria pedido de conversa como sessão (procurado em `tools/` e `work/stella/central/`); nenhuma função da nuvem cria pedido em nome de cliente (procurado em `functions/`, não lido por inteiro).

## A proposta: a porta diz quem fala, e ninguém mais diz
O carimbo que a nuvem já dá é a única origem de "quem fala" e segue com a fala até o fim.

```
o app (o login do dono) → a nuvem carimba "de: dono" → A PONTE LÊ O CARIMBO → O ATENDIMENTO RECEBE QUEM FALA
   ├─ carimbo de dono → a memória e o fio (recebem quem fala, sem padrão) → o Intelecto → a cabeça
   └─ sem carimbo de dono → é cliente: sem mãos, sem cabeça, sem "aprende", sem veredito, sem aprovar aula
```

### Parte 1 — o carimbo segue (APROVADA; nenhuma resposta do dono muda)
- A ponte lê o `de` do pedido: só `'dono'` é dono; sessão, vazio ou desconhecido nunca. `_do_pedido` passa a guardar o `de`.
- O atendimento recebe quem fala e passa adiante (a leitura, a resposta pronta, o caso).
- Sai o padrão `'dono'` das 9 funções e saem as 2 gravações fixas: quem chamar sem dizer quem fala recebe a parte do cliente (a regra da casa, `casa.ve`).
- Um nome para quem fala e outro para quem responde, trocados de uma vez em todos os lugares do código.

### Parte 2 — o poder vem só do carimbo (APROVADA)
- Num lugar só, o atendimento: sem carimbo de dono não há mãos, cabeça, "aprende/esquece", veredito nem aprovar aula.
- O Intelecto saber quem fala serve só para entender; ele nunca decide quem é dono nem libera nada.
- A prova no Argus: pedido sem carimbo de dono nunca chega às mãos nem à cabeça.

### Parte 3 — o Intelecto fica sabendo (APROVADA e mandada fazer pelo dono 20/12 23:02: "ta, pode fazer a parte 3" · implementada 20/12 noite, NÃO testada no app nem na escola)
Como ficou: a conversa que ele lê diz "dono:" ou "cliente:" em cada fala de pessoa (`maior.a_conversa(…, quem)`; as de antes: `bibliotecaria.fio`, pelo caso guardado daquele momento); a ficha do robô chega como "QUEM RESPONDE" (`maior.na_mesa`); saiu a tradução da ponte; as aulas novas `situacao/04-quem-esta-falando.json` e `montar-frase/06-com-quem-voce-fala.json` (a anterior + um parágrafo com o porquê; o resto igual). A prova da escola com frases de dono NÃO foi refeita (precisa da placa do PC).
- O fio e a conversa na mesa dele dizem quem falou de verdade; sai o "cliente" fixo e a tradução da ponte.
- Os dois livros ao vivo explicam dono e cliente; "QUEM FALA" vira "QUEM RESPONDE" (o título está dentro dos livros: por isso é desta parte).
- A escola refaz a prova das duas matérias, com frases de dono.

## Regra 12 (é remendo?)
a) a causa: o carimbo é jogado fora na porta do PC · b) o jeito natural: quem fala chega como já chega quem responde · c) um lugar só: a ponte lê, o atendimento decide · d) sai o que substitui: os padrões, as gravações fixas, a palavra fixa e a tradução · e) a trava: a prova no Argus.

## O que não foi conferido
- `functions/` por dentro e o caminho do site.
- Os outros 21 livros da escola (só contadas as palavras).
- Como a escola monta e roda a prova, e se refazê-la gasta algo além da placa.

## A porta da mesa aberta também exige o login (decidido pelo dono 20/12 22:41)
As palavras dele: "na mesa precisariamos reforçar a segurança então, tem que exigir o login também".

Hoje (conferido): o app fala na sala com o login ANÔNIMO do aparelho (`src/nucleo/relatorio.js` `relConta`, usado por `teste-ao-vivo.js` `tvPede`); a regra das mensagens (`tools/regras-teste.py` → `firestore.teste.rules`) aceita `de: 'dono'` de `doAparelho(c)` — o aparelho que abriu a sala. O Argus é chamado à mesa por um pedido `sala_entra` criado com o login do dono.

A fazer (a parte 2b, três peças que saem JUNTAS — entre a regra nova e o app novo, a mesa do app velho não aceita a fala do dono):
1. a regra: a mensagem `de: 'dono'` na sala só com `dono()` (o login dele), no lugar de `doAparelho(c)`; o resto da sala (abrir, as ordens, ler) fica com o aparelho, como hoje;
2. o app: a fala do dono na mesa vai com o login dele (o mesmo crachá do chat, `nvToken`), não com o anônimo — sem mudar tela nenhuma; sem login na nuvem, a mesa avisa que precisa entrar;
3. o PC: o atendimento da mesa passa a receber quem fala do mesmo jeito do chat (a parte 1).

## A ordem de implementar (um pacote; o teste é com o dono, no app)
A. o PC: a ponte lê o carimbo · o atendimento leva quem fala e decide o que ele pode · saem os padrões e as gravações fixas · os nomes (work/stella: central/ponte_stella.py, central/vigia.py, memoria/aprende.py, memoria/bibliotecaria.py, robos/argus/motor/pede_stella.py) + a prova no Argus.
B. a nuvem de teste: a regra da mensagem da sala (tools/regras-teste.py → firestore.teste.rules) — publicar pelo comando do teste.
C. o app: a fala do dono na mesa com o login dele (src/nucleo/teste-ao-vivo.js, chat-unico.js) — versão nova no Teste.
O teste: tudo responde igual a hoje no chat e na mesa; um pedido sem carimbo de dono não ganha mãos nem cabeça.

