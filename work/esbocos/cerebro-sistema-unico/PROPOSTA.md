# A ARRUMAÇÃO DO CÉREBRO PELO CIRCUITO — proposta (ESBOCO, 13/12/2026 16:2x) — esperando o dono

**Pedido:** "vamos elaborar uma proposta baseado no circuito atual" (dono, 13/12 16:15). O motivo: "foi justamente essa desorganização que impediu de terminarmos" o Argus.

**Base:**
- o circuito: `work/esbocos/sessoes-potenciadas/circuito.png` (13/12 16:12);
- o sistema só: `work/esbocos/cerebro-sistema-unico/sistema.png`;
- o estudo da memória e do cérebro de 13/12, com cada arquivo lido por inteiro.

**Regra de todas as partes:**
- juntar, nunca criar ao lado;
- o comportamento continua IGUAL: as réguas e as contas mudam de lugar, não de jeito;
- melhorar é com a escola, depois.

**Cada parte segue cinco passos:**
1. o backup (`backup-AAAA-MM-DD-antes-<parte>`);
2. o estudo de quem usa cada cópia;
3. a mudança;
4. a conferência rápida;
5. o TESTE COM O ARGUS NA MESA, com as mesmas frases antes e depois. A resposta e o caminho da escada têm de sair iguais.

**As frases do teste (as mesmas em toda parte):**
- "bom dia";
- "kd vc?";
- "Argus, abre Despesas";
- "por que o Groq acaba?" (uma pergunta difícil);
- "Argus, conta quantas telas tem o mapa" (uma ordem de fazer);
- "quantas telas tem o mapa?" (a consulta, com o número contado).

## Parte 1 · A BASE COMUM (o que o sistema todo usa)

São quatro coisas, cada uma num lugar só:
- **os endereços** (`casa.py`): já é assim; fica onde está.
- **a porta da nuvem** (`memoria/guarda.py`): sai da memória e vai para a base, porque a memória, a escada e a escola gravam por ela.
- **as palavras:**
  - o que hoje é o começo do `intelecto/porta.py` (`lista`, `palavras`, `chave`, `perto`, `semelhanca`, `lingua`) desce para a base;
  - o intelecto passa a usar a base;
  - as outras cópias passam a usar a mesma: `confere.palavras`, `ferramentas._palavras` e `caminhos._n`;
  - a do índice tem o corte de 6 letras para a busca; ele vira uma opção da mesma função, e não uma função à parte.
- **a hierarquia:**
  - `cotas.py` e o "de onde sai o pensamento" (`escada.bolso`, `plano_livre`, `claude_pode`) juntos;
  - uma regra só: 1º plano → 2º créditos → reserva em emergência;
  - para todos (o dono, os clientes, os robôs e os olhos).

## Parte 2 · LÊ (o intelecto, a única porta de ler a frase)

**As réguas espalhadas viram UMA ficha da frase:** `intelecto.ficha(frase) → {tipo, peso, destino, quem é chamado, língua}`.
- **tipo:** conversa · pergunta · ordem de fazer · gesto.
- **destino:** a tela, pelo mapa.
- **quem é chamado:** o robô ou a sessão.

**As cinco réguas que entram nela:**
- a da escada: `peso`, `decide`, `_ORDEM`, `_MEXE`, `_LEVE`;
- a do vigia: `TOQUE`, `ANUNCIA`;
- a das consultas: `ferramentas._ANTES`;
- a de "a quem é": `central/quem.py`;
- e o `vigia.na_tela_do_dono`, de hoje.

Elas mudam de lugar sem mudar o que decidem. A escada passa a decidir pela ficha.

## Parte 3 · GUARDA (a memória, um caderno)

**A estudar antes, por inteiro (quem lê cada coisa):**
- **a conversa em dobro:** hoje fica em `stellaMemoria/<robô>` (falas) e em `stellaAprendizado/casos`. Proposta: uma só, se o estudo de quem lê mostrar que dá (o app lê as atas; a ponte lê as falas).
- **os livros:**
  - eles viram lições uma vez (`le_livros`), e isso fica;
  - sai a 3ª cópia (`indice.da_casa` → `casa-licoes.md`): a busca lê as lições direto;
  - sai o `02-caminhos.md`, porque o caminho é a consulta pelo mapa vivo.

