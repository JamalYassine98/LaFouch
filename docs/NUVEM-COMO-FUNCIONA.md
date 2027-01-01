# Nuvem (functions/) — como funciona

Atualizado em 20/11/2026 pela sessão COFRE · implementa (estado e pendências: 24/11). Quem mexe aqui é só a COFRE (CLAUDE.md 1b).
Para publicar, veja docs/PUBLICAR-NUVEM-GITHUB.md (a COFRE publica pelo workflow; o dono pode rodar no PC).

> Onde parei (troca de conta 29/11): `work/nuvem/CONTINUAR-AQUI.md`. Também: app Android com.lafouch.app.teste no lafouch-teste (`app-android-teste.yml`, segredo GOOGLE_SERVICES_JSON_TESTE).

## O sinal da conversa (15/12/2026, dono 18:01 "Pq cada tanto tempo e não somente quando recebe a mensagem?" · 18:02 "Pode fazer")
- Canal ao vivo do teste (Realtime Database, o mesmo da presença): `conversas/<robô>` = a hora em que uma conversa do robô mudou pela
  última vez. Um número por robô, sempre trocado (nada cresce). Regra em `tools/regras-teste.py` (`presenca()` → `database.teste.rules.json`):
  só o dono lê; só o crachá do próprio robô (pc ou nuvem, dentro do prazo) grava, e só um número ≤ agora.
- Quem grava: `pedido_do_app.sinal(robô)`, chamado num lugar só depois de cada gravação no pedido (`pega`, `mostra`,
  `responde`) — vale para o PC e para o corpo na nuvem (o mesmo código). Vai por fora (linha própria, 5 s): nunca atrasa a resposta.
- Quem escuta: o app do dono (`src/nucleo/chat-unico.js`), que só lê o pedido quando o sinal chega — sem relógio.
- Publicar a regra: `publicar-nuvem.yml` com `o_que=regras`, `onde=teste` (o PC pode). Nenhuma função nova.

## A lista dos olhos existe uma vez (16/12/2026; dono 15/12: "cada coisa existe uma vez só")
- A fonte é a casa da Stella (`work/stella/casa.py`): `OLHOS_NOMES` (a tabela: o nome de dentro e o que se vê) e o que nasce dela —
  `OLHOS_TODOS` (os 8), `OLHOS` (os da mesa), `OLHOS_DE_TRABALHO`, `SALA` (quem a porta da mesa aceita: olhos + a sessão de fora + os 6 robôs).
- `tools/regras-teste.py` (o gerador) lê a casa e escreve: as regras do teste e **`functions/nomes.json`**, que o `functions/sala.js` lê
  (`SESSOES`). Ninguém mais escreve a lista à mão; `--conferir` (rodado pela prova `functions/teste-regras-teste.js`) trava tudo, inclusive
  os dois pontos das regras da LOJA (`firestore.rules`: `chama.hasOnly` e `olhosOk`), que são escritos à mão e têm de bater com a casa.
- No app a lista é `SA_NOMES` (src/89a-sala-argus.js); as cadeiras e a lista da porta nascem dela.

## O Argus avisado dos pedidos novos — parte 1 (15/12/2026, dono 18:08 "Sim")
- No PC, o Node da presença (`work/stella/central/presenca.mjs`, o mesmo crachá) ESCUTA a caixa de pedidos do robô (`stellaPedidos`:
  para = robô, estado = novo — a mesma busca que a ponte fazia a cada 3 s / 15 s) e diz `{"ouvindo": true, "pedidos": n}` a cada mudança.
- **O pacote da resposta** (dono 21/12 23:03): `resposta`, `escrevendo` e `ja` do `stellaPedidos` aceitam até 100.000 letras (`pacote()` na regra = `casa.PACOTE`), só como proteção. O PC nunca corta uma fala para caber; se não couber, ele diz. Publicado só no Teste.
- A ponte (`ponte_stella.volta`) só faz a busca quando há aviso (`escuta()['ha']`); o aviso também acorda a volta na hora (`ACORDA`),
  então a mensagem é pega em instantes, não na volta seguinte. Sem a escuta (caiu, crachá vencido, PC fora da conversa) = pergunta por
  tempo como antes, até o próximo crachá religar a escuta. Nenhuma regra nem função nova: é a mesma leitura, escutada.
- Falta (parte 2): a mesa aberta — o vigia ainda lê a sala a cada 1 s; e o corpo da nuvem busca a cada 3 s enquanto está de pé.

## Hosting do app (oficial e teste, 08/12)
- `firebase.json` (só ele tem `hosting`): alvo `app` = lafouch-2f6bd.web.app (oficial) e lafouch-teste.web.app (teste). O `predeploy` roda
  `tools/hosting-montar.py`, que monta `.hosting/` com o `www/` + o APK mais novo do canal + `apk/ultimo.json`; oficial só com `LF_HOSTING_OFICIAL=sim`.
  Detalhes, cabeçalhos e comandos: docs/PLANO-HOSPEDAGEM-20-11.md (08/12).

## CASA DA STELLA lafouch-stella (08/12; esboço work/esbocos/casa-stella/ESBOCO.md)
- O projeto só da Stella. Mora lá: o cérebro (stellaAprendizado, stellaMemoria), o livro das cotas (stellaCotas), o cofre das chaves
  (stella-groq, stella-anthropic, stella-anthropic-reserva) e o corpo na nuvem (trabalho Cloud Run stella-mesa, us-central1, conta stella-casa).
