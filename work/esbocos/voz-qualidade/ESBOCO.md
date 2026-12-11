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

## RÉGUA PARTE 3 · ENTONAÇÃO — versão 3: A ESCOLA (dono 07/12: "a régua aprende, que nem a minha lógica da escola" — a mesma que deu
## MUITO certo no sotaque). Substitui a v2 (regras "pergunta sobe"): o dono ouviu perguntas que DESCEM (áudios 1 e 2) — a regra erra.
1 · OS LIVROS = exemplos de nativos (Common Voice es + pt; no português baixar mais perguntas e exclamações). Ninguém escreve regra.
2 · OS SENTIDOS = o que ela percebe (já feitos e conferidos pelo ouvido do dono): o tom limpo em semitons da pessoa (o estalo e o pingo
    reprovados), a força, o ritmo, a sílaba forte e o fim da fala; + a "impressão" da frase inteira (o mesmo ouvido que aprendeu o sotaque).
3 · AS SÉRIES, do simples ao completo — só passa de série com a prova: 1ª pergunta sim/não × afirmação · 2ª exclamação · 3ª pergunta com
    palavra ("¿Dónde…?") · 4ª o "fica no ar" (vírgula, lista) · 5ª o sotaque da melodia (paraguaio × porteño, com o gabarito do "sh").
4 · A PROVA de cada série = nativos que ela nunca ouviu; responde só com certeza (≥ 99%), no resto "dúvida" — como no sotaque (69% das
    falas respondidas com 99,4%). Ao passar de série, as provas das séries anteriores rodam de novo: ela não esquece.
5 · O PROFESSOR (o dono) ouve só os ERROS e as DÚVIDAS, poucos por vez. A correção dele vira o gabarito (quando a pontuação mente — uma
    pergunta lida como afirmação) e fica guardada para sempre no caderno da Stella; os erros do medidor viram conserto (como o 3 e o 4).
6 · O QUE ELA APRENDE é da STELLA (vale para os 6 robôs); a voz é de cada robô.
7 · A FORMATURA = ensinar o Argus: as frases de prova do PC ("Buenos días" × 3 e as do "sh") têm de soar como as dos nativos que ela
    estudou; a que não soa, o gerador refaz.
Feito antes da escola (vira os sentidos, item 2):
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

## A ESCOLA DA VOZ — APROVADA pelo dono 07/12 ("Aprovado, continue") — substitui a divisão em "partes 1–4" da régua
A régua da Stella é UMA escola; cada problema da voz é uma MATÉRIA, e toda matéria usa a MESMA metodologia que acertou o sotaque
(dono: "é só aplicar a mesma metodologia para essas matérias"): (1) estudar nativos, sem regra · (2) uma pista física medida no lugar
certo · (3) um controle que prova que o ouvido não inventa · (4) prova em quem ela nunca ouviu, gabarito escondido, "dúvida" sem certeza
· (5) o ouvido do dono por último — o erro vira a causa e o conserto; a correção dele vira gabarito para sempre. Só entra em uso a
matéria que passou na prova; daí ela ensina o gerador (refaz · grafia de leitura · treino curto, plano D). O que ela aprende é da Stella
(os 6 robôs); a voz é de cada robô. Mora onde já existe (ferramentas/voz/regua), nada de nome novo.
AS MATÉRIAS e a ORDEM aprovada (com as peças que JÁ existem — nada se refaz em dobro):
 1 IDENTIDADE (nova): o Argus soa sempre o Argus, cada robô a sua voz — o timbre de cada fala × a voz aprovada (casa.robo_voz).
 1 SOM LIMPO e SOAR HUMANO: sem metal, chiado, estalo, corte, respiro falso; melodia viva. Peças: natural.py (UTMOS), o porteiro NISQA,
   medidas.py (o robótico), ouvido.py (aprende do banco de erros).
 2 PRONÚNCIA de cada palavra: sons difíceis → palavras da loja → frases; o som esperado × o ouvido, letra por letra (o alinhamento do
   "sh", sheismo_exame.alinha). Peças: sons.py, os dicionários, as grafias de leitura. Erros do dono 06/12: "está"→"exta", "já sei a causa".
 3 ENTONAÇÃO: as séries (sim/não × afirma → exclama → pergunta com palavra → "fica no ar" → melodia PY × porteño); a pergunta pode subir
   ou DESCER (o dono ouviu). Peças: medir/entonacao.py (tom limpo, sílaba forte, fim da fala) — e regua_forte.py tem OUTRA sílaba
   forte (Whisper + Kokoro): ao montar a matéria, fica UMA só (regra 12c).
 3 RITMO e PAUSAS: respirar na vírgula/ponto, velocidade e alongamento na faixa dos nativos, a emenda das frases-modelo sem degrau.
   Peça: ritmo.py.
 4 SOTAQUE regional do Brasil (neutro × carioca/caipira/nordestino) pelas pistas do mesmo tipo do "sh": o "s" chiado no fim da sílaba,
   o "r" caipira, o "ti/di" sem o "tchi/dji", as vogais. O sotaque frase inteira (BR × PT) e o do Argus (PY × rio da Prata) já passaram.
MATÉRIA IDENTIDADE · PASSO 1 (07/12, medir/identidade_passo1.py, 80 nativos es+pt × 4 falas, ECAPA VoxCeleb): o ouvido de timbre
separa — a mesma pessoa se parece 0,62 (mediana), pessoas diferentes 0,08. Na prova (metade nunca vista): "é a mesma" nunca errou
(85% respondidas, 15% dúvida); o cruzamento dá 4,2% de erro dos dois lados. A maior parte do erro vem do GABARITO: contas do Common
Voice com MAIS DE UMA VOZ (pt 39ab5350: as falas 1 e 4 se parecem 0,69, as 2 e 3 0,72, e entre elas ~0) — como o "Rioplatense" que
juntava 3 países. O ouvido do dono decide se são 2 pessoas; se forem, essas contas saem do gabarito e a prova roda de novo.
- O OUVIDO DO DONO (07/12): "são duas pessoas" (pt 39ab5350). Virou regra (duas_vozes: as 4 falas se dividem em 2 + 2 parecidas por
  dentro ≥ 0,5 e diferentes entre si ≤ 0,2) e saiu do gabarito. Prova de novo: pessoas diferentes 80,6% respondidas com 0 erro;
  a mesma pessoa 66,7% respondidas, 0,8% erro (2 pares); cruzamento 4,2% → 3,0–3,3%. Sobram 3 contas que não se parecem consigo
  mesmas sem dar 2 + 2 (es 5379aa78, pt 5319e4ca, pt 7b6a772c): microfone/ruído diferente ou 3 vozes — o ouvido do dono decide.
- O OUVIDO DO DONO conferiu também QUAIS: "1 e 4 são uma pessoa, 2 e 3 são a outra" — exatamente o que o ouvido de timbre disse antes (0,69 e 0,72). A pista da identidade vale.
MATÉRIA SOM LIMPO · PASSO 1 (07/12, medir/limpo_passo1.py): 5 estragos feitos à mão (o gabarito: sabemos o que estragamos) em falas de
nativos; o corte de cada pista = o pior nativo "limpo" da metade A; prova na metade B (nunca vista), sem comparar com a original (na voz
gerada não existe original). CORTE (buraco de silêncio digital) 30/30 · ESTOURO 29/30 · nenhum dos dois acusou fala limpa. RUÍDO 12/30
e ESTALO 12/30: os LIVROS estão sujos — o Common Voice é gravado em casa (o pior nativo tem 13 dB de chiado e cliques de verdade), então
o corte fica frouxo. METAL 3/30: a pista (harmônicos, HNR) é fraca. Lições: (1) para esta matéria os livros têm de ser gravações LIMPAS
(as âncoras do dono br1/limpa-6, o espelho da Rádio Câmara — no PC); (2) o metal se aprende de EXEMPLOS (a voz × a mesma voz refeita sem
fase), como o sotaque, e não de uma conta pensada; o "soar humano" (UTMOS, natural.py) roda no PC (aqui o download é bloqueado).
- O METAL APRENDIDO (medir/limpo_metal.py, como o sotaque: XLS-R + separador, 80 pessoas nos livros, 40 OUTRAS na prova): 70 de 80
  certas, 0 erro, 10 dúvida (a conta pensada pegava 3 de 30). Controle: o RUÍDO foi chamado de metal 10 de 40 (estalo 0, corte 0,
  estouro 1) — ela aprendeu "sujo", não "metal". Conserto da escola: mostrar nos livros também o que NÃO é metal (--com-outros).
- COM O QUE NÃO É METAL nos livros (--com-outros): prova 71 de 80 certas, 0 erro, 9 dúvida; CONTROLE: ruído, estalo, corte e estouro
  chamados de metal 0 de 40 cada (era o ruído 10 de 40). O metal vale. Falta: chiado e estalo com LIVROS LIMPOS e o "soar humano"
  (UTMOS) — os dois no PC.

