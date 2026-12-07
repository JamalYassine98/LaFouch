# A QUALIDADE DA VOZ (detalhes 1 e 2 antes do passo 0 — dono 06/12 09:38–09:46). ESBOCO · em elaboração com o dono, com calma.
O dono não sabe dizer QUAIS qualidades ("só sei que a qualidade da sua voz é perfeita, não soa robótico"): a lista sai das MEDIDAS e do
OUVIDO dele. A voz do Claude NÃO é copiada nem clonada (05/12 15:35): as gravações servem só para MEDIR, ficam só no PC do dono
(D:\Stella\ferramentas\voz\aprendizado\espelho-claude\), nunca no projeto público; na régua entram só os números.
Passos: (1) o dono grava o Claude lendo as 10 frases (abaixo) · (2) o PC gera o Argus lendo as mesmas · (3) a régua compara frase a frase
em todos os números que já mede (medidas.py, ritmo.py, natural.py…) e mostra quais separam as duas · (4) o dono ouve às cegas qual soa
robótica — confirma os números · (5) esses números viram faixas da régua de qualidade, a mesma para os seis robôs.

## As 10 frases (o que o Argus diria de verdade; cada uma puxa uma qualidade)
PT: Senhor, a venda não salvou. Já sei a causa. (afirma e pousa)
PT: Conferi as vinte e sete telas, e todas estão iguais ao esboço aprovado. (frase longa: respiração e ritmo)
PT: O senhor quer que eu chame a equipe do aplicativo agora, ou prefere olhar primeiro? (pergunta: sobe)
PT: Isso não é um defeito do app; é o meu olho que estava desatualizado. (ênfase em "meu olho")
PT: Bom dia, senhor. Hoje temos três coisas para olhar, e uma é urgente. (lista curta, ênfase em "urgente")
ES: Señor, la venta no se guardó. Ya sé la causa.
ES: Revisé las veintisiete pantallas, y todas están iguales al boceto aprobado.
ES: ¿Querés que llame al equipo de la aplicación ahora, o preferís mirar primero?
ES: Eso no es un error de la app; es mi ojo el que estaba desactualizado.
ES: Buen día, señor. Hoy tenemos tres cosas para mirar, y una es urgente.

## 3 frases dos sons de sopro (dono 09:56: "especialmente com F, Z, S, X" — o problema do 'esfuerXo' de 03/12)
ES: Señor, hice un esfuerzo extra: revisé seis frases y fijé el texto sin sacrificar la sintaxis.
ES: Sí, ese zapato azul tiene un precio fijo, pero la fecha de la factura fue el sábado.
ES: Las francesas y las suizas usan anteojos finos; a veces el sol las fuerza a sacar los oscuros.
Gravação: o gravador local (gravador-voz.html, fora do projeto; aba do Chrome com "Compartilhar áudio da guia") — o Android bloqueia o som do app.

## A RÉGUA QUE APRENDE — da STELLA, para os seis (dono 06/12 11:03–11:05; esboço, esperando o dono)
É a ferramenta de VOZES da Stella (aprovada 04/12 00:24: "ferramenta da Stella para todos os robôs"), em work/stella/ferramentas/voz —
um lugar só; nenhum robô tem régua própria. Duas camadas e um caderno:
1. QUALIDADE (igual para os seis): soa humano, som limpo, pronúncia, sotaque (PT neutro / ES paraguaio), pausas no lugar, entonação viva,
   ênfase, final que pousa / pergunta que sobe. Medida SEMPRE RELATIVA à própria voz (semitons em torno do tom dela, pausas pela
   velocidade dela) — nunca Hz absolutos: a voz do Claude MUDA toda hora (língua, modo, voz escolhida; dono 11:05) e os robôs são
   graves e agudos. Cada gravação do Claude entra como uma VOZ SEPARADA; a régua guarda o que se repete em todas (isso é a
   qualidade) e aprende a não cobrar o que muda (o timbre). Quanto mais vozes diferentes do Claude, melhor.