- O ESCRITÓRIO (o que o app lê: stellaPedidos, salas, presença, stellaPendencias, stellaMaquinas, vozes) continua no lafouch-teste até o app
  abrir a casa (passo 5). Onde mora cada parte: `work/stella/casa.py` (CASA_NUVEM, ESCRITORIO, CHAVE_PUBLICA, conta(), porta_passe()).
- Contas sem chave, que moram na casa: stella-pc (o PC; só o login do dono a empresta) e stella-casa (o corpo). A porta stellaPasse de cada
  projeto aceita as contas dele OU as da casa (`functions/ambiente.js` CASA; `stella.js` ondeDaConta). O robô pede um crachá por projeto.
- Na casa só a porta stellaPasse é publicada (o index.js para logo depois dela quando o projeto é a casa); regras: `firestore.stella.rules`,
  geradas pelo `tools/regras-teste.py` dos MESMOS pedaços do firestore.rules (dono() = ninguém até o passo 5). Login: Identity Platform sem
  nenhum provedor de pessoa (só o token do crachá).
- Publicar: `firebase deploy --config firebase.stella.json --project lafouch-stella --only firestore:rules,functions:stellaPasse`;
  o corpo: `bash work/stella/central/nuvem/sobe.sh` (projeto, conta e presença vêm da casa.py). A stellaMesa do teste liga o trabalho
  da casa e lê o livro da casa (a conta das funções do teste tem só run.jobsExecutorWithOverrides no trabalho e datastore.viewer na casa).
- REGRA A (dono 08/12): a página stellaCotas/plano aceita também o crachá do ARGUS DO PC, só com {plano, dia, teto_reserva,
  fonte:'pagina', lido_em ≤ agora} (o que ele leu nas páginas de cobrança); o dono grava os 3 campos ou o mesmo formato. Prova:
  `casa_vivo.mjs` (casa, 49 casos) e `teste_vivo.mjs` (teste) em work/stella/robos/argus/setor_nuvem, no emulador.
- O CÉREBRO na casa (08/12): stellaAprendizado/{casos, licoes, estudo, placar, roteador, saude} e stellaMemoria/<robô>|atas — o crachá
  do robô lê e grava {robo = ele, linhas}; login comum e sem login não; o dono só pelo console. A lista mora no firestore.rules (bloco
  "O CÉREBRO DA STELLA") e a casa a copia. O placar da escola é UM (13/12, parte 5): stellaAprendizado/placar, com o campo 'de' = prova · exercicio · escada (o que era o roteador e o exercicios.jsonl da máquina entrou nele).
  O que ficou "por mandar" (guarda.py) sobe sozinho na próxima leitura com o crachá — no PC, pelo Ubuntu (o crachá sai do gcloud do Windows via cmd.exe).
- A PORTA DO OFICIAL (passo 4, PREPARADA, nada no oficial): a Stella pede a mudança na casa (stellaMudancas: {caminho, muda, antes,
  por, porque?, criado}; só cria, ninguém muda nem apaga; coleções: `COLECOES_LOJA` do regras-teste.py = `aplica.COLECOES`); a
  função `stellaAplica` (functions/aplica.js) do OFICIAL aplica só com o SIM da digital: desafio → stellaSim/<sim> {pedido, tipo,
  impressão, ate = 5 min, usado}; aplica confere a passkey sobre o sim, o prazo, o uso único, a impressão e se a loja ainda está como o
  pedido viu; guarda stellaAplicados/<pedido> {antes, depois}; desfazer = o mesmo caminho com sim novo. Prova: functions/teste-aplica.js
  (banco de mentira + emulador do Firestore). Ler o oficial = papéis só de leitura para a stella-casa (a lista para o dono publicar).

## Projeto de TESTE lafouch-teste (Fase 3, liberada pelo dono 28/11 17:25)
- Regras: `firestore.teste.rules` e `storage.teste.rules` são GERADAS por `python3 tools/regras-teste.py` a partir do `firestore.rules`
  (mesmas regras, dono do teste, + só a área `relatorios/` — o app de teste só cria; ninguém lê pelo celular). Nunca editar à mão;
  `functions/teste-regras-teste.js` falha se ficarem diferentes. Publicar no teste usa `firebase.teste.json` (a loja real segue com `firebase.json`).
- Modo teste (`functions/ambiente.js`, um lugar só): pelo GCLOUD_PROJECT sabe se é a loja (lafouch-2f6bd) ou o teste; dono, chave pública e
  "pode falar com o mundo" moram lá. Fora da loja real, e-mail (Resend) e mídia (GitHub) não saem: viram registro em `saidas/` (só o servidor grava).
  Prova: `teste-ambiente.js` (com travas: nenhuma cópia do dono/chave no index.js; envio externo novo só passando pelo ambiente).
- Leitor (só sessões): `python3 tools/relatorios.py [dias]` roda `.github/workflows/ler-teste.yml` (só quando chamado), que lê com a conta
  `github-le` do teste (só leitura, sem chave; dados em `tools/teste-projeto.json`, preenchido na parte 4) os `relatorios/` (com fotos do Storage)
  e as `saidas/`; baixa em `work/relatorios/<data-hora>/` (fora do repositório) e mostra o RESUMO.md. `tools/le-teste.py` só conhece o lafouch-teste.
  Prova: `teste-le-teste.js` (travas: só consulta, só o teste, nenhuma chave, nada gravado no repositório).