## O ARGUS NA ESCOLA (07/12, medir/argus_prova.py; as 15 falas que o PC gerou em argus-prova/ + 30 livros limpos em limpos/)
- SOTAQUE: 22 de 22 ll/y sem "sh" (y/lh/dj) — o paraguaio dele está certo no "ll/y".
- SOM LIMPO: as 15 limpas (sem corte, estouro, chiado, estalo; metal 0,00 em todas); UTMOS do PC 4,03–4,42.
- IDENTIDADE: 11 de 15 "é ele" (0,65–0,86 com a voz aprovada); 4 em DÚVIDA (frases 1, 1b, 4, 5: 0,43–0,49) — e nessas ele se parece
  IGUAL com a voz paraguaia de referência (0,44–0,49), enquanto nas "é ele" se parece mais com ele que com ela. Pista (não prova) de
  que nessas tomadas a voz escorregou. Tomadas entre si 0,60–0,69. O ouvido do dono decide (1 × 2).
- ENTONAÇÃO (o par): "¿Buenos días?" tomada 10 sobe +10,3 st (pergunta); tomada 10b +0,4 (chapada ou pergunta que desce?);
  "Buenos días." +0,9; "¡Buenos días!" sem mais força que a afirmação (−19,7 × −20,5 dB) e mais grave (91 × 110 Hz); 9b sem medida.
  "¿Dónde está el Argus?" +0,6 (a pergunta com palavra pode descer). O ouvido do dono decide 10 × 10b e a exclamação.
- O OUVIDO DO DONO no Argus (07/12): C "Buenos días." → "buenos díaX (leve, mas fala)" · D "¿Buenos días?" (a que subia +10 st)
  "quase perfeito, mas ainda soa como AFIRMAÇÃO" · E soa como afirmação · F "não soa como exclamação". B (identidade) — pendente.
  LIÇÕES: (1) o ouvido de sons escreveu "s" em C: ele é grosso demais para o "s" que puxa para "x" — a pista tem de ser FÍSICA no lugar
  certo: o "brilho" do chiado de cada "s" alinhado (o "s" ~ 7 kHz, o "x/ʃ" ~ 4 kHz; medidas.py já tem sopro_centro_hz), com o controle
  dos nativos de espanhol. Ele achou OUTRO vazamento do português: "buenʊs" (o "o" fechado em "u", que o espanhol nunca faz) em 9 e
  10b. (2) A ENTONAÇÃO ainda não passou na prova da escola — usei antes da hora: subir +10 st NÃO bastou para soar pergunta. Ela tem de
  aprender das perguntas dos NATIVOS (a escola, série 1) e não de "subiu quanto". (3) O conserto no gerador já tem peça: geracao/prosodia.py
  (copia a melodia de uma referência) — o Argus pode copiar a melodia de uma pergunta/exclamação de nativo.
- O OUVIDO DO DONO no B (identidade, frase 1, 0,43 com a voz aprovada): "Ainda é o Argus, e inclusive eu AMEI, porque a voz do ser humano
  tem leves mudanças dependendo do tom e da forma de falar"; e (dono): "não é bem um erro, ela ACERTOU que ela soa diferente dos demais,
  mas ainda soa como o Argus". LIÇÃO: a régua ouviu certo (a diferença existe); faltava saber o que a diferença QUER DIZER — a variação
  natural é QUALIDADE, não outra pessoa. A régua comparava com UMA
  gravação só (argus.wav); o certo é comparar com a FAMÍLIA de falas aprovadas do robô (agora as 15 do PC, todas "é ele" pelo dono) —
  o tamanho da variação dele vem delas, e a dúvida só fica para o que sai dessa família. A B entra na família como resposta do professor.
MATÉRIA PRONÚNCIA · PASSO 1 (07/12, medir/pronuncia.py + pronuncia_passo1.py): o "brilho" do "s" no fim da sílaba (o centro do chiado,
no pedaço alinhado). No Argus "Buenos días.": 5,1 kHz no "buenos" e 4,3 kHz no "días" — o "días" é o mais baixo (o "díaX" do dono).
Nos nativos NÃO separou: chiadores (carioca/Portugal) mediana ~4,5 kHz × paulistas/espanhol ~5,3 kHz, mas misturados (prova 6 certas,
3 ERROS, 37 dúvida; medir a 16 kHz — cortado em 8 kHz — era pior ainda e foi trocado pela taxa original). CAUSA: o gabarito é fraco —
"sou carioca" não quer dizer que TODO "s" dele chia — e um número só (o centro) é pouco. PRÓXIMO (a escola): aprender o "s" × "x/ʃ"
onde o som é CERTO para qualquer pessoa — "ch"/"x" do português ("chuva", "xícara": sempre ʃ) × o "s" do começo ("sapo": sempre s) —
o espectro inteiro do pedaço, como o metal; depois ver para que lado cai o "s" do fim de sílaba (controle: o carioca cai mais para ʃ que o
paulista) e o do Argus.
ENTONAÇÃO NA ESCOLA · 1ª prova (07/12, medir/entonacao_escola.py; livros: 7.037 falas de 1.632 pessoas em português, baixa_cv22.py
--entonacao): a régua ouviu só a MELODIA (tom em semitons, força, duração — sem regra) e aprendeu. Prova em pessoas nunca ouvidas:
58% no geral (o acaso é 33%); com certeza ≥ 0,8 responde 12% e acerta 85% (afirma 89%, pergunta 90%, exclamação só 11%). FRACO.
Pergunta: é a régua que ouve mal ou as pessoas do acervo LEEM sem fazer a melodia (o que o dono já ouviu nos áudios 1–4)? O teto humano
decide: 10 falas às cegas (5 perguntas + 5 afirmações) para o ouvido do dono — se ele também não distingue, o livro é que é fraco
(e o remédio é o "leitor que atua"); se ele distingue e a régua não, a régua precisa ouvir mais (a impressão inteira, não só o tom).
## MATÉRIA 7 · PERSONALIDADE — o JEITO DE FALAR (dono 07/12: "a forma que a pessoa fala reflete a personalidade dela, isso vai servir
## para quando gerarmos os outros 5 robôs"; "Sim" = entra como matéria 7). A ficha de personalidade de cada robô (a do Argus já existe,
## pede_stella) passa a valer também para COMO ele soa: velocidade, energia, tamanho da melodia, pausas, calor/firmeza — aprendidos de
## exemplos (pessoas reais com jeitos diferentes; acervos de fala com emoção/estilo), nunca regra minha. O DONO escolhe pelo ouvido o jeito
## de cada robô entre candidatas; as escolhidas viram a FAMÍLIA dele (como a identidade); toda fala tem de caber no jeito dele ("não é
## assim, é assim", com o exemplo). Objetivo do dono: com a régua completa, escolher a voz de cada robô e ele já nasce com a voz pronta.