2. IDENTIDADE — mora na FICHA de cada robô, NÃO na régua (dono 06/12 11:11–11:12: "a voz de cada um deveria ser para a ficha de cada um"):
   work/stella/robos/<robô>/identidade/voz/ = o áudio de origem do timbre + ficha_voz.json (tom médio, faixa de velocidade, energia,
   línguas, a aprovação do dono). A RÉGUA só MEDE e JULGA (e aprende no caderno da Stella); para conferir "soa como ele" ela LÊ a ficha.
   Hoje o argus.wav está DENTRO da ferramenta (ferramentas/voz/verdade/vozes) — muda para robos/argus/identidade/voz/ no dia da
   arrumação, com backup antes (regra 8); cada robô ganha a mesma pasta. Antes era: o timbre de origem, o tom médio, a faixa de velocidade e a energia
   (Argus grave e calmo; Lulinet e Laulinet mais leves e rápidas — atendem cliente; …). A régua confere que a voz soa como ELA e nunca
   escorrega para a de outro robô (distância de timbre entre as seis).
3. O CADERNO DA STELLA (o mesmo do cérebro): cada "bom/ruim" do dono vira LIÇÃO com o áudio, a medida e o veredito — a régua aprende
   de lá. Aprendizado AUTOMÁTICO: "bom" sem perguntar = as vozes do Claude e os paraguaios aprovados; "ruim" = o banco de erros; de
   madrugada (placa livre) o PC gera muitas tomadas, mede e ajusta as faixas sozinho. O DONO só ouve as DÚVIDAS: os casos em que a
   régua não tem certeza, poucos por dia (5 pares às cegas), como Pendência da Stella na Central — 1 minuto.
4. CATRACA (nunca piora): mudança de faixa só fica se acertar MAIS o ouvido do dono num conjunto guardado de falas já julgadas;
   senão volta. O PLACAR ("concordou com o dono em X%") aparece para o dono; acima de 95% por semanas, as dúvidas caem para 1 por
   semana, e depois só quando algo mudar (voz nova, modelo novo). O ouvido do dono é a âncora: o gerador nunca "aprende a enganar a régua".

## PRONÚNCIA: a VERDADE ensina, a RÉGUA toma a lição, o GERADOR aprende (dono 06/12 15:08–15:12; esboço, esperando o dono)
Ideia do dono (como ensinar uma criança a ler e falar), nos lugares que JÁ existem — nada de nome novo nem pasta nova:
1. VERDADE (verdade/) = como cada palavra DEVE soar, em lições do simples ao completo: SONS ("ão", tʃ/dʒ, s no fim da sílaba, lh, nh, r)
   → PALAVRAS (primeiro o vocabulário da loja: senhor, venda, caixa, armação, cliente, está…) → FRASES (melodia: espelho.json).
   Cada lição tem: o CERTO escrito (dicionario_fonemas pt-BR / es-PY, já existe), o CERTO ouvido (nativos limpos: Common Voice com
   região + NISQA ≥4,5, as âncoras do dono br1 e limpa-6) e o ERRADO (Portugal, Espanha, rio da Prata — o eSpeak tem as variantes).
2. RÉGUA (regua/) = toma a lição PALAVRA POR PALAVRA sem o dono: não transcreve livre (errou hoje: ɨ, tʃ, θ) — pergunta
   "este trecho soa mais a versão do Brasil ou a de Portugal?" (duas hipóteses conhecidas, pontuadas pelo ouvido de sons).
   Só entra em uso depois da PROVA: ≥99% de acerto em nativos que ela nunca viu (BR × PT; PY × Espanha × rio da Prata) e marcar sozinha
   o que o dono ouviu em 06/12 ("está"→"exta"; "já sei a causa"; a frase 3 inteira).
