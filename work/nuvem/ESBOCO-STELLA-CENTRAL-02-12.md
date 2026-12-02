# Central da Stella — desenho da NUVEM (parte 1) · 02/12/2026 · ESPERANDO O DONO

Base: central aprovada pelo dono 02/12 11:34 (recado da ESBOCO; desenho em work/argus/esbocos/argus-nuvem/ESBOCO.md, seção 11:29).
Nada implementado. Projeto: **lafouch-2f6bd** (onde o app vive — confirmado no src/97-nuvem.js); conta principal; só o grátis.

## 1. Quem é quem (o coração do desenho: sem chave guardada — regra 22)
Toda entrada leva o nome de quem fala, e as regras conferem esse nome pelo login, nunca pelo que está escrito no documento.

| Quem | Como entra | O que o login carrega |
|---|---|---|
| Dono (app e painel) | o login de hoje | é o dono |
| Robôs que moram no app (Titan e as pendências dos outros, 1º dia) | o mesmo login do dono, no app | dono + `de_onde: app` (ver decisão D1) |
| Argus no PC | o PC prova quem é com o seu login do Google (fica no PC, fora do projeto) → a porta `stellaPasse` devolve um login próprio | `robo: argus`, `onde: pc` |
| Argus na nuvem (Cloud Run) | a conta de serviço dele prova quem é → a mesma porta | `robo: argus`, `onde: nuvem` |
| Cérebros na nuvem (Titan, Semp… em functions/) | escrevem pelo servidor (não passam pelas regras) | o código põe o nome |
| Sessões (Claude) | o dono gera no app um código de 6 números (vale 1 h) → a sessão troca o código na mesma porta | `sessao: sim`, `ate: hora do fim` |

**Uma porta só, a `stellaPasse`**, faz a troca para todo mundo: PC, nuvem e sessões. A mesma porta serve depois para a Sala do teste
ao vivo, sem uma segunda porta. O passe da sessão morre sozinho: as regras conferem `ate > agora`, mesmo que o login dure mais.

## 2. As peças e as regras
**stella/entrada/{auto}** — onde todo robô entrega.
- Campos: {robo, tipo normal|atencao|urgente, area (dinheiro|venda|estoque|site|app|outro), assunto (chave curta e estável, ex.:
  `pedido:123`, `conferencia:app:inicio`), texto ≤ 500, quando = hora do servidor, de_onde pc|nuvem|app, link ≤ 300}.
- **Criar:** só se `robo` = o nome do login (D1 para os robôs do app). **Mudar ou apagar:** ninguém pelo aparelho ("ninguém apaga o de outro").
- **Ler:** o dono.

**stella/pedidos/{auto}** — as ordens.
- Campos: {para, de (dono|sessao), ordem ≤ 2000, quando, estado novo|recebido|feito|falhou, resposta ≤ 2000}.
- **Criar:** o dono e as sessões com passe válido. **Ler:** o robô `para` e o dono.
- **Mudar:** só o robô `para`, e só `estado` e `resposta`, sempre para frente. O dono pode cancelar. **Apagar:** ninguém.

**stella/avisos/{assunto}** — a entrega e o histórico (uma coleção só = "entregas/histórico").
- Campos: {robos[], tipo, area, assunto, texto, vistos, primeiro, ultimo, entregue {mesa, celular}, expira}.
- **Escrever:** só a Stella (servidor). **Ler:** o dono. Marcar como "lido" passa pela porta (assim continua "só a Stella escreve").
- **90 dias:** o campo `expira` com a política de prazo (TTL) do Firestore apaga sozinho, sem tarefa agendada. O mesmo vale para a entrada.

**Presença ao vivo** (Realtime Database) `/presenca/{robo}`: {on, desde, onde}.
- **Escrever:** só o próprio robô (`robo` do login), e ao desconectar marca `on:false` na hora. **Ler:** o dono, os robôs e as sessões.

