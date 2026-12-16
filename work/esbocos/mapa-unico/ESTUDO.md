# O sistema de navegação único — ESTUDO de como é hoje (TRACO, 16/12/2026)

Pedido do dono (16/12 01:49–02:19): o MAPA como melhoria do explorador; "unificar em um único sistema: o sistema de navegação e nele tem
o mapa, e com o mapa onde cada conferência pode ser utilizada, de forma eficiente"; "só melhora o que já existe".

## O que foi lido por dentro
`setor_app/porta.py` · `setor_app/itens.py` · `motor/fila.py` · `motor/retrato.py` · `motor/toques.py` · `motor/abrir.py` (até a página) ·
`motor/explorador.py` · `motor/mapa_telas.py` · `motor/escolha.py` · `motor/selo.py` · `motor/dedo.py` · `cerebro/fonte/caminhos.py` ·
`cerebro/maos/maos.py` · `cerebro/maos/aparelho.py` (baixa, Aparelho, olha, vai, faz, começo do no_comodo) · `cerebro/ciclo.py` (motivos) ·
no app: `tvAchaNome` (src/nucleo/teste-ao-vivo.js).
**Só o cabeçalho** (falta ler por dentro antes de mexer neles): `setor_site/porta.py`, `setor_site/etapas.py`, `motor/compara.py`,
`motor/rodada.py`, `motor/familia.py`, `motor/tempo.py`, `motor/origem.py`, `motor/migracao.py`, `motor/autoprova.py`, `motor/limpeza.py`,
`setor_app/emulador.py`, `motor/js/base.js`, `cerebro/maos/olho.py`, o resto do `aparelho.py`.

## Como é hoje — a mesma coisa feita várias vezes

### 1. O MAPA existe em 6 lugares, cada um com um pedaço
| Onde | O que guarda | Quem faz | Quem usa |
|---|---|---|---|
| retratos (`retratos/app/*.json`: `passos` + `ligacoes`) | o caminho até a tela e o que CADA botão faz (sai para · abre janela · abre ali…) — o aprovado | `retrato.grava` | comparador, toques, medidor, tempo, `caminhos.mapa` |
| mapa vivo (casa da Stella, `caminhos.VIVO`) | os lugares da versão, o caminho pelo nome e o que dá para tocar — SEM o que cada toque faz | `explorador` | `caminhos.plano` (o Argus vai até a tela) |
| mapa das telas (`dados/mapa_telas_app.json`) | qual linha de código roda em cada tela | `mapa_telas` na completa | conferência inteligente (`escolha.pelo_pedido`) |
| `retratos/lotes/lote2_lugares.json` | a lista dos lugares de 28/11 | passeio antigo | a etapa "lugar sem retrato" |
| `docs/APP-MAPA.md` | o aprovado, em texto, e os desvios abertos | sessões | `motor/mapa.py` (avisos) |
| `escola/intelecto/nomes-da-casa.jsonl` | os jeitos de chamar cada tela | escola | `caminhos.jeitos` |

O nome do mesmo lugar muda de mapa para mapa: "Título [view] | janela: X" (explorador) · id + nome da tela (retrato) · `S.view` (mãos) ·
o último pedaço do nome sem acento (caminhos).

### 2. TOCAR num botão existe de 4 jeitos
- `motor/dedo.py` — o dedo de verdade (toque do navegador); usa a base `window.__argus` (motor/js/base.js). A conferência inteira usa.
- `cerebro/maos/maos.py` — lista própria do que se toca (`ALVOS`) e o toque pelo olho do app (`__tvOlho.toca`) ou `e.click()`. O aparelho do Argus usa.
- o app, no celular (`tvAchaNome` + `tvOlho`) — usa a mesma base `__argus`. As ordens do laboratório usam.
- os `passos` dos retratos — pedaços de código soltos (`__LF.inicioGo('prec')`, `querySelector(...).click()`, `tocaNome`). Abrir a tela do retrato usa.

### 3. O PASSEIO pelos botões é refeito por 5 conferências, cada uma abrindo o app do zero a cada toque
Contado pelo código e pelos 35 retratos do app (381 botões, 20 de perigo):

| Aberturas do zero | Onde |
|---:|---|
| 35 | abre_ok |
| 70 | comparador (abre 2× cada tela) |
| 35 | mapa das telas |
| 396 | toques: regravar o que cada botão faz |
| 421 | toques: as regras de cada botão (voltar, dobra, janela) |
| 97 | toques: gestos |
| 175 | medidor (5 aparelhos) |
| 105 | outros modos |
| 396 | tempo (1 por tela + 1 por botão) |
| 400 | passeio do explorador |
| **2.130** | **total** |

Cerca de 1.700 dessas aberturas são para tocar botões, e o MESMO botão é aberto do zero pelo menos 4 vezes (ligação, regra, tempo, passeio).
A última completa anotada no status (06/12 16:22) levou **246,5 minutos**. (As 6 horas que o dono cita não foram conferidas aqui; a conta
acima não inclui o Android emulado, a lógica `tests/run.py`, "onde a diferença nasceu" e a migração, que correm ao lado ou depois.)

### 4. O que já é do mapa e ninguém chama assim
- `toques.confere` compara o que cada botão faz HOJE com o que o retrato aprovado diz: é exatamente "a rota quebrou". O resultado sai como texto de relatório.
- `explorador.mapa` cruza os lugares achados com os retratos: é "lugar sem retrato".
- `aparelho.vai` anda o caminho passo a passo conferindo se a tela mudou: é "a rota funciona ao vivo".
- A conferência inteligente (partes 1, 2 e 3) já existe no código: o mapa das telas, a escolha pelo pedido e o selo inteligente. Depende de uma completa antes (o mapa é dela).

## O defeito de raiz
Não há um sistema de navegação: há um mapa em 6 pedaços e 4 jeitos de tocar, e cada conferência refaz o seu passeio abrindo o app do
zero a cada toque. Nada disso é erro de conferência — todas conferem certo; o que falta é andarem pelo MESMO mapa e pelo MESMO passeio.
