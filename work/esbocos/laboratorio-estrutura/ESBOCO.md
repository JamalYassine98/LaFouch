# PASSO 0 DA MESA · o app "laboratório" estruturado e limpo (esboço ESBOCO 05/12/2026 16:0x — esperando o dono)

Pedido do dono (15:53–15:57): "já deixar corretamente estruturado o app laboratório de testes, assim já vai limpando bonito… se algo
quebrar a gente conserta e vai ter um app laboratório perfeito, a limpeza do app verdadeiro fica MUITO mais fácil". Tudo no oficial
hoje é teste (15:55). Este esboço é o RETRATO do que existe e a PROPOSTA de lugar de cada peça. Nenhuma tela muda nele.

## 1. Retrato — onde está cada peça hoje (LaFouch Teste v654, ramo app/atualiza-ao-vivo, 180 arquivos em src/)
**O canal (quem sabe "sou o Teste") — já é UM lugar só:** `src/nucleo/canal.js` (aprovado 28/11, opção A: **o oficial e o Teste rodam o
MESMO pacote, byte a byte**; quem diz "sou o teste" é a casca instalada). Liga: `atualiza`, `apk`, `marca` (faixa TESTE), `relatorio`,
`aoVivo`, `nuvem` (projeto de teste × loja), `sincroniza`. Só 13 perguntas ao canal em todo o app. ✔ bom ponto de partida.

**As ferramentas do LABORATÓRIO (só no Teste) — espalhadas:**
| Peça | Onde está | Linhas |
|---|---|---|
| Teste ao vivo / "Ligar laboratório" / a sala | `src/nucleo/teste-ao-vivo.js` (no NÚCLEO, mas é ferramenta) | 324 |
| Relatório de erro do Teste | `src/nucleo/relatorio.js` (idem) | 86 |
| A linha "Ligar laboratório" | dentro de `src/96-ajustes.js` (404 linhas da tela Ajustes) | 1 |
| Esboços no celular (aprovado 02/12) | ainda não existe | — |

**A STELLA (os robôs — do app de verdade, não do laboratório) — misturada:**
| Peça | Onde está | Linhas |
|---|---|---|
| A Mesa, o escritório de cada robô, a Central Stella, o laboratório 3D | DENTRO de `src/89-notificacoes.js` (junto das notificações) | 267 |
| Sala do Argus (desenho) · ao vivo | `src/89a-sala-argus.js` · `src/89b-sala-argus-vivo.js` (na raiz) | 83 · 70 |
| Máquinas · Vozes | `src/familias/maquinas.js` · `src/familias/voz.js` (já na pasta das famílias) ✔ | 36 · 110 |
| Os lugares 'mesa' e 'central' | `src/40-formatos-venda.js` (a lista de lugares) | — |

**Achado urgente (não é desenho):** o `build.js` do ramo do Teste lê as peças do Argus em `work/argus/motor/js` — essa pasta mudou
para `work/stella/robos/argus/motor/js` na mudança da casa (05/12 10:00). Quando a APP juntar o ramo com o main, o `node build.js`
quebra. Conserto natural: o build pergunta o endereço à casa (`python3 work/stella/casa.py robo argus motor js` responde o caminho —
um lugar só). Recado deixado para a APP.

## 2. A proposta — duas famílias, cada uma no seu lugar (regra 1b/13: arquivo próprio por família; o velho sai no mesmo passo)
```
src/nucleo/canal.js                 fica: o ÚNICO lugar que sabe o canal (não muda)
src/familias/laboratorio/           SÓ no Teste (cada arquivo começa perguntando ao canal; no oficial não roda nada)
    porta.js       a porta única do laboratório (ver pergunta 2)
    ao-vivo.js     ← src/nucleo/teste-ao-vivo.js   (a sala, o código, as ordens)
    relatorio.js   ← src/nucleo/relatorio.js       (os erros do Teste)
    esbocos.js     NOVO · Esboços no celular (aprovado 02/12 15:17)
    compartilhado.js · mesa.js · cameras.js   NOVOS, nas partes 2–5 da Mesa
src/familias/stella/                os robôs (do app de verdade; o oficial usa)
    mesa.js        ← a Mesa, o escritório, o laboratório 3D (sai de 89-notificacoes.js, que fica só com as notificações)
    central.js     ← a Central Stella (idem)
    sala-argus.js  ← 89a + 89b (uma tela, um arquivo)
    maquinas.js · voz.js   ← já estão em familias/ (só mudam para a subpasta)
    conversa.js    NOVO · a caixa de conversa (Sala e Mesa; o PC já responde — stella-conversa/ESBOCO.md)
```
**Por quê separar Stella e laboratório:** a Stella é ferramenta do dono (vai para o oficial); o laboratório é a bancada de teste
(nunca roda no oficial). Misturar os dois é o que hoje deixa a Mesa dentro das notificações.

