# Os controles da Stella — esboço MONTÁVEL (TRACO, 19/12/2026) · esperando o dono

**O pedido do dono (19/12):** "Ter um botão que abre a janela onde dá três opções": ligar/desligar as animações · ligar/desligar as vozes ·
"Iniciar/pausar/cancelar estudo" — "Tem o botão para iniciar. E ao iniciar, ele vira o botão pausa/resumir — e o botão de cancelar."
"Iniciar o estudo" = a escola estudar o que espera na FOLHA. O lugar: o botão redondo ao lado do título, a janela de baixo ("Isso").

**A base:** o app de verdade, v745 (ramo `app/atualiza-ao-vivo`, `base.txt`). A mudança: `mudanca.patch` (78 linhas; 3 arquivos). As fotos:
`fotos.py` monta as duas cópias (hoje e hoje + a mudança) com o `build.js` do app e fotografa no aparelho do dono, escuro, letra 1×.
- `1-central-hoje-x-proposta.jpg` · `2-o-estudo-nos-tres-momentos.jpg` · `3-quando-nao-da-ou-espera.jpg` · `4-cancelar-A-ou-B.jpg`

## O que muda na tela
1. **Central Stella:** um botão redondo (a família `.ic`, o ícone de ferramenta que o app já tem) ao lado do título. Abre a janela.
2. **A janela de baixo "Controles da Stella"** (a `lfJanela` de sempre: fecha arrastando, tocando fora ou Esc; sem × nem "Fechar"):
   - **Animações** — um interruptor (ligar · desligar), com a frase "Desligadas, as cenas ficam paradas."
   - **Vozes** — um interruptor, com a frase "Ligadas, o PC gera a voz de quem fala."
     (ajuste do dono, 19/12: "E se colocamos um único botão de switch? Para cada um?" — é a peça que o app já tem em Ajustes › Usar biometria:
     `.swrow .sw`. A 1ª versão usava a escolha de dois lados; a janela ficou mais curta.)
   - **Estudo** — uma frase diz o estado e o botão é o do momento:
     parado → "12 coisas esperam na folha." + **Iniciar estudo** · estudando → "Estudando: 5 de 12." + **Pausar** + Cancelar estudo ·
     pausado → "Pausado em 5 de 12." + **Continuar** + Cancelar estudo.
   - **Cancelar** pergunta antes (a confirmação de sempre, o vermelho com o "Voltar" embaixo): "O que ela estudou nesta vez não entra na
     memória. O que espera na folha continua lá."
   - Não dá para iniciar: o PC desligado ("O estudo espera por ele.") ou nada na folha — o botão fica apagado.

## O estudo das regras dos designers (dono 19/12: "estudar os grandes designers… janela, espaçamento e design do botão")
Lidas as diretrizes da Apple (Human Interface Guidelines: toggles, sheets, layout, buttons) e a página das janelas de baixo do Material
(Google). As do Material sobre o interruptor e os espaços não abriram: nenhum número delas foi usado.
- O que o esboço já cumpria: o interruptor numa linha (o nome à esquerda, ele à direita) · o estado não só pela cor (a bolinha muda de lado) ·
  a janela para uma tarefa simples, que fecha arrastando ou tocando fora · toda área de toque ≥ 44 × 44 · um só botão de destaque, e ele não
  destrói · o texto do botão começa com verbo.
- O que mudou por causa do estudo:
  1. **"Pausar" e "Cancelar estudo" com a mesma altura** (52): o preferido se marca pelo estilo, não pelo tamanho.
  2. **Quem espera diz que espera:** tocou "Iniciar" → o botão diz "Iniciando…" até o PC confirmar ("Pausando…", "Continuando…",
     "Cancelando…"); o interruptor fica apagado enquanto o PC não confirma. A tela só muda de estado quando o PC confirma.
  3. **Uma linha fina** separa os dois interruptores do bloco do Estudo (16 acima, 16 abaixo).
- O que fica para o dono escolher — **a confirmação do cancelar** (`4-cancelar-A-ou-B.jpg`): A = a peça de sempre do app, outra janela por
  cima · B = a regra da Apple ("uma janela de cada vez"), a pergunta dentro da mesma janela. Escolher B só aqui deixaria esta tela diferente
  do resto do app; mudar a peça para todos é outro trabalho.