- Publicar no teste: `bash tools/configura-publicar-nuvem.sh teste` (uma vez, pelo dono) e depois `publicar-nuvem.yml` com `onde=teste`
  (o passo "Qual projeto" é o único lugar que escolhe projeto, ponte e conta; loja é o padrão e não mudou). Prova: `teste-publicar-teste.js`.
- Pacote do cupom NO TESTE (dono 28/11 18:17): ramo `nuvem/pacote-teste` (= pacote sobre o main, com o modo teste) publicado só no lafouch-teste
  (`publicar-nuvem.yml` com `ramo=` — outro ramo só no teste). Prova na nuvem do teste: workflow `teste-cupom.yml` → `tools/teste-cupom/cupom.js`
  (emite, tenta burlar, simula o dia 7, roda o diário e confere saidas/; apaga tudo no fim). Loja real: só com OK TRACO e ordem do dono.
- Configurar o teste sem o dono: depois da última rodada no Cloud Shell (18:25), a conta de publicação do TESTE ajusta as permissões do próprio
  teste; a COFRE roda `configurar-teste.yml`. Na loja real, nada mudou (lá só o dono).
- Login anônimo (03/12, Fila 123): ligado SÓ no lafouch-teste pelo `configurar-teste.yml` (o LaFouch Teste entra anônimo: relatório e sala).
  Prova de fora `work/stella/robos/argus/setor_nuvem/login_anonimo.py`: o teste responde 200 e a loja real continua 400 ADMIN_ONLY_OPERATION.
  Ela roda no fim do configurar-teste e no Argus nuvem. TTL de `salas.vence` também é ligado ali.
- SALA do teste ao vivo (Fila 123, 03/12): só nas regras de teste (bloco SALAS do `tools/regras-teste.py`),
  no formato do CONTRATO DA SALA (work/esbocos/teste-ao-vivo/COMO-FAZER.md). O app de teste (login anônimo) cria `salas/<6 números>`
  {uid, criada = hora do servidor, vence (≤ 1 h, só para o TTL), estado esperando, e versao/passo/total/agora/difs (a faixa)}. Ele atualiza a faixa
  e pode pôr `parada`/`terminada`; quem liga a sala é só a porta. MESA SEM PRAZO (dono 06/12 23:40): a sala vive enquanto alguém mexe e
  acaba 1 h depois da ÚLTIMA ATIVIDADE — `ativa` (sem ela, `criada`), que só a nuvem grava: cada entrada pela porta e a função `salaAtiva`
  (toda escrita em `salas/<c>/<sub>/<id>`, no máximo 1 vez por minuto; parada/terminada/acabada não revive); `vence` = ativa + 1 h, só para o
  TTL. Uma conta só: `fim()`/`viva()` em `functions/sala.js`, `fim()` nas regras do banco e `vivaS()` nas do Storage. A porta `salaEntra` (só no teste; na loja, 403) confere o código numa transação e liga a sala. Ela devolve
  {token, vence}: o login `sala-<código>` com a marca {sala, sessao, ger} — SEM hora para acabar: vale enquanto a sala viver e for a geração atual. Cada erro é gravado em `salaBloqueio/geral` (só o servidor);
  5 erros em 10 min bloqueiam (429). `ordens/0001…` {n, faz, argumentos}: só a sessão da marca grava, com a sala ligada; o aparelho lê.
  `respostas/0001…` {n, ok, erro?, tela, coleta?, foto?, ms, diagnostico? (texto ≤ 30000, o pacote do gravador; Fila 144, 08/12)}: só o aparelho grava; a sessão lê. Fotos `salas/<c>/fotos/0001.jpg` (JPEG < 400 KB):
  o aparelho grava, a sessão lê. Ninguém lista salas; a sala acaba por motivo — o dono para o teste ou pede código novo (dono 15/12 15:17: "Tira o limite de 1 hora"); o relógio só varre a ESQUECIDA, 30 dias parada (um número: functions/sala.js DURA = tools/regras-teste.py DIAS_PARADA, travado no teste-sala.js); ordem e resposta ninguém muda nem apaga.
  `mensagens/{m}` {de, texto ≤ 500, em} (Fale com o Claude, Fila 124): o aparelho grava de:'dono' (com `responde:{sessao da lista, em ≤ 40}` opcional — a conversa de grupo, 07/12), a sessão de:'claude'; os dois leem;
  só com a sala ligada; ninguém muda nem apaga.
  O vocabulário das ordens mora em cerebro/maos/sala_do_app.py e no app, não nas regras. Provas: `teste-sala.js`, `teste-regras-teste.js`,
  os casos de sala do `teste_vivo.mjs` e `salas` fechada no retrato da loja.

## PAUSA do dono (27/11 10:37) — guardado 28/11
- O pacote NÃO publicado (cupom da loja sem furos, VIP só com e-mail, telefone completo com o país) saiu do main e está no ramo
  `nuvem/pacote-cupom-24-11`. O `functions/` do main voltou a ser exatamente o que está publicado
  (último deploy: 4bbadb03, aviso da reserva suspeita). As notas abaixo sobre o pacote valem para o ramo.

