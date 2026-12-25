# O MAPA DO CÓDIGO PELO CIRCUITO — a referência de onde cada coisa mora (ESBOCO, 15/12/2026)

**Para que serve (as palavras do dono):**
- 13:33 "Atualizar o circuito exatamente como é o sistema INTEIRO, e deixar tudo devidamente organizado o fluxograma que vai te permitir nunca mais errar"
- 13:35 "O circuito tem que ser a referência de como o código vai ficar organizado pq agora o código é uma bagunça"
- 13:58 "Do que adianta eu aprovar se você é quem vai usar? Você é o cara que ta espalhando tudo e depois nunca encontra onde ficam as coisas"

**Como usar (toda sessão, antes de criar ou mexer em qualquer arquivo de work/stella):** ache aqui a CAIXA do circuito a que a coisa pertence; ela mora na pasta dessa caixa e em nenhum outro lugar. Não há caixa = perguntar ao dono, nunca criar pasta nova. Organizar = tirar as linhas "FORA DO LUGAR", uma por vez (o método: work/esbocos/cerebro-sistema-unico/ORGANIZAR-AS-MAOS.md).

**O MÉTODO DE CADA ARRUMAÇÃO (dono 15/12 14:18, as palavras dele):** "Para cada arrumação que você fizer: Você estuda o código - estuda para onde ele vai - o que ele aponta - o que ele é e faz - junta as pontas soltas - tira código morto quando tiver certeza - e testa cada mudança que fizer no laboratório"

**O que é organizado (definição confirmada pelo dono, 13:04 "Exato"):** 1 cada coisa existe uma vez só · 2 o lugar diz o que a coisa é · 3 um caminho só para cada pedido · 4 nada sobra · 5 dá para dizer onde fica sem procurar.

**Medido por programa em 15/12 13:36:** 153 arquivos de código · 19.337 linhas · 1.373 funções · 104 provas, em work/stella.
**Honestidade da leitura:** [L] = lido por dentro, inteiro · [P] = lido em parte · [C] = só o cabeçalho (a caixa foi escolhida pelo que o próprio arquivo diz de si; conferir por dentro antes de mover).

---

## A CASA E A BASE (o endereço de tudo; a guarda; as cotas) → `work/stella/casa.py`, `work/stella/base/`
- NO LUGAR: casa.py [L] · base/guarda.py [L] · base/cotas.py [L]

## A CENTRAL (tudo passa por ela: os corpos, as portas, os pedidos) → `work/stella/central/`
- NO LUGAR: plantao.py (o laço do PC) [L] · ponte_stella.py (o chat do app) [L] · lugar.py + nuvem/mesa.py (o corpo da nuvem) [L] · casa_nuvem.py (o olho da nuvem no GitHub) [L] · sala.py + quem.py (a mesa e "para quem é") [L] · dono.py [L] · saude.py [L] · estuda.py (o pedido de estudo na placa) [L] · trabalho.py (a SESSÃO do Argus: o Claude com as mãos) [L]
- FORA DO LUGAR: vigia.py [L] — o nome diz "vigia da sala", mas guarda o ATENDIMENTO de toda mensagem (`atende`), que é o caminho de uma frase (o cérebro) · video.py [L] — a câmera ao vivo dos aparelhos (é do corpo: Visão/Mãos)