3. GERADOR (geracao/: Qwen, Chatterbox, Kokoro) = lê com o LIVRO ABERTO (dono 15:09: "a forma mais simples"): o gerador natural
   não lê fonemas, lê texto — então, na palavra em que ele escorrega, a verdade lhe dá a GRAFIA DE LEITURA ("istá", "sêi", "cáuza").
   A régua testa as grafias até o gerador acertar; a que funcionou fica GRAVADA na verdade, por gerador e por palavra
   (verdade/grafias_<gerador>.json) — da próxima vez ele acerta de primeira. Ninguém conserta à mão (princípio de 03/12).
4. PLACAR no caderno da Stella: quantas palavras cada gerador já domina. Disputa entre geradores = quem domina mais com menos
   grafias. O dono só ouve o resultado final e as dúvidas (camada 3 e catraca acima).
O QUE JÁ EXISTE E VIRA PEÇA: dicionários e regras PY/BR (verdade) · espelho de ritmo/melodia · Common Voice + referências limpas ·
regua/confere.py e sons.py (coração da régua) · sotaque.py (PY × rio da Prata) · ouvidos de 06/12 (VoxLingua, ECAPA, NISQA porteiro,
medidas de robô) · banco de erros/aprende.py (placar) · troca.py (timbre do Argus). SAI para work/obsoletos: os consertos à mão de 03/12
(esticar/redesenhar tom) e as contagens livres de sons de 06/12.
ORDEM: (a) prova da régua BR × PT com nativos → (b) grafias de leitura + placar → (c) disputa dos geradores (Chatterbox, Qwen…) no kit fixo de frases.

## ALVO DO PORTUGUÊS = a pronúncia NEUTRA (dono 06/12 16:08: "como os dubladores sérios… sem sotaque nordestino, gaúcho, sulista,
cearense, APENAS o puro e verdadeiro português brasileiro"). Substitui a ideia do Celso Portiolli (dono 13:15: "só uma ideia").
- A Stella tem OLHOS, OUVIDOS (fixos, só percebem), o LIVRINHO (biblioteca) e DOIS PROFESSORES: o dono (ouvido final, aulas curtas até
  não precisar mais dele — dono 16:06) e o Claude (professor técnico; o ouvido dele também é conferido contra o dono). O que o cérebro aprende
  vai para a FICHA de cada robô (o que é dele) ou para a Stella (o que vale para todos) — nada se perde (dono 16:03).
- Biblioteca para o neutro: as Normas de pronúncia do teatro (1º Congresso Brasileiro de Língua Falada no Teatro, 1956/1958) e do canto
  (1938; Normas do PB cantado 2005–2007, "pronúncia neutra"); estudos da fala de telejornal (neutralização de sotaque regional);
  locutores da Rádio Câmara/arquivo sonoro da Câmara (CC BY — já é o espelho.json) como exemplo OUVIDO do neutro; Wikcionário/Lingua Libre
  para palavra por palavra (licença a conferir). Grafia de leitura nunca é a verdade: "istá" pode virar gaúcho — o juiz é o neutro ouvido.
- O espanhol segue o alvo aprovado: o do Paraguai (limpa-6), até o dono dizer outra coisa.

