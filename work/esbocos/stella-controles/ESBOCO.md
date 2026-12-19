# Os controles da Stella — esboço MONTÁVEL (TRACO, 19/12/2026) · esperando o dono

**O pedido do dono (19/12):** "Ter um botão que abre a janela onde dá três opções": ligar/desligar as animações · ligar/desligar as vozes ·
"Iniciar/pausar/cancelar estudo" — "Tem o botão para iniciar. E ao iniciar, ele vira o botão pausa/resumir — e o botão de cancelar."
"Iniciar o estudo" = a escola estudar o que espera na FOLHA. O lugar: o botão redondo ao lado do título, a janela de baixo ("Isso").

**A base:** o app de verdade, v745 (ramo `app/atualiza-ao-vivo`, `base.txt`). A mudança: `mudanca.patch` (3 arquivos). As fotos:
`fotos.py` monta as duas cópias (hoje e hoje + a mudança) com o `build.js` do app e fotografa no aparelho do dono, escuro, letra 1×.
- `1-central-hoje-x-proposta.jpg` · `2-o-estudo-nos-tres-momentos.jpg` · `3-cancelar-e-quando-nao-da.jpg`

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
- **A confirmação do cancelar** é a peça de sempre do app (a A): ver a seção seguinte. A alternativa B (a pergunta dentro da mesma janela)
  saiu do esboço — dono 19/12: "Como você recomende".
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
  existem: `.swrow .sw`), `stCtlHtml`, e as ações `stCtl · stEstuda · stCancela`.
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

## APROVADO (dono 19/12 noite) — a análise antes de implementar ("Analise cada função que será mexida")
"Aprovado e pode implementar de pouco em pouco, com calma, sem simulações, cuidado para não criar funções repetidas, ideias duplicadas.
Analise cada função que será mexida, e iremos testar no laboratório."

### Como uma ordem vai do app ao PC hoje (lido no código, só leitura)
- O app escreve um documento em `stellaPedidos/<id>` (`para · de · acao · ordem · quando · estado · dados`). Dois lugares fazem isso, cada um
  com o seu código: `src/nucleo/chat-unico.js` (a conversa) e `src/nucleo/teste-ao-vivo.js` (entrar na sala).
- A NUVEM só aceita as ações da lista `acoes()` de `firestore.rules`: conversar · lembrar · marcar_visto · conferir · android · pausar · retomar ·
  conferir_vozes · saude · preco · cupom · publicar · dinheiro · apagar · voz_gera · voz_ensina · sala_entra · religar · conversa.
  **`estuda` e `para_estudos` NÃO estão na lista**: a ponte do PC sabe obedecê-las (`ponte_stella.py`, ~linha 392), mas o app não consegue pedi-las.
  Hoje "parar os estudos" só chega pelo texto da conversa ("Stella, para os estudos": `vigia.py`, PARA_ORDEM).
- O PC obedece em `central/ponte_stella.py` (a função que despacha por `acao`): `pausar` / `retomar` escrevem a pausa GERAL do PC (`pausa.json`,
  a do escudinho); `para_estudos` → `estuda.pede_parar`; `estuda` → `estuda.valida` + `estuda.pede` (um pedido de estudo com commit, matéria e script).
- O estado volta ao app AO VIVO por `vivoAbre(caminho, função)` (`src/89-notificacoes.js`): a Central já escuta `presenca/argus/pc`, `escola/agora`
  e `escola/boletim` (`stLiga`, em `src/familias/stella-agora.js`); no PC quem conta é `escola/aula_ao_vivo.py`.

### O que cada parte mexe
1. **O PC (TRACO, work/stella):** a ponte ganhar as ordens dos controles no MESMO despacho (sem função ao lado); o PC contar ao vivo o estado
   dos controles (animações, vozes, o estudo: parado / estudando / pausado, quantas coisas esperam na folha) pelo mesmo canal ao vivo que já
   existe; e o estudo da folha (hoje a folha só guarda: `estudo.folha`, `estudo.leu` e `escola/entrada.py` existem e nada os chama).
2. **A nuvem (COFRE, firestore.rules):** a lista `acoes()` aceitar as ordens novas (e a forma dos dados em `dadosOk`). A TRACO não mexe na regra.
3. **O app (src/, ramo app/atualiza-ao-vivo):** a mudança aprovada (`mudanca.patch`) + mandar a ordem (`stCtlPede`) + ler o estado ao vivo
   (mais um `vivoAbre` em `stLiga`). Para não repetir pela 3ª vez o código que escreve em `stellaPedidos`, a escrita sai para uma função só.
4. **Animações e vozes:** falta ler como cada uma liga e desliga (as vozes estão desligadas desde 17/12; as cenas da Central são vídeos do app).

### A ordem das partes (cada uma testada na mesa antes da seguinte)
A · o PC conta o estado ao vivo e obedece às ordens do estudo que já sabe (cancelar) → B · a regra da nuvem (COFRE) → C · a tela no app,
lendo o estado de verdade → D · o estudo da folha (iniciar / pausar / continuar) → E · animações e vozes.

### O que a análise achou depois (19/12, ainda sem mexer em código)
- **O canal ao vivo também tem regra fechada** (`database.teste.rules.json`): o PC só pode escrever `presenca`, `conversas`, `escola/agora` e
  `escola/boletim`. O estado dos controles precisa de um lugar novo (proposto à COFRE: `escola/controles`). Sem as DUAS regras (a ação e o
  lugar ao vivo), nada dos controles chega à tela: a parte A também depende da COFRE.
- **A folha está VAZIA no PC** (medido, só leitura, `central/aprendizado/estudo.jsonl`, 6.278 itens): na folha 0 · na FILA para estudar 106 ·
  dúvidas da colheita guardadas 5.687 · para o dono decidir 184 · recusadas 262 · feitas 38 · estudando 1. No código, o que espera para ser
  estudado chama-se "fila"; "folha" é a etapa seguinte (o que o Estuda já estudou e espera a escola). O Estuda está pausado, por isso a folha
  não enche. Então "N coisas esperam" e "Iniciar estudo" precisam de uma definição do dono: o número é o da fila (106) e iniciar = o Estuda
  estudar a fila (pelo plano da semana) → a folha → a escola prova → entra.
- **A câmera dos olhos não liga** (o dono viu; anotado na Fila, "vamos resolver isso depois"): não é desta tela.

