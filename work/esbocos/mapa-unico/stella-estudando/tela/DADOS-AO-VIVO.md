# Estudo — como a escola conta a aula ao app, ao vivo · TRACO 16/12/2026 19:50

Pedido do dono (16/12 18:38: "Sim"): antes de implementar a tela aprovada (Central Stella = só a Stella), ligar a escola ao app.
Isto é "por dentro" (não muda tela). **Nada foi mudado**: é o estudo e a proposta. O que NÃO li está no fim.

## O que existe hoje (lido por dentro)
- **Quem dá a aula**: `aula(materia, …)` em `work/stella/escola/treina.py` (linhas 395–476), no PC. Um laço só: para cada pergunta da prova
  → o aluno (o gerador) responde → o programa corrige pelo gabarito → guarda a linha. No fim grava um arquivo com a nota no PC
  (`casa.pc_escola('candidatos', …)`). **Nada sai do PC durante a aula** — o app não tem como saber.
- **Quem liga a aula**: o comando `treina.py aula <matéria> [super N]`, rodado à mão pela sessão da escola (STATUS 16/12 09:45). Não achei
  nada que a comece sozinha.
- **As matérias** que a aula conhece: portugues, espanhol, contexto, situacao, limites, lingua-real, lingua-certa, montar-frase.
- **O canal ao vivo que já existe** (Realtime Database do teste): `presenca/<robô>/{pc|nuvem}` — o PC marca com o crachá dele e a nuvem
  desmarca sozinha quando a conexão cai (`ponte_stella.py` B2, `presenca.mjs`); o app ESCUTA esse canal enquanto a Mesa está aberta
  (`presLiga` em `src/89-notificacoes.js`: chega quando muda, sem relógio). As regras nascem em `tools/regras-teste.py` (`presenca()`)
  → `database.teste.rules.json`: escreve o robô com crachá válido; lê o dono do teste.
- **O crachá do PC**: `ponte_stella.cracha(robo)` (a conta do PC + o login do dono no gcloud; sem chave guardada).

## A proposta (três peças, cada coisa uma vez só)
1. **A escola conta** — em `aula()`, nos DOIS pontos do laço que já existem: antes de perguntar (fase `pergunta`) e depois de corrigir
   (fase `resposta`); no fim, fase `fim`. Uma função só, `conta(…)`, num arquivo próprio da escola (ex.: `escola/ao_vivo.py`), que grava
   UM lugar: `escola/agora` = `{aula, materia, total, feitas, certas, fase, f, r, g, c, antes: {r, c}, em}` (textos cortados em 200 letras).
   Se a gravação falhar, a aula segue igual (contar nunca derruba a aula).
   Cada matéria diz, num lugar só, o que é "a frase", "o que ela escreveu" e "o certo" (ex.: língua real = a fala suja · a fala limpa
   dela · a do gabarito; língua certa = a fala · "português"/"espanhol").
2. **A regra da nuvem** — em `tools/regras-teste.py`, ao lado da presença: `escola/agora` escreve o robô com crachá do PC; lê só o dono
   do teste; só esses campos, com tamanho máximo. (É da COFRE.)
3. **O app escuta** — ao abrir a Central Stella, o MESMO jeito de escutar da Mesa (um só para os dois: `presLiga` passa a servir também
   `escola/agora`); ao sair, fecha. PC ligado/desligado = `presenca/argus/pc.on`, que já existe (desligado = ela dorme).
   A cena do tempo livre o próprio app sorteia quando o motivo acontece (abriu a tela · a aula acabou) — a escola não precisa mandar.
   As letras do painel aparecendo uma a uma são do app, a partir da chegada da pergunta.

## Por que assim
- **Por motivo, não por relógio** (dono 10/12): o canal ao vivo avisa na hora; nada fica perguntando de tempos em tempos.
- **Melhora o que existe**: o canal, o crachá, as regras e a escuta do app já existem para a presença; entra um endereço novo, não um sistema novo.
- **Um lugar só**: a aula conta em dois pontos do mesmo laço; o app lê um endereço; a regra fica junto da presença.
- **Gasto**: nenhum novo de IA; são gravações pequenas no banco de teste (2 por pergunta).

## O que NÃO li / não conferi
- Se o `treina.py aula` roda no Windows ou no Ubuntu do PC, e se dali o crachá do PC (`cracha`) funciona — não testei.
- O que cada matéria devolve em cada campo (o formulário de cada aula) — li a língua real, a língua certa, a situação e o montar só no `aula()`; os arquivos das aulas não.
- `presenca.mjs` por dentro; o limite de escrita do banco ao vivo.
- A escola é da sessão que cuida das provas e da nota do aluno: mexer no `treina.py` precisa combinar com ela (recado pelo status).
- Hoje a aula só acontece quando alguém roda o comando: fora dessas horas a tela mostra o tempo livre (ou ela dormindo, com o PC desligado).

## Andamento
- **16/12 19:00 (dono 18:54: "Sim") — peças 1 e 2 FEITAS:**
  - Peça 1: `work/stella/escola/ao_vivo.py` (a classe `Aula`: `pergunta` · `resposta` · `fim`; grava `escola/agora` numa fila à parte) ligada
    em `treina.aula()` nos dois pontos do laço + o fim (4 linhas). O que conta como "o que ela escreveu" e "o certo" são os campos do
    GABARITO de cada pergunta (vale para todas as matérias, sem tabela por matéria). Conferido aqui, sem nuvem: a ordem, a conta e os
    campos; e que uma falha de gravação é dita uma vez e não derruba a aula.
  - Peça 2: o nó `escola/agora` em `tools/regras-teste.py` (junto da presença) → `database.teste.rules.json`; `teste-regras-teste.js` ok;
    publicado SÓ no teste pela automação aprovada (publicar-nuvem: regras · teste · main — rodada 49914896677, verde; Firestore e Storage
    do teste não mudaram).
  - **NÃO testado**: uma aula de verdade no PC gravando no canal (o crachá do PC a partir de onde a aula roda). Recados deixados à ESBOCO (a escola) e à COFRE.
- Falta a peça 3: o app escutar `escola/agora` e `presenca/argus/pc` ao abrir a Central — vai junto com a tela aprovada.