## BIBLIOTECA (06/12 16:15) — o que já está no PC (D:\Stella\ferramentas\voz\dados) e o que cada prateleira ensina
| Prateleira | Fonte (licença) | Onde | Ensina |
|---|---|---|---|
| Normas da pronúncia neutra | Herr 2007 (Per Musi) sobre as Normas 1938 / 1958 (teatro) / 2005 (canto, "neutro, equidistante dos regionais") | resumo abaixo | as REGRAS do neutro |
| Dicionário de pronúncia por região | Wikcionário via kaikki.org (CC BY-SA 4.0) — 78.943 palavras; marcas Brazil, São Paulo, Rio, Southern, Caipira, Northeast, Portugal | dados/wikcionario | o certo e o errado ESCRITOS, palavra por palavra (ex.: está = Brasil /isˈta/ · Rio /iʃˈta/ · Portugal /(i)ʃˈta/) |
| Locutor profissional | Rádio Câmara, Radioagência (CC BY) — 40 matérias de 12/2026 | dados/radio-camara | o neutro OUVIDO (separar o locutor das falas de deputados) |
| Nativos por região | Common Voice 17 (CC0) | dados/commonvoice-17 | regionais e Portugal OUVIDOS (o "não deve ser") |
| Âncoras e aulas | br1, limpa-6, julgamentos do dono | ficha do Argus | o gosto final |
Regras do neutro (Normas 2005, conferidas com 1958): S no fim da sílaba SEM chiado ([s], o "exta" é proibido) · R no fim da sílaba
levemente vibrado (tepe), sem o R carioca forte nem o caipira · T/D antes de i e do e final: tʃ/dʒ SUAVE (cidade, noite) — antes de e tônico
ou pré-tônico ficam t/d (dever) · e final → i, o final → u · L no fim da sílaba → u (mel, Brasil).
FALTA: Lingua Libre (gravações por palavra, CC BY-SA) e um OUVIDO que ouça DIREITO cada contraste (s×ʃ, tepe×h×ɻ, tʃ×t) — o atual
só ouve bem o tʃ (AUC 0,93); s×ʃ 0,64. Próximo: provar 2–3 ouvidos de sons nos nativos (carioca × paulista × Portugal × caipira) e ficar com o que ouve direito.

## OBJETIVO DE HOJE (dono 07/12 manhã): "fazer a régua estudar a voz, para nunca mais errar SOTAQUE e ENTONAÇÃO; e uma forma de fazer as
## frases eficientes, assim não precisa gerar centenas de milhares de frases repetidas". A régua é da Stella; a voz é de cada robô.
### A · A régua estuda (sotaque + entonação) — aprende com nativos, nunca com regra inventada
- SOTAQUE da frase inteira: ouvido XLS-R (medir/sotaque_frase.py). 1º exame 82,7% por frase (só 25 portugueses no Common Voice) — falta
  mais acervo de Portugal (e do rio da Prata/Espanha para o espanhol) antes de valer; só entra na régua com ≥ 99% em quem ela nunca ouviu.
- ENTONAÇÃO: o contorno da melodia (o tom ao longo da frase) aprendido de nativos lendo frases com "?", "!" e "." (as mesmas pessoas):
  pergunta sobe no fim, exclamação tem força, afirmação pousa. Exame igual: acertar o tipo em ≥ 99% de quem ela nunca ouviu. Depois,
  toda fala gerada passa pelos dois ouvidos; a que erra não sai (o gerador tenta de novo).
### B · Frases eficientes — o LIVRO DE FALAS de cada robô (na voz dele), com a lógica:
1. UMA frase = as palavras (sem pontuação, sem maiúscula); dentro dela as ENTONAÇÕES (afirma · pergunta · exclama…). "Buenos días",
   "Buenos días?" e "Buenos días!" = uma frase, três entonações. Cada entonação é gerada UMA vez (na 1ª vez que é pedida) e fica.
2. FRASES-MODELO com lugares: o que muda (números, nomes, telas) vai num LUGAR da frase ("Conferi {n} telas", "Senhor, {nome} chegou").
   A parte fixa é gerada uma vez; o lugar é gerado à parte e entra NUMA PAUSA NATURAL da frase (onde se respira), nunca no meio da
   melodia — é assim que soam bem os avisos de estação e de aeroporto. A régua confere a emenda (sem degrau de tom, volume ou ritmo);
   emenda reprovada = a frase inteira é gerada de novo. Assim "Conferi 27 telas" e "Conferi 31 telas" não são duas gerações inteiras.
