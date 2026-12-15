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