- A Apple não dá medidas de margem nem de espaço para o celular (manda seguir as do sistema): os espaços continuam os da regra do projeto.
- Fontes: developer.apple.com/design/human-interface-guidelines/ (toggles · sheets · layout · buttons) ·
  github.com/material-components/material-components-android (docs/components/BottomSheet.md).

## A confirmação do cancelar: o que o padrão diz (dono 19/12: "Qual é o padrão dos designers de alto luxo?")
Lidas também as páginas da Apple sobre alertas, folhas de ação e janelas modais. O padrão é a **A**, e eu tinha errado ao chamar a B de "a regra
da Apple": a regra "uma janela de cada vez" é sobre janelas de tarefa; a confirmação é outra peça, curta, e a Apple diz que ela pode aparecer por
cima de uma janela aberta. O que as páginas dizem:
- Confirmar só a ação destrutiva incomum e que não tem volta (não a comum e desfazível) — cancelar o estudo é desse tipo.
- A confirmação é uma peça separada e curta, com um jeito claro e seguro de desistir; nunca duas confirmações ao mesmo tempo.
- A escolha que destrói fica em destaque, no alto da pilha; o desistir, embaixo. O botão diz o verbo certo, nunca "Sim" / "Não" / "OK".
- Nenhuma das páginas recomenda confirmar dentro da mesma tela (a B).
A peça de confirmação do app já é assim: o vermelho em cima, o "Voltar" embaixo.
- O dono (19/12): o nome "Controles da Stella" — "Sim" · o ícone de ferramenta — "Sim".
- Fontes: developer.apple.com/design/human-interface-guidelines/ (alerts · action-sheets · modality).

## As diferenças Hoje × Proposta na tela (medidas nas fotos)
- O botão novo, à direita do título.
- **O título e tudo abaixo dele descem 17 px.** Motivo: a linha do título passa a ter a altura do botão (44 px), como em toda tela do app com
  botão ao lado do título (Caixa, Despesas) — é a regra da família `.view>.top`, não um ajuste desta tela.

## Como fazer (o jeito natural — regra 12)
- `src/89-notificacoes.js`, `renderCentral`: o botão entra no cabeçalho que já existe.
- `src/familias/stella-agora.js`: a janela é da família da Stella — `stCtl` (o estado, em `S.stella.ctl`), `stChave` (o interruptor com as classes que já
  existem: `.swrow .sw`), `stCtlHtml`, e as ações `stCtl · stEstuda · stCancela` (e `stCancelaSim · stCancelaNao`, só se o dono escolher a confirmação B).
- `www/style.css`: uma linha (`.stCtl`), só os espaços 8 / 16 / 24.
- Nada novo de família: `lfJanela`, `lfConfirma`, `.ic`, `.swrow`/`.sw`, `.go`, `.mini`, `.hint` já existem.

## O que o esboço NÃO faz (falta para funcionar de verdade)
- **As ordens não vão ao PC.** No esboço os botões só mudam a tela. Para valer: o app manda a ordem (como já manda "para os estudos"), o PC
  obedece e conta o estado ao vivo, e a tela mostra o que o PC confirmar.
- **O estudo da folha não existe no PC.** Hoje a folha só guarda; nada a estuda sozinho (work/stella/memoria/LEIA.md §9.x; o livro da escola
  em work/esbocos/stella-fala). "Iniciar" precisa dessa parte.
- **Animações e vozes:** ainda não li como o app e o PC ligam e desligam cada uma; o esboço só mostra a escolha.

## O que foi e o que não foi conferido
- Conferido: as duas cópias montam com o `build.js` do app; a tela abre sem erro de página; a janela foi fotografada em 6 estados; a
  diferença Hoje × Proposta da tela foi medida nas fotos.
- NÃO conferido: o comparador do Argus (todas as peças, todos os aparelhos); tablet e PC; a letra; o toque de verdade no celular do dono.
  Antes de ir à implementadora o esboço passa pelo comparador.

## Uma regra a combinar
- A regra 15 do projeto diz "2–3 opções = escolha de dois lados". Ligar/desligar passa a ser o interruptor (aqui e, pela regra da família,
  onde mais houver ligar/desligar): se o dono aprovar, a regra ganha essa linha.

## Para o dono decidir
- O nome da janela ("Controles da Stella" é o meu palpite).
- O ícone do botão (usei o de ferramenta, que já existe no app).
