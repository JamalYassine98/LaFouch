# Esboço — Central Stella = só a Stella, numa tela · TRACO 16/12/2026 (4ª versão, 19:30)

Palavras do dono (16/12): "ver a Stella estudando" (07:55) · as dez cenas aprovadas (18:00) · "o das vozes nem precisa mais… o mais lógico é
ensinar a Stella, não os robôs" (18:19–18:20) · "Proponho ser tela única da Stella e pendências ficar de outra forma" (18:26) ·
"Nem precisa [linha de urgentes] pq quando tem urgência cada robô indica" (18:27).
"Tira isso [Robôs · o painel do robô · Últimos estudos], e tenta colocar a stella em uma tela pro meu xiaomi 13T" (18:32).
Estado: **esboço pronto — esperando o dono**. Nada implementado no app. As versões anteriores deste esboço: `work/obsoletos/stella-agora-esboco-16-12-1840/` e `…-1900/`.

## Arquivos
- `central-stella-hoje-x-proposta.mp4` — Hoje (parado) × Proposta (andando), no tamanho do celular do dono (Xiaomi 13T).
- `central-stella-hoje-x-proposta.jpg` — Hoje (abre em Pendências · a parte Máquinas) × Proposta (só a Stella, sem rolar).
- `central-stella-momentos.jpg` — a proposta em 4 momentos (a pergunta · a correção · tempo livre · PC desligado).
- `mudanca.patch` — a mudança montável sobre o app v735 (www/app.js, style.css, index.html): 62 linhas entram, 213 saem. `filma.py`, `compoe.py` — como foi fotografado e filmado.

## Base
App REAL v735 (ramo app/atualiza-ao-vivo), cenário "normal" da loja do kit (as 15 pendências da foto de Hoje são dessa loja de teste);
as linhas da aula são as REAIS de 16/12 (`../linhas-da-aula-real-16-12.json`). Aprovados incluídos: a Central Stella aberta pelo globo
(03/12), as dez cenas (16/12 18:00), o painel com o texto do app e o lema (16/12).

## Toda diferença Hoje × Proposta (só a Central Stella muda)
1. Saem as duas partes (Pendências | Máquinas): a Central vira UMA tela.
2. Debaixo do título, o lema "Señor, Tú Eres La Luz. Amén." no lugar de "N pendências · N urgentes".
3. Entra, em cima, **a Stella agora**: a câmera da escola (aponta para a mesa, a janela ou a cama), "A Stella está …" + o robô que ela usa,
   e a aula de verdade (a aula, a barra, "N de 100 · N certas", o que ela escreveu — certo ✓ / errou); sem aula: "Tempo livre" + a última
   aula; PC desligado: ela dorme e o painel apaga.
4. Sai a lista de pendências desta tela. Elas continuam onde já moram: em cada robô — a Mesa da Stella pinta o robô de vermelho (urgente)
   ou amarelo (atenção) e a lista fica no escritório dele (conferido: `www/mesa-lab.mjs` e `renderRobo`). Nenhuma linha de urgentes.
5. Saem o bloco "Ferramentas da Stella", a linha Vozes e a tela Vozes inteira.
6. Saem Robôs (os seis retratos com a bolinha), o painel do robô (Saúde e Pausar) e Últimos estudos — a família Máquinas inteira.
7. A tela cabe inteira no Xiaomi 13T, sem rolar: medido no simulador em 407×832 — o conteúdo acaba em 662 px, a caixa da conversa começa
   em 768 px e a página tem 832 px (com a aula e duas respostas, o caso mais alto). Para caber: a câmera usa o recorte 930×640 do quadro
   (40 px a menos em cima e embaixo), saem os rótulos "A aula" / "O que a Stella escreveu" e ficam à vista a resposta da vez + a anterior.
A Mesa, o escritório de cada robô, o caso e a Sala do Argus não mudam.

## O motivo de cada cena (um lugar só: `stCena`)
| Motivo | Cena | Painel | Robô |
|---|---|---|---|
| a pergunta da aula chegou | anotando | a frase do cliente, letra por letra (azul) | Lulinet |
| a pergunta é de contas (quando existir a matéria) | calculadora | as contas | Titan |
| a correção chegou | olhando o painel | a frase; se errou, "O certo" em verde | Argus |
| sem aula (tempo livre, a escola sorteia) | rezando · Bíblia · lendo · desenhando · planta · estrelas | o lema em dourado | Elia · Elia · Lulinet · Semp · Laulinet · — |
| PC desligado | dormindo | apagado | — |