## 2b. Pedido que MEXE NA LOJA só com a sua digital (aprovado pelo dono 02/12 12:16)
O que pede a digital: preço, cupom, publicar, dinheiro e apagar. Conversar e ver nunca pedem. O que é pequeno e tem Desfazer
(lembrar, marcar visto) também não pede.
- **Quem diz se mexe é a ação, nunca o pedido.** Cada pedido leva uma `acao` de uma lista fechada, e uma tabela só
  (`Stella.ACOES`, espelhada nas regras) diz quais pedem digital. Ação fora da lista é recusada, e ninguém consegue escrever
  "não mexe" para pular a digital.
- **A digital é a mesma chave de acesso do painel** (`seg.js`, passkey). O app pede a confirmação, você põe o dedo, e a porta
  confere a assinatura e grava `stella/digital/{id}` = {pacote, ate: agora + 5 min}. Só o servidor grava esse documento.
  - Um dedo vale para o pacote aprovado junto, e para o que você aprovar nos 5 minutos seguintes.
  - Tela travou: o app avisa a porta e o `ate` vira "agora", ou seja, acaba na hora.
- **As regras recusam**, não só o app: um pedido com ação que mexe só é criado se trouxer `digital` válida (existe, `ate` maior que agora).
- **Quem executa confere de novo:** a função que muda preço, cupom etc. olha a digital outra vez antes de mudar. Fica com duas travas.
- **Sessões e robôs não têm digital:** eles só propõem. O pedido que mexe só nasce depois do seu dedo.
- **Visita (aprovado 12:16):** os robôs não falam de avisos nem pendências quando é visita. É regra do app e dos robôs; a nuvem já não
  mostra nada disso para ninguém além de você.
- **Provas** (emulador e `teste-stella.js`):
  - pedido que mexe sem digital → recusado;
  - digital com mais de 5 min → recusada;
  - tela travou → a mesma digital não vale mais;
  - ação inventada → recusada;
  - "lembrar" sem digital → passa;
  - sessão tentando criar pedido que mexe → recusada.

## 3. A Stella (uma função; a regra fica num lugar só, `functions/stella.js`)
Dispara a cada entrada nova e decide, numa transação, sobre `stella/avisos/{assunto}`:
1. **Repetido:** o mesmo robô com o mesmo assunto em menos de 1 h vira um aviso só ("visto N×", e `ultimo` atualiza).
2. **Dois robôs no mesmo problema** (mesmo assunto, em menos de 1 h) vira um aviso só, com os dois nomes.
3. **Urgente = só dinheiro ou venda travada:** `urgente` só fica urgente se `area` for dinheiro ou venda. Fora disso vira `atencao`
   e o aviso guarda que foi rebaixado, para o robô aprender.
4. **Só urgente apita**, uma vez por aviso por hora, pelo mesmo envio de avisos de pedidos que já existe (coleção `dispositivos`).
   Um lugar só: não nasce um segundo jeito de mandar notificação.
5. **Nunca de madrugada:** no horário de silêncio do aparelho não apita. Fica guardado e aparece na reunião da manhã (D2).
6. Tudo vai para a Mesa e a Sala, que leem `stella/avisos`.

## 4. Uso atual medido (painel do Google, lafouch-2f6bd, 25/11–01/12, dia do Paraguai)
| | máximo num dia | média | grátis por dia |
|---|---|---|---|
| leituras | 2.234 | 953 | 50.000 |
| gravações | 757 | — | 20.000 |
| exclusões | 0 | 0 | 20.000 |
| chamadas às funções | 453 | — | — |

Fonte do grátis: Firestore, cota grátis (50 mil leituras, 20 mil gravações e 20 mil exclusões por dia).
https://firebase.google.com/docs/firestore/quotas
- **Folga:** hoje se usa menos de 5% das leituras e menos de 4% das gravações. Mas é tudo teste, sem clientes de verdade (a loja abre depois).
- **Estimativa da Stella:** 6 robôs com ~50 entregas por dia cada dá ~300 gravações + ~600 leituras por dia (a entrada, a transação do
  aviso e a Mesa lendo). Fica abaixo de 3% do grátis.
