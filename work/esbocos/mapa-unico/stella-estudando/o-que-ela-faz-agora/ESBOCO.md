# Central Stella — a tela mostra o que ela FAZ AGORA (uma lógica só) · esboço (TRACO, 17/12/2026 15:1x) · ESPERANDO O DONO

**Palavras do dono (17/12):** "Ta e se você colocar uma única lógica que é literalmente mostrar o que ela ta fazendo agora?" (14:56) ·
"Ta mas lembra que vamos ter novas metodologias de ensino?" (14:55) · "1. Tem video sim · 2. Depois quero ver para conversar com ela" (14:57) ·
"Entendo, pode fazer" (14:59). Antes: "Aqui ela travou" (a tela presa numa aula parada, 17/12 00:2x) · "Aparece mas fica piscando" (16/12 22:06).

**Base:** o app REAL v736 (ramo app/atualiza-ao-vivo), a tela aprovada em 16/12 18:37 (`../tela/`), as dez cenas aprovadas, linhas reais de
uma aula (`../linhas-da-aula-real-16-12.json`). Este esboço fica no lugar do `../camera-nao-pisca/` (traz a parte do vídeo dele e NÃO tira
a cena "lendo a correção", que era o aprovado).

## A lógica
Quem faz diz o que faz (o campo `faz` de `escola/agora`); a tela só mostra, por UMA tabela (`ST_FAZ`: o que ela faz → a cena e a frase):
aula → anotando a aula · errou e a correção chegou → lendo a correção · prova → fazendo a prova · treino → treinando · recuperação →
revendo o que errou · contas → fazendo as contas · nada (acabou, parou, caiu: o plantão do PC diz) → tempo livre, sorteado · PC desligado → dormindo.
A metodologia nova só precisa dizer o nome do que faz: a tela não muda.

## Toda diferença Hoje × Proposta (só a Central Stella)
1. A frase "A Stella está …" vem do que ela faz (antes: da cena deduzida do passo da aula).
2. Na aula, "lendo a correção" só quando ERROU e a correção chegou (dono 16/12 22:26); acertou, segue anotando.
3. Prova e treino aparecem (hoje: "Tempo livre" enquanto ela treina): o nome, a barra e a conta ("37 de 92"); sem "certas" quando não há.
4. Acabou, parou ou caiu → tempo livre (hoje: presa no último passo). "Última aula: …" vira "Por último: …".
5. A câmera não pisca: o vídeo de cada cena nasce uma vez e fica; troca qual está à vista, só depois de ter imagem.
Não muda: as dez cenas, o painel e o lema, o robô de cada cena, o PC desligado = dormindo, o tamanho (cabe sem rolar no Xiaomi 13T).

## Como fazer (jeito natural, regra 12)
- App (`mudanca.patch`, sobre a v736: `src/familias/stella-agora.js` + 1 linha no `www/style.css`): `stFaz` + `ST_FAZ`; saem `stEmAula` e a dedução pela matéria.
- PC: `escola/ao_vivo.py` passa a contar o `faz` (a aula: 'aula' · 'correcao' quando errou; `lora.py`: 'treino' e 'prova' com o passo); o
  último passo fica também no PC, e `central/estuda._fecha` / `arruma` (todo estudo que termina, para ou cai) mandam o "fim".
- A regra da nuvem do `escola/agora` precisa aceitar o campo `faz` (conferir `database.teste.rules.json`).

**Fotos:** `central-stella-o-que-ela-faz-agora.jpg` (2 de Hoje × 6 da Proposta, no tamanho do celular do dono; `fotos.py`).
**Não testado:** nada no celular do dono; o não piscar só o celular prova. Conversar com a Stella: fica para depois (dono 14:57).

## Ajuste 17/12 15:28 — o quarto inteiro (dono: "E por alguma razão ela ta muito perto?" → "Sim")
A câmera mostra o quadro inteiro do vídeo (16:9), sem o recorte 930×640 de 16/12. Saem as três posições da câmera (mesa · janela · cama).
Consequência: ela e o texto do painel ficam ≈ 27% menores; a tela continua cabendo sem rolar (a câmera ficou mais baixa).
`mudanca-quarto-inteiro.patch` (sobre a v737) · foto do simulador `quarto-inteiro-v738.jpg` (correção · prova · tempo livre). NO TESTE: v738.
**Não testado:** no celular do dono.