## Estado em 24/11/2026 (estudo da COFRE)
- **Telefone completo (24/11, não publicado):** `fone.js` é a regra única — o número inteiro com o país (595…/55…/54…); cupons,
  compradores, VIP, limite de pedido por telefone e o token de entrega usam ela (antes: 9 ou 6 últimos dígitos, BR e PY podiam coincidir).
  Prova: `teste-fone.js` (trava: nenhuma parte compara pelos últimos dígitos).
- Última publicação: 22/11 15:22 (03ff0f79, reserva suspeita parte 1). Vigia diário ok (23/11: portas ok, 0 erros em 24 h).
- Testes: 25 arquivos `functions/teste-*.js`, todos ok aqui; o `teste-portas` só roda com `npm install` (precisa do `@simplewebauthn/server`), o GitHub roda antes de publicar.
- **Pendências da COFRE, em ordem:**
  1. ~~Reserva suspeita parte 2 (notificação)~~ — feito 24/11.
  2. Cupom — parte da LOJA pronta 24/11 (NÃO publicada; espera a OBRA + OK TRACO): `emitir px` (caixa, só o dono) exige `venda`, `total`
     e o E-MAIL da cliente; regra LOJA (≥ G$ 150.000, 10%, começa em 7 dias, vale 90); um por vez por e-mail decidido em transação
     (`cupomVez/`); o e-mail sai no dia em que começa (`avisaLoja` no diário; falhou = pendente + aviso, nunca duas vezes);
     `lojaDesfaz` cancela o cartão da venda desfeita (usado = aviso). No SITE, cartão pessoal (px, fiel, pe, vip, ani) só vale para a conta
     do MESMO e-mail do login confirmado (`ver`/`usar` ignoram o e-mail digitado); sem e-mail = só no balcão. VIP só com e-mail (dono 24/11 11:47). Plano: work/nuvem/PLANO-CUPOM-A-24-11.md.
     Histórico: (a) regras novas — Próxima compra ≥ G$ 150.000 ou peça Luxo, um ativo por conta, começa em 7 dias e vale 30, % do Titan (5/10); todo desconto só com cliente cadastrado; um por venda; nada em OFERTA; ev entra na conta de todos durante a data; valores em milhares exatos. (b) cupom do caixa sai da conta + sincronização — espera o dono decidir: chave = telefone (9 últimos), ação `devolve` (venda desfeita devolve o uso 'ok' de `loja:<id>`), cliente do balcão (convite ou junta pelo e-mail).
  3. App Check "exigir": seloDia de 22/11 mostra os clientes do site com selo (cupom 2, análise 1, 0 `_sem_site`); amostra pequena — decidir com mais dias.
- **Cupom hoje (cupom.js):** um documento `cupons/<cod>` com `usos[]` ({pid, tel, email, st 'res'|'ok', canal 'site'|'loja'}); `caixa` grava 'ok' na hora; `libera` só solta 'res' (site); `meus` (site) busca só por e-mail do login; o app guarda o 'caixa' sem internet em `S.cupFila` e manda a cada 1 min. O par e-mail ↔ telefone só nasce de pagamento confirmado (`compradores/e…`).

## Peças comuns (regra 12c: cada uma num lugar só, no começo do index.js)
| Peça | Para que serve |
|---|---|
| `post(nome, opções, fn)` | Porta POST: recusa outro método (405), lê o corpo e trata o erro igual em todas. Só `reserva` (responde 200 + motivo), `avaliacao` e `novidades` (também leem com GET) e `comprovante` (página) não usam. |
| `corpo(req)` | Lê o corpo como objeto, seja JSON ou texto (o sendBeacon do site manda texto). |
| `tokenDe(req)` | Lê e confere o login de quem chama (`Authorization: Bearer …`). `ehDono` e `clienteDe` usam essa peça. |
| `falhou(res, nome, e)` | Erro esperado (`Falha`) → código e motivo dele (com os campos extras); qualquer outro erro → 500 `erro`. |
| `Falha` (functions/falha.js) | O único erro esperado de todos os módulos: `new Falha(motivo, status=400, extra)`. |
| `CORS_SITE` | Os endereços que podem chamar as portas do site (o site e as cópias de teste no computador). `seg` aceita só lafouch.com. |
| `emailResend(op)` | O único envio de e-mail (Resend). |
| `avisaAparelhos(filtra, msg)` | O único envio de aviso ao celular; tira da lista o aparelho que não existe mais. |
| `avisaUrgente(titulo, corpo, tipo, id)` | 24/11: o único aviso que ignora o silêncio e as opções do aparelho (pedido fora da regra `suspeito`, reserva suspeita `suspeita`). |
| `vipDe(req)` | S6: a Cliente VIP é a pessoa LOGADA (e-mail confirmado); o telefone vem do par e-mail ↔ telefone de um pagamento confirmado (`compradores/e…`.tel). Usado no "presentes" do cupom e na reserva de 3 h. |
| `ehVip(tel)`, `telDe(t)` | Cliente VIP e os 9 últimos números do telefone (`telDe` = `Cupom.telN`). |
| `Email.esc` (email.js) | O único escape de HTML dos e-mails. |
| `catalogoPisos()` | Todas as peças com os pisos (presente especial). |
| `hash(t, n)`, `urlFn(nome)`, `criaUmaVez(ref, o)` | Resumo sha256, endereço de uma função e "cria só se não existe". |
| `seloOk(req, res, porta)` | App Check (modo em functions/selo.js). Conta em seloDia/<dia> por porta, estado (com/sem/ruim) e origem (site = lafouch.com, local = localhost, robo = sem Origin: nossas sondas/testes ou robôs de fora), ex. `reserva_sem_site` (22/11). Para ligar o "exigir", olhar só os `_site`. |
| `redeDe(req)` / rede.js | Limites por rede (22/11): a mesma rede = IPv4 inteiro, IPv6 pelo bloco /64; números num lugar só (`LIMITE`: reserva 30, pedido 30 por rede e 5 por telefone, comp 10, cancel 20, avise 10, por hora) — 30 dá folga para a Black Friday no Wi-Fi da loja. (A "rede da loja" sem limite foi retirada pelo dono 22/11 15:10.) Reserva além do limite: `{ok:false, motivo:'espera'}` e o site segue o pedido sem segurar a peça. |
| suspeita.js | Reserva suspeita (aprovado 22/11 15:20; sem limite por pedido): depois de cada reserva feita, marca em `suspeitas/<pedido>` {ts, pedido, motivos ['iguais' 5+ unidades da mesma peça+cor sem pagar · 'rede' 3+ pedidos com reserva aberta da mesma rede na última hora], iguais, abertas[], exp, itens[]}. Rede da hora em `redeRes/<rede>`. Só o dono lê/apaga (regras). Nunca derruba a reserva. O TITAN do app mostra (v640) e o dono cancela/solta (reserva 'liberar'). **Parte 2 (24/11):** quando `suspeitas/<pedido>` nasce, `avisarSuspeita` manda UM aviso urgente ao celular (texto em `Suspeita.aviso`; renovar não avisa de novo; tocar abre Pedidos). Limpeza: redeRes > 1 dia, suspeitas > 7 dias. |

