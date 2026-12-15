# O MAPA · cada arquivo da Stella em cima do circuito (13/12/2026 20:1x, ESBOCO)

A régua é o circuito (`work/esbocos/sessoes-potenciadas/circuito.png`, 13/12 19:5x). Cada arquivo de `work/stella` (sem as provas)
recebe um de quatro estados:

- **✓ fica**: está no lugar certo e faz o certo. Não se mexe.
- **→ muda de casa**: faz o certo no lugar errado. Muda só o endereço; a lógica fica igual (prova antes × depois).
- **✗ junta**: repete outro, ou conflita com outro. Vira um lugar só.
- **? ponta solta**: não cabe em nenhuma peça do circuito. Vai ao dono.

**O que foi lido:**
- Por inteiro: o intelecto, a fonte, a escola (placar, exercício), a voz (porta, lugares, motor, cache, régua/confere, sons, ouvido, estúdio, chatterbox, troca, desenho, escolha), a escada (a parte do funcionamento, do roteador e da decisão), a conversa da ponte e o caderno.
- Só pelo inventário (o cabeçalho e as funções de cada arquivo): o resto.
- Regra deste mapa: antes de mexer numa parte, os arquivos dela são lidos por inteiro. O mapa pode mudar com essa leitura, e o dono vê a mudança.

## As pastas como ficaram (os nomes do circuito, feito 14/12 16:4x–17:0x; dono 16:30: "troca tudo")

```
work/stella/
  casa.py                 a agenda de endereços (casa.LUGAR: um lugar só para cada pasta)
  cerebro/
    intelecto/            INTELECTO: lê a frase (porta, regua da frase, modelo = o treinado, juncao) · intelecto/voz/ JULGA a voz (confere, aprende, aprendido…)
    ouvido/               OUVIDO: escuta (sons = Whisper + wav2vec2 · fortes)
    visao.py              VISÃO: vê a tela (marca piscou/travou/apagou)
    voz/                  VOZ: fala (geracao, verdade, porta, motor quente)
    escada.py             ESCADA: escolhe o motor
    fonte/                FONTE: acha (ferramentas, caminhos, confere)
  memoria/                MEMÓRIA: guarda (o nome já era o do circuito: não mudou de lugar)
  escola/                 ESCOLA: ensina (escola/intelecto = o material do Intelecto; escola/voz)
  base/                   a base comum (guarda = a porta da nuvem, cotas)
  central/                a central, o plantão, a ponte, o corpo dos robôs
  robos/                  os robôs; robos/argus/maos = as MÃOS do Argus
  ferramentas/gesto/      o gesto (a expressão do rosto) — a decidir com o dono onde mora
```
No PC: D:\LaFouch\Stella\cerebro\intelecto (o Intelecto que vale) · D:\LaFouch\Stella\escola\intelecto (os treinos) · D:\LaFouch\Stella\ferramentas\intelecto (o python dele) ·
D:\LaFouch\Stella\ferramentas\voz\aprendizado\aprendido_es.npz (era ouvido_es.npz). Os registros de antes (esboços antigos, falas do dono, status)
ficam com os nomes da época: são o histórico do que aconteceu.

## 1 · COMUNICA (hoje espalhado em 3 lugares)

| Arquivo | O passo | Estado |
|---|---|---|
| cerebro/intelecto/porta.py | percebe (a frase) · as palavras · a língua | → comunica/ (as palavras e a língua → base/) |
| cerebro/intelecto/intelecto.py | intelecto (formas, sentidos, perfis) | → comunica/ |
| cerebro/intelecto/regua.py | intelecto (a ficha) | → comunica/ |
| cerebro/intelecto/juncao.py | monta | → comunica/ |
| central/quem.py | intelecto (para quem é a frase) | → comunica/ (as sessões e a mesa usam: precisa do sim do dono — já era assim na parte 2) |
| cerebro/voz/geracao/fala.py (o estúdio) | expressa (a voz) | → comunica/ |
| cerebro/voz/geracao/{desenho, troca, fonemas, prosodia, melodia} | expressa: a fábrica de vozes (fonemas e prosodia.acabamento em uso) | ✓ ficam (dono 13/12 20:06) · o chatterbox_fala ✓ FEITO 13/12: saiu (o estúdio é o único gerador) |
| cerebro/intelecto/voz/{confere, ritmo, medidas, natural, estudo} · cerebro/ouvido/{sons, fortes} (eram cerebro/intelecto/voz) | confere (a régua da voz) | → comunica/ · os ouvidos (sons) → base/ · a conta não muda nada (a régua "está pronta") |
| cerebro/voz/verdade/ | a verdade da voz | → base/ (a verdade de cada sentido) |
| cerebro/voz/{porta, lugares, motor, motor_codigo, cache, escolha} | o corpo da voz na placa (o motor quente) | → comunica/ (o corpo dele) · a escolha é teste antigo: ? |
| o caminho da voz de 03/12 (VOZ.py/VOZ.bat, escolha.py, ponte gera/ensina/acabamento) | ✓ FEITO 13/12 (dono 22:15 "pode deletar"): em work/obsoletos/voz-antiga-13-12; a NUVEM tira voz_gera/voz_ensina da lista de ações |
| ferramentas/gesto/{porta, detalhe} | expressa (o gesto) | → comunica/ |
| ferramentas/gesto/regua.py | confere (o gesto) | → comunica/ |
| central/ponte_stella.py: frases, etiquetas, banco_fala, banco_le, lingua_da | expressa no app (o banco de falas) | ✓ conferido 13/12: lingua_da já só chama o intelecto (uma porta só) e põe o empate em português — fica |

## 2 · GUARDA

