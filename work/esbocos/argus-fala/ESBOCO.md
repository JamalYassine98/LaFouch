# O Argus fala no laboratório — com o BANCO DE FALAS (ESBOCO, 10/12/2026)

Estado: **APROVADO pelo dono 10/12 15:08 ("Aprovado")** — na Fila (`argus-fala`). Só o LaFouch Teste. Base: `esboco/tela-real` v681 (`base.txt`); mudança montável: `mudanca.patch`; fotos: `fotos.py`.

## O pedido do dono (10/12)
- "Recomendo primeiro o laboratório por que assim podemos ver se ele melhora depois."
- "Será que não tem um banco de voz?" → "Sim" (o banco onde as falas ficam guardadas para reusar).

## O que muda na tela (Hoje × Proposta: `esboco_argus_fala.jpg`; os estados: `esboco_estados.jpg`)
1. **Alto-falante ao lado do balão do robô** que tem fala no banco. Três estados, ditos na linha do nome:
   `preparando a voz` (apagado) → `falando` (rosa; toca sozinha) → sem palavra (tocar de novo). PC desligado e frase nova: `sem voz agora`.
2. **Chave de som no topo das Conversas**, ao lado da seta de fechar. Desligada = nada fala (nem a voz do aparelho do modo conversa).
3. O texto continua chegando na hora, como hoje. A voz vem depois.

## O fundamento de cada escolha
- **Alto-falante fora do balão, à direita** — regra 14 (L1 um eixo; linha de toque ≥ 44 px): fica no mesmo eixo da seta de fechar (medido: os dois em x = 347–391) e na altura do rosto; dentro do balão não cabia um toque de 44 px sem engordar a linha do nome.
- **O estado escrito na linha do nome** — regra 17 (estados iguais em todo lugar, mesma palavra): é onde hoje já se lê "Argus · 14:41"; não nasce peça nova.
- **Rosa só no "falando"** — regra 17 (rosa = ação acontecendo); parado é branco, esperando é apagado.
- **A chave no topo, não na barra** (eu tinha dito "na barra"): a barra já tem Conversas, microfone e Enviar; um quarto botão não cabe no celular (L4). O topo tem a linha de 44 px livre.
- **Um banco, não gerar toda vez** — a ideia do dono: frase repetida toca na hora, funciona com o PC desligado e não gasta a placa de novo.
- **O lugar do banco já existe**: `stellaVozes/<robô>/<etiqueta>.mp3` no armazenamento do teste — é o lugar e a regra da tela Voz (Fila 124, 04/12): só o crachá do robô no PC grava, só o dono ouve, mp3 < 2 MB, nome de até 40 letras/números. **Nenhuma regra nova.**
- **A versão da voz entra na etiqueta** — o motivo do dono para o laboratório: voz melhorada pela escola = etiqueta nova = a mesma frase é regravada e ele ouve a diferença; as antigas não são apagadas (trava T4).
- **A voz do aparelho sai da frente do Argus** — o código de hoje já dizia "as vozes do Argus e do Claude vêm depois": quem tem fala no banco fala com a voz dele; os outros continuam com a voz do aparelho no modo conversa.

## Como fazer (jeito natural, regra 12)
**APP** (`mudanca.patch`, exatamente isto):
- `src/nucleo/falas.js` (novo, a família): `bfBaixa` (UM jeito de baixar som das vozes — a tela Voz passa a usar o mesmo e perde o dela), `bfBusca` (está no banco → toca; não está → "preparando", olha a cada 3 s até 90 s, o mesmo passo da resposta), `bfToque`, `bfChave` (`S.somRobos`).
- `conversa.js`: o alto-falante e o estado em `fala(m)`, a chave no topo, um ouvinte só; `api.diz` obedece à chave e não fala por cima de quem tem `m.fala`.
- `chat-unico.js`: a resposta `{texto, fala}` → `ele.fala`; o toque de Enviar abre o tocador (o aparelho só toca som depois de um toque).
**CÉREBRO (ESBOCO)**, depois do "aprovado":
- `ponte_stella.conversa`: depois de responder, etiqueta = sha1(robô + frase normalizada + versão da voz), 40 letras; a resposta leva `fala`.
- já no banco? não faz nada. Não está: pedido ao estúdio (`geracao/fala.py`), mp3, grava em `stellaVozes/argus/<etiqueta>.mp3`. O registro (etiqueta, frase, versão, data, nota da régua) na Memória da Stella.
- a versão da voz = um número num lugar só, que sobe quando a escola melhora o gerador.
**NUVEM**: nada a mudar (a regra já cobre). Só conferir.

## O que foi visto e o que NÃO foi
- Visto (simulador, celular do dono 407 px, escuro): as 5 cenas, sem erro de página; o app monta com a mudança.
- NÃO visto: som de verdade no celular (tocar sozinha depende do aparelho deixar — prova na mesa, 18b); o banco real (o cérebro ainda não grava); **o Argus falando PORTUGUÊS** — as falas que o dono ouviu e aprovou são em espanhol, e no chat ele responde em português; o estúdio aceita `lingua: pt`, mas ninguém ouviu ainda; frases longas (só frases curtas foram julgadas).
- O comparador Hoje × Proposta não foi rodado nesta rodada.
- Na Mesa da Stella a resposta do robô vai ao balão da cena 3D: lá a voz toca, mas o alto-falante não aparece (fica para depois).

## Depois do esboço (10/12)
- 15:05 · duas frases em PORTUGUÊS pelo estúdio no PC (`voz-argus-pt-01/02`, FALA PRONTA na 1ª tomada, 9,5 s e 16 s). Veredito do dono: o português "falta muito para melhorar", R e S piores que no espanhol, palavras mal pronunciadas — normal, a escola estudou quase só espanhol. A escola tem duas línguas separadas; o português fica para depois.
- 15:08 · APROVADO.