## Central da STELLA (aprovada 02/12/2026 12:49) — fatia 1: as regras (03/12, ramo nuvem/stella-f1, não publicada)
- Coleções (firestore.rules, bloco "CENTRAL DA STELLA"):
  - `stellaEntrada`: o robô entrega; o dono lê.
  - `stellaPedidos`: o dono e as sessões pedem; o robô "para" lê e responde.
  - `stellaAvisos`: só o servidor escreve.
  - O CÉREBRO DA STELLA (dono 07/12 04:47, "a Stella mora na nuvem"): `stellaAprendizado/{casos|licoes|estudo}` (estudo = a fila do estudo, 08/12) e `stellaMemoria/<robô>` (e `stellaMemoria/atas`, as atas da reunião, 07/12), cada um
    `{robo (quem gravou por último), linhas (uma linha JSON por linha, ≤ 900 mil letras)}`; qualquer crachá da Stella lê e grava (um cérebro
    só para os seis); o dono lê e apaga. Quem usa: work/stella/cerebro/guarda.py.
  - `stellaMaquinas/{pc|nuvem}`: sinal de vida, o que está fazendo, saúde e `olhos?` (Fila 145, 08/12):
    um mapa por sessão da câmera (TRACO, OBRA, VITRINE, COFRE, OFICINA, RETRATOS = a PLANTAS, ARAUTO, ATALHO), cada um
    {faz? ≤ 80, tela? [a-z0-9] ≤ 20, nome? ≤ 40, passo? e de? inteiros 0–99, estado? construindo|testando|pronto}. O PC substitui o
    documento inteiro: `olhos` vai junto em toda escrita.
  - `stellaEstudos`: o resultado de cada estudo; só cria.
  - `stellaDigital`: fechada; as regras consultam por get().
- Quem fala vem do login:
  - crachá do robô = `robo` + `onde` (pc|nuvem) + `ate` (ms), nascido só na porta `stellaPasse` (fatia seguinte; um login por robô e
    máquina, `robo-<nome>-<onde>`);
  - passe da sessão = `sessao` + `ate`;
  - os robôs do app entregam com o login do dono (`de_onde: app`);
  - `ate` vencido = recusado, mesmo com o login renovado.
- A lista fechada de ações e as que mexem na loja (preço, cupom, publicar, dinheiro, apagar) só com `digital` válida (`stellaDigital/{id}.ate`).
  - As listas moram nas regras e em `functions/stella.js`; o `teste-stella.js` confere que são iguais.
- Prazos de apagar (TTL no campo `expira`, posto por quem escreve; a regra aceita ±1 dia): entrada 90 dias, estudos 30 dias.
- Provas: os casos da Stella e os 4 estragos novos no `regras.mjs` do Argus, mais robôs e sessões na matriz de todas as coleções.

- VOZES (ferramenta da Stella, aprovada 04/12 00:24, Fila 124): `stellaPedidos` ganha as ações `voz_gera` e `voz_ensina`, com o campo `dados`.
  `voz_gera`: dados = {robo, frase ≤ 300}. `voz_ensina`: dados = {estudo, fala boa|robotica, palavras ≤ 20, motivo ≤ 300}.
  A forma mora só no `dadosOk()` das regras; as outras ações não levam `dados`.
- STELLA PASSO 3 (05/12): ação `sala_entra` só `para: 'argus'`, dados = {codigo: texto de 6 números, vence: timestamp}: o código do laboratório
  mora só no pedido e na sala, nunca no projeto. Ação `religar` sem dados. A sessão `ARGUS` entrou na lista da sala (sala.js e regras).
