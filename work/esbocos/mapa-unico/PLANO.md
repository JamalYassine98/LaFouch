# O PLANO — o Argus que o dono vê trabalhar (16/12/2026)

Montado a pedido do dono (16/12 02:59: "Finalmente você entendeu PERFEITAMENTE o plano, agora sim, a gente vai pegar isso e montar no
nosso plano atual, bem elaborado. E organizado"). O estudo de como é hoje está ao lado (`ESTUDO.md`). As palavras exatas de cada fala
estão na memória dos planos (`python3 work/stella/memoria/planos.py falas "mapa-de-navegacao"`).
Nesta página cada coisa aparece uma vez: 1 o objetivo · 2 as peças · 3 a ordem · 4 os defeitos · 5 o que falta ler · 6 o que falta organizar · 7 o que já vinha de antes · 8 as falas do dono.

## 1 — O objetivo (do dono)
(Não se chama "a visão": VISÃO é o nome de uma peça do circuito, a que faz os robôs enxergarem — dono 16/12 03:01.)
**Um pedido, um olho trabalhando à vista, uma entrega no chat.**
- O dono pede ao Argus, no chat, como falaria com uma pessoa (02:55: "eu peço um esboço ou traço ao Argus: o olho dele trabalha, constrói o esboço e ele me entrega no chat").
- O Argus escolhe o olho; o olho trabalha na tela dele e o dono vê pela câmera, com o cursor andando.
- **O que se vê acontecendo diz quem está trabalhando** (02:57: "se eu vejo a implementação do esboço no app, então eu vejo o olho 'obra' trabalhando. É EXTREMAMENTE intuitivo").
- O pedido atravessa os olhos como uma passagem de bastão visível: **Traço** (a proposta: o app como ficaria) → **Obra** (a proposta virando app) → **Retratos** (o que ficou × o proposto) → a entrega.
- Para que serve tudo (02:44): "A navegação, a conferencia, a forma como o retrato, traço, e as coisas são vistas nas cameras, tudo isso é para facilitar o resultado." · (02:23) "aumentar a eficiencia, organização sem perder a qualidade dos resultados" · (02:07) "só melhora o que já existe".

O que o objetivo exige para ser verdade (análise da sessão, aceita pelo dono em 02:59):
- a câmera é o lugar onde o trabalho acontece — nunca uma foto ou um vídeo de outro lugar;
- cada olho tem um trabalho só, bem separado (onde dois fazem o mesmo, a câmera deixa de dizer quem é quem);
- o que o Obra mostra é o app mudando a cada passo, não código passando.

## 2 — As peças, e para que cada uma serve no objetivo
| Peça | Para que serve no objetivo | Como é hoje (lido ou medido) | O que falta |
|---|---|---|---|
| **O pedido e a entrega** | o dono fala só com o Argus e recebe no mesmo chat | o Argus chama sessões, responde "recebi pelo PC, respondo quando terminar", às vezes de outro assunto e com texto técnico (as 10 falas de 15/12) | o Argus escolher o olho e entregar no chat sem vai e volta — é o assunto aberto "juntar o Argus" e "um Argus só, olhos como ferramentas" |
| **A tela de cada olho** | é onde o olho trabalha e o que a câmera mostra: "a tela é LITERALMENTE o simulador dele… não precisa separar" (02:31), réplica perfeita | três formas: o cômodo ao vivo (olho na mesa), um vídeo do aparelho no PC, uma foto (conferência). Medido: o Início do cômodo bate com a tela do dono texto a texto; o cômodo do Cofre nasceu 322 px curto; a etiqueta do cursor tampa "Vender"; o Retratos aparece por vídeo numa versão antiga (não medido) | uma tela só por olho, ao vivo, na versão do Teste, do tamanho da tela do dono |
| **O mapa** | o olho chega rápido aonde precisa e o dono vê as rotas, a quebrada em vermelho | o mapa em 6 lugares; o mapa vivo estava vazio desde 14/12 | um mapa só, sempre na versão (feito: o Argus roda o passeio como programa; o passeio guarda o que cada botão faz) |
| **A Visão** (o enxergar) | é a ferramenta que faz os robôs enxergarem (dono 03:01) | `cerebro/visao.py`: lê o vídeo da tela e marca, sem IA, piscou · travou · apagou; só esses pedaços vão à IA. Lido só o começo; usada num ponto só (`aparelho.py`, o vídeo da tela do dono) | ler por dentro; ver onde ela entra no passeio e na conferência (o que as fotos de hoje não pegam: o que pisca entre dois toques) |
| **As mãos** | o cursor anda e aperta como uma pessoa | 4 jeitos de tocar (conferência, aparelho do Argus, celular, passos dos retratos) | um jeito só |
| **O passeio** | conferir sem levar horas | cada conferência refaz o seu, abrindo o app do zero ~2.130 vezes por completa (246 min em 06/12) | um passeio só, na tela do Argus, sem perder os toques repetidos |
| **A conferência** | o Argus sabe "exatamente o que tá diferente do que foi proposto e corrige" (02:40) | compara o app com o Retrato (o antes); a comparação com a proposta não existe (14 projetos guardados, nenhuma conferência os usa); a inteligente (partes 1–3) existe e depende de uma completa | as duas perguntas: "mudou algo que ninguém pediu?" e "ficou igual ao proposto?"; a lógica própria para o simples (pedido de 12/12) |
| **As Pendências** | é onde ficam as fotos e os vídeos das propostas (02:40) | as Pendências do Argus já têm "Esboços para aprovar" e "Novos" (agora × aprovado) | as câmeras só com a tela ao vivo; foto e vídeo de proposta só aqui |
| **Ver cada olho trabalhar** | o dono acompanha o trabalho (02:44; pedido também em 12/12 18:30) | — | a elaborar com o dono |

## 3 — A ordem (PROPOSTA DA SESSÃO — o dono ainda não a aprovou)
O objetivo depende, antes de tudo, de a tela de cada olho ser verdadeira; por isso a sessão propõe:
1. **A tela de cada olho, certa e uma só** (a altura do cômodo, a etiqueta do cursor, todos os olhos pela mesma tela ao vivo, na versão do Teste). *Decidida só pela sessão; a altura tem causa achada e espera o sim do dono.*
2. **O mapa só** (o mapa vivo de volta — **aprovado pelo dono, "Concordo" 02:07**, feito e **conferido no PC 16/12 03:00: 105 lugares, 439 botões na v733**; falta ligar a nuvem; o passeio guarda o que cada botão faz — 1º passo feito; falta um nome só para cada lugar). *Proposta da sessão, começada.*
3. **O passeio só, na tela do Argus**, sem perder os toques repetidos (condição do dono, 02:23). *Proposta da sessão.*
4. **As mãos: um jeito só de tocar.** *Proposta da sessão; o dono: "pode ser" (02:23).*
5. **A conferência contra o proposto**, com a lógica própria para o simples. *Fundamento do dono; a parte é proposta da sessão.*
6. **O pedido e a entrega pelo Argus** (o olho certo, a entrega no chat). *Objetivo do dono; o como fazer vem do assunto "juntar o Argus".*
7. **A tela do mapa e ver cada olho trabalhar.** *Ideias do dono; a elaborar com ele (o esboço mostra a TELA).*

O que a conferência dos assuntos de 15/12 acrescenta à ordem (16/12 03:30; proposta da sessão):
- o passo 1 (a tela de cada olho) tem de decidir o que fazer com o aparelho de cada olho filmado no PC (a parte 2 de "juntar o Argus", feita em 15/12): é ele que aparece como vídeo na câmera;
- o passo 6 (o pedido e a entrega) é o resto de "juntar o Argus": a sala do Argus sempre viva, o olho que conversa, e sair o que sobra; e depende da palavra do dono sobre a escada e o Intelecto;
- a reorganização do código (14 mudanças que faltam do `deve.png`) anda junto com cada peça: ao mexer numa ferramenta, ela vai para o lugar dela no corpo.

Como garantir a qualidade em cada troca: rodar o jeito antigo e o novo na mesma versão e comparar as listas de achados; só troca quando saem iguais.

## 4 — Defeitos achados nesta madrugada (medidos ou lidos)
- O cômodo de um olho nasce curto se nasce com o teclado aberto e nunca mais se corrige (medido: Cofre 322 px mais curto; causa: `#comodos{height:100dvh}` + a altura medida uma vez em `cmdAbre`).
- A etiqueta do cursor fica parada em cima da barra de baixo, tampando "Vender" (na tela do dono e nos cômodos).
- A câmera do Retratos mostra o vídeo do aparelho dele no PC: menor, borrado, na versão 5.86.22 (o Teste está na 5.86.37) e com duas barras de conversa. **Não medido**, lido na print e no código.
- Depois da troca dos nomes, os 242 pedidos antigos do main eram recusados e escritos no `trabalho.log` a cada minuto (20.927 linhas em hora e meia). **Consertado 16/12 03:05** (dito uma vez por pedido).
- Desde a v731 o diagnóstico vem com uma linha de texto antes do pacote e `tools/relatorios.py guarda_pacote` não grava o arquivo (defeito da sessão).
- `tests/run.py` rodou duas vezes sem fechar limpo na v733 (a 1ª terminou com um erro não lido; a 2ª foi cortada pelo tempo). Não investigado.
- No mapa da v733, no simulador: "Mandar uma foto" e "Conversar falando" → nada; "Ver as conversas" → "abre o menu: Foto". A conferir no celular antes de chamar de defeito.

## 5 — O que falta ler por dentro antes de mexer
`setor_site/porta.py` e `etapas.py` · `motor/compara.py` · `familia.py` · `tempo.py` · `origem.py` · `migracao.py` · `autoprova.py` · `limpeza.py` · `rodada.py` ·
`setor_app/emulador.py` · `motor/js/base.js` · o resto de `cerebro/maos/aparelho.py` (as filas e a câmera dos aparelhos) · o resto de `src/nucleo/comodos.js` ·
como a Sala do Argus escolhe entre cômodo, vídeo e foto (`src/89a-sala-argus.js`).

## 6 — O que falta organizar (a lista de 15/12 23:54, na ordem do dono, com o estado de hoje)
1. Os nomes dos olhos por dentro — **feito 16/12** (main + app v733, provado no celular). Restos: apagar as pastas de nome antigo no PC (com o ok do dono); o `firestore.rules` oficial só com o PUBLICAR; o Argus chamar um olho pelo nome novo (teste que só o dono pode pedir).
2. Um crachá só (o do Argus serve a ele e aos olhos; a pulseira só para o Claudinho; aposentar os crachás velhos, o cofre "Cofre da Mesa — ESBOCO" incluído) — aprovado, **não começado**. Estudo: `work/esbocos/cracha-unico/ESTUDO.md`.
3. A reorganização do código pelo plano aprovado (`work/esbocos/sessoes-potenciadas/`): próximo `ao_vivo.py` → `central/laboratorio.py`, depois casos, quem, video, ciclo, placar, gesto, conversa, `base/nuvem.py` — **não começado**.
4. O app perguntando à sala de 2 em 2 s com a mesa aberta — não começado.
5. A espera das sessões no chat por relógio (`chatAcompanha`) — não começado.
6. O Argus na internet (o corpo da nuvem) perguntando de 3 em 3 s — não começado.
7. A trava de perigo nas ordens do laboratório — **não é defeito** (dono 15/12: "isso é pq estamos no laboratorio").
8. Provas quebradas: `prova_aparelho`; `prova_plantao` caso 21; `prova_olhos` (4 casos); `prova_argus_obedece` (1 caso) — não começado.
9. A foto no chat (v729) — feita, **falta o dono testar**.
10. O APK depender do servidor de peças (Maven) — não começado (o cache precisa do sim do dono).
11. A Escada e o Intelecto — esperam a palavra do dono.
12. Um jeito de o Argus acordar a sessão — espera a palavra do dono.
13. A regra 20b desatualizada e o arquivo da personalidade do Argus a confirmar — esperam a palavra do dono.
Outros que ficaram abertos: a mesa com a tela apagada por horas (não provado) · a sala parada 30 dias (não provado) · se a loja real recebeu publicação entre 28/11 e 15/12 e se o site trata os motivos novos de recusa do cupom (não conferido).

## 7 — O que já tinha sido elaborado com o dono ANTES e ficou por terminar (dono 16/12 02:47: "volta as conversas até o ponto que a gente elaborou muitas coisas que ainda falta terminar")
Fonte: a memória dos planos (`python3 work/stella/memoria/planos.py mapa`), que guarda as palavras exatas do dono de cada conversa —
49 assuntos, 46 ABERTOS em 16/12. O estado é o das FALAS guardadas; **não foi conferido no código, assunto por assunto, o que já está feito**.
Para ler as palavras: `planos.py falas "<assunto>"`.

### Os assuntos de 15/12, CONFERIDOS contra o código em 16/12 03:30 (dono 03:16: "Confere os assuntos antigos de ontem que estão pendentes e acrescentaremos ao plano")
14 assuntos de 15/12 na memória dos planos. Conferido = o arquivo foi aberto ou procurado hoje; o que não foi, está dito.

| Assunto de 15/12 | O que o dono decidiu | Conferido no código | O que ficou pendente | Peça do plano (seção 2) |
|---|---|---|---|---|
| **juntar o Argus: um Argus só, o corpo, os 8 olhos, o circuito único** (92 falas) | a ordem de cada mensagem: memória → ferramenta → Groq → sessão (11:00, "É UM CONCEITO SIMPLES"); um Argus só, que nasce leve e lê pela memória (11:14); todas as ferramentas sempre com ele, qualquer que seja o motor (12:47) | parte 1 feita (a escada separa); parte 2 feita (um aparelho por olho no PC, filmado — `cerebro/maos/aparelho.py`); parte 4 em parte (a resposta leva só "PARA O DONO") | parte 3: a sala do Argus sempre viva (vir à tela do dono sem o laboratório) · parte 4: o olho que conversa com o dono · parte 5: sair o que sobra (`TOQUE` e `mandou_mexer` continuam em `cerebro/intelecto/regua.py`) | o pedido e a entrega · a tela de cada olho. **Atenção:** a parte 2 de ontem (o aparelho de cada olho filmado no PC) é o que hoje aparece como "vídeo" na câmera — um dos três jeitos da tela que o dono disse em 16/12 02:31 que não precisa separar |
| **organizar o código pelo circuito** (o plano `sessoes-potenciadas/deve.png`, "Sim" 16:30) | "o circuito tem que ser a referência de como o código vai ficar organizado" (13:35); "Ta faça a organização" (13:28) | das 15 mudanças do plano, **1 feita** (a bateria → `robos/argus/bateria.py`); as mãos já estavam em `cerebro/maos` | continuam no lugar antigo: `cerebro/ciclo.py`, `central/video.py`, `central/quem.py`, `motor/pede_stella.py`, `setor_app/ao_vivo.py`, `motor/casos.py`, `escola/placar.py`, `ferramentas/gesto/*`, `motor/perigo.py`; não existem ainda `central/laboratorio.py`, `cerebro/responde.py`, `base/nuvem.py` | as ferramentas de todos (o mapa, as mãos, a Visão): pela lógica de 16/12 03:07 entram também `motor/explorador.py` e `motor/dedo.py`, que moram na conferência |
| **os problemas do Argus vistos no celular** (10 falas, 01:34–03:13) | "retratos é uma imagem estática e bugada"; as câmeras vazias; diz que tocou sem tocar; "demora demais"; "um vai e volta sem fim" | feito na mesma noite: o dedo de verdade no celular (`tvDedo`), os nomes que se veem, a resposta só com "PARA O DONO" | o Retratos continua por foto ou vídeo (print de 16/12 02:36); a demora e o vai e volta do pedido pelo PC — não medidos hoje | a tela de cada olho · o pedido e a entrega |
| **o laboratório sem limites** (5 falas) | chamar o Claudinho pela janela Mesa; sem o limite de 1 hora; a mesa em segundo plano | feito: v724 (a janela Mesa) e v731 (segundo plano, provado com a tela apagada) | nada do que foi pedido. Não pedidos (ficaram de fora de propósito): a conversa fora da sala; o sim que sobrevive ao reinício | — |
| **o chat avisado pela nuvem** | "Pode fazer" (18:02) | feito e publicado (v730) | a espera das sessões no chat ainda é por relógio (`chatAcompanha`) | seção 6, item 5 |
| **o Argus avisado** | "Sim" (18:08) | parte 1 feita (o PC ouve os pedidos novos) | a sala (o laço de 1 s) e o corpo da nuvem (3 s) | seção 6, itens 4 e 6 (vêm com o crachá único) |
| **os nomes dos olhos por dentro** | "sim" (22:44); "prefiro que tire os nomes antigos" (23:54) | feito 16/12 (main + app v733), provado no celular | as pastas de nome antigo no PC; o `firestore.rules` oficial só com o PUBLICAR | seção 6, item 1 |
| **um crachá só** | "assim fica organizado, limpo e mais seguro" (22:55) | não começado | tudo | seção 6, item 2 |
| **a ordem das obras e a trava de perigo** | "vamos fazer por ordem (com exceção do 7 por que não é defeito)" (23:34) | — | é a lista da seção 6 | seção 6 |
| **publicação na loja por engano** | "não esquenta, pq o app esta incompleto" (17:38): a loja fica como está | — | **não conferido:** se a loja recebeu publicação entre 28/11 e 15/12; se o site trata os motivos novos de recusa do cupom | — |
| **a escola do Intelecto** (32 falas) e **o Intelecto da Stella** (48 falas) | "A escada devia escolher o motor quando a memória não é suficiente… o intelecto não está terminado ainda. Espere para mais instruções" (11:37); um único Intelecto, o maior (12:18) | **não conferido** — é trabalho da outra sessão (a da correção de provas e nota de aluno) | — | "o Argus escolhe o olho" depende do Intelecto e da escada: espera a palavra do dono |
| **a mesa em segundo plano** | — | feito (v731) | fechado | — |
| **o método de organizar** (estudar, juntar, tirar o morto, testar no laboratório) | vale como regra | — | — | vale para cada parte |

### De antes de 15/12 e ligado direto ao plano de hoje (estado das falas; não conferido no código)
- **a conferência do Argus com lógica própria** (12/12 14:57, ideia): melhorar a própria ferramenta de conferência, "que provavelmente tá toda solta e desorganizada", para o simples não precisar de sessão nem de Haiku.
- **ver os olhos trabalhando** (12/12 18:30, ideia): uma animação da Stella enquanto ela trabalha, e ver os ponteiros dos olhos trabalhando pelas câmeras.
- **o Argus mexe como a sessão: réplica e o app do dono pelo crachá** (7 falas: 3 aprovada, 3 decidida).
- **a sua tela ao vivo para o Argus (parte d)** (1 aprovada).
- **a mesa dentro do Argus** (2 aprovada) · **o chat novo** (1 aprovada) · **as cenas do Flow, o rosto do Argus e a mesa ligando** (1 aprovada) · **a mesa alinhada e o escritório do Argus** (1 aprovada).

### O Argus e os olhos (a organização)
- **um Argus só, olhos como ferramentas, e o Fênix guardando na memória** (33 falas: 7 aprovada, 9 elaborada, 10 interpretações a confirmar).
- **os 8 olhos ligados ao Argus (a mesa só sai depois)** (13 falas) · **o Argus lê uma vez e reparte entre os olhos** (10 falas) · **os olhos na nuvem** (5 falas).
- **a casa arrumada: limpar e organizar TUDO, testando na mesa** (8 falas) · **a reestruturação das ferramentas no padrão** (2 esboço).

### O Intelecto, a escada e a escola (é de outra sessão: a da correção de provas e nota de aluno)
- **a escada inteligente: a única que escolhe o motor** (4 falas) · **poucas ferramentas, muito úteis: o entende da frase** (9 falas) · **a régua das frases** (7 elaboradas) · **a colheita por categoria** (6 aprovadas) · **colher com os créditos antes de sábado** (6 elaboradas) · **o super estudo junto com o novo molde** (2 esboço) · **a Stella estuda com o plano do dono e alimenta a própria memória** (1 elaborada).

### A memória
- **a memória em três partes e a memória dos planos** (5 falas: 3 elaborada, 1 aprovada) · **a memória no molde do escritório** (8 falas: 6 elaboradas) · **o cérebro da Stella, um sistema só** (1 elaborada).

### A voz (o dono disse: a voz espera, primeiro a memória)
- **a comunicação da Stella: entender → pensar → gerar o áudio certo** (4 elaboradas) · **a régua e a escola da voz** · **o banco de áudio e a lista de vozes pendentes** (4 elaboradas).

### Outros
- **o spam no atendimento** (2 elaboradas) · **a Elia entra depois, do jeito dela** · **testar para aprender a função** · **como trabalhar com o dono**.

## 8 — As propostas do dono em 16/12, na ordem em que falou
1. **O MAPA** (01:49–01:57): uma melhoria do próprio explorador; mostra em tempo real todas as rotas de navegação e permite testar onde uma navegação está bugada.
2. **Navegar como uma pessoa** (01:51): o mesmo mapa ajuda os olhos a navegar como gente; o dono vê o cursor indo e apertando os botões.
3. **Sempre atualizado, por lógica** (01:53): um meio lógico de ter o mapa sempre na versão, com a rota.
4. **O Argus só roda o programa** (02:05): o passeio é do Argus, sem pensar; funciona no plantão do PC e na nuvem. A nuvem não tem custo (02:15).
5. **Um sistema só** (02:16–02:19): a conferência inteligente, a completa e o mapa estão ligados; unificar no sistema de navegação, com o mapa no centro e cada conferência usando o mapa. Hoje uma completa leva horas.
6. **Sem perder os toques repetidos** (02:23): há animações que só aparecem tocando várias vezes o mesmo botão.
7. **O teste na réplica perfeita do Argus** (02:28).
8. **A tela do Argus É o simulador dele** (02:31): literalmente um só, o que o dono vê nas câmeras; réplica perfeita; não precisa separar. Cuidado para não bugar como as telas dos olhos estão bugando nas câmeras.
9. **Retrato e Traço** (02:40): Traço = como o app ficaria com a proposta; Retrato = como o app era antes da proposta; na conferência o Argus sabe exatamente o que está diferente do proposto e corrige. Fotos e vídeos de proposta ficam na aba de Pendências. (02:44: o dono diz que pode ter confundido — até agora não entendeu o que o Retrato faz em relação ao esboço que ele propõe; por isso propõe tudo isto.)
10. **Ver como cada olho trabalha** (02:44): proposta nova, a elaborar mais tarde.
11. **O objetivo inteiro** (02:55–02:59): um pedido ao Argus → o olho trabalha à vista → a entrega no chat; o que se vê diz quem trabalha (ver a implementação no app = ver o Obra). "Finalmente você entendeu PERFEITAMENTE o plano… montar no nosso plano atual, bem elaborado. E organizado."

## 9 · Andamento

- **16/12 07:19 — o dono: "só continue os planos"; a peça "o Argus escolher o olho sozinho" espera o Intelecto melhorado, que ele passa na vez dela.**
- **Passo 1 (a tela de cada olho), parte A — FEITA, v734 no Teste (16/12 07:30):** a tela do cômodo acompanha a tela cheia do dono (`telaCheia`, um lugar só com o tamanho do teclado). NÃO conferida no celular dele: a mesa 630546 não respondeu às 07:35.
- **Passo 1, parte B — a fazer:** uma câmera só. Lido em `89a-sala-argus.js` (`olhoEstado`/`olhoCartao`): a câmera tem 4 estados — mesa e obra (o cômodo), pc (o vídeo do aparelho no PC, ou uma frase), conf (o vídeo, ou a FOTO da última rodada). A print do Retratos (borrada, 5.86.22) é, pela leitura do código, a foto de reserva de uma rodada antiga — NÃO conferido nos dados. O rótulo do ponteiro em cima da barra de baixo muda tela: espera a palavra do dono.
- **Passo 1, parte B — FEITA, v735 no Teste (16/12 08:1x; dono 07:55 "Aprovado"):** a câmera viva — só o cômodo ou o vídeo, senão "livre"; saíram a foto de cada olho no app e a subida dela no PC (`aovivo.py`). Falta: a foto real no celular; o "Conferindo · 3/35" do alto, que vem da rodada que parou no meio (a rodada só é "viva" por `!selo && feitas < total`, sem ninguém a fechar quando o programa morre) — não mexido.
- **16/12 07:55 — o dono: "não dá para eu ver também outras coisas? A Stella estudando, por exemplo?"** — entra na peça "ver cada olho trabalhar" (a elaborar com ele). Já dito por ele: 15/12 "gostaria de ver a Stella estudando… usando um dos olhos do Argus".
