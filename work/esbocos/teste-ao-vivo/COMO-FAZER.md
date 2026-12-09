# Teste ao vivo no celular — esboço (ESBOCO 30/11 18:3x · Fila 123 · pedido do dono 18:09; conceito da SITE em work/s429/teste-ao-vivo/CONCEITO.md)
**APROVADO pelo dono 03/12 17:39 ("Aprovado, vamos lá") — PRIORIDADE MÁXIMA, antes de tudo.** Montável REFEITO 03/12 17:41 só no escuro sobre a v643 (`base.txt` = ad2e36feb, o que está no LaFouch Teste); o de 30/11 (claro+escuro, base 797b2ecf5) foi para work/obsoletos/esbocos/teste-ao-vivo-30-11/. Comparador Hoje × Proposta (Ajustes, escuro): só as 4 peças da linha nova; no oficial (localhost) a linha, a janela e a faixa não existem.

**Esboço:** `esboco_teste_ao_vivo_escuro.jpg` (só escuro) (celular do dono: Hoje · linha nova · código · testando · faixa · terminou).
**Montável:** `mudanca.patch` em cima da v643 (`base.txt` = ad2e36feb). Fotógrafo: `fotos_tv.py` (abre o app no endereço `lafouch-teste`, como o APK de teste) e `folha_tv.py`.
**Aprovados incluídos:** canal de teste (28/11, opção A: o mesmo pacote, quem diz "sou o teste" é a casca), faixa do canal, Ajustes 46d/89a
(Contas ligadas · Este aparelho, linha de tarefa sem seta), janela de baixo (regra 15), cores (verde = certo/ao vivo, vinho = ação).
**Comparador Hoje × Proposta (Ajustes, claro e escuro):** só a linha nova "Testar com o Claude · Desligado" (4 peças: caixa, ícone, nome,
resumo). Nada mais muda. No app oficial (endereço localhost) a linha, as ações e a faixa NÃO existem — conferido no simulador.

## O que o dono vê (as 5 fotos)
1. **Ajustes › Este aparelho › "Testar com o Claude"** — linha de tarefa (abre a janela de baixo, sem seta), resumo: Desligado ·
   Código · 58 min · Testando · 12 de 30 · 2 diferenças / Tudo igual. Ícone da família (traço 1,6): o sinal ao vivo.
2. **Janela "Testar com o Claude"** — o código grande (Fraunces 48, números de mesma largura, "532 720"), "Mande este número na conversa
   com o Claude.", "Vale por 60 min · só este aparelho de teste", "● Esperando a conversa" e o botão "Novo código" (o antigo morre na hora).
3. **Testando** — "● O Claude está testando" (verde, pisca devagar; parado com "reduzir movimento"), "12 de 30", "Agora: Pedidos online"
   e o botão "Parar o teste" (para no passo em que está).
4. **A faixa do canal** (a MESMA de "TESTE · v642", um lugar só) fica verde durante o teste: "TESTE · v642 · CLAUDE TESTANDO 12/30";
   tocar nela abre a janela. É o único sinal enquanto o Claude anda pelas telas — nada cobre o app.
5. **Terminou** — faixa vinho "TESTE TERMINADO"; a linha diz "2 diferenças"; a janela diz o que foi para a conversa. Na conversa chegam
   só o resumo e as fotos do que deu diferente ou deu erro (regra 18: o programa mede, a IA olha só os suspeitos).

## Como fazer — APP (src/, só no LaFouch Teste)
- **Um arquivo de família:** `src/nucleo/teste-ao-vivo.js` (junto do `canal.js` e do `relatorio.js`). Um estado só (`TV`), uma janela só
  (`lfJanela`), a faixa do canal reaproveitada (`#canalFaixa` ganha as classes `tvOn`/`tvFim`). Liga SÓ com `CANAL.nome === 'teste'`.
- Ajustes: a chave `tv` entra no bloco "Este aparelho" (`AJ_BLOCOS`) com o ícone em `AJ_ICO`; em `96-ajustes.js`, `secs.tv` só existe no
  teste (`{ vai: 'tvTeste', tarefa: true }`) — no oficial é `null` e a linha some sozinha (a lista já pula seção sem conteúdo).