- MESA (aprovada 05/12 17:26 e 18:48; só teste, bloco MESA do `tools/regras-teste.py`): o crachá da equipe na sincronização é o login da sala
  (`equipe()` = daSala + viva). A equipe lê e cria `mov`, lê `backups` e só pede/cancela/diz "estou aqui" em `backups/zap-AP????`.
  Aprovar, revogar, a base `zbase-sync` e a cópia do dia continuam só do dono. `sala_entra` ganhou `chama` (lista de sessões da porta, até 8;
  a mesma lista do sala.js, conferida no teste-sala). Ação `conversa` (dono 15:41): só `para: 'argus'`, dados = {texto 1–500, lugar sala|mesa}.
- Porta `mesaEntra` (dono 05/12 19:47 e 21:04; só teste; chamar é MANUAL: o dono diz "vem"): POST {sessao, chave} → {ok, sessao, codigo, vence}.
  Confere a IMPRESSÃO DIGITAL (sha256) da chave em `functions/mesa.js` (DIGITAIS; a chave mora só no Cofre de cada sessão). Devolve o código
  SÓ da mesa mais nova (o pedido `sala_entra` mais recente; o `vence` do pedido não conta): a sessão no `chama` e a sala viva — nunca cai numa
  mesa antiga quando a nova acaba (06/12 23:40) —
  a mesa abre quando o DONO a abre, não depende de o Argus ter entrado (dono 06/12 17:59; parada ou terminada fecha).
  Senão 404 'sem-mesa'. Chave errada = 403 'chave', contada em `salaBloqueio/mesa`; 5 em 10 min = 429 (a regra do sala.js). Prova: teste-mesa.js.
- FAXINA DA MESA (dono 05/12 22:01; só teste; por lógica, sem relógio): a 1ª entrada na salaEntra liga a sala = ABRE a mesa e chama
  `functions/faxina.js`. Ela lê todas as salas, inclusive as que o TTL apagou e só sobraram em subcoleções. As fechadas (parada, terminada,
  parada há mais de 1 h ou sem documento) são apagadas inteiras: documento, mensagens, ordens, respostas e fotos. Antes disso, as pendências
  passam para a sala nova: mensagens do dono depois da última fala do Claude e ordens sem resposta. Sala viva nunca é tocada.
  Se a faxina falhar, a entrada vale assim mesmo. Prova: teste-faxina.js e teste-sala.js.
- ORDENS DA SALA (06/12 18:10): além do celular, as sessões da sala (login atual, sala viva) LISTAM `salas/<c>/ordens`, para numerar depois
  da faxina, que traz pendências. Escrever continua só com o próprio nome (<SESSÃO>-nnnn).
- MESA EM VÍDEO V1 (aprovado 06/12 21:13; work/esbocos/mesa-video; só teste): só a APRESENTAÇÃO WebRTC passa pela nuvem.
  `salas/<c>/videoPede/<QUEM>` {id ≤ 40, oferta ≤ 20000, em}: só o celular dono da sala escreve. `videoResp/<QUEM>` {id, resposta ≤ 20000, em}:
  só o crachá de QUEM (login da sala, sessão = QUEM) escreve. Leem o celular e QUEM; ninguém lista nem apaga; QUEM = uma das sessões (SESSOES).
  A faxina leva tudo (apaga a sala inteira com recursiveDelete).
- CÂMERA DA REUNIÃO (Mesa parte 3, 05/12; work/esbocos/mesa-compartilhada/CAMERA.md; só teste): `salas/<c>/aqui/<SESSÃO>` =
  {sessao, tela ≤ 80, faz ≤ 80, x, y (0–100), foto '' ou 'salas/<c>/aqui/<SESSÃO>.jpg', em (número)}, só esses campos.
  Grava (cria e sobrescreve, nunca apaga) só a própria sessão, com o login da sala (geração atual) e a sala viva.
  Leem o dono da sala (o celular que a criou) e a equipe dela. A foto `salas/<c>/aqui/<SESSÃO>.jpg` (JPEG ≤ 200 KB) segue o mesmo:
  só a própria sessão grava, leem o dono e a equipe. A faxina leva tudo junto (recursiveDelete + as fotos do prefixo da sala).
- B2 · PRESENÇA AO VIVO (aprovada 05/12 23:54; só teste): Realtime Database do teste (instância padrão `lafouch-teste-default-rtdb`,
  us-central1, criada pelo configurar-teste). `presenca/<robô>/<onde>` = {on, desde (hora do servidor)}. O robô entra com o crachá
  (stellaPasse → signInWithCustomToken), grava on:true e deixa o onDisconnect gravando on:false: caiu a conexão, marca na hora.
  Só o crachá daquele robô naquele lugar escreve. Leem o dono do teste e os robôs; as funções leem como admin.
  As regras são geradas pelo `tools/regras-teste.py` em `database.teste.rules.json` (robôs e lugares = os do stella.js; o teste-regras-teste
  confere) e sobem no publicar-nuvem (teste). A loja real não tem Realtime Database.