3. O que ele diz sempre (bom dia, PC desligado, conferido…) a Stella grava antes, com o PC parado (como as 390 falas do site).
4. Mudou a voz do robô ou a grafia de leitura de uma palavra → só as falas com aquela palavra são refeitas.
Mora na ferramenta de voz da Stella (work/stella/ferramentas/voz), o livro de cada robô junto da voz dele.
### C · Fechar o ciclo (dono 07/12 manhã: "o cérebro da própria Stella já saber o que falar, antes mesmo de ser solicitada a frase")
5. O CÉREBRO FALA PELO LIVRO: quando a Stella pensa a resposta de um robô, ela já conhece o livro de falas dele e prefere as frases
   (e frases-modelo) que ele já tem na voz — a resposta sai na hora, sem gerar. Só escreve uma frase nova quando nenhuma serve.
6. ELA ADIANTA: com o PC parado (grátis), a Stella olha o que vem (a mesa aberta, as pendências, o que o dono costuma perguntar, os
   casos parecidos do aprendizado) e prepara antes as falas prováveis de cada robô — quando o dono pergunta, a voz já está pronta.
   Fala preparada e não usada some com o tempo (o livro não incha); a régua confere todas antes de entrarem no livro.
### D · O caminho principal: ensinar o gerador NA FONTE (dono 07/12: "Sinceramente eu concordo com o plano, porque aí fecha tudo")
7. Um treino curto do gerador de cada robô com horas de fala limpa de nativos do sotaque certo (o neutro brasileiro; o paraguaio do Argus)
   — a régua da Stella é a professora no treino e a fiscal depois. Fala em fluxo (começa a falar antes de terminar), se o gerador fizer bem na placa.
### AS 5 TRAVAS (a falha crítica do dono: "se a régua errar são horas jogadas no lixo ou aprendizado que não presta")
T1 a régua passa no exame dela PRIMEIRO (≥ 99% em nativos nunca ouvidos), aqui, sem gastar o PC — abaixo disso não se treina nada.
T2 PILOTO de 15–30 min com poucas falas; o dono ouve às cegas 5 frases antes × depois; não melhorou = para (perde-se meia hora, não horas).
T3 o treino se examina sozinho a cada etapa em nativos guardados à parte; piorou = para e fica a melhor etapa.
T4 a voz de hoje NUNCA é apagada; a nova só substitui quando ganhar no ouvido do dono, às cegas.
T5 o juiz final é o DONO, não a régua.
APROVADO pelo dono 07/12 (manhã): "Concordo, assim eu acho que vai fluir perfeitamente" — A, B, C, D e as 5 travas. Começa por T1.

## RÉGUA PARTE 4 · ESPANHOL: a pista do "sh" (07/12, dono: "é o exercício PERFEITO para a régua")
O Common Voice junta Paraguai, Argentina e Uruguai em "Rioplatense". A pista: o porteño/uruguaio diz "ll"/"y" como "sh/zh" ("posho"); o
paraguaio não (ʎ / dʒ). Ouvido de SONS: wav2vec2 xlsr-53 espeak (medir/sheismo.py), exame por pessoa (medir/sheismo_exame.py), 1568 falas.
- CONTROLE (o ouvido não inventa "sh"): Espanha 184 pessoas → 96% zero "sh"; México 180 → 98% zero. Passou.
- GABARITO escondido: Argentina/Uruguai 7 de 8 com "sh" ≥ metade dos ll/y; Paraguai 2 de 2 com zero "sh"; interior (Córdoba, Catamarca)
  quase zero (1 cordobês com "sh"). Poucos com o país escrito: vale como pista forte, não como os 99% da T1.
- A VOZ DE REFERÊNCIA paraguaia (paraguaio-b0be.wav): zero "sh", "malaya" com ʎ e "y java" com dʒ = o paraguaio de livro.
- O ARGUS (argus.wav, "¿Podés leer la frase acá frente a mí, sin esfuerzo?"): a frase NÃO tem ll/y — não dá para julgar o "sh" com ela.
  E o ouvido ouviu um "sh" falso em "mí, sin" (o s colado). Por isso: (1) só conta o "sh" onde a frase tem ll/y (alinhar som × letra);
  (2) o Argus precisa ser gerado com frases de prova cheias de ll/y ("Ya llegó la lluvia a la calle").