- O código: 6 números de `crypto.getRandomValues` (nunca `Math.random`), vale 1 hora; "Novo código" apaga a sala velha.
- **A sala** (o que a NUVEM fizer): o app usa o MESMO login anônimo do `relatorio.js` (um lugar só), cria `salas/<código>` e lê as ordens
  a cada 2 s enquanto a janela/sala estiver viva (uns 1.800 pedidos por hora, dentro do grátis); para tudo quando a sala vence ou o dono para.
- **O condutor** (executa as ordens): só um VOCABULÁRIO fechado — `aba n` · `toca "nome" k` · `rola y` · `digita "campo" "texto"` ·
  `espera ms` · `coleta modo` · `foto`. NADA de código vindo da nuvem (sem `eval`): o que roda no app é o próprio Argus (`work/stella/robos/argus/motor/js`:
  base, retrato, família), embutido no pacote SÓ do teste pelo `build.js` (o mesmo arquivo do simulador e do Android, nada copiado à mão).
- **A foto:** o app ainda não fotografa a própria tela (o `relatorio.js` já diz isso). Precisa de um plugin nativo de captura (Android:
  `PixelCopy` do WebView) — chamado só no teste e só para as telas que o Argus pediu.
- Remendos que NÃO entram: nenhuma tela nova, nenhuma faixa nova, nenhum botão flutuante — a janela de baixo e a faixa que já existem.

## Como fazer — NUVEM (lafouch-teste, functions + regras)
- `salas/<código>`: `{ uid do aparelho, criada (hora do servidor), vence = criada + 1 h, estado: esperando | ligada | parada }` ·
  `salas/<código>/ordens/<n>` (escreve a sessão, lê o aparelho) · `salas/<código>/respostas/<n>` (escreve o aparelho, lê a sessão) ·
  fotos em `salas/<código>/fotos/` do Storage de teste. **TTL** no campo `vence`: tudo se apaga sozinho depois.
- **Entrar na sala:** a sessão nunca guarda chave (regra 22). Uma função `salaEntra(código)` confere (existe, não venceu, ainda está
  esperando) e devolve um token de login de curta duração com a marca `sala = <código>`, válido só até `vence`; a sala passa a "ligada"
  e ninguém mais entra. **5 códigos errados em 10 min = bloqueio** (o código de 6 números não pode ser adivinhado por tentativa).
- **Regras:** o aparelho (uid) cria a sua sala só se ela não existir e lê/escreve nela; a sessão só lê/escreve a sala da sua marca; ninguém
  lista salas; nada depois de `vence`. Só o projeto de TESTE — a loja real nunca tem salas.
- Provas da NUVEM (no Argus, setor_nuvem): sala vencida não abre · código errado 5× bloqueia · uma sala não lê a outra · a loja real
  recusa `salas/` · o aparelho não escreve ordem e a sessão não escreve resposta.

## Como fazer — ESBOCO (o Argus)
- **Um lugar só para o caminho até a tela:** hoje os passos dos Retratos são texto de código (`()=>window.__argus.aba(0)` …). Eles
  passam a ser DADOS no vocabulário do condutor (`{faz:'aba',aba:0}`, `{faz:'toca',nome:'…',k:0}`) — os mesmos para o simulador, o
  Android emulado e o celular. Migração dos Retratos e Projetos com backup, contagem e as provas (é a maior parte do trabalho).
- **A coleta do Android vira a coleta do aparelho** (`setor_app/no_emulador/coleta.py`): o que muda é só o TRANSPORTE — hoje `ev()` fala
  com o WebView pelo adb + CDP; amanhã fala também pela sala. A lógica (que telas, que modos, o que guardar) fica num lugar só.
- **Quem compara continua sendo o Argus da sessão** (`motor/compara.py`, com os Retratos e os Projetos): o celular só junta as peças e,
  quando o Argus pede, a foto. Volta para a conversa: o resumo (telas conferidas, iguais, diferentes, erros) + a foto só das suspeitas.