- O MOLDE DA STELLA — a mesa na nuvem (B8 aprovada 05/12 23:54; dono 06/12 11:28: é da Stella, vale para QUALQUER robô; só teste —
  `exports.stellaMesa` só existe quando o projeto é o lafouch-teste): gatilho na criação de `stellaPedidos`. Num `sala_entra` a um dos seis
  robôs: PC dele presente (`presenca/<robô>/pc/on`) → nada (o PC pega). PC ausente → pergunta ao livro das cotas se a mesa inteira cabe
  no mês; marca `stellaMesaNuvem/<código>-<robô>` (create: um trabalho só por sala E robô); escreve `salas/<c>/mensagens/<ROBÔ>-chegando`
  {de:'claude', sessao:'<ROBÔ>', texto:'', pensando:true, em} e liga o trabalho `stella-mesa` (us-central1, conta stella-nuvem) com
  `[robô, código]` (sem prazo: o trabalho sai quando a sala acaba; a cota conta a 1ª hora ao ligar).
  O ESCRITÓRIO (UMA Stella, 07/12): num pedido `conversa` (lugar sala|mesa) com o PC ausente, liga o mesmo trabalho com `[robô, 'escritorio']`
  (central/nuvem/conversa_na_nuvem.atende → o MESMO atendimento do PC, caminho_da_mensagem.atende → caminho_da_fala.atende); a marca `stellaMesaNuvem/escritorio-<robô>`
  (transação) vale 2 min depois da última conversa e o trabalho só sai depois de 3 min parado — um trabalho por robô e nenhuma conversa órfã;
  quem PEGA o pedido primeiro (pedido_do_app.pega, commit com a versão lida) atende: o PC e a nuvem nunca respondem o mesmo. Cota cheia →
  o pedido volta 'falhou' com "<Robô> fora…". As chaves do Groq e da Anthropic (no cofre: stella-groq e stella-anthropic): o stella-mesa lê do COFRE do teste (sobe.sh liga só as que
  existem; a conta stella-nuvem lê só aquele segredo). A imagem leva também docs/STATUS.md, docs/APP-MAPA.md e os caminhos (retratos/app/*.json). Não cabe → a sala recebe "<Robô> fora: PC desligado e a cota do mês acabou.". Só o próprio robô (login
  da sala, sessão = o nome dele) troca o <ROBÔ>-chegando pela 1ª fala. Os seis robôs também são sessões da sala (sala.js SESSOES).
  Lógica em `functions/stellamesa.js`; prova `teste-stellamesa.js`. Apagar coisa velha no teste: publicar-nuvem com o_que=apagar e o alvo
  escrito (funcao:/trabalho:/imagem:), só com o sim do dono.
- LIVRO DAS COTAS (aprovado 06/12 00:12; só teste): `stellaCotas/<página>` — <AAAA-MM-DD>, <AAAA-MM>, 'ciclo-AAAA-MM-DD' (o ciclo do plano do Claude, 08/12) ou 'estado' (as páginas do
  work/stella/base/cotas.py). Os campos são os da TABELA do cotas.py (o teste-regras-teste confere): cada cota é um número que só cresce
  (menos na página 'estado', o tamanho de agora), e <cota>_fechado (sim/não). Só os crachás da Stella escrevem; o dono e os robôs leem;
  ninguém apaga. A B8 olha `cloudrun_vcpu_s` e `cloudrun_vcpu_s_fechado` do mês. O PLANO DO MÊS (08/12): `stellaCotas/plano` = {plano:
  sem|pro|max|ultra, dia: 1–31 (o dia em que renova), teto_reserva: US$ ≥ 0} — SÓ O DONO escreve (é dinheiro dele); os robôs leem.
- PENDÊNCIAS DOS ROBÔS (06/12): `stellaPendencias/{id}` é o lugar único do que os robôs têm para o dono na Central: os avisos das cotas
  e os casos do gravador. Campos {robo, titulo ≤ 80, sub ≤ 200, grave, em = hora do servidor, e no caso: vezes, desde, ultimo, onde ≤ 120,
  causa ≤ 500, quem}. O robô do crachá cria e substitui as suas; as do CÉREBRO (`cota-*`, `titan-confere|sobra|diferenca-*`, 08/12)
  qualquer crachá escreve com o robô da TABELA (o Titan fala das finanças), sem trocar o robô de uma que já existe. O dono lê e apaga.
- GRAVADOR DE BORDO (aprovado 06/12 00:32; só teste): `relatorios/` aceita também o app OFICIAL (canal 'oficial', a mesma conta anônima
  técnica; a nuvem da loja não é tocada). Campos: tipo erro|travada|sync, registro (texto ≤ 30000: o anel técnico dos últimos minutos),
  vezes = 1 ao criar. O crachá do Argus lê os relatórios (para montar os casos); o celular nunca lê. O mesmo caso na mesma hora soma `vezes` +1, só no documento do próprio aparelho (`allow update` só de vezes).
  06/12: a regra usava math.floor de um inteiro (erro nas regras) e recusava TODO relatório; agora int(). A lista das ações continua igual nas regras e no stella.js (teste-stella).

## Avaliações e destaque no Início (loja.js; destaque 30/11/2026, 26a/26c — não publicado)
- `avaliacoes/<ref>__<uid>` é fechada no firestore.rules: só a porta `avaliacao` grava. A cliente avalia (`posso`/`avaliar`, só quem comprou e pagou);
  o dono lê (`recentes`), oculta/mostra (`Loja.visivel`: ocultar também tira do Início) e destaca.
- **Destaque** (`{acao:'destacar', id, liga, sai?}`, só o dono): regra num lugar só (`Loja.DESTAQUE`, `naoDestaca`): publicada, nota 4–5, frase de 40 a 160
  letras, peça à venda (`Presente.esg`, a mesma regra do presente). No máximo 5, decidido numa transação (7 pedidos juntos = 5); a 6ª só com `sai`
  (a que sai, na mesma transação); cheio → `409 cheio` com `destacadas` para o app perguntar; fora da regra → `409 regra` com `porque`
  (oculta · nota · frase · peca). A cliente reescrever a avaliação tira o destaque (o dono escolheu aquela frase).
- Início (site): `GET avaliacao?destaque=1` → só as destacadas que AINDA passam (peça esgotada some sozinha), campos públicos (ref, nome, cidade,
  nota, txt, ts). Termos: enviar = aceitar (26c), sem campo de permissão na nuvem.
- Travas: `teste-loja.js` (regra, 7 ao mesmo tempo = 5, troca, reescrever) e o estrago "avaliações abertas" no `regras.mjs` do Argus (emulador).

## Pagamento automático pelo e-mail do banco (pix.js; atualizado em 20/11/2026)
- **Ficha do pedido:** `conferePedido` confere o pedido do site com o catálogo e o valor a pagar com a cotação de `config/site` (`Presente.confere` → `pagar`). Pedido dentro da regra ganha a ficha `pixEspera/<pedido>` (`tipo: 'site'`, `conf: true`, `moeda`, `valor` = o preço do carrinho, sem final único — 39, 21/11; `nome`, `itens`), que o app não apaga. Pedido suspeito, de teste ou com erro não ganha ficha e nunca é confirmado sozinho.
- **Robô (`Pix.recebe`):** uma regra só para Nubank, Itaú e Banco Familiar. Só o VALOR EXATO acha o pedido; vários iguais → vale o único com a reserva aberta (`Reserva.aberta`), depois nome e hora. O resto vai para `pixSemPar` com `motivo`: `sem-pedido`, `empate` (com `ids`) ou `sem-peca`.
- **Ligar na mão (39):** `reserva {acao:'ligar', pix:<id do pixSemPar>, pedido:<id>}`, só o dono: o mesmo caminho da confirmação automática; o `pixSemPar` fica com `ligado`.
- **Confirmar = segurar a peça como paga** (`Reserva.pagar`, a mesma regra do app). Se a peça já foi para outra pessoa: "sem par" com `motivo: 'sem-peca'` e o pedido, nunca "pago" sem a peça.
- **Tudo ou nada:** se der erro no meio, o e-mail volta a "não visto" e o robô tenta de novo.
- **Robô do Gmail (work/pix/robo-pix.gs, Apps Script; o dono cola):** os bancos num lugar só (`BANCOS`); o e-mail só vale se a PRIMEIRA linha `Authentication-Results: mx.google.com` (a do próprio Gmail) aprovar o DKIM/DMARC do banco, ou se a cadeia de reenvio que o Gmail aprovou (`arc=pass`) trouxer o DKIM do banco. Manda também o pagador e a hora do Nubank (só desempate). Travas: `functions/teste-robo.js`.

## Pedido pela nuvem (pedido.js; S3 parte 1, 20/11/2026)
- Porta `pedido`: POST `{id, doc}` com o mesmo documento que o site gravava direto em `pedidos/<id>` (pedido, `comp`, `cancel`, `avise`). Confere o formato (as regras que eram do firestore.rules), limita 10 por rede/hora (cancelamento 20) e 10 pedidos por telefone/hora, e só aceita comprovante/cancelamento de pedido que ela recebeu (`pedidoIds/<id>`) e que não foi pago. Mandar de novo o mesmo = igual a 1.
- Parte 2: o SITE passa a usar a porta. Parte 3: o firestore.rules fecha a criação direta em `pedidos/`.

## Novidades por e-mail (inscricao.js; S5 + S7)
- Inscrever (site ou "Avise-me") grava `inscricoes/<id>` com `conf: false` e manda 1 e-mail "Confirme" (no máximo 1 a cada 10 min por e-mail; 5 inscrições por rede por hora). O link (`novidades?confirmar=<id>&t=<código>`, vale 7 dias) marca `conf: true`.
- O e-mail do tema e a lista do painel só têm quem confirmou e não saiu (`Inscricao.vale`). A limpeza diária apaga a não confirmada de 7+ dias.

## Travas (functions/teste-*.js; o GitHub roda todas antes de publicar)
- `teste-portas.js`: as 15 portas respondem certo a método errado, corpo vazio, ação inválida, corpo em texto e dono sem login; as portas do site usam uma lista só; cada peça comum aparece num lugar só; os avisos ao celular.
- `teste-email.js`: um só envio de e-mail · `teste-selo.js`: toda porta pública chama o selo.
- No ar: `tools/sonda-nuvem.sh` confere as portas publicadas (sem login, sem gravar). Roda no fim de "Publicar a nuvem" e sozinho pelo workflow "Conferir a nuvem no ar":
  `gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/conferir-nuvem.yml/dispatches -f ref=main`
- **Teste de compra de ponta a ponta** (workflow "Teste de compra…", tools/teste-compra/compra.js; só quando chamado): reservar → pedido pela porta → ficha com o valor exato → PIX do robô simulado → pago, peça segura, token no lugar fechado → token pelo telefone (errado recusado) → aviso repetido = 1 → apaga tudo. O celular do dono recebe o aviso "Novo pedido … Teste automático (robô)".
  `gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/teste-compra.yml/dispatches -f ref=main`
- **Vigia diário** (workflow "Vigia diário da nuvem", tools/vigia-nuvem.sh; 06:37 no Paraguai): sonda, erros das funções nas últimas 24 h e selo de ontem → recado VIGIA → COFRE no status.