## O CÉREBRO → `work/stella/cerebro/` (uma peça, uma tarefa; as mesmas para os seis robôs)
### OUVIDO · escuta → `cerebro/ouvido/`
- NO LUGAR: sons.py [C] · fortes.py [C]
### VISÃO · vê → `cerebro/visao.py`
- NO LUGAR: visao.py (piscou, travou, apagou) [L]
### INTELECTO · entende → `cerebro/intelecto/`
- NO LUGAR: porta.py (as palavras, a língua) [L] · juncao.py (monta a fala) [L] · regua.py (as LISTAS de palavras: peso, toque, anúncio) [L] · modelo.py (o menor — DESLIGADO pelo dono 15/12 12:46) [L] · voz/ (7 arquivos: o Intelecto julga a voz) [C]
- A FAZER: o Intelecto MAIOR (na escola; ainda não ligado a nada)
### MEMÓRIA · guarda e sabe o que resolve → `work/stella/memoria/`
- NO LUGAR: aprende.py [L] · conversa.py [L] · estudo.py [L] · indice.py [L] · planos.py [L] · camadas.py [L] · ata.py [L] · caderno.py + caderno/BASE.md [L] · conhecimentos/gera.py + as 10 páginas [L]
- FORA DO LUGAR: `robos/argus/motor/casos.py` (a leitura dos erros do gravador de bordo) [L 15/12] — NÃO é memória: junta os erros repetidos do app num caso, pede a causa à escada e entrega como Pendência; quem chama é central/lugar.py. É trabalho do Argus (conferir), fica com a conferência
### ESCADA · escolhe o motor → `cerebro/escada.py`
- NO LUGAR: escada.py [L] (espera as instruções do dono, com o Intelecto pronto)
### FONTE · acha: consulta antes, confere depois → `cerebro/fonte/`
- NO LUGAR: ferramentas.py (A LISTA ÚNICA das ferramentas do Argus, 15/12) [L] · confere.py [L] · caminhos.py [L]
### VOZ · fala → `cerebro/voz/`
- NO LUGAR: 13 arquivos (porta, motor, cache, lugares, geracao/, verdade/) [C]
- FORA DO LUGAR: `work/stella/ferramentas/gesto/` (3 arquivos: o gesto dos robôs — o rosto que se move) [L 15/12] — porta.py roda o LivePortrait na placa do PC (quem chama: central/plantao.py, pedido setor 'gesto'), detalhe.py devolve o detalhe do retrato, regua.py mede o vídeo (ninguém chama: só à mão). É ferramenta da PLACA, irmã da voz; uma pasta "ferramentas" solta, fora do cérebro
### MÃOS · tocam (o corpo: de todos os robôs, cada um no que é do seu trabalho — dono 15/12 13:27) → `cerebro/maos/`
- NO LUGAR (movidas em 15/12 14:2x, backup `backup-2026-12-15-antes-mover-as-maos`; o endereço é `casa.maos()`; 50 funções antes e depois; as travas das mãos iguais a antes): maos.py [L] · aparelho.py [L] · olho.py [L]
- FORA DO LUGAR: `robos/argus/setor_app/ao_vivo.py` [P] — a porta do laboratório (as ordens na tela do dono), dentro da conferência do app
- FORA DO LUGAR, a BASE das mãos (lida por dentro em 15/12 14:0x — é bem menor do que o cabeçalho fazia parecer): `robos/argus/motor/perigo.py` [L] (5 linhas: os botões que nunca se tocam) · de `motor/aparelhos.py` [L] só FAIXA, DONO e FUSO (o tamanho e o fuso do celular; o resto do arquivo, MODOS, é da conferência) · de `motor/esboco.py` [L] só a função `serve` (servir uma pasta numa porta; o resto do arquivo é o esboço montável) · o simulador `work/kit/sim.py` (fora de work/stella, não lido)
- CORREÇÃO (15/12 14:0x, depois de ler por dentro): abrir.py, loja.py, mundo.py, js.py e dedo.py [L] NÃO são base das mãos — são da CONFERÊNCIA do Argus (o mundo fixo, a loja de teste, o tempo de mentira) e estão NO LUGAR. As mãos só chegam a eles pela função `confere` que mora dentro do aparelho.
- REPETIDO (achado ao ler): há DOIS jeitos de tocar — `maos.Maos.toca` (pelo nome do botão; a conversa e os olhos) e `motor/dedo.py` (`toque`, pelo número do botão, com eventos de toque de verdade; a conferência: toques, explorador). O dedo.py diz "todo toque do Argus passa aqui", e as mãos não passam.
- DENTRO DA PEÇA ERRADA: a função `confere` em aparelho.py é conferência (o ofício do Argus), não é mão
### A CONVERSA (o caminho de uma frase: entende → memória → ferramenta → motor → fala) → `cerebro/`
- FORA DO LUGAR: `robos/argus/motor/pede_stella.py` [L] — a conversa de todos os robôs, guardada na pasta do Argus · `central/vigia.atende` [L]
### O CICLO (o que roda por motivo) → `cerebro/ciclo.py`
- NO LUGAR: ciclo.py [L]
### ESCOLA · ensina todas → `work/stella/escola/`
- NO LUGAR: treina.py [P] · medir.py · micro.py · supergerar.py · placar.py · exercicio.py · intelecto/ (2) · voz/estudos/ (21) [C]

## OS ROBÔS → `work/stella/robos/<nome>/` (só o que é do OFÍCIO de cada um)
### ARGUS — o ofício: conferir o app e o site, e dar o selo
- `identidade/` — NO LUGAR [L]
- A CONFERÊNCIA (o motor) — NO LUGAR: abrir · loja · mundo · js · dedo [L] · e, lidos por dentro em 15/12 [L]: retrato · compara · toques · familia · explorador · autoprova · escolha · mapa · mapa_telas · origem · relatorio · rodada · fila · selo · conhecidos · limpeza · tempo · migracao · montagem · plantao · github · anota · aovivo (a Sala ao vivo)
- OS SETORES — NO LUGAR: setor_app (porta, itens, modos, versao, emulador, defeitos_conhecidos [L 15/12] · no_emulador/coleta [C]) · setor_site (8) · setor_nuvem (2) · nuvem/entrada.py · retratos/lotes (6)
- NA PASTA DELE SEM SER DO OFÍCIO: pede_stella.py (a conversa) · maos/ (o corpo) · ao_vivo.py (o laboratório) · a base das mãos (perigo.py e dois pedaços) · bateria.py (o peso da sessão: é da Central — só central/trabalho.py a usa; lê o registro da conversa do Claude Code) [L 15/12] · casos.py [L 15/12]
### SEMP · TITAN · ELIA · LULINET · LAULINET
- só a identidade (a nascer)

