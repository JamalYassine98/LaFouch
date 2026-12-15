# ESTUDO: OS JEITOS DE TOCAR NUM BOTÃO (ESBOCO, 15/12/2026 14:0x — dono: "Então faça o estudo próprio")

Lido por dentro, inteiro: `robos/argus/maos/maos.py`, `robos/argus/motor/dedo.py`, e em `robos/argus/motor/js/base.js` as linhas 1–21, 73–81 e 110–117 (o resto do base.js, 120 linhas, NÃO foi lido). Quem usa cada um foi medido por busca.

## São TRÊS jeitos no código da Stella (e um quarto dentro do app)
| | 1 · AS MÃOS `maos.Maos.toca` | 2 · O DEDO `dedo.toque` + `base.js A.alvo` | 3 · POR NOME `base.js A.tocaNome` |
|---|---|---|---|
| Acha o botão | por PARTE do nome (sem acento, sem maiúscula) | pelo NÚMERO na lista do que se pode tocar | pelo NOME inteiro (os números do nome não contam) |
| O que conta como tocável | `button, a, [role=button], [data-act], [data-vai]` | `button, a[href], [data-act], [role=button], summary, input[type=checkbox], select` — sem a barra de abas, sem botão dentro de botão | a mesma lista do 2 |
| O que conta como visível | a caixa dentro da tela (não rola para achar) | o estilo (display, visibility, opacity) em toda a cadeia; ROLA até o botão | o mesmo do 2; rola |
| O nome do botão | o texto, senão o aria-label (80 letras) | o aria-label, senão o texto, senão o valor (60 letras) | o mesmo do 2 |
| Como aperta | o olho do app anda até lá e toca (`__tvOlho.toca`); sem o olho, CLIQUE POR COMANDO (`e.click()`) | TOQUE DE VERDADE (eventos de toque pelo CDP: encosta e solta no meio do botão) | CLIQUE POR COMANDO (`e.click()`) |
| Vê se há algo por cima | não | sim (`coberto`: o dedo pega o que está por cima, como no celular) | não |
| A trava do perigo | sim, dentro (`trava`: `perigo.py` + os botões da mesa) | não tem dentro (o explorador confere o perigo por fora) | não |
| Diz o que o toque FEZ | não (quem compara a tela antes × depois é `aparelho.faz`) | sim (`dedo.faz` + `A.depois`: saiu para · abriu a janela de baixo · abriu ali · trocou a escolha · aviso · nada) | não |
| Quem usa | a conversa, os olhos e a sessão (`aparelho.faz`, `aparelho.vai`, `olho.py`) | a conferência: `toques.py` (9 lugares), `explorador.py`, `retrato.py`, `relatorio.py`, `tempo.py`, `setor_app/itens.py`, `setor_site/etapas.py` | o caminho até a tela nos retratos: `retratos/lotes/lote2.py`, os passos gravados nos retratos, `autoprova.py` |
| Onde toca | o app de teste PUBLICADO, vivo (o aparelho do olho) | a cópia do app no mundo fixo (o simulador da conferência e o Android emulado) | a mesma cópia do 2 |

O 4º: as ordens da sala (`{'faz': 'toca', 'nome': …}`), cumpridas pelo próprio app no celular do dono — o código disso mora no app, não aqui, e não foi lido.

## O que está repetido (uma coisa feita mais de uma vez)
1. **"O que é um botão tocável"** — duas listas diferentes (a das mãos e a do base.js). O base.js diz no topo: "UM lugar só… mudou aqui, mudou em todas as ferramentas". As mãos têm a sua cópia.
2. **"O que é visível"** e **"qual é o nome do botão"** — duas regras diferentes.
3. **"Como se aperta"** — o dedo.py diz: "nunca 'clique por comando', que pula o que o dedo dispara". O jeito 3 (da própria conferência) e as mãos sem o olho do app usam o clique por comando.

## O que cada um tem que o outro NÃO tem (o que se perderia juntando sem cuidado)
- Só as mãos têm: achar por parte do nome; a trava do perigo e da mesa DENTRO; o olho do app andando até o botão (o que o dono vê na câmera).
- Só o dedo tem: o toque de verdade; rolar até o botão; saber que há algo por cima; dizer o que o toque fez.
- O exemplo do dono (13:27: "se ele ver que tem algo errado ele confere") precisa justamente do que só o dedo tem: saber o que o toque FEZ.

## O que NÃO foi verificado
- Se o app de teste publicado (onde as mãos tocam) tem o `window.__argus` (o base.js) dentro — o `esboco.py` diz que o build "da v644 em diante embute o Argus (motor/js) no pacote do teste", mas não abri o build nem o pacote.
- O resto do base.js e o `__tvOlho` do app (src, que não está no main).

