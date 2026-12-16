# O PLANO — tudo o que o dono propôs em 16/12/2026 e tudo o que falta organizar

Guardado a pedido do dono (16/12 02:44: "guarde nos nossos planos: TUDO que estas sendo proposto e tudo que falta organizar (que você
mesmo disse)"). O estudo de como é hoje está ao lado: `ESTUDO.md`. As palavras exatas de cada fala estão na memória dos planos
(`python3 work/stella/memoria/planos.py`, assunto `mapa-de-navegacao`).

## Para que serve tudo isto (dono 02:44)
"A navegação, a conferencia, a forma como o retrato, traço, e as coisas são vistas nas cameras, tudo isso é para facilitar o resultado."
"A idéia é aumentar a eficiencia, organização sem perder a qualidade dos resultados." · "Só melhora o que já existe."

## A — O que o dono propôs (na ordem em que falou)
1. **O MAPA** (01:49–01:57): uma melhoria do próprio explorador; mostra em tempo real todas as rotas de navegação e permite testar onde uma navegação está bugada.
2. **Navegar como uma pessoa** (01:51): o mesmo mapa ajuda os olhos a navegar como gente; o dono vê o cursor indo e apertando os botões.
3. **Sempre atualizado, por lógica** (01:53): um meio lógico de ter o mapa sempre na versão, com a rota.
4. **O Argus só roda o programa** (02:05): o passeio é do Argus, sem pensar; funciona no plantão do PC e na nuvem. A nuvem não tem custo (02:15).
5. **Um sistema só** (02:16–02:19): a conferência inteligente, a completa e o mapa estão ligados; unificar no sistema de navegação, com o mapa no centro e cada conferência usando o mapa. Hoje uma completa leva horas.
6. **Sem perder os toques repetidos** (02:23): há animações que só aparecem tocando várias vezes o mesmo botão.
7. **O teste na réplica perfeita do Argus** (02:28).
8. **A tela do Argus É o simulador dele** (02:31): literalmente um só, o que o dono vê nas câmeras; réplica perfeita; não precisa separar. Cuidado para não bugar como as telas dos olhos estão bugando nas câmeras.
9. **Retrato e Traço** (02:40): Traço = como o app ficaria com a proposta; Retrato = como o app era antes da proposta; na conferência o Argus sabe exatamente o que está diferente do proposto e corrige. Fotos e vídeos de proposta ficam na aba de Pendências. (02:44: o dono diz que pode ter confundido — até agora não entendeu o que o Retrato faz em relação ao esboço que ele propõe; por isso propõe tudo isto.)
10. **Ver como cada olho trabalha** (02:44): proposta nova, a elaborar mais tarde.

## B — A ordem de trabalho (PROPOSTA DA SESSÃO — quase nada aqui tem a palavra do dono; corrigido 16/12 02:46, quando ele perguntou de quem era)
| Parte | O quê | De quem é | Estado |
|---|---|---|---|
| 0 | O mapa vivo volta a existir: o Argus roda o passeio como programa (era pedido em texto à IA e parou na permissão em 48 pedidos) | ideia do dono (o mapa sempre na versão); causa e conserto da sessão; ajustado e **aprovado pelo dono ("Concordo", 02:07)** | feito no código 16/12; falta ver o passeio inteiro no PC e ligar a nuvem (só com o PC fora, uma vez, na versão mais nova) |
| 1 | Um mapa só: o passeio guarda o que cada botão faz e aonde leva | **proposta da sessão**; o dono não respondeu a ela; a sessão começou | 1º passo feito 16/12; falta as rotas dos retratos e o mapa vivo usarem o mesmo nome de lugar |
| T | A tela dos olhos certa e uma só, na frente de tudo: a altura do cômodo; a etiqueta do cursor por cima da barra; o Retratos por vídeo do PC numa versão antiga | **decidida só pela sessão** (tirada das prints e da fala "a tela é literalmente o simulador"); o dono não mandou passar na frente | não começado — a altura tem causa achada e espera o sim do dono |
| 2 | Um passeio só, na tela do Argus, sem reabrir o app do zero a cada toque | **proposta da sessão**; condição do dono: não perder os toques repetidos (02:23); o teste pode ser na réplica (02:28) | não começado |
| 3 | Um jeito só de tocar | **proposta da sessão**; o dono: "pode ser" (02:23) | não começado |
| C | A conferência responde também "ficou igual ao proposto?" (app × a proposta do Traço — não existe: os 14 projetos estão guardados e nenhuma conferência os usa) | fundamento do dono (02:40); virar uma parte do trabalho é **proposta da sessão**, não aprovada | não começado |
| 4 | A tela do mapa, ao vivo: onde o app está, a rota quebrada em vermelho, o cursor andando | ideia do dono (01:49–01:57); o lugar na ordem é da sessão | não começado (o esboço precisa mostrar a TELA) |
| 5 | Ver como cada olho trabalha | **proposta do dono** (02:44; já tinha proposto em 12/12 18:30) | a elaborar com o dono |