---

## A CONTA
- NO LUGAR: 142 arquivos (15/12 14:2x: as mãos entraram; corrigido em 15/12 14:0x: eram 132 antes de ler a base das mãos por dentro).
- FORA DO LUGAR: 11 arquivos — a base das mãos (1 arquivo inteiro e dois pedaços de outros dois) · a porta do laboratório (1) · a conversa (1) · o gesto (3) · a câmera (1) · a bateria (1) · os casos (1) · e 2 de nome/peça errada (vigia.atende, a função confere dentro do aparelho).
- LIDO SÓ PELO CABEÇALHO: cerca de 92 arquivos (a conferência do Argus, a voz, o ouvido, a escola). Nenhum deles se move antes de ser lido por dentro.

## O QUE FALTA NESTE MAPA
- O DESENHO do circuito mostra cada caixa por dentro, em fluxograma, desde 25/12 (quadros.py = o conteúdo · quadro.py = como se desenha · circuito_gera.py = a página). O que falta em cada uma sai das peças tracejadas e vermelhas: o botão "O que ainda falta".
- As provas (104) não estão distribuídas por caixa.


## ESTUDO POR DENTRO — o que a leitura de 15/12 achou (matéria do fluxograma de como é HOJE)
Medido pelo próprio código (15/12 15:00): work/stella tem 257 arquivos .py · 26.543 linhas · 1.721 funções (com as provas: 5.311 linhas). Por pasta: robos/argus 6.825 · provas 5.311 · central 3.656 · memoria 1.986 · escola 3.117 · cerebro 4.442 · base 630 · ferramentas/gesto 217 · casa.py 194.

**A conferência (robos/argus/motor + setores) é uma máquina só e fechada:** aparelhos → abrir → retrato → compara · toques · familia · tempo → itens (um por tela/modo) → fila (8 olhos, retoma) → rodada → porta (rápida · completa · inteligente) → selo → anota (status). Do lado: escolha + mapa_telas (a inteligente), origem, migracao, limpeza, autoprova (prova que ainda enxerga), explorador (o passeio → o mapa vivo), emulador + github (Android), aovivo (escreve a rodada no escritório do app), montagem (roda a porta sobre um commit: é a entrada do plantão). Não está espalhada.

**Pontas soltas achadas (cada uma conferida no arquivo):**
1. FALAR COM A NUVEM DO TESTE está escrito várias vezes, cada arquivo com o seu jeito (converter valor, pedir, gravar): central/ponte_stella.py · base/cotas.py · base/guarda.py · motor/aovivo.py · setor_app/ao_vivo.py · setor_site/ponte.py · setor_site/nuvem.py · motor/casos.py · central/lugar.py · cerebro/maos/maos.py · casa.py. É a maior função repetida do sistema.
2. A porta do app (conferência) importa o arquivo da CONVERSA (motor/pede_stella.py) só para `olha_foto` e `frase` — a conversa e o olhar-a-foto moram no mesmo arquivo.
3. Dois jeitos de dizer o endereço: `casa.…()` e `A = os.path.dirname(...)`/`'..','..','cerebro'` (explorador.py:60 e casos.py:75 chegam ao cérebro por caminho relativo, sem a casa).
4. Nomes de arquivo repetidos: porta.py ×5 (gesto, setor_app, setor_site, cerebro/voz, cerebro/intelecto) · plantao.py ×2 (central e motor) · regua.py ×2 · aprende.py ×2 · estudo.py ×2 · confere.py ×2. Quem importa "porta" pega a que estiver primeiro no caminho.
5. `motor/retrato.py` (o motor) chama `setor_site/lfsite` (um setor) — o motor depende do setor.
6. gesto: `regua.py` ninguém chama (só à mão); gesto é ferramenta da PLACA (quem chama: central/plantao.py).
7. bateria.py só serve à sessão (central/trabalho.py) e mora no motor da conferência.
8. casos.py é do Argus (ler os erros do app), chamado por central/lugar.py.

## FEITO (a organização pelo plano — work/esbocos/sessoes-potenciadas/deve.png, "Sim" do dono 15/12 16:30)
1. **A bateria** saiu do motor da conferência: `robos/argus/motor/bateria.py` → `robos/argus/bateria.py` (o plano dizia central/, mas o dono disse em 13/12 13:54 que a bateria é do ARGUS — fica na casa dele, fora do motor). Backup: `backup-2026-12-15-antes-mover-a-bateria`. Antes = depois: 138 linhas, 8 funções; prova_bateria 15/15, prova_trabalho 45/45; trocados os 6 que apontavam (trabalho.py, status.py, ferramentas.py, a prova, o próprio arquivo, CLAUDE.md 1e). Não é coisa do laboratório (o app não a usa): provada pelas provas e pelo status.