## Fundamento de cada escolha
- **Tela única**: proposta do dono (18:26). Um caminho só para "ver a Stella"; some o lugar dentro de lugar da 1ª versão (cartão › tela).
- **Pendências só em cada robô**: palavra do dono (18:27) e o que o código já faz — hoje a mesma lista aparece em três lugares
  (Central, escritório do robô, Sala do Argus › Pendências); a Central era a repetição. O que se perde: ver todas juntas, urgentes primeiro.
- **As Vozes saem**: o plantão do PC deixou de atender voz_gera/voz_ensina em 13/12 (`work/stella/central/ponte_stella.py`, dono 13/12
  22:15 "pode deletar"); a voz de cada resposta nasce sozinha (banco de falas) e o aprender da voz mora no Intelecto, por língua
  (`work/stella/cerebro/intelecto/voz/aprende.py`) — é da Stella, não de cada robô.
- **Sai a família Máquinas**: palavra do dono (18:32). Conferido no código: nada no app enche esses dados (`S.maq` só é escrito pelo gancho
  de teste) e os botões Saúde e Pausar só mostram o aviso "chega com a central da Stella" — o bloco aparece sempre vazio/"sem notícia".
- **Câmera que acompanha**: no celular o quarto inteiro deixa a Stella com ~25 px; o recorte 930×720 dobra o tamanho dela e mantém o painel inteiro na aula.
- **Texto do painel = do app**, por cima do vídeo (dono 16/12); o vídeo nunca traz texto.
- **Cores**: azul do holograma; verde = certo e amarelo = atenção ("errou") (regra 17); o lema em dourado (aprovado 16/12).
- **Espaços** 8/16/24, linhas ≥ 44 px, um título por tela (regras 14 e 16).

## Como fazer (jeito natural, regra 12) — com BACKUP antes (regra 8)
- `renderCentral` (src/89-notificacoes.js) fica: título + lema + `stAgora(S.stella)`. Saem `S.ctAba`, `ACT.ctAba` (src/97w-guardiao.js),
  `#v-central .lbl.ctUrg` e 'central' do `PD_TELAS` (a Central não lê mais os casos). `.ctLados` FICA (as Fotos do aviso usam).
- `src/familias/maquinas.js` sai inteiro (36 linhas: `maqRetratos`, `renderMaquinas`, `MAQ_*`, `ACT.maqRobo/maqSaude/maqPausa`, `S.maq`,
  `__maqEsboco`) com o bloco `.mq*` do CSS; no lugar nasce `src/familias/stella-agora.js` (`ST_CENAS`, `stCena`, `stPainel`, `stAgora`,
  dados em `S.stella`) com o bloco `.st*`.
- A família da voz sai inteira no mesmo passo: `src/familias/voz.js` (108 linhas), o bloco "VOZ DOS ROBÔS" do CSS, `.ctVazio` (só ela
  usava), a tela `voz` (lista das telas, telas sem barra, o desenho, o `v-voz` do index.html). Fica o banco de falas (`nucleo/falas.js`).
- Os dez vídeos vão para `www/img/stella/cenas/<cena>.mp4` (hoje 2,4 MB cada: recomprimir antes — a medir).
- No esboço o quadro vem como imagem (`st.quadro`, só para filmar); no app é o `<video>` em laço — esse ramo sai na implementação.
- docs: a linha da Central no mapa (docs/APP-MAPA.md) e o APP-COMO-FUNCIONA mudam no mesmo commit.

## O que falta / não conferido
- **Os dados ao vivo**: a escola precisa contar ao app a aula e cada resposta (`S.stella`: pc, livre, estudo{aula,total,feitas,certas,fase,letras,linhas}) — é da nuvem/escola, não estudado aqui.
- **A auréola com a cor do robô** (desenhada pelo app): não está; o robô aparece ao lado da frase.
- **Ensinar a voz pelo celular**: com a tela Vozes fora não há outro caminho (pelo que li); fica para quando a voz voltar (pausada, dono 15/12).
- **Na nuvem**, `functions/stella.js` ainda lista voz_gera/voz_ensina; e as cotas (80% = "Pendência na Central Stella", aprovado 06/12) passam a aparecer só no Argus — é da COFRE, não mexido.
- **Pausar e Saúde das máquinas**: saem com o bloco (hoje não funcionam no app); o "pausar" continua no escudinho do PC — não conferido.
- **Outros celulares**: mais baixos que o Xiaomi 13T a tela rola um pouco (não medido).
- **A Central no PC** (os dois cliques no escudinho abrem "a MESMA tela"): não li como o PC a abre.
- A troca de cena com esmaecer; a matéria de contas (ainda não existe); o tamanho da câmera pela conta do CSS (`tan(atan2())`) **não conferido no WebView do celular do dono**.
- Testado: só no simulador, no tamanho do celular do dono (filtro de erro bobo). **Não testado em aparelho real.** PC/tablet não desenhados.
