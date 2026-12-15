# ORGANIZAR AS MÃOS — o estudo por dentro e o destino, escritos ANTES de mexer (ESBOCO, 15/12/2026)

## As palavras do dono
- 13:27: "As mãos: tecnicamente todos os robôs podem tocar nos botões que correspondem seus respectivos trabalhos. (…) quando eu peço para o argus tocar algo ele pode ir la e apertar o botão, se ele ver que tem algo errado ele confere. Tão difícil é que fique organizado? Ja fiz isso 7 vezes"
- 13:28: "Ta faça a organização"
- O que é organizado (definição da sessão em 13:04, confirmada por ele: "Exato"): 1 cada coisa existe uma vez só · 2 o lugar diz o que a coisa é · 3 um caminho só para cada pedido · 4 nada sobra · 5 dá para dizer onde fica sem procurar.
- 02:56: "o sistema precisa entender se da para usar uma ferramenta sem a necessidade de chamar a sessão, e faz um simples toque, essa MESMA ferramenta a sessão pode usar"

## O que cada arquivo faz (LIDO POR DENTRO, inteiro, em 15/12 13:2x)
- `robos/argus/maos/maos.py` (117 linhas) — a mão: ir, voltar, tocar pelo nome, aba, rolar, digitar, ler, foto, onde. As travas num lugar só (`trava`): só o endereço lafouch-teste; nunca os botões perigosos (`motor/perigo.py`) nem os da mesa/sincronização. `cerca` = a cerca do navegador (só o teste).
- `robos/argus/maos/aparelho.py` (485 linhas) — o celular de cada olho: `baixa` (o pacote publicado do Teste, pela soma) · `Aparelho` (o navegador do tamanho do celular do dono, com as letras do Android) · `olha` · `vai` (o caminho do mapa, conferindo cada passo) · `faz` (um gesto: olha, vai, toca; vem/sai só com o laboratório) · `no_comodo` (os mesmos gestos como ordens da sala, no cômodo dele ou na tela do dono; ve_dono, ve_video) · `abre`/`fila`/`pede` (UM caminho para todas as mãos) · `_escritorio` (o laço de cada aparelho, filmado) · `confere` (a conferência de uma tela com o retrato, no aparelho) · `atende_pasta`/`ponte_viva` (os pedidos da sessão pela pasta) · `na_mesa` · `exercicio`.
- `robos/argus/maos/olho.py` (38 linhas) — a porta da sessão: deixa o gesto na pasta e espera a resposta (`manda`).

## Quem usa as mãos (medido por programa)
- `aparelho`: central/ponte_stella.py, central/vigia.py, cerebro/fonte/ferramentas.py, cerebro/fonte/confere.py + 9 provas (13 arquivos importam).
- `maos`: 5 arquivos · `olho`: 3 arquivos.
- O endereço escrito (`robos/argus/maos/…` ou `casa.robo('argus','maos')`) aparece em 20 arquivos: ferramentas.py (7), olho.py (4), prova_plantao (4), ponte_stella (3), aparelho.py (2), vigia (2), pede_stella, compara, aovivo, trabalho.py (o texto da instrução), gera.py + a página 01, .claude/agents/site.md, e as provas maos, maos_gesto, aparelho, olhos_corpo, varios_passos, ferramentas.

## De que as mãos dependem NA PASTA DO ARGUS (o que impede um "mover" simples)
- Direto: `motor/perigo.py` (5 linhas: os botões perigosos) · `motor/aparelhos.py` (21: os tamanhos de celular) · `motor/esboco.py` (73: servir a pasta do app) · `sim` (o simulador) — o CHÃO, pequeno, mas usado por 24, 23 e 26 arquivos da conferência.
- Só por causa do `confere()` que mora dentro do aparelho: `motor/compara.py`, `motor/abrir.py`, `motor/aovivo.py` — isso é o OFÍCIO do Argus (conferir), não é mão.
- Transitivo (pelos nomes): 17 arquivos, 1.752 linhas.

## Os perigos de mover (para quem for executar)
- Os módulos se acham pelo NOME SOLTO (`import maos`, `import aparelho`) depois de pôr a pasta no caminho; mover um arquivo exige que TODO importador ponha a pasta nova no caminho (pela casa: um endereço novo, `casa.maos()`).
- Uma pasta chamada `maos` com `__init__.py`, estando `cerebro/` no caminho, esconderia o módulo `maos.py`. A pasta nova NÃO leva `__init__.py` (ou ganha outro nome).
- Dentro de aparelho.py e maos.py os caminhos são relativos (`'..', 'motor'`, `'..','..','..','cerebro'`): viram endereços da casa.

## O destino (as frases que têm de ser VERDADE depois — conferidas por programa)
1. "As mãos (maos.py, aparelho.py, olho.py) moram em `cerebro/maos/` e nenhum arquivo do projeto aponta para `robos/argus/maos`."
2. "A conferência de uma tela no aparelho (`confere` + compara/abrir/aovivo) mora na pasta do Argus (o ofício dele) e usa as mãos — as mãos não importam a conferência."
3. "O chão das mãos (perigo, aparelhos, esboco.serve, sim) mora no cérebro; a conferência do Argus o usa de lá." (o passo maior: 24 + 23 + 26 importadores)
4. "Mesmas funções antes e depois (contagem por programa), nenhuma a mais; as provas das mãos passam: prova_maos, prova_maos_gesto, prova_aparelho, prova_olhos_corpo, prova_varios_passos, prova_ferramentas, prova_plantao."
5. O teste do dono no app: pedir para ir a uma tela e tocar num botão que existe.

## O que NÃO foi lido por dentro ainda
`setor_app/ao_vivo.py` (só as 45 primeiras linhas), `setor_app/porta.py`, `motor/selo.py` (30 de 45), e os módulos do chão (aparelhos, esboco, perigo, sim) e da conferência (compara, abrir, aovivo).

## O que NÃO foi feito
Nenhum arquivo foi movido. O exemplo do dono ("se ele ver que tem algo errado ele confere") não existe como ligação no código: tocar e conferir são duas ferramentas que não se conhecem.
