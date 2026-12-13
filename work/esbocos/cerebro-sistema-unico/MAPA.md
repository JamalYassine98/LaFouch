# O MAPA · cada arquivo da Stella em cima do circuito (13/12/2026 20:1x, ESBOCO)

A régua é o circuito (`work/esbocos/sessoes-potenciadas/circuito.png`, 13/12 19:5x). Cada arquivo de `work/stella` (sem as provas)
recebe um de quatro estados:

- **✓ fica**: está no lugar certo e faz o certo. Não se mexe.
- **→ muda de casa**: faz o certo no lugar errado. Muda só o endereço; a lógica fica igual (prova antes × depois).
- **✗ junta**: repete outro, ou conflita com outro. Vira um lugar só.
- **? ponta solta**: não cabe em nenhuma peça do circuito. Vai ao dono.

**O que foi lido:**
- Por inteiro: o leitor, a fonte, a escola (placar, exercício), a voz (porta, lugares, motor, cache, régua/confere, sons, ouvido, estúdio, chatterbox, troca, desenho, escolha), a escada (a parte do funcionamento, do roteador e da decisão), a conversa da ponte e o caderno.
- Só pelo inventário (o cabeçalho e as funções de cada arquivo): o resto.
- Regra deste mapa: antes de mexer numa parte, os arquivos dela são lidos por inteiro. O mapa pode mudar com essa leitura, e o dono vê a mudança.

## As pastas como deveriam ser (espelho do circuito)

```
work/stella/
  casa.py                 a agenda de endereços (✓ fica: é a base de tudo)
  cerebro/                O CÉREBRO, UM SISTEMA
    comunica/             1 · percebe · entende · monta · expressa · confere
    guarda/               2 · a memória
    escada/               3 · escolhe o motor (+ o funcionamento e a hierarquia)
    fonte/                4 · acha a fonte (✓ já está)
    escola/               5 · ensina (uma lição vale para todas)
    base/                 a base comum: a porta da nuvem, as cotas, as palavras, os ouvidos, a verdade, o entender comum
  central/                A CENTRAL + O PLANTÃO E A PONTE + o corpo dos robôs (PC e nuvem)
  robos/                  os robôs (o ofício de cada um) — o Argus e os olhos
```

## 1 · COMUNICA (hoje espalhado em 3 lugares)

| Arquivo | O passo | Estado |
|---|---|---|
| cerebro/leitor/porta.py | percebe (a frase) · as palavras · a língua | → comunica/ (as palavras e a língua → base/) |
| cerebro/leitor/entende.py | entende (formas, sentidos, perfis) | → comunica/ |
| cerebro/leitor/regua.py | entende (a ficha) | → comunica/ |
| cerebro/leitor/juncao.py | monta | → comunica/ |
| central/quem.py | entende (para quem é a frase) | → comunica/ (as sessões e a mesa usam: precisa do sim do dono — já era assim na parte 2) |
| ferramentas/voz/geracao/fala.py (o estúdio) | expressa (a voz) | → comunica/ |
| ferramentas/voz/geracao/{chatterbox_fala, desenho, troca, fonemas, prosodia, melodia} | expressa: a fábrica de vozes e o material da escola (corrigido 20:06: fonemas e prosodia.acabamento estão em uso pela régua e pelo estúdio; o desenho e a troca fizeram o timbre e o áudio-modelo — servem aos robôs que vão nascer) | → comunica/ (ficam todas) |
| ferramentas/voz/regua/{confere, sons, ritmo, medidas, natural, regua_forte, estudo} | confere (a régua da voz) | → comunica/ · os ouvidos (sons) → base/ · a conta não muda nada (a régua "está pronta") |
| ferramentas/voz/verdade/ | a verdade da voz | → base/ (a verdade de cada sentido) |
| ferramentas/voz/{porta, lugares, motor, motor_codigo, cache, escolha} | o corpo da voz na placa (o motor quente) | → comunica/ (o corpo dele) · a escolha é teste antigo: ? |
| ferramentas/voz/pc/VOZ.py | ensinar a voz pelo ouvido do dono (o atalho do PC) | ✗ junta com a escola |
| ferramentas/gesto/{porta, detalhe} | expressa (o gesto) | → comunica/ |
| ferramentas/gesto/regua.py | confere (o gesto) | → comunica/ |
| central/ponte_stella.py: frases, etiquetas, banco_fala, banco_le, lingua_da | expressa no app (o banco de falas) | ✗ a língua da fala já é do leitor (lingua_da só chama ele): fica uma porta só |

## 2 · GUARDA

| Arquivo | Estado |
|---|---|
| memoria/conversa.py, planos.py, indice.py, camadas.py, caderno.py, ata.py, conhecimentos/gera.py | → cerebro/guarda/ (só o endereço) |
| memoria/tira_licao.py | → obsoletos (dono 13/12 20:06: sim; o jeito normal hoje é "Argus, esquece: …") |
| memoria/aprende.py (720 linhas) | ✗ metade é guardar (as lições, as fichas, a resposta pronta) e metade é APRENDER (o caso, o veredito do dono, o rascunho da lição): a parte de aprender vai à escola |
| base/guarda.py | ✓ fica (a porta da nuvem, na base) |

## 3 · ESCOLHE O MOTOR