## 3. A ordem (cada parte: backup antes, Argus rápida, nenhuma tela muda até a parte d)
a. **O build achando o Argus pela casa** (urgente; por dentro, regra 6b).
b. **Mudar de lugar o laboratório** (ao-vivo, relatório → familias/laboratorio) — só lugar; o app fica byte a byte igual por fora.
c. **Mudar de lugar a Stella** (tirar a Mesa e a Central de 89-notificacoes; juntar 89a+89b) — idem.
d. **Esboços no celular** dentro da família (já aprovado) → é a primeira peça da Mesa.
e. **A conversa** (Sala do Argus e Mesa) dentro da família Stella.
Depois: as partes 1–5 da Mesa (vazamento → aparelho do Argus → Mesa → sessões → câmeras), cada uma no seu arquivo da família.

## 4. As travas (o Argus, para nunca voltar)
- O oficial NUNCA roda nada de `familias/laboratorio/` (o passeio do Argus no canal oficial: 0 funções da família rodaram).
- Cada arquivo do laboratório pergunta ao canal (um lugar só: `canal.js`); ninguém mais escreve "se for teste".
- Família no lugar: nenhum arquivo de laboratório ou da Stella fora da sua pasta (a regra de família da limpeza do Argus).

## 5. Perguntas para o dono
1. **O mesmo pacote byte a byte (aprovado 28/11) continua?** (A) SIM — o oficial leva os arquivos do laboratório, mas eles nunca rodam
   lá (a trava prova); o que foi testado é exatamente o que vai. (B) Dois pacotes — o oficial sem nenhum arquivo do laboratório; mais
   limpo por dentro, mas o oficial passa a ser um pacote que ninguém testou igual. **Recomendo A.**
2. **Uma porta só para o laboratório:** hoje "Ligar laboratório" mora em Ajustes (aprovado 05/12 12:00) e os Esboços vão para um
   quadrado no Início (aprovado 02/12). Junto os dois no quadrado do Início ("Laboratório": Ligar · Esboços · depois a Mesa)?
   Isso muda tela → esboço próprio antes.
- 06/12/2026 09:23 · DONO: PASSO 0, pergunta 2 — UMA porta só ("Sim, não vejo motivo para outras portas"). O LUGAR já estava decidido desde 05/12 18:48: a porta única é o "Abrir mesa" da Reunião (a pergunta antiga dizia "no Início"; a ESBOCO corrigiu às 09:3x). Pergunta 1: respondida 09:25 (o galho de lego).
- 06/12/2026 09:25–09:26 · DONO: PASSO 0, pergunta 1 — nem A nem B: a ÁRVORE COM O GALHO DE LEGO. O TRONCO (o app de verdade, um arquivo) é o MESMO byte a byte no Teste e no oficial; o GALHO do laboratório (mesa, câmeras, Argus, conversa da Stella) é um arquivo à parte, preso por UM encaixe só (o laboratório se pendura no app, nunca o contrário). Teste = tronco + galho; oficial = só o tronco, sem arquivo nenhum do laboratório. O Argus prova antes de cada selo: tronco idêntico byte a byte; o tronco roda sozinho (rodada sem o galho); o oficial sem nada do laboratório. O GRAVADOR é TRONCO ("quando decidimos fazer um laboratório, ele já tem informações cruciais"). O dono ainda vai listar detalhes ANTES do passo 0.
- 06/12/2026 09:31 · DONO: DETALHES ANTES DO PASSO 0 (lista do dono): (1) a voz do Argus; (2) a ferramenta de geração de voz; (3) as animações dele; (4) interagir com ele FORA da Sala = não precisa reproduzir animações; (5) como levar um problema do app OFICIAL para o laboratório, e o patch do laboratório de volta ao oficial (o "vazamento", o cano); (6) o patch tem de ser SEGURO: os dados (armações, preços, vendas, lucros, históricos) NÃO são bidirecionais — copia-se o oficial para o laboratório para reproduzir o erro enquanto o oficial segue vendendo; ao levar o conserto ao oficial, nada pode alterar as vendas, lucros e históricos de lá.
- 06/12/2026 09:38 · DONO (detalhes antes do passo 0, correções): (3) ANIMAÇÕES = tantas GRAVAÇÕES que parecem ao vivo (por causa da placa do PC); ÚNICA exceção: a LAULINET controla o MASCOTE — o mascote SIM precisa de um ARSENAL de animações e, se preciso, GERA uma na hora, para a imersão no teste de leitura; as VOZES da Lulinet e da Laulinet são AO VIVO; os outros robôs falam com o dono e têm tempo (gravado). (1)+(2) a ferramenta de voz está incompleta: usar a QUALIDADE do áudio da voz do Claude para aprimorar a RÉGUA e ter a ferramenta para dar voz a TODOS os robôs, não só ao Argus. (4) fora da Sala sem animação = economizar bateria do celular (e processamento). Elaborar 1, 2 e 3 primeiro.
- 06/12/2026 09:40 · DONO: (1) a voz ao vivo das atendentes NÃO é o Kokoro ("tentamos antes e deu errado") — fica o clone do Qwen no PC, e a espera vira o "PENSANDO" da atendente (a ideia do dono); (2) a animação do mascote gerada na hora sai do PC do dono (grátis).