| Arquivo | Estado |
|---|---|
| memoria/conversa.py, planos.py, indice.py, camadas.py, caderno.py, ata.py, conhecimentos/gera.py | → cerebro/guarda/ (só o endereço) |
| memoria/tira_licao.py | → obsoletos ✓ FEITO 13/12 (work/obsoletos/tira-licao-13-12/) |
| memoria/aprende.py | ✓ FICA TODO NA MEMÓRIA (dono 13/12: "a memória guarda o que a Stella sabe e aprende com o uso e com o que a escola manda") — corrigido: não se divide |
| base/guarda.py | ✓ fica (a porta da nuvem, na base) |

## 3 · ESCOLHE O MOTOR

| Arquivo | Estado |
|---|---|
| cerebro/escada.py | → cerebro/escada/ |
| base/cotas.py: a saúde dos degraus | ✓ FEITO 13/12: voltou à escada (ebd1132a4) |
| base/cotas.py: as cotas | ✓ ficam na base (o Cloud Run, o Test Lab e as imagens também contam nelas, não só a escada) |
| central/trabalho.py: plano_livre, plano, plano_cheio, le_plano, bateu_limite, creditos, teto_hoje | ✓ FEITO 13/12: o plano mora na escada, os créditos pela regra das cotas, saíram a regra vencida, o diário repetido e o teto da nuvem (e5ef5d5bb, d823709f7, 657ef57fb) |
| central/ponte_stella.py: conversa() | ✓ FEITO 13/12: a memória antes da escada (fe3093457) |

## 4 · ACHA A FONTE

| Arquivo | Estado |
|---|---|
| cerebro/fonte/{ferramentas, caminhos, confere} | ✓ ficam (feito na parte 4) |
| robos/argus/motor/pede_stella.py: _palavras | ✓ FEITO 13/12 (e352c1f74) |

## 5 · ENSINA

| Arquivo | Estado |
|---|---|
| escola/{placar, exercicio, medir, treina} · escola/voz/ (21 estudos + o material) | ✓ FEITO 13/12: o estudo da memória foi para memoria/estudo.py; o treino do intelecto entrou (treina.py); a separação da prova num lugar só (medir.separa); os estudos do ouvido entraram, os 31 que acabaram em obsoletos |
| cerebro/intelecto/voz/aprende.py (o banco de erros) e aprendido.py (o ouvido aprendido; era ouvido.py) | ✗ dois jeitos de aprender só da voz → matérias da escola, no mesmo placar, o veredito do dono num lugar só |
| memoria/aprende.py: caso, veredito, rascunha, ultimo_ruim | ✓ ficam na memória (corrigido 13/12, a definição do dono) |
| central/estuda.py (o pedido "estuda" na placa) | ✓ fica na central (é o pedido ao corpo); quem decide o que estudar é a escola |

## A BASE COMUM

| O que | Onde está | Estado |
|---|---|---|
| a porta da nuvem | base/guarda.py | ✓ |
| as cotas | base/cotas.py | ✓ |
| as palavras | 6 cópias (caderno e pede_stella já juntadas 13/12): intelecto/porta, regua, fonte/confere, fonte/ferramentas, indice, aprende (_pal = o cache do intelecto, fica) | ✗ somem quando ficar UM intelecto (o treinado — decisão (e) do dono) |
| os ouvidos (Whisper, wav2vec2) | cerebro/ouvido/sons.py | → base/ |
| a verdade de cada sentido | voz/verdade, os retratos aprovados, a colheita | → base/ (a da voz); as outras ficam onde estão, com o endereço na casa.py |
| o entender comum | ainda não existe (o treino: work/stella/escola/treina.py) | a fazer, quando o treino terminar |

## O QUE NÃO É DO CÉREBRO (fica, com o nome do circuito)