Com a palavra do dono, de fato: o conserto do mapa vivo ("Concordo"), o estudo ("Excelente comece"), o "pode ser" do jeito único de tocar e a condição dos toques repetidos.
Como garantir a qualidade em cada troca: rodar o jeito antigo e o novo na mesma versão e comparar as listas de achados; só troca quando saem iguais.

## C — O que falta ler por dentro antes de mexer
`setor_site/porta.py` e `etapas.py` · `motor/compara.py` · `familia.py` · `tempo.py` · `origem.py` · `migracao.py` · `autoprova.py` · `limpeza.py` · `rodada.py` ·
`setor_app/emulador.py` · `motor/js/base.js` · o resto de `cerebro/maos/aparelho.py` (as filas e a câmera dos aparelhos) · o resto de `src/nucleo/comodos.js` ·
como a Sala do Argus escolhe entre cômodo, vídeo e foto (`src/89a-sala-argus.js`).

## D — Defeitos achados nesta madrugada (medidos ou lidos)
- O cômodo de um olho nasce curto se nasce com o teclado aberto e nunca mais se corrige (medido: Cofre 322 px mais curto; causa: `#comodos{height:100dvh}` + a altura medida uma vez em `cmdAbre`).
- A etiqueta do cursor fica parada em cima da barra de baixo, tampando "Vender" (na tela do dono e nos cômodos).
- A câmera do Retratos mostra o vídeo do aparelho dele no PC: menor, borrado, na versão 5.86.22 (o Teste está na 5.86.37) e com duas barras de conversa. **Não medido**, lido na print e no código.
- Desde a v731 o diagnóstico vem com uma linha de texto antes do pacote e `tools/relatorios.py guarda_pacote` não grava o arquivo (defeito da sessão).
- `tests/run.py` rodou duas vezes sem fechar limpo na v733 (a 1ª terminou com um erro não lido; a 2ª foi cortada pelo tempo). Não investigado.
- No mapa da v733, no simulador: "Mandar uma foto" e "Conversar falando" → nada; "Ver as conversas" → "abre o menu: Foto". A conferir no celular antes de chamar de defeito.

## E — O que falta organizar (a lista de 15/12 23:54, na ordem do dono, com o estado de hoje)
1. Os nomes dos olhos por dentro — **feito 16/12** (main + app v733, provado no celular). Restos: apagar as pastas de nome antigo no PC (com o ok do dono); o `firestore.rules` oficial só com o PUBLICAR; o Argus chamar um olho pelo nome novo (teste que só o dono pode pedir).
2. Um crachá só (o do Argus serve a ele e aos olhos; a pulseira só para o Claudinho; aposentar os crachás velhos, o cofre "Cofre da Mesa — ESBOCO" incluído) — aprovado, **não começado**. Estudo: `work/esbocos/cracha-unico/ESTUDO.md`.
3. A reorganização do código pelo plano aprovado (`work/esbocos/sessoes-potenciadas/`): próximo `ao_vivo.py` → `central/laboratorio.py`, depois casos, quem, video, ciclo, placar, gesto, conversa, `base/nuvem.py` — **não começado**.
4. O app perguntando à sala de 2 em 2 s com a mesa aberta — não começado.
5. A espera das sessões no chat por relógio (`chatAcompanha`) — não começado.
6. O Argus na internet (o corpo da nuvem) perguntando de 3 em 3 s — não começado.
7. A trava de perigo nas ordens do laboratório — **não é defeito** (dono 15/12: "isso é pq estamos no laboratorio").
8. Provas quebradas: `prova_aparelho`; `prova_plantao` caso 21; `prova_olhos` (4 casos); `prova_argus_obedece` (1 caso) — não começado.
9. A foto no chat (v729) — feita, **falta o dono testar**.
10. O APK depender do servidor de peças (Maven) — não começado (o cache precisa do sim do dono).
11. A Escada e o Intelecto — esperam a palavra do dono.
12. Um jeito de o Argus acordar a sessão — espera a palavra do dono.
13. A regra 20b desatualizada e o arquivo da personalidade do Argus a confirmar — esperam a palavra do dono.
Outros que ficaram abertos: a mesa com a tela apagada por horas (não provado) · a sala parada 30 dias (não provado) · se a loja real recebeu publicação entre 28/11 e 15/12 e se o site trata os motivos novos de recusa do cupom (não conferido).