## A STELLA PEDE CERTO — eficiência da geração (dono 07/12: "a Stella aprender a solicitar corretamente a voz, para não ficar refazendo
## toda hora"; "certifique que não sejam duplicadas… acrescentar coisas novas e melhorar o que já existe"). CONFERIDO contra o que existe:
| ideia | o que JÁ existe | o que muda |
| caderno de receitas (o que fez a régua aprovar: grafia, pontuação, melodia de referência, ajustes do gerador) | verdade/grafias_<gerador>.json (só a GRAFIA de cada palavra, por gerador) | MELHORA: o mesmo arquivo passa a guardar a receita inteira do pedido, por tipo de frase (pergunta curta, exclamação, número…) — nada de arquivo novo |
| pedir certo da 1ª vez | escolha.py gera SEMPRE várias versões (4 velocidades × 2 finais = 8) e fica a melhor | MELHORA: começa pela receita que já deu certo; só gera as outras se a régua reprovar — 1 tomada em vez de 8 quando a receita existe |
| receita que reprovou não se repete | o caderno da Stella guarda cada "bom/ruim" do dono como lição | MELHORA: o caderno passa a guardar também o "ruim" da RÉGUA (a receita que falhou), não só o do dono |
| placar de eficiência (tomadas por fala, por robô) | o placar do aprende.py (quantas palavras cada gerador domina) | MELHORA: o mesmo placar ganha "tomadas por fala"; se não cair com o tempo, vira assunto de estudo da Stella (o estudo sozinha) |
| não gerar de novo o que já foi falado | o livro de falas (B, aprovado) — que já substituiu o "banco de falas" de 28/11 | nada novo: é o B |
| dúvida da régua vira pergunta ao dono | o caderno da Stella + as pendências do bom dia | NOVO só o caminho (a dúvida entra nas pendências, poucas por vez); a resposta vai para o mesmo caderno |
| identidade pela família de falas aprovadas | regua/confere.py "semelhança com a voz aprovada" (com 1 áudio) e a ficha_voz.json de cada robô | MELHORA: a semelhança passa a ser com a família aprovada pelo dono |
| matéria 7, o jeito de falar | ficha_voz.json: tom médio, faixa de velocidade, energia ESCRITOS À MÃO ("Argus grave e calmo; Lulinet e Laulinet mais leves e rápidas") | MELHORA: os números saem da família que o dono escolheu de ouvido (aprendidos), não escritos à mão |
ENTONAÇÃO NA ESCOLA · espanhol (07/12; 9.362 falas de 2.082 pessoas): prova em pessoas nunca ouvidas 67% (acaso 33%); com certeza
≥ 0,8 responde 20% e acerta 88% (afirma 92%, pergunta 90%, exclamação 37%). No ARGUS, às cegas (sem saber o que o dono ouviu): só a D
("¿Buenos días?" 10) com certeza — "pergunta 0,98" (o dono: "quase perfeito, mas ainda soa como afirmação"); E, F, C, a 12 e a 8:
todas em dúvida (≤ 0,58), e as frases curtas puxam para "exclamação" — CAUSA provável: nos livros as "!" são frases CURTAS ("¡Hola!"),
então ela aprendeu "curta = exclamação" (o tamanho, não a melodia). Ainda NÃO passou. Remédios (escola): comparar com livros do mesmo
tamanho (frases curtas com frases curtas) e livros de LEITORES QUE ATUAM; e o teste às cegas do dono (10 falas) diz se o livro é fraco.
PRONÚNCIA POR PALAVRA · 1º EXAME (07/12, medir/palavras_nativos.py + palavras_exame.py; 48 palavras com turma de 5–20 nativos de
espanhol, a impressão XLS-R da palavra; "cabe" = tão perto da turma quanto os nativos entre si). CONTROLE 1 (nativo tirado da turma):
802 cabem, 93 dúvida, 0 "não cabe". CONTROLE 2 (nativos de PORTUGUÊS dizendo lado/frente/dias/sem): quase todos "CABEM" — REPROVADO:
o "cabe" é frouxo (a impressão guarda mais a VOZ e o microfone da pessoa que a pronúncia). A pergunta de duas turmas ("soa mais à
turma do espanhol ou à do português?") acerta mais (sem: 13 de 20 → português; dias: 4 de 7), mas não basta. O ARGUS às cegas: tudo
"cabe" (frouxo); na pergunta das duas turmas, o "días" da C (9) saiu "mais perto do PORTUGUÊS" — o que o dono ouviu ("díaX") — e
também 10b e 11; 9b e 10 "espanhol". Pista, não prova (o controle 2 não passou). PRÓXIMO (a escola, sem regra): (1) o ouvido certo
para pronúncia — a camada de dentro do OUVIDO DE SONS (treinado para dizer o SOM, não quem fala), no lugar do ouvido do sotaque;
(2) turmas maiores (centenas de nativos por palavra) e mais palavras escritas igual nas duas línguas para o controle.
ENTONAÇÃO PELA CARTILHA (07/12 noite, medir/cartilha_escola.py; a cartilha do PC cortada em 102 frases do professor):
- DIAGNÓSTICO: o ouvido do Common Voice ouvindo o PROFESSOR acertou 28 de 102 (abaixo do acaso; chamava toda frase curta de "exclamação")
  — o dono estava certo: o livro era o problema.
- O professor LIMPOU o Common Voice (ficaram 3.312 de 9.362) e a régua estudou o livro limpo. PROVA nas aulas nunca ouvidas
  ("¿Eres Javier?"/"Eres Javier.", Clark, Angelines, "Hace calor" × 3): 3 de 9 — e errando COM CERTEZA. REPROVADO.
- CAUSA (a metodologia do "sh", passo 2 esquecido): a melodia foi dada ESTICADA na frase inteira, e não NO LUGAR CERTO (a última sílaba
  forte até o fim, onde a pergunta e a afirmação se separam — o par "¿Eres Javier?"/"Eres Javier." só difere ali). E 93 frases do
  professor (muitas de diálogo, várias vozes) é pouco para aprender sozinho.
- PRÓXIMO: o mesmo estudo com a melodia NO LUGAR CERTO (da sílaba forte ao fim, medida em relação ao tom da própria sílaba forte, com a
  hora que o ouvido de sons dá) e o PAR da mesma pessoa (a cartilha tem a mesma frase dita de 2–3 jeitos): comparar as versões entre si.
ENTONAÇÃO NO LUGAR CERTO (07/12 noite, medir/entonacao_lugar.py; a melodia da última sílaba forte ao fim; 989 falas do CV + a cartilha):
PROVA 3 de 7 (2 aulas ficaram sem a sílaba forte achada) — de novo errando COM CERTEZA ("Hace calor." → pergunta 0,99; "¡Hace calor!" →
pergunta 0,99). O livro limpo ficou com só 41 perguntas. REPROVADO de novo. O que as duas tentativas mostram: (1) o professor da
cartilha é POUCO (80 frases de diálogo, só 4 conjuntos da MESMA frase dita de jeitos diferentes) e o Common Voice limpo por um
professor fraco continua fraco; (2) o que funcionou até hoje foi COMPARAR versões da mesma frase da mesma pessoa (13 de 16 pares no
passo 2; o "Buenos días" × 3 do dono). Caminhos (para o dono escolher): mais aulas de professor (o PC procura outros cursos abertos com
áudio); o DONO como professor (bilíngue, do Paraguai: a mesma frase dita de 3 jeitos — o sotaque certo do Argus); e a régua comparando
as versões da mesma frase com as do professor ("o professor diz assim, você disse assim").

## ENTONAÇÃO · O EXERCÍCIO (dono 07/12 noite: "você ensinou a ela o que é uma pergunta?" — a raiz: ela aprendeu o SOM sem o SENTIDO;
## "não precisamos trocar o material, podemos ser criativos e reutilizar o próprio material"; o formato: "é exatamente o que eu imaginei")
O material precisa das 4 coisas — INTENÇÃO (por que a pessoa fala assim) · CONTEXTO (a pergunta seguida da resposta) · CONTRASTE (a mesma
frase com intenções diferentes) · EXPLICAÇÃO (o que muda e por quê) — e o material de hoje JÁ as tem, se reaproveitado:
- contraste: a pergunta de cada pessoa × a afirmação DELA MESMA (o Common Voice baixado tem as duas por pessoa);
- os bons professores saem do próprio livro: fica quem faz a pergunta soar diferente da própria afirmação; quem lê tudo igual sai;
- contexto: nos diálogos da cartilha a RESPOSTA prova a pergunta ("¿qué tal?" → "Muy bien");
- intenção: o TEXTO diz (palavra de pergunta, "¿", "¿no?"); a Stella lê o sentido e a régua confere se a voz entregou.
O FORMATO de cada exercício (aprovado): 1 o sentido antes do som (o que a pessoa quer) · 2 o contraste (o que mudou e ONDE — da sílaba
forte ao fim) · 3 o contexto (a resposta prova a pergunta) · 4 a regra com as palavras dela ("nesta voz, quando a pessoa quer saber, a
melodia faz ___ a partir da sílaba forte") · o gabarito: o texto, a resposta do diálogo e o ouvido do dono.
CUIDADO (dono): no diálogo C (cartilha 8) a professora fala INGLÊS por um momento — as aulas têm instruções em inglês no áudio. Antes de
qualquer exercício, cada pedaço passa pelo ouvido de LÍNGUA (o VoxLingua que a régua já tem): o que não é espanhol sai.
O EXERCÍCIO EM POUCAS FRASES (07/12 noite, medir/exercicio_entonacao.py; a didática do dono: o sentido pelo texto do PROFESSOR, o
contraste da MESMA frase no lugar certo, a regra com as palavras dela; o número da aula — "uno", "dos" — tirado do começo de cada áudio):
- A REGRA que ela tirou das aulas: "quando a pessoa quer saber, a melodia, da sílaba forte até o fim, fica −0,6 semitons em relação à
  afirmação no começo, +4,7 no meio e +15,7 no fim" (sobe no fim).
- A PROVA (tira um par, aprende com os outros): 5 de 5 — mas são só 2 pares independentes (Angelines e Hace calor); em Javier e Clark a
  afirmação ficou sem a sílaba forte achada (o alinhamento — a consertar).
- O ARGUS às cegas (1 = tão clara quanto a pergunta do professor): D "¿Buenos días?" (10) 1,22 · E (10b) −0,04 · F (11) 0,22.
  O dono tinha dito: E "soa como afirmação" — a régua CONCORDA (−0,04). D "quase perfeito, mas ainda soa como afirmação" — a régua diz
  pergunta clara (1,22, sobe até mais que o professor): DISCORDAM — o dono decide.
DICA DE OURO DO DONO (07/12 noite): "às vezes não é a frase inteira que mantém a mesma entonação" — "¡Hace calor! ¿No?" · "Hace calor,
¿no?" · "¿Hace calor? ¿No?": a frase tem PEDAÇOS de entonação (cada um com a sua melodia, na SUA sílaba forte). Mudanças:
1. A régua corta a frase nos pedaços (a pontuação de dentro: , ¿? ¡! e as pausas de respiro, com a hora que o ouvido de sons dá) e
   julga CADA pedaço no seu lugar certo — não a frase inteira por um sinal só.
2. O gabarito é POR PEDAÇO (o Common Voice e a cartilha etiquetavam a frase inteira pelo último sinal — errado quando mistura).
3. Um tipo novo: a PERGUNTA DE CONFIRMAÇÃO ("¿no?", "¿verdad?", "né?"): quem fala já sabe e pede um "sim" — melodia própria.
4. O livro de falas (B) e as receitas (a Stella pede certo) guardam a entonação POR PEDAÇO; a emenda das frases-modelo também.
5. Os três exemplos do dono viram aula de contraste (o mesmo "Hace calor" em três combinações).
- PASSO 1 feito: o corte das aulas Javier/Clark — DUAS causas no alinhamento (um lugar só): o ouvido escreve a vogal LONGA ("eː", "ɑː")
  e ela contava como outra vogal (sheismo_exame._custo: a vogal longa é a mesma vogal); e o núcleo "ie" de "Javier" virou um "eː" só
  (entonacao.nucleo: vale a 1ª vogal do núcleo INTEIRO que o ouvido achou). Clark voltou; a prova foi a 6 de 6 (3 frases independentes);
  a regra: −0,3 · +8,9 · +16,4 semitons; o Argus: D 1,16 · E −0,03 · F 0,21. O controle do "sh" não mudou (100% / 99%). Javier "." ainda falta.
- PASSO 2 (os bons professores do próprio livro): 42 pessoas do Common Voice com pergunta sim/não E afirmação; a pergunta delas × a
  própria afirmação, pela régua do professor (1 = tão clara quanto ele): 17 ≥ 0,5 (bons professores) · 17 entre 0 e 0,5 · 8 ≤ 0 (leram
  a pergunta como afirmação). O ouvido do dono confere 4 às cegas (as 2 melhores e as 2 piores; chave em /tmp/cv22/professores_cego.json).
- O OUVIDO DO DONO nos 4 professores (07/12 noite): "as que eu desconfiei, acertou" — a régua do professor separou os bons professores (2 e 4) dos que leram chapado (1 e 3) como o dono ouviu. A escolha dos bons professores pelo próprio livro VALE. (A 3 tem pedaços — ", ¿vale?" — a medir por pedaço.)
O EXERCÍCIO DO ÚLTIMO PEDAÇO (07/12 noite, medir/exercicio_pedaco.py; o dono: "na 1 ela afirma do início e só em PARTIDO vem a pergunta;
na 3, só no ¿VALE?"): dentro da mesma fala, a última palavra × as outras (tom, subida dentro da palavra, ponto alto, alongamento),
a regra tirada do professor (a subida DENTRO da última palavra: +10,5 st).
- Professor (tirando um par): 9 de 10 (errou "¿Eres Javier?").
- As 4 pessoas: as perguntas da 1 e da 3 agora dão "pergunta no fim" — ONDE o dono ouviu (antes: "chapadas"); a 2 também. MAS as
  AFIRMAÇÕES da 1, 2 e 3 também deram "pergunta no fim" (alarme falso em 3 de 4) e a 4 ("¿vivirías?", uma palavra só) não tem com o
  que comparar. Ainda NÃO passou: ela acha a pergunta onde ela está, mas também acha onde não está.
- O Argus: D 2,21 · E 0,78 · F 0,63 · C 0,42 — o E (que o dono ouviu como afirmação) passou do meio: mais um alarme falso.
ELA ESTUDA O GABARITO (07/12 noite; o gabarito é DADO e se ajusta: work/esbocos/voz-qualidade/gabarito_entonacao.json — por pedaço;
medir/estuda_gabarito.py). Pequeno, como o dono pediu: 24 frases, 28 pedaços (o professor, as 4 pessoas, as 4 falas que o dono julgou,
o E do Argus). PROVA (cada frase tirada do estudo): 23 de 28 (82%). Acertou o que antes errava: "vosotros no hubierais" = afirma e
"partido" = pergunta (o pedaço, como o dono ouviu); as afirmações das pessoas sem alarme falso (só 1). Errou: "¿Eres Javier?", 1 afirmação
("Participa con relatos…"), as 2 perguntas que DESCEM (só 2 no gabarito: tirando uma, sobra 1 para aprender) e o E do Argus. Sem
medida: "Eres Javier." e "vale". O ARGUS às cegas: C afirma 0,72 · D pergunta 0,82 · F afirma 0,50 / pergunta 0,41 (não exclamação, como
o dono ouviu) · "¿Dónde está el Argus?" afirma 0,67. PRÓXIMO (dono: "depois aumenta"): mais pedaços no gabarito — perguntas que
descem, bons professores do livro (os 17), afirmações que sobem antes de vírgula — e ela estuda de novo.
A PROVA DIFÍCIL (dono 07/12 noite: "dificultar: a MESMA frase com entonações diferentes"; medir/prova_dificil.py):
- O TRIO "Hace calor" (. ? !, a mesma frase, a mesma voz; ela estudou o gabarito SEM ele): acertou as 3 versões em 8 de 8 trios.
- O EXERCÍCIO DO JORGE (10 frases que ela nunca estudou; licença sem obra derivada = só prova; o número da frase é dito em INGLÊS no
  áudio e ficou fora): 7 de 10 — todas as perguntas e afirmações certas; as 3 EXCLAMAÇÕES ("¡Qué mala cara tienes!", "¡Es una pena!",
  "¡Tienes unas notas buenísimas!") ela chamou de afirmação. A exclamação é o ponto fraco: no gabarito só há o "¡Hace calor!" e as
  despedidas da cartilha 3 ("¡Hasta luego!") — outro tipo de exclamação. Falta: exclamações de ênfase/emoção (pedido ao PC: cartilha 2;
  e os bons professores do livro para "!").
- Obs.: a prova pequena caiu para 20 de 36 porque tirar a cartilha 3 inteira (um diálogo = uma "frase") tira 8 das 10 exclamações do
  estudo — a prova por frase não serve para um diálogo: tirar por PEDAÇO nesses casos.
MAIS PROFESSORES (07/12 noite, medir/bons_professores.py --grava; a régua do professor que o dono validou): pergunta — 17 das 42 pessoas
≥ 0,5 (8 leram chapado); exclamação — só 4 das 47 ≥ 0,5 (19 leram chapado: no livro quase ninguém exclama de verdade). Entraram 20
pedaços (os melhores, cada um com a própria afirmação). Gabarito: 55 pedaços. A prova por diálogo passou a tirar pedaço por pedaço.
Resultado: o TRIO 8 de 8 · o EXERCÍCIO DO JORGE 8 de 10 (a 1ª exclamação certa: "¡Tienes unas notas buenísimas!") · a prova do gabarito
39 de 55 (71% — com mais casos difíceis; a confusão maior: afirmação ↔ exclamação). O Argus: C afirma 0,81 · D pergunta 0,91 · F afirma
0,60 (não exclamação, como o dono ouviu). Falta exclamação de verdade no gabarito — esperando a cartilha 2 do PC.
AS DUAS AULAS (dono 07/12 noite: "ela precisa ter DUAS aulas, português e espanhol"; e, corrigindo o meu cuidado de separá-las: "é por
isso que ela tem que estudar as duas línguas — para saber exatamente DIFERENCIAR o português do espanhol"): as duas línguas na MESMA
escola, lado a lado, como o sotaque aprendeu Brasil × Portugal. O contraste entre as línguas é aula: "a pergunta em espanhol soa assim, em
português assim". Serve para pegar o VAZAMENTO (o português no espanhol do Argus — o "díaX", o "buenʊs", a pergunta com melodia
brasileira — e o espanhol nos robôs que falam português). Professor de português: pedido ao PC (o "Tá Falado", UT Austin/COERLL).
AS DUAS LÍNGUAS NA RÉGUA (07/12 noite): sheismo_exame.sons/esperados e entonacao.silaba_forte/nucleo/palavras_tempo e
entonacao_lugar.melodia_lugar ganharam lingua='pt' (o português do Brasil: lh, nh, ch/x, j, rr, s entre vogais, o "e"/"o" átono do fim
= i/u, ti/di = tʃ/dʒ, o nasal do fim; a sílaba forte do português — a/e/o(s), am/em/ens = penúltima; o til marca). O espanhol não mudou
(o controle do "sh": 100% / 99%). Começou a melodia do livro de português (medir/extrai_melodia.py pt) — para os bons professores do
português quando o professor dele (o "Tá Falado", pedido ao PC) chegar.
PRONÚNCIA com o OUVIDO DE SONS (40 nativos por palavra): o controle 2 ainda NÃO passa — "sem" do português sai "mais perto do português"
(30 de 35), mas "lado" e "dias" ainda caem no espanhol (as turmas do português são pequenas: lado 9, dias 7). O Argus: o "días" da C, da E
e da F "mais perto do português". A pronúncia precisa da mesma escola da entonação (o gabarito por palavra, o professor, os bons do livro).

## QUANDO A RÉGUA FICAR PRONTA (dono 07/12 noite): "vamos implementar para já dar VOZ e OUVIDOS para o Argus; por mais que a ferramenta é
## da Stella, CADA ROBÔ TEM O SEU OUVIDO E A SUA VOZ, como se estivéssemos falando com diferentes pessoas"
- A FERRAMENTA (a escola, a régua, os ouvidos aprendidos, os professores) é da Stella — uma só, vale para os 6.
- CADA ROBÔ tem o que é DELE, na identidade dele (casa.robo_voz / robos/<robô>/identidade/voz): a VOZ (a família de falas aprovada
  pelo dono — a identidade), o JEITO DE FALAR (a personalidade, matéria 7), a LÍNGUA dele (Argus: espanhol do Paraguai) e o OUVIDO dele —
  as pessoas que ELE conheceu (a voz da mãe do dono que o Argus conheceu é memória do Argus; sem gravação, só o aprendido) e como ele
  responde a elas. Como pessoas diferentes: a mesma escola, cada aluno com a sua voz e os seus conhecidos.
- 1º o ARGUS. Implementar = esboço → aprovação → a sessão de cada área (o app é da APP; a ESBOCO não mexe em src/).
### MELHORIA DO OUVIDO REAL (10–11/12) — o mesmo desenho de cima, com o que o dono decidiu depois: UM ouvido só, o original, melhorado.
O que NÃO muda (07/12, acima e na lista viva): a ferramenta é da Stella, uma para os seis; de cada robô são as pessoas que ele conheceu;
quem está falando = a voz; o que a pessoa quer = a entonação; "sem gravações" — guarda o aprendido, nunca o áudio; primeiro o Argus.
Princípio dito em 11/12: "as ferramentas da stella são ferramentas do robô, já que o robô é uma parte da stella, o que muda é o ofício dele".
O QUE ENTRA DE NOVO:
1. UM OUVIDO SÓ — o ORIGINAL, MELHORADO (decisão do dono 11/12, noite; substitui "são dois ouvidos"). O dono definiu: "As ferramentas podem
ser reutilizadas, assim 1 ensinamento já vale para os dois ouvidos, por 'ouvido' eu me refiro ao que ele faz. Um ouvido ele escuta para
saber como é uma linguagem de português e espanhol neutro sem sotaque — para gerar as vozes. O outro ouvido é para escutar a voz da pessoa,
para entender o sentimento dela, as palavras, a entonação (se estou fazendo uma pergunta). Ou seja as ferramentas praticamente todas podem
ser reutilizadas mas para funções diferentes." E, perguntado se era melhor um segundo ouvido ou melhorar o original ("QUE ESTAVA
funcionando perfeitamente"), concordou em MELHORAR O ORIGINAL e deixá-lo mais eficiente. Então: UMA ferramenta, UMA régua
(work/stella/ferramentas/voz/regua), DOIS USOS — julgar a voz gerada · entender gente. Não existe peça, pasta nem pedido de "segundo ouvido".
- O QUE FALTA AO ORIGINAL PARA ENTENDER GENTE (dono 11/12: "é só isso"): entender as palavras apesar do sotaque — "imagina um argentino:
  'Sho creo va shover' = 'Yo creo que va llover' (ele tem que entender)" — e o SENTIMENTO da pessoa. Mais: ser rápido (uma conversa não
  espera) e descobrir a língua sozinho. "Ele já tem a lista dos sotaques."
- O MEDO DO DONO, que é regra: "A régua para gerar voz finalmente tem a voz que eu tanto desejo, soa como um humano com sotaque neutro.
  Meu medo é que se ele escutar argentinos e outros sotaques ele acaba poluindo o sotaque que tive tanto trabalho de construir." COMO O
  ORIGINAL JÁ SE PROTEGE: o alvo mora à parte, em verdade/ (o neutro da Rádio Câmara, os paraguaios, o áudio-modelo de cada robô); o
  gerador fala no jeito do áudio-modelo e não aprende com o que o ouvido escuta; os outros sotaques sempre entraram com a etiqueta "o que
  NÃO deve ser" (foi assim que ele aprendeu a recusar o "sh" do rio da Prata). Ouvir gente NUNCA escreve em verdade/, nos limites que o
  dono ensinou nem na voz de um robô; todo sotaque aprendido entra com o NOME dele.
- O QUE FOI FEITO E DESFEITO EM 11/12: um "segundo ouvido" chegou a ser construído como peça própria (pasta ouvido/, pedido "ouve", um
  ouvir rápido dentro da régua) e foi EXCLUÍDO no mesmo dia por ordem do dono (backup: ramo backup-2026-12-11-antes-excluir-segundo-ouvido;
  o texto antigo desta seção: work/obsoletos/voz-segundo-ouvido-11-12.md). Ficaram, como melhoria do original: a conta da língua
  (regua/sons.py lingua_das_feicoes / lingua_ouvida) e a conferência da língua da fala gerada no estúdio (geracao/fala.py).
- O OUVIR DO ORIGINAL NA PLACA — A PROVA ANTES × DEPOIS (estudo-ouvir-placa-1, 11/12 10:18–10:23, medir/ouvir_placa.py; as 27 falas do
  Argus, os MESMOS modelos): processador 8,18 s por fala (pior 18,9) → placa 1,22 s (pior 2,9); ir à placa 0,8 s, voltar 0,9 s.
  Palavras 27/27 iguais · a hora de cada palavra 27/27 igual (diferença 0,000 s) · os SONS 26/27: numa fala em português o processador
  ouviu um som a mais ("k a d ð ɐ" × "k a ð ɐ", em "cada") e noutra um som mudou 0,02 s de lugar. NÃO É a mesma resposta som por som →
  a peça existe (sons.na_placa) mas NÃO está ligada no estúdio nem na régua. FALTA O DONO DECIDIR se essa diferença (1 som em ~1.500)
  é aceitável; não ligar sem a palavra dele.
2. A LÍNGUA DESDE A 1ª FRASE (10/12 19:55: "este limite não deve acontecer… a laulinet e a lulinet vão ser expostas constantemente a
   pessoas que falam diferentes idiomas"). Hoje o app ouve pelo reconhecimento do celular, na língua da última resposta: "buen dia" vira
   "bom dia". Medido 10/12 (medir/ouvido_gente.py): sem ninguém dizer a língua, língua certa 120/120; 0,21 s por frase na placa (0,58 GB);
   6,5 s na CPU de 2 fios. Limite da medida: vozes de estúdio.
3. SOTAQUES E MICROFONE RUIM (10/12 19:58: "espanhol da espanha, argentina, venezuela, português de nordestinos, paulistas e sulistas";
   "se um cliente com um microfone ruim falar com a Luna, ela vai entender perfeitamente") — matéria de estudo, pelo método da escola.
4. CHAMADO × CITAÇÃO (11/12: "eu quero poder interagir de forma livre… o Argus saber quando realmente estou chamando ele? E quando estou
   citando o nome dele mas falando com outra pessoa?"; "eu chamo um robô e fico falando com ele, se eu chamar outro robô, aí ele troca…
   se eu chamar vários robôs ao mesmo tempo, eles me escutam… similar ao 'acordar' de vocês"). Sai a regra do app de só enviar a frase
   que começa com um nome. O julgamento "é comigo?" nasce de: quem fala (a voz) + o tom (a entonação) + a forma da frase + o fio da
   conversa; a correção do dono ("não era com você") vira caso de estudo. Só o nome dito sozinho acorda o robô e não é enviado.
O CAMINHO (novo): o celular só CAPTA → o ouvido entende e entrega {texto, língua, quem falou, para qual robô, com certeza ou "dúvida"}
→ a Memória / a escada → a voz. O áudio é jogado fora depois de entendido.
O QUE JÁ EXISTE PARA APROVEITAR (só estudos, nada ligado ao app): a assinatura de voz (medir/identidade_passo1.py: mesma pessoa 0,62 ×
pessoas diferentes 0,08 — nunca usada para reconhecer o dono); a classe de entonação (acima: 80% es, 78% pt; comparar versões 80–86%).
O MÉTODO DE ENSINO é o da escola (acima): nativos sem regra → uma pista medida → um controle → prova em quem nunca ouviu, com "dúvida" →
o ouvido do dono por último (T5: o juiz final é ele).
TRÊS PONTOS PARA O DONO DECIDIR:
 a) COMO A VOZ CHEGA AO OUVIDO — hoje não há caminho: o reconhecedor do Android devolve só texto e o app não envia áudio a lugar nenhum
    (a única regra de áudio na nuvem é a das falas dos robôs, PC → app). É preciso o app mandar o pedaço de áudio de cada frase.
 b) ONDE RODA PRIMEIRO — no PC está medido e é grátis, mas só com o PC ligado; na nuvem não há medida, e um ouvido pronto de fora pede
    ler termos e limites antes. Recomendação: começar no PC; PC desligado = o reconhecimento do celular de hoje (nunca fica surdo).
 c) DE ONDE VÊM AS VOZES PARA ESTUDAR SOTAQUE — do dono e dos parentes fica só a impressão (números), nunca a gravação; para os sotaques
    de fora é preciso acervo (custo e termos a conferir).
ORDEM PROPOSTA: a língua desde a 1ª frase → reconhecer a voz do dono → chamado × citação → sotaques e ruído.

#### FEITO 11/12 (tarde) NO RAMO esboco/ouvido-entende — só compilado; o dono: "não rode na placa nem teste, vou te dar instruções depois"
A proposta dele (11/12 10:45): "já existe uma régua que separa de certa forma os sotaques… Podemos reutilizar essa mesma régua para ele
justamente entender o que escuta, e nisso seriam: idioma, sotaque, entonação, sentimento"; o resultado esperado: "o robô escuta o cliente,
se faz uma pergunta, se está bravo, feliz, e gera uma voz de acordo com essas variáveis, e nela também influi o pensamento do robô"
("de acordo" = o jeito que serve ao cliente: bravo → calmo e firme, nunca bravo igual; o sotaque da resposta é sempre o neutro). A ordem
dele: aprimorar a ferramenta atual → os estudos para ela aprender → deixar eficiente e rápida.
O QUE ENTROU (passo 1, só o ouvido): `regua/confere.py entende(item, base)` — a mesma entrada da régua (os `audios` do pedido), o item com
`"entender": true`. Usa só peças que existiam: a língua (sons.lingua_da_fala, com a folga → "dúvida" abaixo de 1,0), o ouvir completo
(sons.ouvir), as marcas do sotaque (português: confere.marcas sobre o que o texto ouvido pede no neutro; espanhol: a conta do "sh",
verdade/sotaque.conta_sh), a melodia (espelho_fala.melodia) e o jeito (ritmo.medir + o tamanho da melodia). Julgado hoje: só o idioma. Qual
sotaque, se é pergunta e o sentimento saem MEDIDOS e escritos "ainda não aprendeu" — é o que os estudos vão ensinar.
Três contas passaram a morar num lugar só, sem mudar o que fazem: a língua de uma fala (sons.lingua_da_fala; lingua_ouvida usa ela), a
conta do "sh" (sotaque.conta_sh; a separação do Paraguai usa ela) e os sons esperados de um texto (confere.esperado_do_texto). sons.medir
aceita o que já foi ouvido (não ouve duas vezes). NÃO entrou: o ouvir na placa (espera a palavra do dono), o "para quem é" (é da conversa),
o pensamento dizer o jeito da resposta e os jeitos de cada robô no estúdio. NADA rodou: nem na placa, nem em simulação — só compila.

#### COMO O ORIGINAL PASSA A ENTENDER GENTE — as mesmas peças, a outra pergunta (o app enviar o áudio de cada frase: dono 11/12 "Sim")
A régua (work/stella/ferramentas/voz/regua) é uma fila de OUVIDOS PEQUENOS, cada um mede UMA coisa com nota mínima, e no fim sai um
resultado só. Para julgar a voz gerada a pergunta é "esta voz está boa?"; para entender gente, as MESMAS peças respondem "o que esta pessoa
disse, e para quem?".
| A peça da régua (existe), ao JULGAR a voz gerada | A mesma peça, ao ENTENDER gente |
|---|---|
| Palavras (Whisper small, na língua que lhe dizem) | Palavras + a LÍNGUA, sem ninguém dizer (o mesmo modelo; medido 120/120) |
| Identidade (a impressão da voz × a voz aprovada) | QUEM FALA (a impressão × as pessoas que o robô conheceu; só números) |
| Melodia / entonação (afirma · pergunta · exclama) | O QUE A PESSOA QUER + um tipo novo: CHAMADO × CITAÇÃO |
| Sons e sotaque (os fonemas; o sotaque da frase) | ENTENDER O SOTAQUE de quem fala |
| Acabamento (silêncio, volume, pico) | MICROFONE RUIM (ruído demais = "dúvida", pede para repetir) |
| A matéria 7, o JEITO DE FALAR do robô (velocidade, energia, tamanho da melodia, pausas, calor/firmeza) | O SENTIMENTO de quem fala — as mesmas medidas, ouvidas na PESSOA |
| O ouvido aprendido (dorme até ter casos bastantes) | O "é comigo?" aprendido com as correções do dono |
O QUE VALE IGUAL NOS DOIS USOS:
- O GABARITO é dado, não regra escrita; tem o campo do ouvido do dono; quando ela erra, é ela que estuda — o gabarito só muda se o dono disser.
- Cada matéria nos CINCO PASSOS: nativos sem regra → uma pista medida no lugar certo → um controle (prova que não inventa) → prova em
  quem nunca ouviu, com "DÚVIDA" quando não tem certeza → o ouvido do dono por último.
- AS TRAVAS: T1 só passa a valer com ≥ 99% em quem nunca ouviu · T2 piloto curto com o dono · T3 examina-se a cada etapa · T4 o de hoje
  nunca é apagado (aqui: o reconhecimento do celular continua existindo, de reserva) · T5 o juiz final é o dono. E a catraca: uma
  mudança só fica se concordar MAIS com o ouvido do dono.
- Os ESTUDOS rodam de graça na placa do PC, pelo pedido "estuda", um por vez, com a voz e a conversa do dono na frente.
- "DÚVIDA" é resposta certa: na dúvida o robô não chuta — pergunta ("É comigo, senhor?" / "Não entendi, pode repetir?").
O QUE MUDA QUANDO ELE OUVE GENTE:
- O que ele aprende sobre PESSOAS (quem ele conheceu, as correções "não era com você") vai para a MEMÓRIA da Stella (nuvem); os casos da
  voz gerada continuam no PC, com o gerador.
- Nunca guarda o áudio de uma pessoa (dono 07/12: "sem gravações"); os áudios bons e ruins que o dono julgou são vozes GERADAS.
- Precisa ser rápido (uma conversa) — por isso a melhoria é o ouvir do original rodar na placa, e não um segundo ouvir ao lado.
O SOTAQUE: O MESMO SABER, USADO AO CONTRÁRIO (proposta do dono 11/12: "os sotaques em um ouvido, ele pega o sotaque para diferenciar entre um
'neutro' e um 'sotaque', um 'portugal' e um 'brasileiro'… No segundo ouvido ele pegaria isso para ENTENDER o que a pessoa está falando").
Ao JULGAR a voz gerada, o sotaque serve para recusar (esta voz saiu neutra? saiu de Portugal?). Ao ENTENDER gente, o mesmo saber serve
para DECIFRAR: o som que num sotaque seria erro, no outro é a palavra certa (o "sh" do rio da Prata em "yo/llover", já estudado no
sheísmo; as vogais engolidas de Portugal). O que já existe: as marcas do sotaque neutro do português (regua/confere.py marcas), o ouvido de
sons (os fonemas), o sotaque da frase inteira (1º exame 82,7%) e o estudo do sheísmo (verdade/sotaque.py). A lição é uma só, na escola da
Stella. NÃO MEDIDO ainda: se a peça das palavras já escreve "yo creo que va a llover" para um argentino (ela escreve a palavra, não o som).
O SENTIMENTO (dono 11/12: "esse segundo ouvido precisa de mais detalhes na entonação, assim o sistema consegue identificar o 'sentimento'
da pessoa, isso vai ser importante para os atendimentos ao público"). Não é matéria nova: é o espelho da MATÉRIA 7 (acima) e o "ânimo" do
ouvido real de 07/12 ("a entonação = O QUE a pessoa quer: pergunta, exclamação, ânimo"). Na matéria 7 a Stella aprende a FAZER um jeito de
falar; aqui ela aprende a OUVIR o jeito de quem fala, com as mesmas medidas (velocidade, energia, tamanho da melodia, pausas, calor/firmeza).
- O que sai: além de afirma · pergunta · exclama, COMO a pessoa está — os sentimentos que mudam o atendimento (exemplos para o dono
  ajustar: com pressa · irritada · insegura/confusa · contente · calma) — sempre com certeza ou "dúvida".
- Para que serve: o robô ajusta o JEITO de responder pela ficha dele (a Lulinet não pressiona; a Laulinet vai sem pressa) e sabe a hora de
  passar a uma pessoa — é o estudo de atendimento do plano dos seis robôs (10/12: "o cliente que acha caro, quando passar a uma pessoa").
- Como aprende: igual à matéria 7 — de EXEMPLOS (pessoas reais; acervos de fala com emoção), "nunca regra minha"; o dono julga pelo ouvido.
- O que guarda: o sentimento é do MOMENTO; não fica preso ao nome do cliente (plano dos seis, decisão 3: ao time vai só a contagem).
- Aviso honesto: é a matéria mais difícil — no exame da entonação a exclamação acertou só 11% e o julgamento sozinho ficou em 58%
  ("FRACO", acima). Até passar na trava T1, o robô não age só pelo sentimento que ela diz ouvir.
O QUE A ESCOLA JÁ ENSINOU DE AVISO: a língua já sai forte (120/120); o tom julgado SOZINHO ainda é fraco (~70–80%) e só fica bom
COMPARANDO versões (80–86%). Então o "chamado × citação" não pode nascer apoiado só no tom: começa pela forma da frase, pelo fio da
conversa e por quem fala, e o tom entra quando passar na trava T1.

A ESCOLA COM A CARTILHA 2 (07/12 noite; o gabarito: 245 pedaços — espanhol 184, português 61; cada língua com o seu professor):
- ESPANHOL: 73% dos pedaços · a MESMA frase dita de 2–3 jeitos (qual é qual): 44 de 55 (80%) · o trio "Hace calor" 6 de 8 · o exercício
  do Jorge 8 de 10. PORTUGUÊS: 70% dos pedaços · a mesma frase de 2–3 jeitos: 25 de 29 (86%).
- O que mostra: COMPARAR as versões da mesma frase já funciona (80–86%); julgar um pedaço SOZINHO ainda não (~70%). Para o Argus o
  comparar é o uso natural (gerar as versões e conferir que soam diferentes e no tipo certo).
- Os erros do português são frases curtas de leitura ("Tom está lá?", "Você é honesta?" → afirmação): pode ser o leitor que leu sem
  melodia (o gabarito) — o OUVIDO DO DONO (nativo do português) decide alguns; o que ele corrigir, ajusta-se o gabarito.
- O Argus: C afirma 0,83 · D pergunta 0,98 · F afirma 0,63 (não exclamação, como o dono ouviu).
- O OUVIDO DO DONO nas 4 do português: "Tom está lá?" pergunta · "Você é honesta?" pergunta ("até eu duvidei… super difícil") ·
  "Tu és honesto." afirmação · "São canadenses." afirmação → o GABARITO estava certo nas 4; quem errou foi ELA (precisa estudar mais o
  português, não ajustar o gabarito). A "Você é honesta?" fica marcada DIFÍCIL: nela o certo da régua é a "dúvida", não o chute.
  Confirmações anotadas no gabarito (campo ouvido_do_dono).
MUITOS EXEMPLOS (dono 07/12 noite: "se der MUITOS exemplos para ela praticar, ela vai ter uma melhoria explosiva — estamos indo na
direção certa agora"): a melodia do lugar certo de TODO o livro (português ~7 mil falas, espanhol ~11 mil; até 6 de cada tipo por
pessoa — medir/extrai_melodia.py, horas de máquina, roda sozinho) → os bons professores escolhidos pela régua do professor (só quem faz a
melodia de verdade entra: a QUALIDADE do exemplo continua sendo a lição do Common Voice) → ela estuda de novo → a prova de sempre (o
exercício do Jorge, a mesma frase de 2–3 jeitos, cada pedaço sozinho).
- Com os 32 pedaços dos bons professores do PORTUGUÊS: pt 56 de 80 (70%, igual — o gabarito cresceu com casos de leitura, a taxa não mudou); a mesma frase 25 de 29 (igual). Pouco exemplo a mais não move a nota: o livro inteiro (na fila) é o próximo teste.

## ENTONAÇÃO · PRÁTICA OU OUVIDO? — o resultado (estudo_ouvidos.py, 08/12 03:2x; mesmo gabarito, mesma prova, cada grupo tirado do estudo)
| | es | pt |
|---|---|---|
| 0 · hoje (a melodia, 46 números) | 73% | 70% |
| 1 · + o caderno de erros (o errado vale 3×) | 65% | 65% |
| 2 · o ouvido do Whisper (o ouvido já estudado) | **80%** | **78%** |
| 3 · os dois ouvidos juntos | 80% | 79% |
| 4 · os dois ouvidos + o caderno de erros | 79% | **81%** |
| o Whisper SEM escola (o sinal que ele mesmo escreve) | 61% | 62% |
Lição: era o OUVIDO, não a prática. O caderno de erros sozinho PIORA (decora os casos difíceis/errados do gabarito); um ouvido já
estudado + a escola sobe ~8 pontos nas duas línguas; o Whisper sem a escola fica em ~61% — é a ESCOLA que ensina, o ouvido melhor só
ouve melhor. Próximo: os dois ouvidos como base; o caderno de erros só depois de o dono conferir os erros (pode ser o gabarito errado).

## OS DOIS OUVIDOS NA PROVA DIFÍCIL (estudo_dois_ouvidos.py, 08/12 ~04:40) — a mesma frase dita de 2–3 jeitos (qual é qual?)
| | es: pedaço · a mesma frase | pt: pedaço · a mesma frase |
|---|---|---|
| só a melodia (antes) | 73% · 44 de 55 (80%) | 70% · 25 de 29 (86%) |
| só o ouvido do Whisper | 80% · 44 de 55 (80%) | 77% · **28 de 29 (96%)** |
| os DOIS ouvidos | 80% · 44 de 55 (80%) | 78% · 27 de 29 (93%) |
O ARGUS às cegas com os dois ouvidos × o OUVIDO DO DONO (07/12): F "¡Buenos días!" (11) → afirmação 0,92 = CONCORDA com o dono ("não soa
como exclamação") · D "¿Buenos días?" (10, a que sobe +10 st) → pergunta 0,95 × o dono "ainda soa como AFIRMAÇÃO" = DISCORDA (o ouvido
novo ainda acredita na subida; o do dono ouve mais) · 9 "Buenos días." → afirmação 0,93 ✓ · 12 "¿Dónde está el Argus?" → afirmação 0,79
(a pergunta com palavra pode descer — o dono não julgou). Lição: no português o ouvido novo quase gabaritou a prova difícil; no espanhol
ficou igual (80%) — os erros que sobram são os mesmos com qualquer ouvido (o gabarito desses grupos a conferir com o dono). O caso D
vira gabarito do dono: "subir muito não basta" — o ouvido aprende com ele na próxima rodada.

## ENTONAÇÃO · O LIVRO INTEIRO — o resultado (medir/estudo_livro.py, na placa do PC, 10/12 13:07–13:09; a prova de sempre, os exemplos a
## mais dos bons professores do livro em degraus; ninguém da prova entra no estudo a mais). Pedido do dono 10/12: "terminar a ferramenta de voz"
| o que ela estudou além do gabarito | es: pedaço · a mesma frase | pt: pedaço · a mesma frase |
|---|---|---|
| 0 · só o gabarito (hoje) | 73% · 44 de 55 (80%) | 74% · 25 de 29 (86%) |
| os 8 melhores de cada tipo (+59 / +63) | 70% · 46 de 55 (84%) | 74% · 24 de 29 (83%) |
| os 50 melhores (+265 / +363) | 67% · 46 de 55 | 71% · 24 de 29 |
| os 150 melhores (+710 / +968) | 61% · 44 de 55 | 67% · 25 de 29 |
| TODOS os bons (≥ 0,5) (+936 / +1.280) | 60% · 44 de 55 | 68% · 25 de 29 |
Lição: MUITOS exemplos do livro NÃO melhoram — pioram o pedaço sozinho (es 73 → 60%, pt 74 → 68%) e não mexem no "qual é qual". O livro
(Common Voice) é gente LENDO: mesmo os "bons" não soam como o professor que diz a frase com intenção. Confirma 08/12 ("era o ouvido, não
a prática") e fecha a pergunta de 07/12: o que falta não é quantidade de leitores, é PROFESSOR BOM — a mesma frase dita de 2–3 jeitos
por quem fala com intenção (hoje: 1 professor no espanhol, 2 no português). É onde entram vozes de atores (ElevenLabs, com o teto do dono):
a prova continua HUMANA; se o exemplo novo sobe a nota na prova humana, é bom professor — senão, sai.
ACHADOS no caminho: (1) a régua do professor (regra_pergunta.npy) e a melodia das aulas (melodia_lugar.jsonl) só existiam no contêiner
de 07/12 — refeitas no PC (exercicio_entonacao.py 6 de 6; entonacao_lugar.py); por isso os bons professores do ESPANHOL nunca tinham
rodado no PC. (2) No espanhol do livro quase ninguém EXCLAMA de verdade: 20 de 641 pessoas com nota ≥ 0,5 (pergunta: 203 de 614).
(3) bons_professores cortava ã õ ç ê â ("você" → "voc", "não" → "n o"): os pedaços do português entravam no gabarito SEM MEDIDA — a
letra consertada e os pedaços do gabarito refeitos a partir da frase. (4) estuda_gabarito não cai mais por um clipe que não está na máquina.
- O PORTUGUÊS DE NOVO, com os 25 pedaços consertados (13:14): o gabarito passou de 95 para 119 pedaços medidos; hoje 76% (90 de 119) ·
  a mesma frase 25 de 29 (86%); com o livro: 8 melhores 77% · 50 → 74% · 150 → 70% · todos 69%. A mesma lição: o livro em volume piora.

## ENTONAÇÃO · OS PROFESSORES DE FORA — o 1º lote de teste (ElevenLabs; dono 10/12 13:13–13:20: "Concordo, vou te passar a chave" · "Sim",
## teto 8.000 créditos; gasto 4.573). medir/estudo_professores.py na placa do PC, 13:25–13:28. A chave só na conversa (restrita a gerar
## fala e ler vozes/usuário/modelos); nada dela no projeto.
O lote: 15 frases curtas de loja por língua × 3 jeitos (afirma · pergunta · exclama) × 4 vozes × 2 modelos = 720 áudios, em
<escola>/professores-eleven/ (indice.json). Vozes — espanhol: Cristhian, Rafael Alejandro e Nico (os três PARAGUAIOS da biblioteca,
clones profissionais; não há mulher paraguaia) + Norah (latina); português: Gabriel Neutro, Diego (locutor), Raquel, Roberta.
A PROVA É A DE SEMPRE, DE GENTE (o gabarito); o lote só entra no estudo:
| o que ela estudou além do gabarito | es: pedaço · a mesma frase | pt: pedaço · a mesma frase |
|---|---|---|
| 0 · só o gabarito (hoje) | 73% · 44 de 55 (80%) | 76% · 25 de 29 (86%) |
| + o lote do modelo antigo (multilingual v2) | 69% · 80% | 70% · 86% |
| + o lote do modelo novo (v4) | **79%** (144 de 183) · 46 de 55 (84%) | 77% · 26 de 29 (90%) |
| + os dois modelos | 77% · 84% | 73% · 90% |
| + só os áudios que o ouvido de hoje reconhece como o tipo pedido | **79%** · 84% | **82%** (97 de 119) · 86% |
O OUVIDO DE HOJE ouvindo o lote (soa como o tipo pedido?): v2 — es 65%, pt 52% (quase não exclama: es 12 de 58); v4 — es 75%, pt 65%.
Lições: (1) é a PRIMEIRA prática que sobe a nota do pedaço sozinho (o livro inteiro baixava): professor que fala com intenção ensina,
leitor não. (2) O modelo importa mais que a voz: o v4 ensina, o v2 atrapalha — o lote seguinte é só v4. (3) Filtrar pelo ouvido de
hoje (só o que "fez" a entonação) dá o melhor resultado nas duas línguas — a régua escolhe os professores, como já escolhia no livro.
(4) CUIDADO: a prova é pequena (183 e 119 pedaços; +11 e +7 acertos) e o lote também (15 frases) — é sinal, não certeza; a nota por
voz isolada (Raquel v4 81%) não se usa para escolher (seria escolher pelo acaso). Próximo: lote maior só v4 + os DOIS ouvidos (o Whisper
deu 80% sozinho em 08/12) na mesma prova.

## O GERADOR · A FALA DE UM PARAGUAIO COM O TIMBRE DO ARGUS (10/12 13:33–13:41; dono: "o ouvido dela está quase perfeito, mas a voz
## continua trabalhando mal, agora é a hora de melhorar o gerador de voz")
A peça já existia (geracao/troca.py, 03/12: o Chatterbox VC troca SÓ o timbre; os sons, o ritmo e a melodia ficam os da fonte). O que
mudou foi a FONTE: em vez do Kokoro/Mochi em português, a fala de um ator PARAGUAIO (ElevenLabs v4: Nico, Rafael Alejandro, Cristhian)
dizendo as MESMAS frases da prova do Argus de 07/12 (8–12). Pedido de voz `voz-argus-troca-1` na placa do PC: 15 falas em 38 s, grátis;
as 15 falas-fonte custaram 120 créditos. Alvo do timbre: robos/argus/voz/argus.wav.
TESTE ÀS CEGAS (trava T2): 5 pares A/B (a fala de 07/12 pelo Qwen × a nova com a fonte Rafael), ordem sorteada, mesma altura de som.
- O OUVIDO DO DONO (13:41): "Eu sei EXATAMENTE qual é a nova, e melhorou DEMAIS."
FALTA: ele confirmar a chave dos pares e se a nova AINDA SOA COMO O ARGUS (identidade); medir as 15 com os ouvidos da régua (identidade
pela família, sotaque "sh", som limpo/metal, soar humano, entonação); decidir como isso vira o jeito de o Argus falar (o LIVRO DE FALAS
do plano B: cada frase gerada uma vez — fonte → troca de timbre → a régua confere → fica guardada).
- A CHAVE DOS PARES confirmada pelo dono (13:42–13:43): "Sim! Melhorou demais". O QUE ELE QUER (13:46–13:50): o ElevenLabs é PROFESSOR,
  não gerador — "as frases servem para a régua finalmente entender como soa um paraguaio; uma vez terminado eu posso gerar a frase que
  eu quiser"; "você me deu uma voz nova que é do Argus… eu AMEI o resultado, agora só precisamos de uma forma de gerar falas ILIMITADAS".
  NÃO se copia a voz do ator (pessoa de verdade, licenciada na biblioteca) — a voz nova é a do Argus (o timbre dele sobre a fala paga).

## O GERADOR · FALAS ILIMITADAS NO PC, NO JEITO DAS FALAS NOVAS (medir/gera_no_jeito.py, estudo `estudo-argus-ilimitado-1`, 13:55–14:00)
O áudio-modelo: quatro das falas novas do Argus juntas (7,3 s; <escola>/argus-ilimitado/argus-novo-modelo.wav). O Chatterbox multilíngue
(0.1.7, MIT, no python das vozes do PC — o venv próprio dele nunca terminou de se instalar: o pkuseg não se monta no Windows; fica para a
PC) disse 4 frases que o Argus NUNCA tinha dito, 3 tomadas de cada, só na placa: 4–8 s por tomada, custo zero. O gerador avisou "forcing
EOS / token_repetition" em 3 das 12 e a mesma frase saiu com durações diferentes (f02: 3,2–5,0 s) — olhar sobras no fim.
- O OUVIDO DO DONO, frase 1 "Señor, encontré dos errores en la pantalla de ventas." (14:02): "gostei muito do primeiro e do terceiro";
  "no geral os três soam como um humano, limpo, polido, literalmente um humano". (As outras 3 frases: esperando o ouvido dele.)
  → gabarito do dono para a régua escolher: f01 = t1 e t3 boas; t2 humana mas não a preferida.
- O DEFEITO DA SOBRA (o dono 14:03–14:05: "nos segundos 1 a 2 ele fala normal, termina a frase; no segundo 2 a 5 sai um barulho estranho"):
  o Chatterbox termina a frase e NÃO PARA — segue fazendo som sem palavra até ser forçado a encerrar (o aviso "forcing EOS /
  token_repetition"). Medido com a hora de cada palavra (transcrição): a sobra depois da última palavra vai de 0,3 a 2,6 s, em TODAS as
  tomadas, maior nas frases curtas (a pergunta: 1,3–2,6 s). CONSERTO: cortar onde a fala acaba (a última palavra + a queda da energia) —
  a mesma regra que a régua já usa para a melodia (entonacao.nucleo: "a fala acaba no último som + 0,15 s"). Feito à mão nas 12 para o
  dono ouvir; FALTA morar na ferramenta (geracao: o acabamento depois de gerar). Outros dois achados da transcrição: f02-t3 trocou
  palavras ("¿Quieres que debís el inventario…") e f01-t2 soou "doce errores" (a que o dono NÃO escolheu) — a régua de palavras
  (sons.py) reprova as duas.
- O OUVIDO DO DONO nas 12 já sem a sobra (14:07): "Perfeito, os áudios estão muito bons, e olha que a gente nem terminou a escola."
- O CORTE COMIA O FIM DA FRASE (o dono 14:17, no arquivo "limpo 4": a 2ª e a 3ª tomadas diziam "…las nueve y cuaren", sem o "ta").
  CAUSA (medida nos áudios crus): o corte parava no PRIMEIRO silêncio depois do fim que o ouvido dava para a última palavra — e o "t" de
  "cuarenta" são 30 ms de silêncio DENTRO da palavra (o ouvido ainda dava o fim dela cedo, antes do "ta"). CONSERTO (geracao/fala.py
  fim_da_fala): depois de a última palavra COMEÇAR, a fala acaba na primeira PAUSA DE VERDADE (0,20 s seguidos de silêncio) — a sobra
  do gerador vem sempre depois de uma pausa de 0,3 s ou mais; sem pausa, não corta no escuro. Nos 12 crus: f04-t2 4,06 → 4,25 s e
  f04-t3 3,53 → 3,71 s (o "ta" de volta); os outros 10 iguais. Prova: parteV1_voz (o caso "cuaren|ta").
- O ESTÚDIO NA FERRAMENTA (geracao/fala.py, pedido de voz "fala"; a voz nova em robos/argus/voz/argus-novo.wav, a antiga intacta):
  1ª prova no PC 14:15 — "¿Quiere que revise el inventario ahora?" FALA PRONTA na 1ª tomada (nota 1,0; sobra cortada 1,31 s) em 48 s
  com o motor frio; "Señor, el pedido de hoy ya está listo." em 13,8 s com o motor quente (gerar 6,1 s + ouvir, cortar e acabar 7,7 s).
- AS DEZ FRASES DO ESTÚDIO (pedidos voz-argus-dezb-01…10, 14:20–14:23): as dez FALA PRONTA na 1ª tomada; 10–15 s cada com o motor quente
  (a 1ª 34 s, fria); sobra cortada 0,3–1,2 s em todas. O OUVIDO DO DONO (14:29): "Ele soa a MESMA VOZ, mas às vezes ele tem dificuldade
  com o S e o R"; "a qualidade da voz está boa, eu acho que se ele terminar os estudos fica perfeito. Do jeito que tá agora continua
  mais HUMANO do que robô." Frase 8: o ouvido da régua escreveu "por sabor"; o dono ouviu "por favor" — quem errou foi o OUVIDO (f × s),
  não o gerador: gabarito do dono. → IDENTIDADE: aprovada pelo dono na voz gerada no PC. → PRÓXIMA MATÉRIA: a PRONÚNCIA do "s" e do "r"
  (a mesma queixa de 03/12 "esfuerxo/fraxe" e 07/12 "díaX", agora mais leve) — a escola, com os professores paraguaios.