- Comando da sessão: `python3 work/stella/robos/argus/setor_app/ao_vivo.py <código> [roteiro]` — roteiro padrão = as telas que o último commit mexeu.
- **Medida de tempo no celular real:** fica de fora da porta (o celular do dono não é sempre o mesmo estado); serve só para o dono ver.
- Provas: o oficial não tem a linha nem o condutor · ordem fora do vocabulário é recusada · o mesmo roteiro dá o mesmo resultado no
  Android emulado e na sala de teste (com um aparelho de mentira) · a sala some depois de 1 h.

## Limites (como no conceito)
Só dentro do app (permissões do Android, outros apps e as configurações ficam de fora); o toque é pelo código (não um dedo de verdade);
a sessão só trabalha enquanto conversa com o dono. O robô do dono na mesma sala fica para depois (quando ele tiver motor).

## Ordem sugerida (depois do "implementar" e do LaFouch Teste instalado)
1. NUVEM: sala + função + regras + provas (no projeto de teste). 2. ESBOCO: passos como dados + transporte da sala (com o aparelho de
mentira). 3. APP: a linha, a janela, a faixa, o condutor e o plugin da foto. 4. Primeira rodada com o dono, medindo leituras e tempo.

Testado no simulador (claro e escuro; endereço do teste e do oficial). NÃO testado: aparelho real, tablet, PC, as 3 letras.

## O CONTRATO DA SALA (fixado pela ESBOCO 03/12 17:43 — APP e NUVEM fazem ao mesmo tempo em cima dele)
Firestore do lafouch-teste (REST, como o resto do app):
- `salas/{codigo}` (o aparelho cria): `{ uid, criada: hora do servidor, vence: criada + 3600 s, estado: "esperando"|"ligada"|"parada"|"terminada", versao: APP_BUILD, passo: n, total: N, agora: "nome da tela", difs: n }` — o app atualiza `passo`, `total`, `agora`, `difs` e `estado` (é o que a faixa e a janela mostram).
- `salas/{codigo}/ordens/{n}` (a sessão escreve; n = 1, 2, 3… em ordem, com zeros à esquerda: `0001`): `{ n, faz, ...argumentos, criada }`.
  Vocabulário FECHADO (o resto é recusado com `erro: "fora do vocabulário"`; nunca `eval`):
  `{faz:"aba", aba}` (qual aba; `n` é só o número da ordem — 09/12, v673) · `{faz:"puxa"}` / `{faz:"solta"}` (os dois lugares, v675: sem a vez a sessão testa no cômodo dela, a réplica; a tela do dono é de UM olho por vez — `puxa` pega a vez ou entra na fila, `solta` devolve) · `{faz:"view", id}` · `{faz:"toca", nome, k?:0}` · `{faz:"rola", y}` · `{faz:"digita", campo, texto}` · `{faz:"espera", ms}` (máx. 10000) · `{faz:"coleta", modo:"retrato"}` · `{faz:"foto"}` · `{faz:"fim", total, difs}`.
- `salas/{codigo}/respostas/{n}` (o aparelho escreve, o mesmo n da ordem): `{ n, ok: true|false, erro?, tela: S.view, coleta?: {…o que o Argus coleta hoje (retrato.COLETA)…}, foto?: "salas/{codigo}/fotos/{n}.jpg", ms }`.
- Fotos: Storage do teste `salas/{codigo}/fotos/{n}.jpg` (JPEG ≤ 400 KB).
- O app lê as ordens novas a cada 2 s (a partir da última respondida) só enquanto `estado` = "ligada"; "Parar o teste" = `estado: "parada"` (a sessão vê e para).
- Login: o aparelho usa o login anônimo do `relatorio.js`; a sessão entra pela função `salaEntra({codigo})` → `{ token, vence }` (marca `sala = codigo`). Sala "esperando" vira "ligada" na entrada da sessão.
Até a NUVEM publicar as regras, a APP testa contra o EMULADOR do Firebase (work/stella/robos/argus/setor_nuvem), com uma sessão de mentira escrevendo as ordens.
