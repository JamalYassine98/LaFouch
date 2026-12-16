# Esboço — A Stella agora (a câmera da Stella na Central) · TRACO 16/12/2026

Pedido do dono: ver a Stella estudando (15/12 e 16/12 07:55); a arte das dez cenas aprovada em 16/12 18:00; "Sim" ao esboço da tela 18:04.
Estado: **esboço pronto — esperando o dono**. Nada implementado no app.

## Arquivos
- `a-stella-agora-hoje-x-proposta.mp4` — Hoje (parado) × Proposta (andando), no tamanho do celular do dono (Xiaomi 13T).
- `central-maquinas-hoje-x-proposta.jpg` — Central Stella › Máquinas: Hoje × Proposta (tempo livre · em aula).
- `a-stella-agora-tela-nova.jpg` — a tela nova em 4 momentos (hoje ela não existe).
- `mudanca.patch` — a mudança montável sobre o app v735 (www/app.js, www/style.css, www/index.html); `filma.py` e `compoe.py` — como as fotos e o filme foram feitos.

## Base
App REAL v735 (ramo app/atualiza-ao-vivo), cenário "normal" da loja do kit; as linhas da aula são as REAIS de 16/12
(`../linhas-da-aula-real-16-12.json`). Aprovados incluídos: a Central Stella (03/12: Pendências | Máquinas), as dez cenas (16/12 18:00),
o painel com o texto do app (16/12 10:59–11:24), o lema "Señor, Tú Eres La Luz. Amén." (16/12 11:24).

## Toda diferença Hoje × Proposta
1. **Central Stella › Máquinas** ganha, em cima, o bloco "A Stella agora": a câmera com o quarto inteiro + a linha "A Stella está …" com ›.
   O resto da tela (Ferramentas, Robôs, painel, Últimos estudos) desce igual, sem mudar.
2. **Tela nova "A Stella agora"** (lugar ›, volta "‹ Central Stella", sem a barra de baixo, como as outras da Stella): o lema; a câmera
   grande, que aponta para onde ela está (mesa · janela · cama); "A Stella está …" + o robô que ela usa; em aula: a aula, a barra,
   "N de 100 · N certas" e o que ela escreveu (certo ✓ / errou); sem aula: "Tempo livre" + a última aula; PC desligado: ela dorme e o painel apaga.
Nenhuma outra tela muda.

## O motivo de cada cena (um lugar só: `stCena`)
| Motivo | Cena | Painel | Robô |
|---|---|---|---|
| a pergunta da aula chegou | anotando | a frase do cliente, letra por letra (azul) | Lulinet |
| a pergunta é de contas (quando existir a matéria) | calculadora | as contas | Titan |
| a correção chegou | olhando o painel | a frase; se errou, "O certo" em verde | Argus |
| sem aula (tempo livre, a escola sorteia) | rezando · Bíblia · lendo · desenhando · planta · estrelas | o lema em dourado | Elia · Elia · Lulinet · Semp · Laulinet · — |
| PC desligado | dormindo | apagado | — |

## Fundamento de cada escolha
- **Fica na Central Stella › Máquinas**: é a parte aprovada (03/12) para "estudos e saúde" — melhora o que já existe, sem lugar novo
  na Mesa. A recomendação de 16/12 12:11 (a cena mora na Central; o Argus é o olhar que mostra) ainda **não tem a palavra final do dono**.
- **Cartão com › e tela própria**: regra 16 — "lugar = linha com ›" para assunto com lista longa (as respostas da aula).
- **Câmera que acompanha**: no celular, o quarto inteiro (16:9) deixa a Stella com ~25 px; o recorte 930×720 dobra o tamanho dela e ainda
  mostra o painel inteiro nas cenas de aula. No cartão da Central fica o quarto inteiro (visão geral).
- **Texto do painel = do app**, por cima do vídeo (dono 16/12: "o próprio texto que está sendo ensinado"); o vídeo nunca traz texto.
- **Cores**: azul do holograma e verde do certo (regra 17: verde = certo); "errou" em amarelo (atenção); o lema em dourado (aprovado 16/12).
- **Espaços** 8/16/24, linhas ≥ 44 px, um título por tela (regras 14 e 16).

## Como fazer (jeito natural, regra 12)
- Família Máquinas (`src/familias/maquinas.js`) ganha `ST_CENAS`, `stCena`, `stPainel`, `stCamera`, `renderAula`; bloco próprio no CSS (`.st*`).
- A tela `aula` entra na lista das telas, nas telas sem barra e no desenho (um registro em cada lugar que já existe).
- Os dez vídeos vão para `www/img/stella/cenas/<cena>.mp4` (hoje 2,4 MB cada: recomprimir antes — a medir).
- No esboço o quadro vem como imagem (`st.quadro`, só para filmar); no app é o `<video>` em laço — esse ramo sai na implementação.
- O tamanho da câmera é conta do CSS (`tan(atan2(100cqw, 930px))`): **não conferido no WebView do celular do dono**.

## O que falta / não está neste esboço
- **De onde vêm os dados**: a escola precisa contar ao app, ao vivo, a aula e cada resposta (`S.maq.stella`: pc, livre, estudo{aula,total,feitas,certas,fase,letras,linhas}). É da nuvem/escola (outra sessão) — não estudado aqui.
- **A auréola com a cor do robô** (desenhada pelo app): não está; hoje o robô aparece ao lado da frase.
- A troca de uma cena para outra com esmaecer; a matéria de contas (ainda não existe na escola); o Argus responder "o que a Stella está fazendo?" (depende do Intelecto).
- Testado: só no simulador, no tamanho do celular do dono (filtro de erro bobo). **Não testado em aparelho real.** PC/tablet não desenhados.
- O esboço antigo desta pasta (`../mudanca.patch`, a câmera dentro do olho Oficina, com óculos) fica superado por este se o dono aprovar.