| Arquivo | Estado |
|---|---|
| cerebro/escada.py | → cerebro/escada/ |
| base/cotas.py: a saúde dos degraus | → escada/ (o circuito põe o funcionamento DENTRO da escada; eu tinha posto na base na parte 4) |
| base/cotas.py: as cotas | ✓ ficam na base (o Cloud Run, o Test Lab e as imagens também contam nelas, não só a escada) |
| central/trabalho.py: plano_livre, plano, plano_cheio, le_plano, bateu_limite, creditos, teto_hoje | ✗ a HIERARQUIA está em três lugares: o 1º bolso (o plano) no trabalho.py, o 2º e o 3º (créditos e reserva) nas cotas, e a ordem no escada.bolso. O circuito diz "uma hierarquia": um lugar só, na escada |
| central/ponte_stella.py: conversa() | ✗ a ORDEM: hoje decide a escada antes da memória, e a ordem de fazer pula a memória. Circuito: comunica → memória → escada |

## 4 · ACHA A FONTE

| Arquivo | Estado |
|---|---|
| cerebro/fonte/{ferramentas, caminhos, confere} | ✓ ficam (feito na parte 4) |
| robos/argus/motor/pede_stella.py: _palavras | ✗ chama a conferência por outro nome: usa direto |

## 5 · ENSINA

| Arquivo | Estado |
|---|---|
| escola/{estudo, placar, exercicio, medir} | → cerebro/escola/ (só o endereço) |
| ferramentas/voz/regua/aprende.py (o banco de erros) e ouvido.py (o ouvido aprendido) | ✗ dois jeitos de aprender só da voz → matérias da escola, no mesmo placar, o veredito do dono num lugar só |
| memoria/aprende.py: caso, veredito, rascunha, ultimo_ruim | ✗ o veredito do dono na conversa → a escola |
| central/estuda.py (o pedido "estuda" na placa) | ✓ fica na central (é o pedido ao corpo); quem decide o que estudar é a escola |

## A BASE COMUM

| O que | Onde está | Estado |
|---|---|---|
| a porta da nuvem | base/guarda.py | ✓ |
| as cotas | base/cotas.py | ✓ |
| as palavras | 8 cópias: leitor/porta (palavras), regua (_palavras), fonte/confere (palavras), fonte/ferramentas (_palavras), caderno (_palavras), indice (palavras), aprende (_pal), pede_stella (_palavras) | ✗ uma só, na base; cada cópia é estudada antes (umas tiram acento, outras não; umas cortam "não", outras não — juntar sem estudar muda respostas) |
| os ouvidos (Whisper, wav2vec2) | ferramentas/voz/regua/sons.py | → base/ |
| a verdade de cada sentido | voz/verdade, os retratos aprovados, a colheita | → base/ (a da voz); as outras ficam onde estão, com o endereço na casa.py |
| o entender comum | ainda não existe (a outra sessão está treinando: work/esbocos/stella-estudo/leitor-treino) | a fazer, quando o treino terminar |

## O QUE NÃO É DO CÉREBRO (fica, com o nome do circuito)

| Arquivo | A peça do circuito | Estado |
|---|---|---|
| central/plantao.py, saude.py, dono.py, estuda.py | o plantão + a ponte, o escudinho | ✓ |
| central/ponte_stella.py (fora a conversa e as falas) | a ponte | ✓ |
| central/vigia.py | o corpo dos robôs (atende a conversa na mesa) | ✓ fica; a ordem dentro do atende segue o circuito (ver 3) |
| central/lugar.py, casa_nuvem.py, nuvem/mesa.py, video.py | o corpo no PC e na nuvem, as câmeras | ✓ |
| central/trabalho.py (fora a hierarquia) | os olhos (as sessões no PC e na nuvem) | ✓ |
| cerebro/ciclo.py | o ciclo por motivo (o plantão chama) | ✓ fica no cérebro, a porta dos motivos (dono 13/12 20:06: sim); o circuito ganha a linha plantão → cérebro |
| robos/argus/* | o Argus e os olhos (o ofício dele: conferir o app e o site) | ✓ |
| robos/argus/motor/olho_tela.py | a sua tela ao vivo (parte 6) | ✓ |
| robos/semp/*.py, robos/titan, elia, lulinet, laulinet | os outros robôs | ? os .py do Semp são esboços de telas de 20/11 (fazem quadros, não trabalham): são do robô ou obsoletos? |

## A ordem de fazer (uma parte de cada vez, cada uma com backup, prova antes × depois e o Argus na mesa)

1. **As pastas** (só os endereços, nada por dentro): `cerebro/{comunica, guarda, escada, escola, base}`, com a casa.py dizendo onde mora cada uma.
2. **A ordem do caminho**: comunica → memória → escada; a ordem de fazer leva o que a memória sabe.
3. **A hierarquia num lugar só** e a saúde dos degraus de volta à escada.
4. **As palavras numa só**, na base (depois do estudo de cada cópia).
5. **O comunica**: a voz e o gesto entram como passos dele, com os ouvidos e a verdade na base.
6. **Um ensinar só**: o banco de erros, o ouvido aprendido e o veredito da conversa viram matérias da escola.
7. **As pontas soltas**: o que o dono decidir (as fases antigas da voz, os esboços do Semp, o tira_licao, o ciclo).
8. **O entender comum**, quando o treino da outra sessão terminar.
9. **O Argus terminado** (a parte 6): a sua tela ao vivo.