## O que este estudo permite dizer (sem mexer em nada)
- Juntar é possível em UMA direção sem perder nada: a regra de "tocável, visível, nome" fica num lugar só (o base.js, que já se declara o lugar único) e as mãos passam a usá-la; o apertar fica um só (o toque de verdade, com o olho do app andando antes quando ele existe); a trava do perigo fica num lugar só, valendo para os três.
- Isso MUDA como a conferência e as mãos tocam: os retratos e os toques gravados dependem da lista e do nome de hoje. Não se faz sem rodar a conferência completa antes e depois (a prova de que nenhum retrato mudou) e sem o teste do dono.
- Depende do item não verificado: se o app publicado não tem o base.js, as mãos não têm como usar a regra única sem que ele entre no aparelho.

---

## CONFERIDO EM 15/12 14:1x (o dono: "Sim") — o que faltava verificar, aberto no código do app de teste
Onde: o ramo `origin/app/atualiza-ao-vivo`, commit `f8d030029c` (v723, 15/12 04:04) — o código do app de teste NÃO está no `main`. Lidos: `build.js` linhas 32–35 e `src/nucleo/teste-ao-vivo.js` linhas 132–135, 244–275, 330–340 e 515 (o resto do arquivo não foi lido).

1. **O app de teste TEM a base da conferência dentro.** O `build.js` embute `motor/js/base.js` e `retrato.js` no pacote; o app os carrega quando precisa (`tvArgus()`).
2. **O 4º jeito de tocar (o do próprio app) JÁ usa a regra única.** `tvAchaNome(nome, k)` diz: "ACHAR UM BOTÃO PELO NOME (um lugar só: a ordem 'toca' das sessões e do Argus)" — usa `__argus.tocaveis`, `nome` e `chaveNome` do base.js (o nome igual → sem os números → o que começa com ele) e aperta com o olho (`tvOlhoToca`).
3. **O app tem o vocabulário inteiro das mãos, uma vez só: `TV_FAZ`** — aba · view · toca · rola · digita · espera · coleta · foto (e a vez: puxa, solta). É o que as sessões usam na sala (`ao_vivo.py`) e o que o Argus usa no cômodo (`aparelho.no_comodo`).
4. **No modo `#test` — o modo em que o aparelho de cada olho abre o app — o app expõe `window.__tvFaz = TV_FAZ`.** Ou seja: no aparelho do olho as mesmas ordens estão ao alcance, sem a sala.
5. **O `TV_FAZ` não tem trava de perigo** (busquei "perig", "proib", "nunca toca" no arquivo: nada). A trava (`perigo.py` + os botões da mesa) só existe nas mãos do Python (`maos.trava`).

## O que isso muda no estudo
- As mãos de verdade já existem UMA vez, dentro do app (`TV_FAZ`). Em volta delas há três refeitas no Python: `maos.Maos` (ir, voltar, tocar, aba, rolar, digitar — com a própria lista do que é tocável), a tradução do `aparelho.no_comodo`, e o `dedo.py` (este é da conferência e mede o toque: fica).
- O caminho único para as mãos dos robôs e dos olhos: todo gesto é uma ORDEM DO APP (`TV_FAZ`) — pela sala quando o laboratório está aberto, e direto por `__tvFaz` no aparelho do olho —, com a trava do perigo aplicada antes, num lugar só. Assim a lista "tocável/visível/nome" das mãos (a cópia) sai, e o Argus passa a ter as MESMAS ordens que as sessões têm (rolar, digitar, foto…), porque são as mesmas.
- NÃO verificado ainda: o que cada ordem do `TV_FAZ` devolve (para o "o que o toque fez"), e se `__tvFaz` responde igual no aparelho do olho (nunca foi chamado de lá: `maos.py` usa só `__tvOlho.toca`).

## TESTADO NO LABORATÓRIO EM 15/12 14:27–14:3x (a sessão entrou como Traço, sala 886623, app 723)
- As mãos movidas (cerebro/maos) carregaram no PC de verdade: `sala/vigia.log` 14:26:26 "vigia: entrou na sala" · "mãos: o ARGUS está na sala pelo cômodo dele (o app do dono)" — a linha é do `aparelho.na_mesa`, já no endereço novo.
- As ordens do próprio app (o `TV_FAZ`), no cômodo do Traço: `view ajustes` ok · `toca "Atualização"` ok (o botão que o Argus disse "não achei" às 12:44) · `toca "Botão que não existe"` → erro honesto "não achei" · `coleta retrato` ok.
- O que cada ordem devolve (era o item não verificado): `{n, ok, ms, tela, erro}` — diz se deu e em que tela ficou; NÃO diz o que o toque fez.
- NÃO testado: um gesto pedido ao Argus pelo dono depois da mudança (tocar/ir pelas mãos do Python).