## F — O que já tinha sido elaborado com o dono ANTES e ficou por terminar (dono 16/12 02:47: "volta as conversas até o ponto que a gente elaborou muitas coisas que ainda falta terminar")
Fonte: a memória dos planos (`python3 work/stella/memoria/planos.py mapa`), que guarda as palavras exatas do dono de cada conversa —
49 assuntos, 46 ABERTOS em 16/12. O estado é o das FALAS guardadas; **não foi conferido no código, assunto por assunto, o que já está feito**.
Para ler as palavras: `planos.py falas "<assunto>"`.

### Ligado direto ao plano de hoje (já tinha sido pedido)
- **a conferência do Argus com lógica própria** (12/12 14:57, ideia): melhorar a própria ferramenta de conferência, "que provavelmente tá toda solta e desorganizada", para o simples não precisar de sessão nem de Haiku.
- **ver os olhos trabalhando** (12/12 18:30, ideia): uma animação da Stella enquanto ela trabalha, e ver os ponteiros dos olhos trabalhando pelas câmeras.
- **os problemas do Argus vistos no celular em 15/12** (10 falas, ideia): "retratos é uma imagem estática e bugada"; as câmeras dos olhos vazias; o Argus diz que tocou sem tocar; "demora demais"; "um vai e volta sem fim".
- **o Argus mexe como a sessão: réplica e o app do dono pelo crachá** (7 falas: 3 aprovada, 3 decidida).
- **a sua tela ao vivo para o Argus (parte d)** (1 aprovada).
- **o laboratório sem limites — chamar o Claudinho pela janela Mesa** (5 falas: 3 aprovada).
- **a mesa dentro do Argus** (2 aprovada) · **o chat novo** (1 aprovada) · **as cenas do Flow, o rosto do Argus e a mesa ligando** (1 aprovada) · **a mesa alinhada e o escritório do Argus** (1 aprovada).

### O Argus e os olhos (a organização)
- **juntar o Argus: um Argus só, o corpo, os 8 olhos e o circuito único** (90 falas: 71 elaborada, 4 aprovada, 10 decidida) — como fazer: `work/esbocos/cerebro-sistema-unico/ORGANIZAR-AS-MAOS.md` e `work/esbocos/sessoes-potenciadas/MAPA-DO-CODIGO.md`.
- **um Argus só, olhos como ferramentas, e o Fênix guardando na memória** (33 falas: 7 aprovada, 9 elaborada, 10 interpretações a confirmar).
- **os 8 olhos ligados ao Argus (a mesa só sai depois)** (13 falas) · **o Argus lê uma vez e reparte entre os olhos** (10 falas) · **os olhos na nuvem** (5 falas).
- **organizar o código pelo circuito — o método do dono** · **a casa arrumada: limpar e organizar TUDO, testando na mesa** (8 falas) · **a reestruturação das ferramentas no padrão** (2 esboço).
- **um crachá só** (aprovado, não começado) · **o Argus avisado, sem perguntar por tempo** (aprovado; parte 1 feita) · **a ordem das obras e a trava de perigo** (decidida).

### O Intelecto, a escada e a escola (é de outra sessão: a da correção de provas e nota de aluno)
- **a escola do Intelecto: a dúvida vira aula** (32 falas elaboradas) · **o Intelecto da Stella: o porteiro, o grande e os cadernos** (33 falas; "NÃO é código") · **a escada inteligente: a única que escolhe o motor** (4 falas) · **poucas ferramentas, muito úteis: o entende da frase** (9 falas) · **a régua das frases** (7 elaboradas) · **a colheita por categoria** (6 aprovadas) · **colher com os créditos antes de sábado** (6 elaboradas) · **o super estudo junto com o novo molde** (2 esboço) · **a Stella estuda com o plano do dono e alimenta a própria memória** (1 elaborada).

### A memória
- **a memória em três partes e a memória dos planos** (5 falas: 3 elaborada, 1 aprovada) · **a memória no molde do escritório** (8 falas: 6 elaboradas) · **o cérebro da Stella, um sistema só** (1 elaborada).

### A voz (o dono disse: a voz espera, primeiro a memória)
- **a comunicação da Stella: entender → pensar → gerar o áudio certo** (4 elaboradas) · **a régua e a escola da voz** · **o banco de áudio e a lista de vozes pendentes** (4 elaboradas).

### Outros
- **o spam no atendimento** (2 elaboradas) · **a Elia entra depois, do jeito dela** · **publicação na loja por engano 15/12** (1 espera) · **testar para aprender a função** · **como trabalhar com o dono**.