- MELHORIA 1 testada (dono 07/12: "testarmos a melhoria antes de prosseguir"): o "sh" só conta ONDE a frase tem ll/y (a frase vira sons
  esperados e é alinhada com o que o ouvido escreveu). Controle: Espanha 96% → 100% zero; México 98% → 99%. Gabarito igual (AR/UY 7/8, PY
  2/2 com y/lh/dj). O "sh" falso do Argus em "mí, sin" sumiu: a frase dele agora diz "0 ll/y = nada a julgar". MELHORIA 2 (o Argus com
  frases cheias de ll/y): pedida ao PC (recado 07/12), frases em argus-prova/.
- O OUVIDO DO DONO conferiu (07/12): os 6 áudios (2 com "sh", 3 sem, o Argus de hoje) — "Excelente, funcionou à perfeição". A pista do "sh" vale.

## RÉGUA PARTE 3 · ENTONAÇÃO — versão 2, mais funda (dono 07/12: "o mesmo progresso que a régua teve no sotaque") — espera o sim do dono
POR QUE O "SH" DEU CERTO (e a entonação copia cada peça): (1) uma pista FÍSICA, (2) medida NO LUGAR CERTO (alinhada à letra), (3) um
CONTROLE que prova que o ouvido não inventa, (4) um GABARITO escondido, (5) o OUVIDO DO DONO por último.
1 · A PISTA FÍSICA = a melodia (o tom em semitons de cada pessoa) + a força + o alongamento. Os tipos: afirma (pousa) · pergunta sim/não
    (sobe no fim) · pergunta com palavra (alta na palavra, desce no fim — a versão 1 errava aqui) · exclama (pico forte, desce) · continua
    (vírgula/lista: fica no ar) · chama ("Señor,").
2 · NO LUGAR CERTO: a melodia mora na ÚLTIMA SÍLABA FORTE e no que vem depois (em "Buenos DÍas" é o "dí"; em "¿Dónde está el ARgus?"
    é o "ar" + o "gus"). A sílaba forte sai da escrita (regra fixa do espanhol e do português: acento gráfico, senão a penúltima/última),
    e o MESMO ouvido de sons dá a hora de cada som (alinhamento) — então se mede do "dí" até o fim, não "o último meio segundo". Na pergunta
    com palavra, mede-se também a palavra ("dónde") — onde deve estar o alto.
3 · O CONTROLE do medidor: dois medidores de tom diferentes (praat e um segundo) têm de concordar fala a fala; onde discordam (oitava
    pulada, voz rouca) a fala sai do exame. E o controle do tipo: as AFIRMAÇÕES das mesmas pessoas (a régua não pode ver "pergunta" nelas).
4 · O GABARITO escondido: a pontuação NÃO basta (no Common Voice muita gente lê "!" como "."). Dois gabaritos: (a) o par das MESMAS
    PESSOAS — a sua pergunta contra a sua afirmação (o que muda é só a melodia; a voz é a mesma); (b) LEITORES QUE ATUAM: audiolivros de
    domínio público lidos por gente que interpreta os diálogos (procurar acervo com pontuação e licença livre; só para estudo).
5 · O OUVIDO DO SENHOR, às cegas: 10–20 falas sem o texto; o senhor diz "pergunta · afirma · exclama". A régua tem de concordar com o
    senhor tanto quanto o senhor concorda com a pontuação — aí ela ouve como gente. Onde a régua não tem certeza: "dúvida", nunca chute.
6 · VIVA OU MORTA (o "entonação viva" da qualidade): além do TIPO, a régua mede se a melodia tem o tamanho de gente (a faixa dos nativos):
    o gerador costuma falar a pergunta certa mas chapada. Chapada = reprovada, mesmo com o tipo certo.
7 · A PROVA DO ARGUS É O PAR PERFEITO: "Buenos días." · "¿Buenos días?" · "¡Buenos días!" — as mesmas palavras, a mesma voz: a régua
    compara as três ENTRE SI (a pergunta tem de subir mais que a afirmação no "dí…as", a exclamação ter mais força) — não depende de
    número absoluto. + "¿Dónde está el Argus?" (a pergunta que desce). Pedido ao PC.