| Arquivo | A peça do circuito | Estado |
|---|---|---|
| central/plantao.py, saude.py, dono.py, estuda.py | o plantão + a ponte, o escudinho | ✓ |
| central/ponte_stella.py (fora a conversa e as falas) | a ponte | ✓ |
| central/vigia.py | o corpo dos robôs (atende a conversa na mesa) | ✓ fica; a ordem dentro do atende segue o circuito (ver 3) |
| central/lugar.py, casa_nuvem.py, nuvem/mesa.py, video.py | o corpo no PC e na nuvem, as câmeras | ✓ |
| central/trabalho.py (fora a hierarquia) | os olhos (as sessões no PC e na nuvem) | ✓ |
| cerebro/ciclo.py | o ciclo por motivo (o plantão chama) | ✓ fica no cérebro, a porta dos motivos (dono 13/12 20:06: sim); a linha plantão → cérebro ✓ desenhada 13/12 |
| robos/argus/* | o Argus e os olhos (o ofício dele: conferir o app e o site) | ✓ |
| cerebro/visao.py (era robos/argus/motor/olho_tela.py) | a VISÃO: a sua tela ao vivo (parte 6) | ✓ |
| robos/semp/*.py, robos/titan, elia, lulinet, laulinet | os outros robôs | ✓ FEITO 13/12: os 21 geradores de esboço do Semp (a função quadro repetida 16×, pastas que não existem) em work/obsoletos/semp-esbocos-20-11; as imagens ficam |

## A ESCOLA DO INTELECTO É UM CICLO SÓ (dono 14/12 23:56 – 15/12 00:01: "como a stella vai aprender se ninguém ensina ela?" · "é tudo um só sistema" · "primeiro faça as melhorias")
O ciclo: a DÚVIDA dele → a ESCADA responde (ou o dono, pelo veredito) → a resposta vira AULA → ele ESTUDA por motivo (cresce por dentro, sem
esquecer) → a PROVA de sempre trava → o que ele ainda não sabe vira a próxima dúvida. Usar e aprender são uma coisa só. Ao lado, as AULAS
PARTICULARES (o Claude professor: escola/intelecto/claude.jsonl) ensinam o que a conversa não traz.
FEITO 15/12 00:xx (melhorando o que existia — o Estuda de 08/12, o F1/F2 do veredito, o pedido 'estuda'):
- a dúvida fica guardada: cerebro/intelecto/modelo.hesitou (as duas gavetas) → aprende.hesitou (as duas fichas) → o caso (hesitou);
- o Estuda: estudo.lista põe "é a X ou a Y?" na fila; estudo.faz_escolha → a escada responde 3 vezes (as 3 iguais, senão o dono decide);
- um caminho só que ensina as gavetas: aprende.ensina_gaveta (o veredito do dono F1/F2 e a dúvida respondida) — conta as aulas na ficha;
- crescer por dentro mora no Intelecto (modelo.cresce/guarda; o carrega lê camadas.pt); o estudo por motivo: cerebro/ciclo ('intelecto':
  a cada 30 aulas, o pedido 'estuda' treina.py aprende → só vai ao cérebro se a prova de sempre não cair).
- A DÚVIDA NA MESMA CHAMADA (dono 15/12 00:24: "se a escada vai de todos modos para o Claude, qual a lógica de não aproveitar para atender a
  dúvida? é justamente a eficiência"): a pergunta à escada leva as duas situações; quem ensina no estudo (o Claude) diz "qual" e a aula entra
  na hora (robos/argus/motor/pede_stella.conversa → aprende.ensina_gaveta); o Groq não ensina — a dúvida segue ao Estuda. O veredito do dono
  depois confirma ou corrige (o caso leva a gaveta escolhida). Um lugar só: aprende.escolhas (as opções) e aprende.sem_nome (a frase).
- FALTA (o dono decide): as dúvidas da COLHEITA (estado 'duvida', o mesmo formato) ainda ficam fora da roda — soltá-las custa o Claude do estudo.

## JUNTAR O ARGUS — UM ARGUS SÓ (dono 15/12 01:02–01:07: "a raiz: EU SABIA… por isso ele não parece um Claude eficiente" · "finalmente é
isso mesmo" · "lembra que eu te falei que ele possui ferramentas?" · "exatamente, agora sim pode juntar o Argus")
O ESTUDO (15/12 01:0x, o código lido por inteiro): o corpo e a cabeça do Argus estão espalhados. O Argus do CHAT tem um pedaço do corpo (as
mãos só se a frase tem um verbo da lista intelecto.TOQUE; a tela do dono só com a mesa) e pensa com o motor mais fraco (o Groq preenchendo o
JSON de pede_stella). O Argus do PC (central/trabalho.py: o Claude Code do plano, a sessão que continua, com os olhos) tem a cabeça inteira,
mas não tem corpo e quase nunca é chamado ("só quando nada antes resolve"). A mesa, que dá corpo, só existe com o laboratório aberto (a
"sala do Argus sempre viva", parte 2 do pacote aprovado 13/12 14:49, nunca foi feita). A frase "estou sem as minhas mãos (o laboratório
está fechado)" é falsa: o aparelho dele no PC existe.
A ORDEM DE CADA MENSAGEM (a escada automática, dono 13/12 23:24 e 15/12 01:07): (1) a MEMÓRIA (o que ela sabe sai na hora) → (2) a
FERRAMENTA (o Intelecto entende o que a frase pede; a memória sabe qual ferramenta resolve — ir a uma tela pelo mapa, tocar, conferir, ver
a tela do dono: o CÓDIGO faz, sem motor) → (3) o GROQ (a conversa simples, que não é trabalho) → (4) a SESSÃO do Argus pelo plano (depois os
créditos), só quando não há ferramenta: consertar, criar, decidir o novo. O que a sessão faz com maestria vira ferramenta ou lição. Os
clientes (Lulinet e Laulinet) seguem com a escada de atendimento delas.
AS PARTES (cada uma com backup, prova e o teste do dono na mesa):
 1. FEITA 15/12 01:2x — a escada separa: memória → ferramenta → Groq (só conversa) → sessão. A marca do professor nas 362 situações de
    trabalho (colheita, resolve.por: 261 sessão · 44 ferramenta confere_tela · 359 conversa, pt+es) → aprende.colhe a leva à ficha (o veredito
    do dono vale mais) → aprende.resolve_de → robos/argus/motor/pede_stella._segue_a_memoria: a ferramenta o código faz; a sessão vai pelo
    chama ARGUS; a dúvida entre situações de trabalho vai à sessão. aprende.SEM_MOTOR: a escada e a ferramenta não viram resposta pronta.
    Saiu a dica "A MEMÓRIA SABE COMO SE RESOLVE" (o código faz no lugar). Provas: ferramentas 31, aprende 163, estudo 70, cérebro 35.
 2. FEITA 15/12 02:xx (pacote "juntar o Argus + os olhos vivos", dono 01:37 "faz um pacote inteiro… é o único jeito de testarmos") — O
    CORPO DE CADA OLHO: um aparelho por olho (o ARGUS e os 8; robos/argus/maos/aparelho.py abre/pede), o LaFouch Teste filmado pelo
    Transmissor e com o olho-cursor do app; tudo o que o olho faz acontece nele (ir, tocar, olhar, CONFERIR). Um caminho só para quem manda:
    a conversa (ponte_stella: o aparelho do ARGUS no lugar do do_argus), a ferramenta confere_tela (no aparelho do RETRATOS) e a SESSÃO do
    Argus no PC com os olhos dela (maos/olho.py pela pasta ~/.stella/olhos, atendida pela ponte — os 8 ao mesmo tempo; a ficha de cada olho e
    a instrução do Argus dizem isso; saiu o "ver e tocar" pela mesa, que não existe desde 14/12). O OLHO APONTA O ERRO (aprovado 01/12: "o
    olho fica parado na tela do defeito"): na conferência o olho lê, passa por cada diferença e FICA na 1ª, sempre (antes só se alguém já
    olhasse); a aba da conferência fica como a tela do olho (as mãos tocam ali). A ZONA amarela medida em cada foto (antes: no retrato, com
    3 px fixos, e desenhada na de agora — o print de 01:34). Fecha 300 s sem trabalho e sem ninguém olhando. A dúvida que não é toda da
    sessão segue para a conversa ("Toca na aba ajustes" ia à sessão). A frase falsa do laboratório saiu (sem mãos só se o aparelho falhou).
    O app (montável para a APP: work/esbocos/olhos-vivos/mudanca.patch sobre a v717): a câmera do olho que trabalha no aparelho mostra o
    VÍDEO (antes só a frase "no PC"), a câmera ampliada diz o que ele faz, e cada foto do aviso leva a SUA zona. Provas: olhos_corpo 12,
    ferramentas 32, plantão 139.
 3. a sala do Argus sempre viva (aprovada 13/12): ele vem à tela do dono sem o laboratório.
 4. a resposta da sessão volta ao chat (o que ela fez e viu), como a de uma sessão — e o 8º olho, o que CONVERSA com o dono (pede, responde,
    repassa ao Argus, confere e volta para contar), dono 15/12 01:31: falta o dono dizer qual dos 8 é.
 5. sai o que sobra: a lista de verbos (intelecto.TOQUE/mandou_mexer nas mãos), o motor fingindo ser o Argus.

## O QUE FALTA — OS PLANOS ATUALIZADOS (dono 14/12 16:30–16:36; vale por cima da lista antiga logo abaixo)

1. **Trocar todos os nomes de uma vez** (dono 16:30–16:33: "faça com calma e troca tudo"; Plantas → Retratos levou mais de um mês aos
   pedaços): Ouvido · Visão · Intelecto · Memória · Escada · Fonte · Voz e Mãos · Escola — o código, os documentos, os comentários e os
   endereços de fora (a pasta do intelecto treinado no PC, os nomes na nuvem). Backup num ramo antes; levantar TODAS as formas de cada nome
   velho; trocar; RELER procurando de novo e repetir até não sobrar nenhum, sem quebrar nada (as provas antes × depois). Junto: as pastas
   do circuito (o item 1 da lista antiga).
2. **O material do Intelecto** (dono 16:33): interpretação de texto · acentos ("é" × "e", "está" × "esta", o dono sem acento) · pontuação e
   vírgula (além dos 28 pares) · o contexto da frase inteira e do conjunto de mensagens da conversa. Ao lado dos nomes da casa e dos
   antônimos (escola/intelecto → escola/intelecto).
3. **O áudio: o Intelecto e o Ouvido aprendem juntos** (dono 16:33): a mesma lição em texto e falada — o Ouvido aprende a escutar com o que
   o Intelecto sabe; o Intelecto aprende a entender o áudio com o que o Ouvido escuta. Material de som: as vozes do estúdio falando a colheita
   (pt/es) para começar; a voz do dono quando o app guardar o áudio do microfone (hoje só o texto).
4. **O treino** (na placa do PC, grátis): a escolha do professor (bge-m3 · e5-large) → a destilação (o Intelecto de hoje ensina o novo, o
   Claude nos erros) com todo o material (1–3).
5. **Sair os remendos do intelecto fraco**: ~~a ponte do F3 (aprende.em_aberto · o caso 'feito' · consulta.achou)~~ SAIU 15/12 00:5x (dono: "tira essa ponte": ela prendia "espera eu voltar da janta" a uma conferência de ontem; na dúvida, a escada decide) — o Intelecto novo percebe a
   continuação da conversa sozinho. O "Sim, é a Ajustes" NÃO vira regra (dono 16:35: é remendo): entra só como lição comum da escola.
6. **H**: a escola pelo motivo (não pelo relógio) · guardar só o novo · o Intelecto também na nuvem.
7. **A voz ouve o veredito**: a situação "reclama da voz" no material → o "errado" do dono chega à voz.
8. **A prova do Argus para as Conversas** (aprovada 16:04): ele mesmo manda, fecha e reabre o app e confere; sai a leitura do run.py.
9. **Os testes do dono no celular**, no final.
Depois dos planos: a Lulinet com corpo + o motor do atendimento (Groq · OpenRouter) · o Argus eficiente (a ordem de fazer no Claude
completo, com o ciclo tentar → conferir → corrigir; a decidir) · a conferência inteligente do Argus · a prova do toque · o retrato de
Ajustes · o GitHub privado · o .git de 3,4 GB.

## A ordem de fazer (uma parte de cada vez, cada uma com backup, prova antes × depois e o Argus na mesa)

1. **As pastas** (só os endereços, nada por dentro): `cerebro/{comunica, guarda, escada, escola, base}`, com a casa.py dizendo onde mora cada uma.
2. **A ordem do caminho**: comunica → memória → escada. ✓ FEITO 13/12.
3. **A hierarquia num lugar só** e a saúde dos degraus de volta à escada. ✓ FEITO 13/12.
4. **As palavras numa só**: 2 juntadas; as 6 que leem de jeitos diferentes somem com o intelecto único (decisão (e) do dono).
5. **O comunica**: a voz e o gesto entram como passos dele, com os ouvidos e a verdade na base.
6. **Um ensinar só**: o banco de erros e o ouvido aprendido da voz viram matérias da escola (o veredito da conversa fica na memória: definição do dono 13/12). A escola já reuniu o treino do intelecto e os estudos do ouvido.
7. **As pontas soltas**: as fases da voz ✓ ficam · o tira_licao ✓ obsoleto · o ciclo ✓ fica · os esboços do Semp ✓ obsoletos · so_chamou e toques._passa (código morto) ✓ saíram.
8. **O entender comum**, quando o treino da outra sessão terminar.
9. **O Argus terminado** (a parte 6): a sua tela ao vivo.

## A CONFERÊNCIA CONTRA O CIRCUITO FINAL (13/12 23:3x, dono: "pode conferir tudo") — uma frase do dono seguida do começo ao fim
Perguntas em cada parada: a memória foi perguntada antes? as ferramentas tentaram antes de gastar? aqui gasta, precisava? a escada aprende?

| Parada (chat · mesa) | Onde | Bate com o circuito? |
|---|---|---|
| 1 a frase chega (texto, foto; "APP, …" com o nome da sessão) | ponte.conversa · vigia | ✓ o dono chamou a sessão pelo nome: vai a ela (é escolha dele) |
| 2 "me leva / abre <tela>" → o mapa vivo, sem motor | vigia.na_tela_do_dono (só no chat) | ✓ "tocar na tela: as mãos, sem motor" (o verbo levar entrou 13/12) |
| 3 a memória: comandos, o veredito, a resposta pronta | vigia.atende → aprende | ✓ antes de tudo (13/12) — mas só acha a resposta IGUAL; não diz "isto eu consigo sem gastar" |
| 4 a escada decide pelo VERBO: ordem → o Argus trabalhando no PC | vigia.pela_escada → escada.decide | ✗ DIVERGE: pula a memória, as consultas, a conferência inteligente e as mãos; não aprende; desde 13/12 22:xx também na mesa (o remendo da junção) |
| 5 a escada decide pelo PESO: "pesado" → o Claude direto, sem o Groq | escada.decide → soma(direto) | ? lista de palavras fixa: aprende QUAL Claude (a rota), mas nunca se o Groq dava conta — o dono decide se fica |
| 6 a pré-consulta e o laço das consultas (a fonte antes de responder) | pede_stella.conversa → fonte/ferramentas | ✓ "consulta antes" — o Claude não paga a consulta |
| 7 o Groq responde; sem certeza → o Claude pela rota que aprende; a amostra auditada | escada.soma / rota / sobe | ✓ a escada inteligente (plano → créditos) |
| 8 o cérebro CHAMA um olho para um fato (uma sessão no PC, sem mudar nada) | pede_stella → rp['chama'] → chama_olho / pedido | ? gasta uma sessão do plano por decisão do motor, e a escada não anota se precisava (não aprende) |
| 9 as mãos: tocar no aparelho dele (mesa) · a trava da ordem | vigia.toque_pedido / executa | ✓ sem motor; no chat diz a verdade ("daqui não tenho as mãos") |
| 10 a junção, a fala final, o caso e a memória da conversa | intelecto.junta · fala_final · aprende.caso · conversa.lembra | ✓ |
| 11 a voz: o estúdio na placa do PC | ponte.banco_fala → fala.py | ✓ grátis (a placa); um gerador só (13/12) |
| 12 o motor do Argus no PC (quando vai): plano → créditos; o modelo pela escada que aprende | trabalho.conta · escada.modelo_sessao | ✓ — mas o "ir ou não ir" é a parada 4 |

**O que diverge:** a parada 4 (a porta do trabalho no PC pelo verbo — a raiz do "confere a tela" gastando); a 5 e a 8 são o mesmo jeito (gasto decidido sem a escada aprender), para o dono decidir.

## O PACOTE DO CONSERTO (dono 13/12 23:39–23:43: "exatamente, você entendeu direitinho" · "não esquece desse pacote") — ELABORADO; a ordem A–H em cima da estrutura de hoje aprovada (dono 14/12 00:0x: "excelente, pode começar")
FEITO · A (14/12): saiu a porta pelo verbo — escada.decide só escolhe o motor de pensar (o ramo "argus" saiu), a régua não tem mais a lista de verbos de
ordem (_ORDEM, a "ordem" da ficha); vigia.pela_escada só pensa; o trabalho no PC é a ÚLTIMA ferramenta do cérebro (pede_stella: o "chama" com a sessão
ARGUS); o pedido ao PC sai de UM lugar na mesa e no chat (vigia.pedido_do_olho: a ordem de fazer ou o fato do olho). Saiu a trava da prova_mesa_nuvem
(escada.decide fixo, o alerta escondido de 13/12). Provas: argus_chama_olho 26/26 ("confere a tela" nunca vai ao PC), mesa_nuvem 19/19, chat_pc 28/28,
cerebro 35/35, argus_obedece 28/28, uma_stella 13/13. Backup: backup-2026-12-14-antes-parte-a. Testada na mesa (14/12 00:03): "Confere a tela de ajustes" → conversa, nada ao PC.
AS GAVETAS PRIMEIRO (dono 14/12 00:17–00:29: "o aprendizado NEM TA ORGANIZADO" · "precisamos DE NOVO organizar" · para cada passo: estudar o
arquivo e a gaveta, fazer, testar no laboratório). As gavetas (a divisão do dono de 11/12): CONVERSAS · ESTUDA · SABE · PLANOS (o que o dono
planeja com cada robô), todas divididas pelos OFÍCIOS (o trabalho de cada robô). A ordem: 1 os casos em CONVERSAS · 2 o placar (SABE) com uma
porta só · 3 a ficha da escola no SABE · 4 os PLANOS pela guarda (se as sessões alcançarem a casa) · 5 só no fim o código numa casa só.
FEITO · gavetas 1 (14/12): O CASO MORA NA CONVERSA — a fala do robô leva o caso (conversa.lembra caso=, conversa.casos, conversa.julgou;
aprende.caso/casos lêem e gravam ali); saiu a gravação dupla (o pedido e a resposta iam também a stellaAprendizado/casos). Sem mudar a regra da
nuvem (stellaMemoria/<robô> já era permitido). A caixa da conversa segue a do aprendizado (aprende._conversa); o momento do caso em milésimos.
Os 307 casos antigos: junta_casos.py (uma vez, no PC, backup em D:\LaFouch\Stella\central\backup-2026-12-14-casos); o caderno velho FICA até o dono
conferir. Achados para a NUVEM: firestore.stella.rules ainda aceita 'roteador' (virou placar em 13/12) e, depois da conferência, 'casos'.
As ideias do dono: (1) a escada experimenta DESCER um nível — se não deu conta, aprende ("isso também é informação valiosa"); (2) a porta pelo
VERBO é remendo puro: pelo contexto (a memória) a Stella deduz a ferramenta; sem ferramenta, aí sim o Argus no PC — vale para TODOS os robôs
("peço ao Semp para tirar foto: é só apertar o botão… ir direto pro Claude Code não faz sentido").
O caminho de uma frase, para qualquer robô (só com o que já existe):
1. ENTENDER: o intelecto liga a frase a uma SITUAÇÃO da memória (a colheita, o intelecto treinado) — sai a lista de verbos de ordem (regua._ORDEM / escada.decide).
2. A MEMÓRIA diz como aquilo já foi resolvido: o caso (aprende.caso) já grava degrau, toque e caminho — devolve, além da resposta pronta, o JEITO que resolveu.
3. A FERRAMENTA, escolhida pelo cérebro (pede_stella já escolhe acao/vai/consulta/chama): a ordem não é mais desviada antes; o TRABALHO NO PC vira a
   ÚLTIMA ferramenta da lista; as ferramentas de cada robô vêm da ficha dele (Semp: a câmera; Titan: o câmbio…).
4. A ESCADA APRENDE NOS DOIS SENTIDOS: a subida que já existe (rota, chance, placar 'escada') + a DESCIDA — de vez em quando um nível abaixo (Groq×Claude,
   Haiku×Sonnet×Opus, o modelo do trabalho no PC); deu conta = anota e começa mais baixo; não deu = sobe na hora e anota (o "serve" e a conferência julgam).
5. A escada anota o uso do trabalho no PC: terminou sem mudar nada (só leu) = "este tipo não precisava".
Fica como está: o "APP, …" do dono vai direto à sessão; as travas duras (a loja oficial, publicar, toque sem ordem) nunca descem; a hierarquia plano → créditos → reserva.
A ordem de fazer, em partes: (1) tirar a porta pelo verbo e pôr o trabalho no PC como a última ferramenta (conserta o remendo de 13/12 na mesa e no chat) ·
(2) a memória devolve o jeito que resolveu · (3) a descida da escada · (4) as ferramentas na ficha de cada robô · (5) o intelecto treinado no lugar da régua das palavras.
A prova de cada parte: o raciocínio no PC antes × depois (13/12: 17 de 21) e a mesa com frases novas, inclusive pequenas ("confere a tela" nunca mais abre trabalho no PC).
FEITO · o mapa vivo (14/12, dono 00:51 "resolver na raiz"): (3) o ciclo pede UM mapa por versão, pela lista de pedidos do PC (sai a lembrança só
na memória, que zerava a cada religada da ponte — 00:02 e 00:37 no Opus); (2) o mapa vivo mora na gaveta SABE, pela guarda
(stellaAprendizado/mapa; caminhos.VIVO/versao_viva/grava_vivo; o explorador grava sozinho, sem commit) — a regra da casa ganhou 'mapa' e
perdeu 'roteador' (firestore.stella.rules e as cópias; casa_vivo.mjs com a trava). (1) "o Argus nunca escreve no main" era só um comentário
velho (as instruções já deixavam o push sem forçar): corrigido. FALTA: publicar a regra na casa (lafouch-stella) e o modelo pelas palavras (parte D).
FEITO · 14/12 01:1x–01:4x: o caso de queda fica DITO (degrau 'ninguém', aprende.NINGUEM; corrige_quedas.py no PC: 20 casos e 19 itens de
lixo da fila) · o Argus no PC usa a mesma decisão de motor de cada parte (trabalho.modelo_argus → modelo/peso; o pedido de 01:20 rodou no Haiku)
· gavetas 2: O PLACAR COM UMA PORTA SÓ (placar.anota com várias linhas numa gravação; guarda.acrescenta aceita várias; o grava só traduz a
prova; o estudo deixou de gravar uma por vez). Achados para depois: o veredito pela lista de palavras (BOM/RUIM → o intelecto, parte C); a tarefa
simples acorda a sessão inteira do Argus (parte D); as provas com a nuvem de mentira gravam a cópia no endereço real da caixa.
DECIDIDO · os PLANOS (dono 14/12 01:48: "vamos deixar para quando o Argus realmente estiver completo"): ficam no git por enquanto — é a porta
que todos alcançam (as sessões não têm o crachá da casa). O passo 4 das gavetas sai da lista. PARA QUANDO O ARGUS ESTIVER COMPLETO: os planos
atrás da porta blindada (a guarda) + o HISTÓRICO no porteiro (o livro de registro: só as linhas que mudaram, com data e robô, no PC) + o corpo
da nuvem puxando o main ao acordar (hoje lê os planos da imagem, talvez atrasados).
FEITO · D, A ESCADA NOS DOIS SENTIDOS (14/12 ~02:0x; dono 13/12: "testar o nível anterior… isso também é informação valiosa"): uma frase em cada
DESCE_CADA (10, pela conta da frase — escada.desce_agora, não sorte) experimenta o nível anterior; o resultado vai ao mesmo caderno ('escada').
· decide: a pergunta pesada só vai direto ao Claude enquanto o Groq não mostrou que dá conta (chance no tipo peso:<p>; o soma anota).
· rota: na vez de descer, começa um degrau abaixo do menor gasto. · modelo_sessao (os olhos): desce com experiência firme (10+ vezes, 90%+ —
a experiência VIVIDA, escada._vividas, que trocou o _conferidas) ou na vez de descer. Travas: prova_escada_inteligente 23/23.
Fica para depois: a tarefa simples acorda a sessão inteira do Argus (a leitura toda) · o _fecha anotar "terminou sem mudar nada" (sem quem use ainda).
FEITO · C (14/12 04:1x–07:0x): o intelecto treinado na conversa (intelecto.gaveta, no processador; a régua da dúvida; o "para quem"; a memória
pergunta a ele primeiro) e a COLHEITA NA MEMÓRIA VIVA (9.277 fichas, 96.618 lições). Testado na mesa: "boa noite, já vou deitar" → da memória em 1 s.
FEITO · G1 (14/12 07:44 "Sim"): O PEDIDO DE TRABALHO VAI À FERRAMENTA — a lição colhida da categoria "trabalho" não responde (aprende._so_faz:
a do dono continua); o que o INTELECTO entendeu da frase inteira vai ao cérebro ("O QUE A FRASE PEDE"), que escolhe a ferramenta; SAIU a
pré-consulta por palavras (regua.PRE_CONSULTAS, ferramentas.antecipa); o caso guarda as consultas que a resposta usou e o aprender com o uso
não guarda resposta de consulta (no lugar de adivinhar pelas palavras). Provas: aprende 139, ferramentas 20, argus_chama_olho 26,
varios_passos 13 + as do cérebro iguais. FALTA testar na mesa. A SEGUIR (o dono decide): G2 (a escola com um método só) · G3 (uma lição ensina todas).
FEITO · C, o fim (14/12 08:11 "Sim"): A MEMÓRIA DEVOLVE O JEITO QUE RESOLVEU — o caso guarda a gaveta que o intelecto leu (e as consultas, G1);
o veredito do DONO ("Exatamente!") ensina à ficha "resolve com: <ferramenta>"; a bronca com ela a faz esquecer; a conversa diz ao cérebro
"A MEMÓRIA SABE COMO SE RESOLVE" e ele pede a ferramenta direto (sem tentar texto, sem subir ao Haiku). Só o veredito ensina. O veredito ainda
é lido por palavras (aprende.BOM/RUIM): trocar pelo intelecto fica anotado. Provas: aprende 142, ferramentas 23, as do cérebro iguais.
ANOTADO · para o F e a escola (dono 14/12 08:45–08:46: "EXCELENTE idéia de estudo pro leitor, sinonimos e antonimos" · "Sim"): (1) uma matéria
OS NOMES DA CASA — cada tela/botão/robô com os jeitos de chamá-lo ("configurações" = Ajustes), como as situações da colheita; (2) os
ANTÔNIMOS ("liga" × "desliga", "aprovado" × "recusado") nas aulas "o que parece mas não é" (o ponto fraco do intelecto); (3) o que o dono
esclarece na conversa ("Sim, é a Ajustes") vira MATERIAL dessa matéria (o caminho de volta). A mesa de 08:42 mostrou: ele não achou
"configurações", não inventou e perguntou "se for a Ajustes…" — o teste do dono é ver se ele aprende com a resposta.
ANOTADO · o escritório (dono 14/12 09:02, a foto: "Argus · Em repouso · 8 olhos livres" enquanto ele conferia pela conversa): a conferência
da conversa (ferramentas.confere_tela) não acende o ao vivo da Sala (robos/argus/motor/aovivo.py — só nas rodadas do plantão). Ligar ao que já existe.
FEITO · F1 (14/12 09:03 "Sim"): A CONVERSA VIRA JEITO — o caso respondido pela memória também guarda a gaveta (vigia); o veredito BOM com
gaveta põe a frase do dono (sem o nome do robô) nos nomes da ficha (o caminho do ensina_pronta); o treino do intelecto lê esses jeitos novos da
memória viva (treina._da_conversa: só os que a colheita não tem, nem na prova — a prova continua justa). Provas: aprende 148; o resto igual.
FEITO · F2 (14/12 09:05 "Sim"): "VOCÊ ENTENDEU ERRADO" VIRA "NÃO É ESTA GAVETA" — 27 situações de bronca marcadas erro='entendeu' (entendeu
errado, interpretou literal, confundiu, fugiu do assunto, não intelecto gíria/sotaque…); o veredito ruim com essa bronca põe a frase em
ficha.nao_e (até 30); "você inventou"/"errou a conta" (a resposta errou, não a gaveta) não mexe; o treino usa como "parece mas não é"
(treina.aulas: um jeito da gaveta × outro jeito × a frase que não é). Provas: aprende 150, estudo 65.
FEITO · A SUA TELA AO VIVO, do jeito aprovado (14/12 tarde; esboço 13/12 15:25/16:16 — substitui o 'olhar' de fotos): LfTela nativo
(MediaProjection, H.264 30 q/s, anel de 20 s; app v715 — precisa do APK novo: só quando o dono pedir), quadro 1/s para a câmera, faixa verde
"<QUEM> VENDO A SUA TELA · PARAR", 10 min por pedido; a ordem 'video' (dono-video.mp4, regras do teste) → aparelho 've_video' → olho_tela
(piscou/travou/apagou) → só as fotos dos momentos ao cérebro; a régua VIDEO_DONO ("olha isso", "piscou", "travou").
FEITO · F4 pontuação (material): escola/intelecto/pontuacao.jsonl (28 pares pt/es), para a destilação no final.
FEITO · G3 (dono 14/12: "uma lição da ESCOLA ensina toda a stella"): o veredito do dono (aprende.veredito, um lugar só) agora ensina também
a ESCADA — o caso guarda o tipo que o motor disse; bom/ruim vira a linha conferida 'por: dono' no caderno dela (escada.anota_dono: Groq →
auditoria; Claude → a subida conferida) — além do intelecto (F1/F2) e da ficha (resolve). A VOZ: o ensina do banco de erros anota a nota no
MESMO placar da escola ('voz'). FALTA para a voz ouvir o veredito da conversa: uma situação "reclama da voz" (erro='voz') na colheita — o
intelecto novo a aprende no treino; aí o veredito manda a fala ao banco. Provas: aprende 157/161 (as 4 de antes), cerebro 35, plantao 139.
DECIDIDO · OS NOMES DO CIRCUITO (dono 14/12 16:14–16:18, "Excelente concordo"): cada peça pelo que faz, uma só para tudo —
OUVIDO (só escuta: a voz do dono e a dos robôs; um só) · VISÃO (vê: a tela, a câmera, as fotos) · INTELECTO (entende o que o ouvido e a
visão trazem — texto, voz com o tom, imagem — e também julga se a voz soa robótica: um Intelecto só, uma lição ensina tudo, G3) · MEMÓRIA
(guarda) · ESCADA (escolhe o motor) · FONTE (acha: consultas e ferramentas) · VOZ e MÃOS (falam e tocam) · ESCOLA (ensina todas).
Hoje: o leitor → Intelecto (14/12 se chamou Entende; o nome Intelecto é do dono, 15/12 00:14); a régua/ouvido da voz → o julgar vai ao Intelecto e o escutar ao Ouvido; o microfone do celular continua dando o
texto na hora (o Ouvido do PC acrescenta o tom). APROVADO (16:20): "olhos" ficam só os 8 olhos do Argus (as ferramentas
dele, desenho de 13/12 13:01: um Argus, uma sessão do plano); a peça que vê se chama VISÃO. Entra junto com "o código numa casa só" (as pastas do circuito), no fim do plano.
FEITO · OS 3 DEFEITOS DO PRINT DE 15:14 (dono 16:24 "Sim"): (1) o "vem" — o gesto que vale num lugar só (pede_stella.gesto: toca · vai · vem ·
sai; antes duas cópias e só toca/vai passavam) e as mãos esperam o "Pode" (vigia.maos_espera; eram 20 s); (2) a tela que não veio chega ao
cérebro com o motivo (ponte: foto_de 'sem_tela:<motivo>' → "precisa do app novo"); (3) tocar num nome de TELA que não está à vista = ir até
ela (aparelho._e_tela, nas duas mãos) e um gesto só diz "Feito" só quando deu (vigia.deu; antes "Feito: não achei"). Travas: prova_varios_passos 22/22.
FEITO · OS NOMES DO CIRCUITO NO CÓDIGO (dono 16:30–16:38 "troca tudo", com calma, relendo): backup-2026-12-14-antes-nomes-do-circuito.
Parte 1 o leitor → INTELECTO (cerebro/intelecto, escola/intelecto, intelecto/modelo.py; as 3 pastas do PC) · parte 2 olho_tela → VISÃO (cerebro/visao.py)
· parte 3 ferramentas/voz → VOZ (cerebro/voz), a régua → o INTELECTO julga a voz (cerebro/intelecto/voz; ouvido.py → aprendido.py), sons +
regua_forte → o OUVIDO (cerebro/ouvido/sons, fortes); o motor quente conta as três pastas. Conferido no PC: a ponte quente com o Intelecto
(16:58, 15,5 s) e uma fala nova gerada e julgada ("Teste dos nomes novos, senhor." → FALA PRONTA, nota 1,0). Achado no caminho: sala.py
chamava para_quem/chamados/NOMES sem importar de quem.py desde 13/12 (a escuta da mesa caía) — corrigido. As falas do dono citadas no
código ficam como ele disse. Provas iguais a antes (aprende 157/161 e casa 15/19 já eram assim).
A NOITE DE 14/12 (dono 16:38 "pode fazer tudo", dormindo): 1 FEITO os nomes (acima) · 2 FEITO o material do Intelecto (escola/intelecto:
acentos, pontuação e vírgula, interpretação, contexto; treina.materiais lê tudo com a colheita) · 3 EM CURSO o Intelecto e o Ouvido juntos
(escola/intelecto/ouvir.py: 160 frases do material faladas pela Voz e escutadas pelo Ouvido na placa → ouvido.jsonl → aulas) · 4 NA FILA o treino
pelo método aprovado (treina.py professor → destila; a trava: não piora em nenhuma língua) · 5 ESPERA: a ponte do F3 só sai quando o Intelecto
novo ler a conversa de antes (conversa_e_frase na leitura de verdade) e provar a continuação — depende do 4 · 6 H ESPERA O DONO: guardar só o
novo apaga versões (só com o sim dele) e o Intelecto na nuvem muda a máquina da nuvem · 7 FEITO a voz ouve o veredito (da_voz → o banco de erros
da Voz; a marca nas fichas da memória pedida ao PC) · 8 FEITO a prova do Argus para as Conversas (4/4 na v717, 0/4 na v715).
PERGUNTAS AO DONO: (a) o gesto (ferramentas/gesto) — fica onde? é da Voz e Mãos; (b) a junção ficou no Intelecto (cerebro/intelecto/juncao.py)
— no circuito ela é "Voz · monta a fala": mover para cerebro/voz mistura os caminhos da voz (que põe porta.py, motor.py no caminho) com os do
cérebro; recomendação: fica no Intelecto e o circuito passa a mostrá-la lá, ou ganha um lugar próprio.
O RESULTADO DA NOITE (14/12 ~20:40): 3 FEITO — as 160 frases faladas e ouvidas (25 com o Ouvido errando: "abrenstock", "sierva la caja"),
ouvido.jsonl no treino. 4 FEITO E BARRADO PELA TRAVA — o professor: o Intelecto de hoje pt 66,0% · es 65,8%; bge-m3 55,5% · 55,6%; e5-large
58,4% · 59,5% (os maiores, SEM treino, acertam menos que o nosso treinado); a destilação com o e5-large (40.000 aulas, 126 min na placa):
pt 67,0 → 65,2 · es 65,0 → 63,0 — PIOROU, o cérebro ficou com o de hoje (a completa guardada em D:\LaFouch\Stella\escola\intelecto\destila-20261214-1826).
Leitura: o professor só ensina onde acerta (70% das aulas, contra 82,7% do de hoje) e puxa a régua para a dele. 5 ESPERA (o Intelecto novo não
passou). 7 a marca da_voz está nas 11 fichas da memória (conferido no assuntos.jsonl do PC; as 10 "dúvidas" que o PC viu já existiam: elogios
iguais em fichas de cliente e de dono). PARA O DONO DECIDIR: o próximo método — (a) treinar o próprio motor maior (e5-large) com as aulas, em
vez de destilar; (b) o "Claude nos erros" (aulas só do que o Intelecto erra); (c) os dois.