**O caderno morto:**
- sai a parte de vereditos do `caderno.py`: `anota`, `licoes`, `exemplos`, `texto_exemplos`, `placar`;
- fica o `BASE.md`, o texto de quem cada robô é;
- sai o `camadas.licao`, que ninguém chama.

**O que fica solto:** os exercícios (`exercicios.jsonl`, só na máquina) passam a ser gravados pela porta da nuvem.

## Parte 4 · ESCOLHE O MOTOR · ACHA A FONTE

**O funcionamento sai do caderno do aprendizado:**
- a saúde dos degraus (`stellaAprendizado/saude`);
- as subidas da escada (`roteador`);
- as cotas.

Os três vão para um lugar só, o funcionamento.

**Acha a fonte:** a consulta (`consulta.py`, `ferramentas.py`) e a conferência (`confere.py`) num lugar só, com os caminhos (`caminhos.py`, o mapa vivo).

**Um caminho só para o mapa vivo:** hoje ele está escrito duas vezes (`ciclo.MAPA_VIVO` e `caminhos.VIVO`).

**FEITA 13/12 (commit da parte 4):**
- a saúde dos degraus saiu da escada para o funcionamento (`base/cotas.py`: bolso, cotas e saúde — "o degrau pode ser usado agora?");
- o roteador FICA no aprendizado: é o placar da escada (o que ela aprende por tipo), que a parte 5 junta aos outros placares;
- `cerebro/fonte/`: ferramentas (as consultas; o `consulta.py` entrou nelas), caminhos e confere, num lugar só;
- o mapa vivo tinha TRÊS endereços (explorador, ciclo, caminhos): agora um só, `caminhos.VIVO`;
- falta só a NUVEM abrir o endereço próprio da saúde na nuvem (hoje ainda `stellaAprendizado/saude`; um nome só: `cotas.SAUDE_NA_NUVEM`).

## Parte 5 · ENSINA (a escola única)

**Juntam-se na escola, cada um como uma matéria:**
- `escola/estudo.py`;
- o placar das habilidades (`cerebro/placar.py`);
- a escola do intelecto (`intelecto/medir.py`);
- o exercício do bug (`robos/argus/estudo/exercicio.py`);
- a escola da escada (a parte 4 da escada).

**Os três placares viram um:**
- o das habilidades;
- o da escada;
- o morto do caderno.

**FEITA 13/12 (commit da parte 5):**
- a escola é UMA pasta, `work/stella/escola/`: o estudo, o placar, o exercício do bug (vinha de robos/argus/estudo/) e a medida do intelecto (vinha de cerebro/intelecto/medir.py);
- UM placar (`escola/placar.py`, stellaAprendizado/placar) com o campo 'de': prova · exercicio · escada. O que era o roteador da escada e o exercicios.jsonl (que só existia no PC, sem documento na nuvem) entra nele; a escada lê e anota por ele, com a mesma conta de antes;
- o placar morto do caderno já tinha saído na parte 3;
- a escola da escada (a régua do peso aprendendo) ainda não existe para juntar: quando for feita, nasce aqui dentro.

## Parte 6 · O ARGUS TERMINADO, EM CIMA DISSO

- **A ordem de fazer:** vai pela ficha do intelecto e pela escada até a sessão do Argus. FEITA 13/12: a escada lê só a ficha (`intelecto.ficha`), nunca as listas por dentro. (Correção minha: a "parte 3 da escada" é o NENHUM MOTOR — as regras de cada robô quando todos os motores estão fora, que o dono disse que vai elaborar —, não "um pedido novo no meio do trabalho"; fica para quando ele escrever essas regras.)
- **As mãos:** andam pelo mapa vivo, na sua tela (v704) e no cômodo dele (v705).
- **As câmeras ao vivo:** v705.
- **A sua tela ao vivo (aprovada 15:25/16:16):**
  - o LfTelaPlugin;
  - a faixa verde;
  - o olho que marca piscou, travou e apagou — FEITO 13/12: `robos/argus/motor/olho_tela.py` (sem IA; vale já para um vídeo gravado à mão).

Testar cada coisa na mesa, com o senhor.

Não testado em aparelho. Cada parte vai ao dono antes da seguinte (regra 3).
