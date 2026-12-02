# Ajustes sem Tema: o app só no escuro (ESBOCO 02/12; decisão do dono 02/12 09:39). Esperando o dono.

Esboço: `esboco.jpg`, com quatro quadros: Hoje escuro, Hoje claro (o que sai), Proposta, e Proposta com o celular no claro (continua escuro).
Mudança montável: `mudanca.patch` (base em `base.txt`). Fotos e comparador: `fotos.py`.

## Aprovados incluídos
- 46d + 89a: Ajustes em dois blocos, Contas ligadas e Este aparelho.
- 149i: linhas sem cartão.
- Instagram sem ⌄ fica.
- 101: só a cor oficial (#943d6f; no escuro, letra e link #bf8ba9).
- 84: ícones de traço.

## Comparador Hoje × Proposta
Telas conferidas: Início, Vender, Peças, Clientes, Pedidos, Histórico e Ajustes, no escuro. Aparelhos: celular do dono, celular 320, tablet 768, PC 1440 e PC 2560.

**Única diferença: em Ajustes, sai a linha "Tema · Auto".** As três linhas abaixo dela (Segurança, Sons e avisos, Atualização) sobem uma linha.

Peças e Clientes também mudam, mas mudam igual ao abrir o Hoje duas vezes. É a animação do ícone de tela vazia e o brilho do quadro da foto, ou seja, ruído que muda sozinho; não vem da mudança.

Sem erro de página nas 70 aberturas.

Com o celular no claro, o app de hoje abre claro; a proposta abre escuro.

## Como fazer (regra 12: apaga o que substitui, no mesmo passo)
1. `src/97-tema.js`: SAI inteiro (temaVal, temaEscuro, temaMeta, temaMarca, temaSet com a revelação em círculo, temaCard, o clique `.tmTrk`, o ouvinte de `prefers-color-scheme`).
   - Fica só uma chamada, ao abrir: `LfBars.set({cor:'#0f1216', escuro:true})`, para as barras do Android.
   - Quando o dono pedir um APK novo, essa cor vai para o tema do próprio Android (`android-extra/LfBarsPlugin.java` e o tema do app), e a chamada sai.
2. `src/96-ajustes.js`: sai `tv = temaVal()` e a linha `tema` das seções.
3. `src/97-ajustes-lista.js`: sai o ícone `tema` e `'tema'` do bloco Este aparelho. Uma ordem antiga guardada com 'tema' cai sozinha (`ajOrdem` filtra o que não existe).
4. `www/style.css`: saem todos os blocos do claro:
   - `@media (prefers-color-scheme:light)` e `html[data-tema="claro"]` / `:root[data-tema=claro]`, nas linhas 5–13, 855–856, 1037, 1114, 1189–1190, 1219–1220 e 1651–1654;
   - `.brand img.lg-c`;
   - a transição `.tt` (só a troca de tema a usava).
5. `www/index.html`:
   - sai o script que lia `lf_tema`;
   - os dois `theme-color` viram um só (`#0f1216`);
   - saem as duas regras claras do `#lfIntro` e a `<img class="lg-c">`.
6. `www/logo-app-claro.png`: o arquivo sai.
7. `tests/run.py`:
   - sai o teste "tema: Ajustes tem Auto/Claro/Escuro…" (linha ~349);
   - no teste da ordem dos Ajustes (~1381), a linha que arrasta passa a ser outra (Segurança), e a conta de linhas cai em 1;
   - a checagem do `#lfIntro` (~1980) deixa de pedir `logo-app-claro.png`.
   - Prova nova: o app abre escuro com o celular no claro, e nenhum `data-tema` ou `prefers-color-scheme:light` volta ao CSS.

**Ficam:** os `#f4f1f4` de `.pdIm` e de `97-fotos-padrao.js`, que são o fundo claro da FOTO da peça e não um tema; as temáticas de data (`97r-temas-s183.js`, Natal etc.), que são outra coisa; a cor da marca #943d6f, que é usada no escuro também.

**Sobra sem efeito:** a chave `lf_tema` no aparelho de quem já escolheu um tema. Ninguém mais a lê, e ela não precisa de código para sair.

## Argus (ESBOCO faz, no mesmo dia da publicação)
- O app passa a ter só o modo escuro: `motor/aparelhos.py` (`'app': {'tema': ['escuro']}`), `setor_app/modos.py` (`TEMAS`) e `setor_app/emulador.py` (os dois laços).
- 26 retratos do app têm foto do claro (`retratos/app/*.json` → `temas.claro`). Saem com backup (regra 8).
- O site não muda: ele continua só no claro.

## Regras e documentos (o dono aprova o texto)
- CLAUDE.md, título da seção 5: "app claro e escuro" → "app só escuro".
- CLAUDE.md, regra 18: "App: claro e escuro" → "App: só escuro".
- docs/APP-MAPA.md: linha de Ajustes sem Tema; linha 101 sem o "claro".

## Backup (regra 8), antes de a APP apagar
Ramo `backup-AAAA-MM-DD-antes-app-so-escuro`, conferido (abre e roda), e contagem antes/depois: hoje, 19 linhas do claro no style.css + 102 linhas no 97-tema.js.