- Comando que mediu (só lê): `tools/medir-uso.py`, rodado pelo robô `medir-uso.yml` (vai sair com o GitHub; no PC é o mesmo script).

## 5. Provas (quando implementar)
- **Emulador** (retrato da nuvem novo):
  - robô A não escreve como B;
  - ninguém apaga nem muda a entrada;
  - pedido só para o robô `para`;
  - passe vencido é recusado;
  - presença só a própria.
- **Funções** (`teste-stella.js`):
  - 7 entradas iguais em 1 h viram 1 aviso "visto 7×";
  - 2 robôs no mesmo assunto viram 1 aviso com 2 nomes;
  - urgente fora de dinheiro/venda vira atenção;
  - de madrugada não apita;
  - o mesmo aviso não apita 2 vezes na mesma hora.

## Decisões do dono
- **D1 · RESPONDIDO pelo dono 02/12 11:53:** "o mesmo que usa o painel, minha biometria". Os robôs do app entregam com o login do dono,
  o mesmo que a biometria (chave de acesso do painel) abre; o Argus do PC e o da nuvem, que rodam sem ninguém, usam o crachá da `stellaPasse`.
  Modo visita (aprovado 29/11): a visita conversa com os robôs só no celular do dono, por enquanto (dono 02/12 11:56); quem fala é
  reconhecido pelo robô (voz/conversa), não pelo login; a entrada, os pedidos e os avisos da Stella só o dono lê. Porta de visita no
  celular dos conhecidos: fora, por ora.
  Texto original da pergunta:
- **D1 · Robôs do app:** como o Titan e as pendências moram no app, que usa o seu login, recomendo aceitar que o login do dono entregue
  em nome desses robôs (`de_onde: app`). A alternativa (um login por robô dentro do mesmo celular) não protege mais nada e complica.
- **D2 · RESPONDIDO pelo dono 02/12 11:57: sim** (silêncio do app; o urgente da noite aparece na reunião). Texto original:
- **D2 · Madrugada e manhã:** recomendo que "madrugada" seja o mesmo silêncio por horário que o app já tem em Ajustes > Avisos de pedidos
  (um lugar só; se estiver desligado, vale 22:00 a 07:00). O urgente da noite aparece na reunião quando você abre o app: é grátis e não
  precisa de tarefa agendada nova. A alternativa, apitar às 07:00, usa mais uma tarefa agendada (3 grátis por conta de cobrança).
- **D3 · TROCADO pelo dono 02/12 11:58–11:59:** sem etiquetas de assunto e sem regra fixa de urgência. **O robô decide** o que é
  urgente e **vai aprendendo com o dono**: o dono ensina NA CONVERSA com o robô (janela de baixo da Mesa: quem fala, a conversa, as ESCOLHAS RÁPIDAS do chat e "Falar com…" + microfone — o chat ATUAL da central de comando, desenhado pela ESBOCO; o esboço de 29/11 está superado): quando o robô traz um aviso, as escolhas rápidas trazem "Não era urgente" / "Me avise na hora", ou o dono escreve/fala; o robô confirma o que aprendeu. Conversando ("isso não era urgente", "me avisa na hora" — dono 02/12 12:03;
  a tela é da ESBOCO: escritório do Argus e central de comando já desenhados). O robô guarda a lição em
  `stella/aprendizado/{robo}` (cada robô escreve só o próprio; o dono lê e pode apagar) e entra no que o robô consulta antes de julgar. Filtrar a Mesa = pelo robô
  (cada um no próprio escritório). Continua: repetido < 1 h = um, nunca de madrugada, 90 dias. (No §2/§3 acima, `area` e o item 3 saem.)
  Texto original:
- **D3 · Nomes das áreas:** dinheiro · venda · estoque · site · app · outro. Só as duas primeiras podem ser urgentes.