8 · A EMENDA (frases-modelo, B2): no ponto onde o lugar entra ("Conferi {27} telas"), o tom e a força não podem dar degrau — a mesma
    medida, no ponto da emenda.
9 · O SOTAQUE DA MELODIA (depois): paraguaio × porteño também diferem na melodia; a mesma régua, com o gabarito do "sh".
O ACERVO (contado): pt 98 sim/não · 63 com palavra · 102 "!" (84 pessoas); es 302 · 69 · 409 (252 pessoas). O português é pouco:
baixar do Common Voice só as perguntas e exclamações (e as afirmações das mesmas pessoas).
ORDEM: 3 (o medidor) → 2 (o lugar) → 4a sim/não × afirma → pergunta com palavra → 6 viva/morta → 5 o senhor → exclamação → 7 o Argus.
PASSO 1 feito (07/12, dono: "ir aos poucos"; medir/entonacao_passo1.py, 10 pessoas × pergunta sim/não + afirmação): o MEDIDOR presta —
praat × pyin concordam em 95% dos pedaços; 1 fala reprovada no controle (era inglês, "Do You Puffy?"), 1 com oitava pulando (16%).
Olhada crua (sem o lugar certo): a pergunta sobe mais que a afirmação da mesma pessoa em 9 de 10 (mediana +7 semitons). Lições para o
passo 2: (a) "pergunta" só se a frase COMEÇA com ¿ (títulos entre aspas "¿Sabes?" no meio da frase não são pergunta); (b) a falha é uma
afirmação que "sobe" 25 semitons no fim — provável ruído/voz rouca no fim, o lugar certo (sílaba forte) deve resolver; o dono ouve.
- O OUVIDO DO DONO no áudio 3 ("Tome el gatillo un poco fuerte."): "não sobe". CAUSA achada: os dois medidores pegaram 400 Hz num
  estalo do "te" de uma voz de 105 Hz. CONSERTO (lógica, um lugar só: limpa()): só vale o tom que voz humana pode ter — pedaço com voz
  ≥ 40 ms e dentro de uma oitava da nota do meio da própria fala. Nas mesmas 10 pessoas: 10 de 10. Em 10 pessoas NOVAS (semente 11):
  7 de 10 — a olhada crua (último 30% × meio) não basta: o passo 2 (medir na sílaba forte) é necessário. Entraram também "perguntas"
  que não são (inglês "Am I Right?", duas perguntas numa fala, "Pero… ¿…?"): a escolha das falas também é do passo 2.
PASSO 2 (07/12, medir/entonacao_passo2.py + entonacao.py: a sílaba forte pela regra fixa, a hora dela pelo mesmo ouvido de sons do "sh"):
- 1ª tentativa ("o fim" = o último pedaço com voz): PIOROU (3 de 8 nas duas sementes). Causa vista: em "¿no se encuentra bien?" o tom sobe
  118 → 158 Hz no "bien" e cai a 87 Hz no "n" final (voz rouca no fim) — o último pedaço escondia a subida.
- 2ª: a subida = o ponto mais alto depois da sílaba forte − o tom dela. O PAR (pergunta sobe mais que a afirmação da mesma pessoa): 6 de 8
  e 7 de 8 (13 de 16 = 81%). Cada uma por si (pergunta > 2 semitons ≥ afirmação): 5/8 e 4/8 — ainda longe. 3 falas sem a sílaba forte
  achada (o alinhamento). Ainda não é o "perfeito" do "sh": o senhor ouve as 2 perguntas que "não sobem" e as 2 afirmações que "sobem"
  — se quem leu leu assim, o erro é do gabarito; se não, é do medidor.
- Obs.: a escolha nova das falas trocou algumas pessoas (não são exatamente as 20 do passo 1).
