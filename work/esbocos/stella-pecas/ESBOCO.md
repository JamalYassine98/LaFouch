# A Stella em 2.5D (por peças) — em andamento, nada no app

## O PLANO (dono, 23/12 02:09: "Ferramenta de esqueleto · Receita que te passei com as leis da fisica · As MILHARES de fotos montáveis que te dei · E UM ESTUDO COMPLETO de animação de anime") — substitui o de 01:35
**O que é:** UM boneco 2D em camadas ("LITERALMENTE o que eu te pedi", 01:57), feito das peças pintadas dela, movido pelo ESQUELETO gravado (`modelo/veste.py` + `grava.py`; "eu ainda acho que o esqueleto foi o melhor, só que teve detalhes muito bobos", 02:07), pelas regras da RECEITA e do ESTUDO abaixo.
1. **As juntas no lugar** — ombro, cotovelo, pulso, quadril, joelho e tornozelo marcados na pintura, no centro da junta; ele vê a pintura parada com os pontos. ← COMEÇA AQUI
2. **O corpo dela, não o do adulto** — passo, ritmo e postura (estudo, E4).
3. **O andar num lado só**, com o pé preso e a palma pelos ossos → ele aprova.
4. **Os outros lados** no MESMO modelo (`modelo/lados.py`, os 8 aprovados 01:39), cada um nas mesmas peças; depois a virada.
**Andamento (23/12):**
- Etapa 1, 08:22 "Sim": as juntas gravadas em `modelo/ossos_modelo.py`. O quadril estava 62 pontos baixo; o primeiro conserto (descer mais) estava ERRADO e foi desfeito: supor coxa = canela não vale para ela. Vale a leitura do esqueleto nos 5 desenhos em pé e em 652 quadros dos vídeos (o quadril a 0,37 do caminho ombro → tornozelo). O joelho ficou na marca pintada. **Junta escondida pela roupa: medir em muitos desenhos dela, nunca por suposição.**
- Etapa 2, poses paradas esperando o dono: tempo × √s (100 → 117 passos por minuto), caminho × s (passo de 42 cm, 1,45 m de altura); o quadril balança o que a gravação balança e nunca puxa a perna além do comprimento; coxa e canela com medida exata em todo quadro. A cabeça ainda sobe e desce 4,1 cm (a gravação, na escala dela, 2,9).
- **08:27, dono: subir o nível, "já considerando a hitbox dos outros materiais do quarto dela". 08:28, O EXERCÍCIO: "ela levantar da cadeira de forma natural e ir até a janela admirirar as estrelas".** 08:39: "o intelecto vai decidir como levantar. Mas repare que CADA ação precisa fazer sentido". 08:41: "Se tudo tiver sentido, lógica, não necessariamente ela precisa largar o lápis, mas a movimentação precisa ter coerência: Ou ela gira da cadeira para se levantar / Ou ela empurra a messa para legar a cadeira atras / Ou ela pega a cadeira para empurrar pra trás. Tem varias possibilidades". 08:42: "por isso você MONTOU o quarto com fisica e hitbox".
- **O princípio:** o Intelecto diz o que ela QUER; o quarto (hitbox) responde quais jeitos CABEM; o jeito escolhido vai até o fim, sem misturar; cada ação tem o seu motivo e só começa quando a anterior acabou — nunca pelo relógio. Mora em `modelo/jeitos.py` (`cabe()`, `fila()`); `grava.py janela` transforma as ações em poses e grava um movimento só, já no chão do quarto. Hoje cabem os três; o girar passa a 2 cm do pé da mesa (joelhos juntos). As 8 poses do girar esperam o dono; o empurrar está gravado em `gravacoes/levanta-empurrando.npz`.
- Falta para vestir: ela de costas em PEÇAS (as pinturas dos 8 lados já existem em `lados.npz`, ainda inteiras) e sentada.
- Falta antes do vídeo: a falhinha no traço atrás do joelho muito dobrado; a postura (só dá para julgar andando).
5. **No quarto** (hitbox, luz, sombra) → **as ações** (levantar, sentar, pegar o livro) → **vida própria**, no LaFouch Teste.

**Regras:** uma etapa por vez, só passa com o "aprovado" · pose parada antes do vídeo · falhou, conserta dentro da etapa, sem trocar de método · se faltar peça, pedir ao Flow em IMAGEM (01:50: "se falta PEÇA MAIS"), nunca depender dele para o movimento (01:47: "eu NÃO QUERO depender do flow").
**RECUSADO nesta noite, não refazer:** recortar ela dos vídeos (01:56: "sempre dá flicker") · colar cenas (01:33) · girar esticando 8 desenhos parados · 3D (01:57) · o andar tirado do vídeo plano (02:07: "o jeito de andar é estranho"). **Aprovado, não se refaz:** o andar gravado, olhos e boca, a forma do rosto (01:29), os 8 lados (01:39).

## A RECEITA DE TODA ANIMAÇÃO DA STELLA (dono, 23/12 00:19: "Exatamente, guarde toda essa receita") — vale para ela e para os objetos; ler ANTES de animar
**O que ela junta (palavras dele):** "As leis da fisica" · "Os seus estudos sobre os fundamentos de animação" · "As hitbox, a lógica, iluminação, fluidez, e delicadeza".

**O CONCEITO (elaborado com o dono, 00:28–00:33; "Isso e pega de novo minha receita"):** um esqueleto só, vestido por TODAS as fotos, vivendo no quarto DELA. Com uma foto ela se mexe presa a um lado ("com apenas uma misera foto você conseguiu fazer a animação dela se mexer"); com todas, para qualquer lado. Nunca animar num fundo vazio: ela QUER alguma coisa, o quarto (que já tem hitbox) diz o caminho, o apoio e a luz, o esqueleto anda, as fotos vestem. "Não falta material para ela se mexer."

**1. As leis da física** ("as LEIS existem"; é a física de aula)
- Força: nasce no centro do corpo e passa adiante — tronco → ombro → cotovelo → pulso → dedos. Nada se mexe sozinho.
- Direção e sentido: a mão vai para onde o braço leva; a palma gira junto com o antebraço; o corpo anda para onde aponta.
- Peso e inércia: arranca devagar, freia antes de parar, a gravidade ajuda na descida; cabelo e saia chegam depois.
- Atrito e reação: o pé preso não escorrega; quem empurra é empurrado (a cadeira abre PORQUE ela empurra, não depois).

**2. Os fundamentos de animação** (estudo de 23/12: 12 princípios da Disney; anime — ficha de modelo e diretor de desenho; Animation Mentor, AnimSchool; Toon Boom)
- Ficha de modelo: a mesma paleta, proporção, ângulos, mãos e rosto em todo desenho.
- Poses-chave primeiro, naturais e fáceis de ler pela silhueta; anatomia possível para uma pessoa.
- Pose de passagem: diz o arco, quem puxa e quem vem atrasado.
- Tempo e espaço: mais desenhos perto das poses, poucos no meio. Tudo anda em arco.
- O que gira troca de desenho pintado, nunca se espreme; nunca parar a mão de perfil; dedos sempre um pouco curvos, desiguais.
- Parada ela ainda respira e pisca.

### O ESTUDO DE ANIMAÇÃO DE ANIME (23/12 02:09, pedido do dono: "regras, politica de trabalho dos estudios… guardar tudo para ser uma referência de como fazer")
**E1. Como o estúdio trabalha** — quem faz nunca é quem confere.
| etapa do estúdio | o que é | aqui |
|---|---|---|
| ficha do personagem | todos os ângulos, rostos, mãos e medidas; quem foge dela está "fora do modelo" | `lados.npz`, `rosto`, `maos` |
| layout | onde ela está no quarto, câmera, cenário; o diretor aprova ANTES de animar | a pose parada no quarto → o dono |
| desenho-chave (genga) | só as poses principais, com o tempo de cada uma anotado | as poses-chave → o dono |
| diretor de animação (sakkan) | corrige os desenhos-chave para ficarem iguais à ficha | medir contra a pintura |
| intervalos (douga) | os desenhos do meio, seguindo o arco e o tempo marcados | o esqueleto |
| conferência dos intervalos | tempo errado, rosto diferente da chave, linha que treme ("derreter") | revisor separado, depois o dono |
A Kyoto Animation põe a ATUAÇÃO acima de tudo: até parada, a postura mostra o que ela sente. Em *A Voz do Silêncio* a conferência foi dividida em duas: uma do layout, outra do movimento.
**E2. O andar** — quatro poses: CONTATO (o pé da frente encosta), BAIXO (o joelho recebe o peso), PASSAGEM (uma perna cruza a outra), ALTO (impulso). O que dá vida: acelera e freia, sobe e desce, anda em arco e TORCE (ombro ao contrário do quadril). Braço e perna são dois movimentos separados (Mitsuo Iso); tronco ou cabeça vai na frente e o resto chega depois. Cabelo e roupa sempre atrasados.
**E3. Quadros:** o anime mistura: 1 em 1 para o que é vivo e rápido, 2 em 2 e 3 em 3 para o normal e o pesado. Fluido não é só ter muitos quadros: é arco certo, tempo certo e atraso entre as partes.
**E4. A gravação é de ADULTO e ela é criança (a causa do andar estranho):** trocar só o tamanho do corpo faz "uma criança andando como adulto" (Gleicher). Com `s` = perna dela ÷ perna de quem foi gravado: o caminho no chão × s, o tempo × √s, e o pé preso por cinemática inversa enquanto pisa. Medido em gente: criança dá ~130 passos por minuto e passada de 110 cm; adulto, ~116 e 135 cm. **Só isso não basta no andar:** no teste de Dong, o andar assim ajustado ainda parecia de adulto; falta mudar postura e coordenação → tirar das fotos DELA (joelho mais solto, braço mais junto do corpo) e conferir com o dono.
**E5. O boneco em camadas (Toon Boom e Live2D):** a junta é um CÍRCULO, com o eixo no centro exato dela; as duas peças se sobrepõem em meia-lua e o traço some dentro da dobra; se a peça dobra por deformação, não se corta na junta. Mão, pé, cabeça e rosto são peças à parte: não esticam, TROCAM de desenho. Tudo o que fica escondido é pintado (pescoço, ombro, coxa sob a saia, testa sob a franja), senão aparece buraco. Cabelo: franja, lados e costas separados. A virada só funciona se os ângulos foram desenhados com o mesmo padrão. Primeiro o movimento principal; física de cabelo e saia só no fim.
**Fontes:** Anime News Network, guia dos créditos (2016) · Sakugabooru, KyoAni School (2020) e mesa-redonda de *Koe no Katachi* (2017) · Wikipedia, Walk cycle · E. Hoarfrost, Ebata walk (Medium) · Clip Studio (走り方) · Gleicher, *Retargetting Motion* (1998) · ManyBody (arXiv 2612.00865) · Dong e outros, MIG 2017 · PMC1628350 (tabela 1) · Toon Boom Harmony, Articulations · Live2D, Illustration Processing. **Não achei** uma tabela confiável de quantos quadros por passo os estúdios usam para criança; o livro de Toshiyuki Inoue sobre "andar" (P.A. Works, 2018) trata disso e não foi lido.

**3. As hitbox:** todo objeto e o próprio corpo dela têm volume; ela encosta, não atravessa; a mão não solta do punho; todos os objetos podem ser interagidos.
**4. A lógica:** a causa vem antes do efeito e a regra mora num lugar só. Se toda hora precisa de correção, o método está errado: voltar à causa, nunca consertar quadro por quadro. O desenho é escolhido pelos ossos gravados, não por regras de grau.
**5. A iluminação:** a cor dela é fixa (a paleta); só a luz do ambiente a muda; sombra no chão junto do pé; ela faz parte do cenário.
**6. A fluidez:** "fluida e afiada" — sem tranco, sem emenda aparente, sem borrão; o que aparece é desenho pintado.
**7. A delicadeza:** gestos suaves, mãos pequenas e delicadas como na pintura original; o corpo inteiro, sem deformar, nem aumentar ou diminuir.

**8. Os materiais** (dono, 23/12 00:21: "De nada adianta você ter toda a receita sem material para montar e manter a ficha do personagem") — o material está TODO guardado: não pedir mais ao Flow; nunca espremer, espelhar ou inventar para tapar o buraco. **Antes de dizer que falta, olhar TUDO o que está guardado, não só as folhas já em peças** (dono, 00:23: "Você TEM todos os materiais guardados" — tinha razão). O guardado, visto em 23/12: 18 vídeos em `desenhos/cenas/` = 3.048 quadros, mais as pinturas de `desenhos/`:
| material | onde está |
|---|---|
| costas, os dois perfis, todos os 3/4 | `volta`, `janela`, `levanta`, `corrida` · nítidos: `em-pe/folha.png`, `chave-pe-costas` |
| joelho e pé dobrando | `janela` e `volta` (andar), `corrida`, `livro` e `pega` (agachar), `levantar` · nítidos: `pega-*` |
| braço direito e esquerdo em toda dobra, estendido, aberto | `estrelas` (aponta), `levantar` (abre os dois), `corrida`, `pega` · nítidos: `pega-*`, `modelo/bracos.png` |
| mãos | `modelo/gira`, `palmas`, `maos` (as duas mãos) |
| sentar, ajoelhar, deitar | `alegria`, `corrida`, `tv`, `cama-*`, `chave-0/1` |
| rosto em muitos ângulos | `rosto/virada` (23), `modelo/rostos.png`, `estrelas`, `tv` |
| cabelo e saia em movimento | `corrida`, `levantar` (vira), `volta` |
Os vídeos TÊM quadros nítidos que servem de desenho (dono, 00:25: "eu dúvido que não tem uma misera foto que não sirva" — conferido: os melhores de cada vídeo têm traço limpo, dedos e pregas): escolher sempre o quadro mais nítido de cada pose, nunca o do meio do movimento; a cor se acerta pela paleta. O que falta não é material: é estar JUNTO.
**Um modelo só** (dono, 00:27: "TUDO ISSO é material para você construir um único modelo e assim ter todas as possibilidades"): não é uma coleção de poses para trocar. Cada quadro mostra um pedaço da MESMA Stella; acha-se nele o esqueleto dela e o que se vê vai para o lugar certo do corpo único (parte × ângulo × dobra). Pose nova = o corpo único visto de onde for preciso, mesmo que nenhuma foto a tenha.
**A luz do quarto** (dono, 00:27: "tem a iluminação do quarto"): a cor diferente entre os quadros não é defeito, é a luz do lugar onde ela estava. Primeiro tira-se essa luz (sobra a cor dela, a da ficha); depois o quarto ilumina o modelo conforme o lugar em que ela está (`isola/luz.py`).

**9. A ferramenta à altura** ("a ferramenta precisa acompanhar o parâmetro de qualidade") — a que GRAVA o movimento (Kimodo, 77 juntas) é boa. A que PINTA (Flow) segue a ficha quando recebe a referência. A que MONTA (`modelo/veste.py`, `braco.py`, `maos.py`) é a fraca: joga fora os 24 ossos da mão e escolhe desenho por regra de grau; tem de passar a casar os ossos gravados com os ossos marcados em cada desenho.

**10. O controle de qualidade** (dono, 00:35: "Lembra que a gente fez a escola, e nela tinha como deve soar uma voz humana? Aqui o principio é como se faz uma animação de qualidade, bem fluida e natural. Já te dei as ferramentas, receita, material, só falta o controle de qualidade") — o princípio da régua da voz (`work/esbocos/voz-qualidade/ESBOCO.md`), aqui para o movimento: a régua aprende comparando BONS com RUINS, não com regra inventada; passa numa prova com movimentos que nunca viu antes de valer; vê ANTES do dono; o que reprova volta; cada "gostei"/"está estranho" vira lição; o juiz final é o dono.
- Bons: o que ele aprovou (ida à janela e volta completa, "simplesmente perfeitas"; o andar gravado, "extremamente bom"; a virada do rosto) e animes de qualidade (00:36, "Sim, e muito mais fácil") — do anime só se MEDE o movimento (tempo, espaço, arco), nada se copia.
- Ruins: o que ele reprovou (boneca de pano, mão invertida, mão em lâmina, caranguejo, cores erradas, encolher).
- Olha: natural (anatomia) · fluida (arranca e freia macio, sem salto) · física (pé preso, encosta sem atravessar) · é ela (cor, traço, tamanho da ficha).

**A ordem, em toda animação:** ficha → materiais → poses-chave → O DONO APROVA AS POSES PARADAS → passagem → tempo → acabamento. Cada etapa é conferida contra os dez itens antes de ir a ele.

Dono 22/12: "2.5D, mantém exatamente o estilo de arte dela" (01:55) · "deve inclusive ter ferramentas com isso" (01:55) · "ah tranquilo, pode fazer" (01:57).
- Ela é o DESENHO dela, separado em peças que se mexem; só o ARO é 3D, com SEIS pontas (dono, 3 vezes: "são 6 pontas não 4"), nas cores
  da base aprovada: três douradas, duas rosa, uma branca. O Flow desenha 4: o aro dele nunca se usa (pedir o desenho SEM aro).
- O caminho: o Flow desenha a posição (imagem = 0 crédito, na vista da câmera do quarto) → See-through separa as peças no PC (uma vez por
  desenho) → o app só mexe as peças prontas (não usa a placa nem crédito).
- RECUSADO 22/12 01:55: o corpo em 3D montado à mão ("não está dando muito certo"). Motivo: perdia a pintura dela.
- See-through (Apache-2.0): https://github.com/shitagaki-lab/see-through · para 8 GB: inference_psd_quantized.py.
- O 1º teste: `desenhos/de-costas.png` → peças → ela em pé no quarto (respira, o cabelo balança, o aro gira) ao lado da cena de hoje.
- 22/12 02:01: o Argus no PC não pôde instalar (a permissão recusou nvidia-smi e as pastas do D); a trava não se contorna. O dono instala
  com dois cliques: `D:\LaFouch\Stella\Claude outputs\pecas\INSTALAR-PECAS.bat` → `D:\LaFouch\Stella\ferramentas\pecas\see-through`.
- 22/12 02:17: instalada, modelos baixados (6 GB); a separação parou por falta de memória na placa (8 GB). O Intelecto ocupa ~5,3 GB.
- 22/12 02:25: a versão compactada (4 bits) quebra nesta placa; o caminho é inference_psd_blockswap.py (sem compactar). `SEPARAR.bat`.
- O DESENHO DE COSTAS APROVADO (dono 22/12 02:32, "esse aqui ta bom"): `desenhos/de-costas.png` — na medida da Stella da janela
  (`desenhos/medida-do-corpo.jpg`); o anterior ele recusou ("gordinha").
- O AMBIENTE TAMBÉM VIVE (dono 22/12 02:22): o que ela usa vira peça (cadeira, livro, lápis, edredom, regador, calculadora) e lembra como ficou.
- O ESTILO DE ARTE ORIGINAL MANDA (dono 22/12 02:35 "eu quero manter exatamente o estilo de arte original") e ela é INTEGRADA ao quarto, nunca
  um PNG por cima (02:27, "MUITO importante"). Quem pinta é o FLOW (ideia dele, 02:34): o quarto vazio + o desenho aprovado + a da janela + a
  base → ela já pintada no quarto (`desenhos/no-quarto-janela.png`, 0 crédito). Recusado: pintar a luz e o cabelo por código ("parece plastico").
- O ARO (`aro.py`): medido ponto a ponto na base — fio creme fino, mais largo que a cabeça; na volta: rosa, dourada, dourada, branca, rosa, dourada.
- A luz vem pintada para o lugar: um desenho por canto (janela, mesa, planta, tapete, cama) e um neutro para andar.
- A POSIÇÃO E O ÂNGULO DA REFERÊNCIA (ideia do dono 22/12 02:40): a cena parte da própria pintura original (`desenhos/original-na-janela.png`; o
  Flow só tirou o aro pintado: `desenhos/original-sem-aro.png`). `janela.py` só MEXE o que está pintado: respiração, cabelo, cabeça, saia, folhas,
  estrelas, poeira na luz; o aro gira. 16 s, volta ao começo sem trava (`telas/viva-na-janela.mp4`). Vale igual para as outras nove cenas.
  Ela em pé no meio do quarto (`no-quarto-janela.png`) fica para o andar: as pernas saíram 7% mais curtas que as da original (medido 02:40).
- JANELA APROVADA no jeito (dono 22/12 02:46: "VOCÊ CONSEGUIU, É ELA MESMAAA"). Nada no app ainda.
- A MESA (`mesa.py`, 22/12 02:55, esperando o dono): três camadas — a página limpa (o Flow tirou a mão), a mão com o lápis e ela. A linha NASCE da
  ponta do lápis; no app, a ponta e a pausa seguem o que ela escreve de verdade. O que as cenas têm em comum mora em `comum.py`; o aro, em `aro.py`.
- O BRAÇO (dono 22/12 02:55 "um pouquinho esquisito" · 02:57 "boa referencia… justamente o video dela que esta escrevendo"): copiado do
  `stella-anotando.mp4` — não estica: gira no cotovelo, a manga desliza por trás do cabelo; no fim da linha o punho sobe e o lápis deita um pouco;
  escreve num trecho curto da página, com as linhas de cima já escritas. REGRA para as outras cenas: o vídeo aprovado é a referência do MOVIMENTO,
  a pintura original é a referência da ARTE.
- "UM POUCO SOLTO" (dono 22/12 03:02): medido no vídeo original — a ponta anda 10, a mão 8, a manga 5; a ponta sobe e desce a cada letra; no ar a
  mão sobe bem mais e o lápis deita. `mesa.py` usa essas medidas (`braco`, `risco`, `onde`: escreve palavra por palavra). O cabelo balança a metade.
- "SUA MAO PARECE 2D, A DELA PARECE UMA MAO NORMAL" (dono 22/12 03:08): a mao desenhada por nos saiu; a mao, a letra e a sombra no papel sao as do
  video original, quadro a quadro, e a cabeca dela acompanha a do video. O corpo, o cabelo, o quarto e o aro continuam nossos. Na pausa a mao
  espera no ar o quanto ela pensar. Video novo do Flow em blocos de encaixe: proposto e deixado de lado (dono 03:11: "deixa quieto").
- O QUARTO EM PECAS (dono 22/12 03:16: "fazer primeiro o ambiente inteiro montavel, por que assim ela mesma nao deforma"; 03:17: "mais lapis de cores
  para ela pintar, a cadeira, os livros, a planta, a cama, e iluminacao"). O Flow pintou o mesmo quarto sem cadeira, sem mesa, sem moveis, com os
  lapis de cor e sem a luz da janela (`desenhos/quarto/`); `recorta-quarto.py` tira 14 pecas com a sombra de cada uma; `quarto.py` monta e mexe
  (`telas/quarto-montavel.mp4`). A mao do video original: "ficou muito boa". FALTA: ela por cima deste quarto, e a letra nascer no caderno ("ela nao escreve no livro").
- ELA DENTRO DO QUARTO EM PECAS (dono 22/12 03:24: "bom trabalho"): atras dela ha pintura de verdade, nada e inventado; a letra nasce na ponta e fica no
  caderno. "pq neste frame a mao dela ta cortada?" (03:36) e "a ponta do dedo indicador dela, parece cortado" (03:40): a pele e a manga tem quase a cor do
  papel e o recorte pela cor as comia; agora o contorno da mao e feito a mao (`PM`, `NOAR_`) e o indicador ganhou pele e contorno.
- OS LAPIS DE COR SAEM DO COPO (dono 03:28; 03:30: "usa o google flow"): copo vazio e seis lapis pintados pelo Flow; cada lapis e a mesma peca no copo e na mesa.
- A FILOSOFIA (dono 22/12 03:51-03:52): "todas as vezes que voce pediu para o google flow pintar para voce, ele foi a ajuda necessaria para voce alcancar
  a perfeicao"; "se nos dividirmos em partes, acho que o flow seria a ferramenta perfeita para te ajudar em todas as animacoes". Entao: dividir em partes, o
  Flow pinta cada parte, o programa so da o movimento. O quarto: "ta PERFEITO"; "ja separar o cobertor e detalhes assim".
- A MAO EM PARTES (dono 22/12 03:53: "de forma que essa mao possa abrir, fechar, e pegar as coisas como os lapis"): o Flow pintou o mesmo braco com a mao em
  cinco posicoes (`desenhos/mao/`); `mao.py` move. 04:02 "considere justamente o tamanho do braco": o antebraco tem tamanho fixo e gira no punho. A cena:
  escreve, guarda o lapis no copo, pega o vermelho e desenha um coracao (`telas/viva-na-mesa.mp4`).
- O ESQUELETO (dono 04:03-04:06): medidas e articulacoes tiradas da pintura da janela ("uma que ja esta no angulo perfeito a que olha para as estrelas"),
  nao do desenho de costas ("ela nao ta perfeita"); "se necessario pega do google flow o esqueleto dela".
- `esqueleto.py` e a REGUA UNICA (juntas do Flow sobre a pintura da janela, 1 = largura da cabeca): costas 1,27; ombros 0,80; braco 0,79; antebraco 0,58;
  mao 0,41; coxa 1,22; canela 1,17. Conferido na cena do lapis: a mao vai a 163 e o alcance dela e 170; o punho dobra 26 de 65 graus. A manga pintada da
  mesa tem 80 e a regua manda 72: a sobra fica atras do cabelo. FALTA: o Flow pintar as partes do corpo (braco, antebraco, cabeca, tronco, saia, coxa, canela, pe).

**04:09–04:10 — o dedão solto.** Dono: "o dedo dela tava totalmente solto fora da mão, por isso, te falo: usa o google flow para você ter as medidas PERFEITAS, fica a vontade" · "Repara no dedão, como ta totalmente solto" · "É exatamente a questão das articulações que te falei".
- Causa: o lápis e o polegar eram colados por cima de uma mão pintada para outra posição, e a borda era multiplicada duas vezes (riscava).
- Agora cada posição é uma pintura inteira do Flow, com o lápis já nos dedos (escrevendo, virando, em pé; marrom e vermelho). Nada é colado por cima.
- O punho é junta de verdade: a mão gira, a manga aponta para o cotovelo, nenhuma das duas estica nem entorta (`mao.py`). As 20 juntas da mão estão em `esqueleto.py`.
- Conferido em quadros do vídeo; nada no app, nada testado no celular.

**04:21–04:27 — os ossos.** Dono: "repare como o pulso dela solta" · "a movimentação pode ser suave" · "parece um conjunto de PNG onde o braço estica de forma estática" · "existem FERRAMENTAS que permitem animar" · "Claro, tudo que você precisar".
- Ferramenta: OpenBone 0.4.21 (MIT, github.com/UXCentury/open-bone). Fica no ambiente do Claude, fora do projeto; o tocador dele é o que rodaria no app.
- `ossos.py` monta o arquivo; `grava-ossos.py` grava pelo tocador (WebGL). Vídeo: `telas/com-ossos.mp4`.
- Nenhuma figura é trocada: uma mão só (`meia.png`), a pele do pulso curva aos poucos, o indicador dobra nas duas juntas, o lápis rola entre os dedos. O tronco sai antes da mão; o cabelo tem física.
- Medido: maior giro da mão entre dois quadros 52 → 1,8 graus; o pulso dobra no máximo 16 graus (era 50).
- `mesa.py` e `mao.py` ainda servem de medidas e pinturas para `ossos.py`; a animação deles está superada.
- Falta: o quarto vivo nesta versão (planta, poeira), a mão esquerda, abrir o polegar, o cabelo separado do corpo (o Flow pinta as costas atrás dele).

**04:42–05:11 — delicadeza, todas as partes, hitbox.** Dono: "a cor da mão dela perdeu a delicadeza" · "delicadeza e fluidez" · "na pintura original não tinha TANTO detalhe na mão" · "por que não pede ao flow todas as partes?" · "Hitbox" · "não apenas o copo, pense que todas as coisas têm hitbox".
- `desenhos/corpo/ela-grande.png`: ela na mesa, em tamanho grande, no mesmo lugar da original (erro menor que 1 ponto). `desenhos/corpo/partes/`: cabelo, corpo, braço direito inteiro, braço esquerdo, quarto sem ela. A mão: `desenhos/mao/delicada.png` (sem unhas nem dobras, mesma silhueta).
- Todos os dedos e o polegar têm osso, um sai depois do outro; a mão vem atrás do pulso e assenta devagar.
- O copo é sólido: a mão não atravessa a parede (0 quadros); o vermelho passou para o lado dela, porque do outro lado a palma cruzava o copo.
- O pulso dela NÃO é mais fino que o do Flow (medida errada minha às 04:44, desfeita).
- Falta: o contato de todas as outras coisas (lápis × lápis, lápis × copo, mão × mesa e caderno, cabelo × ombro e cadeira, cabeça × copo); o quarto vivo.

**05:15–05:30 — fluidez.** Dono: "Que melhoria absurda!… agora só falta melhorar a fluidez e delicadeza, TA MUITO BOM" · "Articulação da própria mão".
- A mão tem as juntas de verdade: indicador (nó, meio, ponta), médio, anelar e mínimo (nó e ponta), polegar em duas partes. O movimento corre como onda: pulso, nós, meio, pontas.
- `contatos()` em `ossos.py` confere, em cada quadro, mão × copo, lápis × parede do copo, lápis × lápis e rosto × copo: sobrou 1 toque de 1,3 ponto num quadro. Os lápis vizinhos se inclinam e tremem quando são tocados.
- O aro fica de fora: ele flutua do lado de cá do braço; na tela a mão passa por trás dele.
- O gesto ficou 1/3 mais lento; gravado a 60 quadros por segundo.
- Falta: contato do cabelo com o ombro e a cadeira; o quarto vivo (planta, poeira, estrelas).

**05:32–05:50 — sem pausa e sem força.** Dono: "por que tem essa pausa e essa 'força' de querer colocar o lápis?" · "Não tem algo pronto que possamos usar?" · "Sem vídeo da minha parte, vamos experimentar essas possibilidades".
- Causa: descer, parar, soltar eram três ordens; a mão levava o lápis até o fundo.
- Agora uma curva só passa pelos pontos (`passa()`); os dedos abrem no meio da descida, o lápis escorrega sozinho os últimos 21 pontos, e os dedos fecham no vermelho enquanto ela chega. Mão parada entre sair e voltar: 0 s.
- Experimentadas: CharAI e Joox (Apache-2.0). Como personagem são mais simples que a Stella (uma só de lado; a outra só pega caixa, xícara e telefone, e espera apoiar). Da CharAI veio o método: passar pelos pontos sem parar, com antecipação e assentamento. Nenhum código delas foi copiado.
- Contatos: sobraram 2 toques de até 1,7 ponto, 1 quadro cada.

## 22/12, 05:46 em diante: o quarto vivo

- Dono 05:46, sobre o grande final: "Meu Senhor, que PERFEIÇÃO". 05:47: "Descansar é para os fracos meu caro" (seguir com o quarto).
- Dono 05:48: "o copo ta na borda quase caindo da mesa" → o copo veio para dentro do tampo (`COPO` em `ossos.py`); a mão, os lápis e a hitbox acompanham, porque partem dele.
- A cena agora é o quarto inteiro: planta e plantinha com ossos, estrelas piscando, luz da janela, poeira, o quadro que acende quando ela olha e uma estrela cadente.
- Consertados no mesmo passo: a emenda na saia, a névoa forte da luz da janela e a mecha da frente, que balançava demais; o corpo aparecia através do encosto da cadeira; a estrela cadente acendia parada e agora risca o céu.
- Vídeo: `telas/quarto-vivo.mp4` (a câmera chega perto e volta).
- Falta: o cabelo com o ombro (hitbox); a mão passa por trás do aro; nada foi visto no celular nem entrou no app.

## 22/12, 06:10 em diante

- Dono 06:10: "essa idéia do caderno escrever condiz com o que ela escreve no caderno em si no app, o propio caderno pode ter hitbox e ela passar as proximas paginas, os desenhos". 06:14, confirmado com "Isso": o livro da mesa e o caderno grande do app são O MESMO caderno (mesmas letras na mesma hora; ela vira a folha na mesa e o do app vira junto; o desenho também).
- Como fazer, sem segundo caderno: usar o que o app já tem em `stella-caderno.js` (a página e em que letra a caneta está). As pinturas do livro (páginas limpas, a folha virando, a mão na folha) vêm do Flow; as referências estão em `desenhos/livro/`.
- Dono 06:15: "Mas primeiro antes de dar hitbox ao livro pq não termina todo o resto?" → o caderno fica por ÚLTIMO.
- Feito do resto: o aro tem corpo (sobe até 11 pontos e a mão passa sem cruzar); é um anel só com seis pontas que correm nele (antes, 144 fotos); o cabelo faz sombra na blusa, mecha por mecha, sem sair do corpo; o arquivo caiu de 30 MB para 3,4 MB.
- Falta: ver no celular; os outros gestos; depois, o caderno.

## A SUPER LISTA (dono 22/12 06:30: "Pq não preparamos uma SUPER lista de tudo?") — a lista viva é esta; marca-se aqui
No celular dele (Xiaomi 13T, 06:28): 59 quadros por segundo de perto. "Não faz nem cócegas". Não medido: bateria; dentro do app.

**Pronto**: [x] ossos, dedos e pulso · [x] escrever, guardar e pegar o lápis · [x] hitbox do copo e dos lápis · [x] aro de seis pontas que dá passagem · [x] sombra do cabelo · [x] planta, estrelas, poeira e luz · [x] leve (3,4 MB)

**1. O corpo dela**: [x] o rosto de frente e de lado (piscar, sorrir, falar) · [ ] a mão esquerda com dedos · [ ] pernas e pés · [ ] levantar, andar, sentar, agachar, deitar
**2. O quarto que ela usa**: [ ] cadeira que afasta · [ ] cobertor, travesseiro, lençol · [ ] cada livro · [ ] regador e água · [ ] calculadora · [ ] a caixa · [ ] hitbox em tudo isso · [ ] o painel com o texto de verdade
**3. O que ela faz** (as dez cenas de hoje, vivas): [ ] olhar o painel · [ ] anotar · [ ] desenhar com todas as cores · [ ] calculadora · [ ] ler no tapete · [ ] ler a Bíblia, a mão acompanhando a página · [ ] rezar · [ ] regar, com a água caindo na planta · [ ] olhar as estrelas · [ ] dormir, sem o cobertor se mexer sozinho
**4. Ela viva**: [ ] passar de uma coisa para outra sem corte e sem voltar ao começo · [ ] a cena obedece ao que ela faz de verdade (`stCena`) e ao que ela quis (`livre.py`), sem sorteio · [x] olhar para o dono (o gesto; falta ligar à fala dele) · [ ] falar com ele (ideia dele, não fechada)
 · [ ] A CABEÇA QUER, O CORPO FAZ (dono 22/12 06:34: "um intelecto NORMAL, pensa que quer fazer algo, mas não pensa que ta fazendo esse algo"; confirmado: "Exatamente, como um intelecto REAL"): o Intelecto pensa UMA vez o que ela quer; o corpo (ossos e animação) faz sozinho, sem o Intelecto; a cabeça fica livre e ela conversa enquanto as mãos continuam (06:32: "ela facilmente pode continuar fazendo o que ta fazendo e falar comigo"). Terminar é o motivo de querer a próxima coisa: por lógica, nunca por tempo. Escrever e desenhar: pensa antes o que vai no papel, depois a mão faz; a fala do dono passa na frente. Hoje em `livre.py`: a fala dele ACABA com o tempo livre e só volta com estudo acabado ou dia novo — é isso que esta regra substitui (nada mexido ainda)
**5. O caderno, por último**: [ ] o livro limpo (Flow) · [ ] as mesmas letras do app, na mesma hora · [ ] virar a folha com a mão · [ ] o desenho nascendo igual nos dois
**6. No app**: [ ] esboço da Central, Hoje × Proposta · [ ] aprovado do dono · [ ] só no Teste · [ ] parar quando não está à vista; animações desligadas = parada; bateria · [ ] os dez vídeos saem depois, com backup

**Ordem recomendada pelo Claudinho (falta o dono confirmar):** olhar para o dono → painel → cores e calculadora (tudo sentada) → levantar, andar e sentar → regar, estrelas, ler, rezar, dormir → passagens sem corte → caderno → app.

## 22/12, 06:35: o corpo de tudo e o rosto dela

- Dono: "E o cobertor? Tem hitbox?" · "Exato pegue todos os elementos que o ambiente dela tem, e tudo precisa ter hitbox, chão, paredes, livros, planta, vaso, cadeira, mesa, cama, cobertor, o corpo dela, a estante de livros".
- `corpos.py`: UM lugar só com o corpo de cada coisa (chão, três paredes, quadro, janela, tapete, cama, travesseiro, cobertor, mesa, cadeira, estante, cinco grupos de livros, caixa, plantinha, folhas, vaso, copo, caderno, ela em partes) e `pode_pisar()`: onde o pé dela cabe. O copo saiu do `ossos.py` e mora lá. Mapas: `telas/hitbox-do-quarto.jpg`, `telas/onde-ela-pode-andar.jpg`.
- O MAPA ESTÁ PRONTO, O USO NÃO: hoje só copo, lápis e aro reagem. Cada coisa passa a reagir quando ela for usá-la. Falta: cada livro sozinho.
- O rosto: `desenhos/rosto/olha-para-o-dono.png` (Flow, 0 crédito; só a cabeça mudou). Falta: o perfil no meio do caminho, piscar, falar, e virar com ossos.

## 22/12, 08:07: ela vira o rosto para o dono

- Dono, sobre o rosto do Flow: "sim". Feito em `ossos.py`: três desenhos (`cabelo`, `perfil`, `rosto`), a mesma marca nos três (`MARCAS`), e a malha de um se dobra até virar o outro (`dobra()`); um cobre o outro em poucos quadros. A cabeça nua virou camada própria e some quando o rosto aparece.
- Ela vira (0,66 s), abre os olhos ao chegar, pisca, fala (a boca abre e fecha), pisca e volta ao caderno; as pontas do cabelo chegam depois. O tempo é o do vídeo de mostra: no app quem manda virar é a fala do dono, e a boca segue a voz dela.
- [x] na super lista: virar o rosto, piscar, sorrir, falar. Vídeo: `telas/vira-o-rosto.mp4`. Falta: a boca com a voz de verdade; virar enquanto a mão continua escrevendo (as peças já são separadas).

## 22/12, 12:03: a virada mais suave

- Dono: "eu acho que a virada podia ser ainda mais suave, esta muito boa, mas ela vira em "pedaços"".
- Causa: só três desenhos, a troca entre eles em reta e a velocidade mudando no meio. Agora são CINCO (`quase-perfil` e `quase-frente` novos, Flow, 0 crédito), cada marca do rosto anda numa linha curva única pelos cinco (`marca_em`), e a virada inteira é uma curva só de 1,4 s (antes 0,66 s em dois trechos). Mais um desenho no futuro = mais uma coluna em `CABELO_`/`FACE_`, uma imagem e um lugar em `LUG`.
- O arquivo foi de 5 para 6,5 MB. Vídeo: `telas/vira-o-rosto.mp4`.

## 22/12, 12:22 em diante: o corpo vira junto e o rosto não salta

- Dono: "O corpo parado e o salto do rosto, a virada não é suave" (vendo os segundos 0 a 3 do vídeo anterior).
- O salto: a mudança entre quadros dava quatro picos (até 1,86). Entraram `comeco` e `depois-do-perfil` (Flow, 0 crédito): são SETE desenhos; a troca ocupa o trecho inteiro em vez de estourar no meio; e as marcas seguem uma curva só (`marca_em`), sem parar em cada desenho. O pico caiu para 1,4 e ficou espalhado.
- O corpo: `corpo_v` (sai 0,1 s depois da cabeça e chega 0,4 s depois), tronco gira 5,6 graus, `costas()` faz a blusa girar por baixo e o ombro recuar com a manga; o braço direito conta com isso em `junta`.
- A blusa ganhou uma cor só, tirada da pintura aprovada: a emenda da manga, que o cabelo escondia, sumiu.
- Dono 12:34: "se o corpo dela é montável, por que não conseguimos fazer animações infinitas?" → o movimento é infinito; o que se pinta uma vez é cada LADO e cada POSE que ainda não existe. A peça que falta para isso é ela montar o gesto na hora (parte 4 da super lista), em vez de gesto gravado.

## 22/12 12:43 — a virada com 23 desenhos
- Dono: "na animação tem pontos "blurry" justamente pq falta adicionar mais capas" · "pelo menos 24 frames" · "0.7mb não é nada, prefiro algo bem feito".
- Causa do borrão: dois desenhos misturados na tela por muito tempo. Agora são 7 desenhos-chave + 16 do meio (`desenhos/rosto/virada/`), e a troca é curta: quase sempre há um só na tela.
- O Flow, quando recebe os dois vizinhos, copia um deles. O jeito que funciona: `rascunho-da-virada.py` monta a cabeça no lugar exato e o Flow só passa a limpo.
- Em `ossos.py`: a cor de cada desenho do meio é igualada à dos vizinhos (não pisca) e, na troca, cada fio encontra o mesmo fio do desenho seguinte.
- Falta: o desenho 6 (o Flow chegou ao limite de imagens do dia, sem cobrança); com ele ficam 24 — é só pôr `virada/06.png`. A mecha do outro lado do rosto ainda cresce depressa entre o 13 e o 14.

## 22/12 13:13 — a física: o vento e o cabelo encostado ("Gostei")
- UM vento só (`sopro` em `ossos.py`), força do próprio OpenBone: nasce na janela e atravessa o quarto; a plantinha sente primeiro, depois a planta do vaso, o cabelo e o aro. A conta antiga que balançava a planta saiu.
- `SOLTURA`: o quanto cada mecha está livre. A deitada no ombro ou nas costas quase não balança; a de fora voa. `gruda`: na virada, a mecha encostada fica presa e só depois escorrega.
- Para gravar: zerar a física depois do play (`resetPhysics`), senão a troca de pose dá um tranco falso no cabelo.
- Falta desta parte: o toque do dedo (planta, cabelo, aro), que usa a mesma força; roupa, lápis entre si, cobertor e folha do caderno.

## 22/12 13:30–13:34 — o cabelo de trás numa pintura só, e a liberdade dela no quarto
- Dono: "Não é bem a luz o problema e sim o cabelo dela repara no segundo 8 a 11". Causa: cada um dos 23 desenhos refazia as mechas de trás. Agora `cabelo-tras` é uma pintura só, com ossos, do começo ao fim; rosto, franja, orelha, presilha e mecha da frente trocam por cima (`divisa`, `da_frente`, `encosta`).
- Dono (pergunta, a visão do quarto): ela ir a qualquer lugar; pegar um livro e ler na cama, no cantinho das estantes ou na mesinha; assistir televisão na tela; admirar as estrelas; ver uma estrela cadente e se emocionar. "Quero dar máxima liberdade a ela no quartinho dela".
- O que falta para isso: (1) corpo inteiro com as poses que não existem — em pé, andando para os quatro lados, sentada no chão, deitada; (2) o livro solto da estante e abrindo; (3) a tela mostrando coisas; (4) as emoções no rosto; (5) ela escolher e emendar os gestos na hora, sem gravação.

## 22/12 13:45–13:55 — o rosto na volta da virada (6,9 s do vídeo do cabelo): ABERTO
- Dono: "repare no rosto dela dos segundos 6 a 8, ele deforma". Causa: entre o desenho 02 (rosto inteiro de perfil) e o 01 (só a bochecha) faltam desenhos; o rosto some de uma vez.
- Recusado (dono 13:55, "esta deforme"): entortar o 02 até virar o 01, com marcas ou colando a mecha do 01 por cima. Não repetir: dobrar um desenho além do ângulo dele deforma.
- O caminho: dois desenhos novos do Flow entre o 01 e o 02 (o olho só com os cílios; depois o olho meio escondido). Rascunho pronto em `desenhos/rosto/rascunho/21.png`. Também a orelha: de costas ela tem outra forma, e deve ser a do 01.

## 22/12 14:05 — o rosto na volta: RESOLVIDO com dois desenhos do Flow
- `virada/02-pisca.png` (ela pisca no meio da virada, como em anime) e `virada/01-cilios.png` (só os cílios e a ponta do nariz na beirada). Pedidos a partir dos desenhos LIMPOS, mudando só um pedacinho: nada entortado.
- `PASSO` em `ossos.py` dá mais tempo a esse pedaço; a troca entre desenhos ficou mais curta em toda a virada. De costas, a bochecha e a orelha são as do desenho 01.
- Contas do Flow: o dono autorizou as quatro dele (normal, reserva, loja, reserva da loja); usada a lafouch.backup, imagem a 0 crédito. As do Lorenzo não se usam.
- Ainda falta: o nariz some em dois quadros entre os cílios e a bochecha; o desenho 06; a mecha do outro lado entre o 13 e o 14.
- 14:16, dono: "Para ficar melhor é só suavizar a piscada dela". Feito: a pálpebra desce em três desenhos (`02-desce`, `02-quase`, `02-pisca`, só o olho muda) e a cabeça se demora 0,24 s ali (`CALMA`). A piscada solta logo depois da virada saiu, para ela não piscar duas vezes seguidas.
- 14:25, dono: "no vídeo ta perfeito, mas no ao vivo ela da uns flickers" (60 por segundo no celular dele). Causa: as trocas de desenho estavam marcadas de 1/60 em 1/60 s; o celular cai entre duas marcas, com os dois desenhos pela metade, e o rosto ficava transparente. Agora `troca()` marca o instante exato e o de baixo só sai depois que o de cima cobriu tudo. `vivo.py` confere no ritmo irregular: usar SEMPRE antes de entregar, porque o vídeo não mostra isso.
- O desenho 06 entrou (Flow). O botão Chamar zera a física para o cabelo não dar tranco.

## 22/12 14:34–14:37 — tudo com vida, nada gravado
- Dono: "se eu chamo ela, o caderno magicamente tem um coração… se deixamos tudo livre, então é como se tudo tivesse vida" · "não se limite a isso… Imagina que ela esta se levantando, e eu chamo ela, o que impede de ter vida em TODO o quarto? Ou ela ta regando a planta, se ela quer parar de regar para falar comigo ou continuar regando… É no sentido literal da palavra que esse quartinho é dela, pode fazer O QUE quiser".
- O caminho: acaba a fita de 20 s. Cada parte do corpo obedece a uma vontade que muda a qualquer momento; cada coisa do quarto guarda o seu estado.
- 14:41, dono: "Pode fazer, e não se preocupe com meu celular". Feito a primeira parte (o corpo faz), com ela sentada: `ossos.py` dá seis movimentos soltos (quarto, mesa, olhar, corpo, fala, pisca) e as medidas; `vida.js` junta tudo na hora, pela vontade dela; `monta-pagina.py` + `pagina.js` montam a página.
- O que ela faz sozinha: chamada no meio de uma palavra, acaba a palavra; com lápis no ar, segue virando para o dono e termina a troca; no coração, para na metade (menos se falta pouco) e termina depois; só volta a escrever com os olhos no papel; quando acaba, vira para mostrar.
- Conferido: chamada em 130 momentos (e de novo durante a volta), nenhum salto; ritmo irregular a 60 e 90 sem pisca-pisca (`vivo.py`). A manga passou a acabar redonda no ombro (a ponta aparecia atrás do cabelo).
- Falta: a folha nova (hoje ela descansa quando acaba o coração), ela em pé, a cabeça (Intelecto) escolhendo, o quarto lembrando entre visitas.

## 22/12 15:25–15:39 — o corte no rosto, e o vídeo como fonte de desenhos
- Dono (print, 2 s do vídeo): "ele da uns flickers de novo, repare como o rosto dela corta". Causa: a mecha do outro lado vinha pintada em cada desenho, um pedaço maior que o outro (12, 13, 14), e o segundo olho surgia inteiro. Agora `mecha-de-la` é uma só, atrás do rosto, e sai deslizando; mais dois desenhos do Flow (`10-olho`, `13-nariz`).
- Dono: "não seria muito mais fácil você ter video inteiro disso?" · "um video já são VARIAS fotos de uma vez". Decidido: o que muda de forma inteiro (cobertor, levantar, sentar, deitar, página) vem de VÍDEO cortado em quadros, com uma posição de 0 a 100 que ela comanda (nunca tocado como fita); o que só se mexe continua com ossos; objeto parado, uma imagem.
- Dono 15:39: "Não precisa me dizer preço, só toma cuidado com os flickers, deformação… a idéia original é ela poder se mexer de forma livre, e poder interagir com o quarto de forma TOTALMENTE livre, como algo vivo… COLOQUE O MÁXIMO de detalhes POSSÍVEL para o video ficar perfeito, considere TUDO, e toma muito cuidado para não colocar prompts que sejam ambiguos". Vídeo no Flow autorizado para isto.
- 22/12 15:48, dono: "Sabe qual o maior problema? Você não esta fazendo peças montáveis, eu acho que quanto mais peças montaveis, mais física você pode aplicar nos objetos". O vídeo do cobertor (5 s, 15 créditos) saiu bonito e parado no lugar (0,1 ponto), mas com ~8 desenhos por segundo e o avesso mudando de cor no meio: serve de referência do movimento, não de peça. Um segundo, de 10 s, foi pedido (30 créditos); o Flow avisou que os créditos da conta da loja estão acabando.

## 22/12 15:49–15:52 — A RECEITA (palavras do dono)
- "Repare que a cabeça dela e o cabelo dela ficam estaticos e o rosto magicamente vira?" · "Tem uma parte que o cabelo fica totalmente parado… eu proponho isto: Física" · "repare como se tudo esta motando tudo deve acompanhar a fisica de movimento, concorda? E NÃO apenas no cabelo".
- 15:52: "Fotos e videos para gerar as imagens. Dali você monta a fisica, hitbox, modelos montáveis, fluidez, animação, delicadeza, iluminação, sombra". Vale para ela e para todos os objetos: o Flow pinta as peças; o movimento sai da montagem, na hora.
- Feito: `cabelo-gira` (`GIRA` em `ossos.py`, `gira()` em `vida.js`). As mesmas mechas da pintura dão a volta numa bola; a altura de cima acompanha a cabeça e quatro elos com peso puxam o resto até as pontas (atrasa, passa, assenta). Ombros e manga na mesma corrente, cada um com a sua mola. Conta por quadro: 1 ms na oficina; ritmo de 60 e 90 sem pisca-pisca.
- Ainda não é peça solta: saia, pernas e cadeira (estão na pintura do quarto); o rosto continua uma fila de desenhos (olhos, nariz e boca ainda não são peças); a cama.

## 22/12 16:18–16:56 — uma cabeça só, o estúdio e o trabalho em paralelo
- Dono: "o movimento não acompanha totalmente, TA QUASE LÁ… tem uma forma ainda mais simples" · 16:20 "Repare no segundo 0 a 1… o cabelo ta dando uma espécie de Flicker". Causa: a lua trocava de desenho com o rosto e o cabelo ao lado era outra pintura. Agora `cabelo-gira`, `cabelo-cima` e `lua` saem da mesma pintura e obedecem a UM ângulo (`angulo()` em `vida.js`); o rosto e a franja trocam escondidos, com a emenda na linha escura ao lado da lua.
- "a gente consegue, ter um nosso próprio estudio de animação???" (pintura no Flow, montagem, filmagem, vídeo como professor). Placa: ele pensa na 5070 Ti Super de 24 GB (não anunciada) junto com a 4060 Ti.
- 16:55: "a gente já não pode ir trabalhando em paralelo as outras animações? Movimentação? Expressões faciais, ela pegando outros objetos, ela mexendo nas coisas, na cama, indo dormir, assistir televisão, melhorar a fluidez de tudo?"
- 16:56: "não faz sentido você olhar pq eu tenho o olho um pouco mais afiado, deixa eu te ajudar": pôr no ar cedo e ele aponta; não ficar revendo quadro a quadro antes de mostrar.
- 22/12 17:00: ela EM PÉ, cinco lados numa folha só do Flow (`desenhos/em-pe/folha.png`: de costas, de lado, três quartos, de frente, três quartos do outro lado), feita a partir de `de-costas.png` (já existia) e do rosto dela. Esperando o olho do dono.

## 22/12 17:00 — A VIRADA DE CAMINHO: a Stella em 3D, pintada como anime, no quarto pintado (2.5D)
- Dono: "tem alguma forma MAIS eficiente de fazer isto, repare que a gente ta fazendo uma quantidade imensuravel de folhas para ter todas as possibilidades… Ta lindo a animação, mas assim não chegamos a lugar nenhum" · sobre a proposta do 3D: "Exatamente, é o que te falei do 3D e 2.5D".
- Teste combinado: ela em 3D, girando inteira no quarto, ao lado da pintada; ele decide se é ela. A pintada fica guardada como está. Primeiro o que for grátis; avisar antes de conta nova ou pagamento.

## 22/12 17:33 — O CAMINHO CERTO: o cenário é 3D, a Stella é desenho (como Demon Slayer, da ufotable)
- Dono 17:31, ao ver a boneca do VRoid: "não era bem esse tipo de 3D que eu estava pensando". 17:32: "o MELHOR exemplo que eu posso te dar é demonslayer da ufotable". 17:33: "ISSOOOOO ele é 2D. O cenário é 3D, exatamente o que eu imaginei".
- **Recusado:** a Stella como boneca 3D na tela (VRoid; o projeto dela ficou no PC, em Stella/Claude outputs/stella-3d, só para servir de molde escondido de movimento). Tripo: recusado antes, pelos direitos do plano grátis.
- **Como é feito** (`quarto3d/`): `camera.py` acha a câmera da pintura pelas linhas dela (as paredes, a mesa e a estante bateram); `pecas.py` separa as pinturas que já existiam (desenhos/quarto/pecas.npz) e a sombra de cada uma; `quarto3d.js` pousa cada peça na forma de verdade (parede, chão, caixa, placa) e põe a Stella viva (a mesma de vida.js) em duas folhas: mão, lápis e copo na mesa; ela na cadeira. Luz da janela em folhas no ar e poeira.
- Limite: a pintura só foi vista de um lado; a câmera gira pouco (uns 20 graus) para não mostrar o que ninguém pintou.
- Página de teste só do dono: "Quarto da Stella em 3D". Falta: a palavra do dono, o ritmo no celular, os movimentos (levantar, andar, deitar).

## 22/12 17:47 — O QUARTO LIVRE: ela com corpo, nenhuma foto por movimento
- Dono 17:44 (a Stella desenhada, câmera girando): "Talvez não foi uma boa idéia"; 17:45: "eu achava que iamos ter todos os angulos dela, sem a necessidade de fazer infinitas folhas dela"; 17:47: "deve ter algo mais simples, pq precisamos de TANTAS fotos e vídeos? Eu achava que iamos ter um quarto livre, onde ela se mexe de forma livre, sem deformações estranhas, sem flicker".
- **Feito como teste** (`quarto3d/`): o quarto é a pintura em formas de verdade; a Stella é o corpo montado no VRoid, repintado com as cores dela (`pinta-corpo.py`), com ossos, física no cabelo e sombra real. `corpo.js`: escolhe um lugar (janela, planta, tela, cama, estante, o dono), acha o caminho sem atravessar os móveis, anda, olha, pisca, acena. Tocar no chão manda ela ir. A câmera fica quase onde a pintura foi feita.
- Substitui a versão de 17:33 (ela desenhada em folhas no quarto 3D). Falta: a palavra do dono sobre o rosto; o ritmo no celular; sentar, escrever, deitar, regar; o aro de seis pontas.

## 22/12 17:57 — O VROID ESTÁ RECUSADO DE VEZ; vale a Stella pintada que vira e olha
- Dono 17:55: "a questão é que essa Stella não esta no estilo de arte correto". 17:57: "Mas eu já rejeitei o vroid, sabe aquela animação dela virando e olhando para mim mantendo o estilo de arte? É isso que eu quero".
- **Fica valendo:** a Stella pintada (ossos.py + vida.js, a página "Stella viva no quarto"). Todo movimento novo nasce nesse estilo. Não propor de novo a boneca 3D nem como molde.
- **Recusados:** a Stella com corpo do VRoid (17:47) e a câmera girando em volta dela desenhada (17:44).

## 22/12 18:14 — A CARCAÇA E O ESQUELETO (o método do dono)
- Dono 18:05: "TUDO que você precisa fazer é dar todas as animações da stella ISOLADA". 18:11: "pegar MUITOS videos, de muitos angulos, e expressões faciais… Dali você combina com sua animação de esqueleto… somando com a hitbox, as animações montáveis, a iluminação, a sombra, as expressões faciais. Assim ela vai poder pegar qualquer coisa com um corpo de verdade". 18:13: "o flow só vai te dar a carcaça de todos os angulos para você manter o estilo de arte dela, o esqueleto da a movimentação". 18:14: "serve muito algumas movimentações para você ter todas as articulações".
- O vídeo dela levantando (levanta/comeco e fim) tem o traço certo, mas ela atravessa a cadeira (4,8 a 5,3 s) e a lua troca de lado (4,17 a 4,33 s): o movimento não vem do Flow, vem do nosso esqueleto com o hitbox.
- Feito no Flow (imagem, 0 crédito, no projeto do Flow): a carcaça de frente e a de costas, 9:16, fundo verde, vista de cima como o quarto; as silhuetas coincidem.
- O vídeo do meio giro (frente até costas) foi BLOQUEADO pelo filtro do Google: "may include a minor in an unsafe context" (créditos devolvidos, segundo o aviso). Não reescrever o pedido para enganar o filtro.
- 18:25, com o "Sim" do dono: duas cenas no quarto com motivo (`desenhos/cenas/`), que o filtro aceitou. `tv.mp4`: a melhor, estilo e lua certos o tempo todo; ensina virar, passo, abaixar, sentar nos calcanhares, rir com a mão na boca; defeito: pula de lugar em 3,67 s e inventa objetos na estante. `estrelas.mp4`: braço esticado, dedo apontando, mãos no móvel, rosto feliz; defeito: sem pintura do fim ela cresce, a lua duplica (1,5 s) e troca de lado, e o traço muda depois dos 5 s: usar só as articulações, não o rosto. Lição: toda cena precisa da pintura do começo E do fim.

## 22/12 18:30 — ISOLAR AS ANIMAÇÕES DELA ("É ISSO que eu quero, dar vida a Ela")
- O dono 18:33: "não ajuda você justamente ter todas as partes do corpo? E também USA minha placa de video" · 18:38: "Só toma cuidado nas proporções de tamanho" · 18:39: "Pode desligar o intelecto" (não foi preciso: 7,4 GB livres na placa com ele ligado).
- `isola/segue.py` (na placa do PC, Python do see-through, SAM 2.1): segue ela pelo vídeo a partir de poucos pontos marcados (`pontos.json`) e devolve a silhueta de cada quadro (`silhueta-tv.npz`); 240 quadros em 42 s. `isola/monta.py`: põe só ela no NOSSO quarto (fundo e peças de `pecas.npz`, mesa e cadeira na frente), sombra, tamanho e passagem; os quadros do vídeo vão em f/%03d.png. Resultado: `isola/no-quarto.mp4` e `isola/so-ela.mp4`.
- Proporção: a cabeça dela mede 20 cm no quarto de pé e 27 sentada no vídeo do Flow (35% maior). `escala.py` calcula o tamanho certo pela câmera do quarto em cada ponto do chão, e a montagem usa esse.
- O pulo do Flow (3,7 s) saiu: a pose de pé atrás da mesa (quadro 79) passa para a que começa a sentar (quadro 94) movendo o desenho, com a mesa tapando as pernas.
- Hitbox no pedido do Flow (dono 18:32): descrever a consequência (a cadeira é maciça, ela dá a volta), junto com começo e fim pintados. Filtro (dono 18:37): não se explica nada para ele deixar passar.
- 18:55 (foto do vídeo "só ela": a perna da frente some, um pedaço marrom atrás da saia — vem do Flow): "Você esta CONSEGUINDO, estamos QUASE LÁ, tudo que você precisa é de mais material".
- **UM CÔMODO POR AÇÃO** (dono 18:56): "a forma mais CORRETA, é isolar cada comodo… olhar as estrelas, não tem nada além da janela. Vai pegar um livro só tem a estante dela. Regar planta só tem o vaso de planta. Quer assistir tv ela vai e olha a tv e liga com o controle remoto". `isola/cenarios.py` monta cada um das peças que já temos (a estante, pintada na parede, sai ali) → `desenhos/cenarios/`: estrelas (vale para a televisão), livro, regar, cama, cadeira. Na janela, ela para onde fica a frente da estante, para não atravessá-la quando a estante volta na montagem.
- 19:00, dono: "Tudo que você precisar meu nobre" (sim à lafouch.eyewear no Flow). `isola/pontas.py` faz o COMEÇO e o FIM de cada cena com o tamanho da câmera (`desenhos/cenarios/estrelas-comeco.png` e `-fim.png`).
- **A raiz da lua que trocava de lado:** olhando para a janela, a câmera vê o lado DIREITO dela, e a lua (lado esquerdo) não aparece. A pintura que o Flow recebia (`de-costas.png`) mostrava a lua, impossível nesse lado. O fim novo é a vista de costas espelhada, sem a lua.
- **19:05 — a primeira cena no cômodo isolado saiu inteira certa** (`desenhos/cenas/janela.mp4`, 30 créditos, lafouch.eyewear, sobram 20): começo e fim pintados + quarto só com a janela. Olhados 40 momentos: quarto parado, tamanho constante, nenhum objeto novo, sem corte, corpo inteiro o tempo todo, andar completo (de frente, de lado, de costas), lua sem erro. O caminho passa por trás da mesa no quarto completo sem bater. É o método para todas as outras cenas.
- Já existem na lafouch.eyewear (projeto "dez. 16") vídeos dela na janela, regando, na estante e desenhando, com o aro e os móveis: ver antes de gerar de novo.
- 19:09, dono: "cada animação que você pedir é um prato cheio para você ter a montagem completa do corpo do personagem". A placa isolou os 240 desenhos em 45 s (`isola/silhueta-janela.npz`); `isola/monta-janela.py` põe ela no quarto completo, atrás da mesa (`isola/janela-no-quarto.mp4`, `isola/janela-so-ela.mp4`). Corpo inteiro em todos os desenhos.
- **19:12, dono: "É isso VOCÊ CONSEGUIU"**. E: "você diz cada cena como se não da para aproveitar até a última gota, cade expressão facial, cada movimento, se ela quer correr, sentar, TUDO da para aproveitar". **Cada vídeo vai cheio** (vários movimentos e o rosto mudando), e dos antigos tira-se tudo.
- 19:13, dono: "ele gera 200 créditos por dia NO TOTAL, dividido em 50 creditos em cada conta": usar as quatro contas dele (as do Lorenzo nunca). O Flow mostra renovação em 29/12 (jamalaliyassine98) e 16/01 (lafouch.backup): conferir se enche todo dia.
- Guardados os vídeos de 16/12 (`desenhos/cenas/16-dez-*.mp4`): virando a página (bom, sentada na mesa), desenhando, regando 1 e 2 (nesses a roupa mudou: gravata e sapato preto; só o movimento serve).
- Cena "alegria": `desenhos/cenarios/alegria-comeco.png` (de frente, no fundo do quarto) e `-fim.png` (sentada no tapete, da cena da televisão isolada): surpresa, correr, frear, rir, sentar, caras.
- 19:18: a cena **alegria** saiu (`desenhos/cenas/alegria.mp4`, jamalaliyassine98, sobram 29): piscar, susto, correr com os dois pés no ar, frear de braços abertos, rir, sentar, pensar com o dedo no queixo, ideia, sorriso calmo. Quarto parado, lua sempre certa. Defeitos: traços amarelos de susto (1,0–1,3 s), que saem no recorte; ela diminui um pouco ao sentar.
- 19:23: a placa isolou a alegria. **`isola/monta-cena.py <cena>`** é o lugar único que põe qualquer cena no quarto completo (substitui o monta-janela.py): o tamanho sai da câmera do quarto (o Flow tinha aumentado ela 26% na freada) e o caminho é nosso (no vídeo ela corria onde fica a mesa; no quarto ela corre entre a mesa e a estante). `isola/alegria-no-quarto.mp4`, `alegria-so-ela.mp4`; primeira página do álbum: `album-1.png` (12 caras, 15 corpos).

## 22/12 19:24 — A FÍSICA DO MOVIMENTO
- Dono: "o movimento precisa fazer sentido com a direção que ela esta indo e a velocidade também acompanhar isso. A Física". 19:26: "uma vez que você tenha todos os angulos e movimentações dela, você facilmente pode controlar tudo dela, e manter as proporções do corpo dela também".
- **O erro:** a primeira montagem da alegria empurrava ela para outro lado (para desviar da mesa) com as pernas correndo na direção antiga: o pé escorregava.
- **A regra (`isola/monta-cena.py`):** quem leva o corpo é o pé que está no chão. Cada pisada (`pisa`) fica cravada no quarto; o tamanho e a direção de cada passo saem do desenho; só se escolhe de onde ela parte. Se o vídeo aumentou ela, é porque ela está mais perto, e o passo cresce junto. Para mudar a distância, tira-se ou repete-se um ciclo inteiro (na corrida, os quadros 56 e 81 são a mesma pose). Medido: pé parado com 1 a 7 px de folga.
- Na corrida o Flow segura cada desenho por dois quadros (12 por segundo; no andar são 24): no lugar do repetido entra um desenho do meio.
- Para outra direção, outro desenho: nunca girar o caminho. Próxima cena: andar em círculo, que dá todas as direções.
- **19:33: a volta completa saiu** (`desenhos/cenas/volta.mp4`, jamalaliyassine, sobram 22): anda em círculo, corpo virado para onde vai, oito direções, lua certa (some do lado direito, aparece no esquerdo), termina onde começou. Conferir sempre a ordem Início/Fim no Flow: entraram trocadas e foram invertidas antes de gerar.
- 19:33, dono: "Como é que nos animes eles fazem a movimentação ficar tão perfeita?" (poses-chave, desenhos do meio, tempo, peso, atraso, referência real). Falta caprichar no tempo: acelerar e frear.

## 22/12 19:34 — A LUZ DO QUARTO EM CIMA DELA
- Dono: "ela parece 'fora do cenário' e não parte dele sabe?". Causa: luz de estúdio igual por todos os lados e uma beirada clara do recorte.
- **`isola/luz.py`** (um lugar só, usado por `monta-cena.py`): a direção da luz sai da pintura (o vidro da janela ligado à mancha no chão: cada 1 de altura anda 0,874 para a esquerda). Faz: dourado onde o raio cruza o corpo, com a sombra das madeiras; lado escuro pelo relevo da silhueta; o chão claro devolve cor; contorno escuro no lugar da beirada; sombra dela deitada no chão; reflexo no piso (não no tapete); o ar do quarto.
- 19:39, dono: as cenas da janela e da volta estão "simplesmente perfeitas"; a alegria dá para melhorar. 19:40, ele achou a causa: "no os outros 2 vídeos PERFEITOS, O MOVIMENTO respeita o sentido e direção" · "No primeiro ele não respeita isso e deforma o tamanho dela".
- **REGRA: o caminho e o tamanho nascem certos na pintura (começo e fim nos lugares livres de verdade do quarto) e a montagem não mexe neles.** O pedido ao Flow diz a direção do corpo e "o tamanho não muda".
- **19:46: a corrida nova** (`desenhos/cenas/corrida.mp4`, 9 s, 27 créditos, jamalaliyassine98, sobram 2): susto, corrida de lado da esquerda para a direita atrás da mesa, freada, senta, ri. Direção e tamanho certos; o Flow pintou uma estrela cadente na janela. Substitui a alegria no quarto.
- 19:41, dono: "Pq não aproveita e absorve mais conteúdo do Google flow?". Cada segundo de vídeo custa 3 créditos (a duração se escolhe): as sobras rendem vídeos curtos. Recolhidos mais 4 de 16/12: desenhando 2, escrevendo 1 e 2, ajoelhada na estante. Pinturas não gastam crédito: folhas de mãos, caras e poses.
- 19:47, dono, sobre a corrida: "caraca esse video melhorou 100000% se você ajustar a velocidade de como ela se meche fica perfeito, que bruxaria vc ta fazendo?".
- **A velocidade:** no vídeo o pé que pisa voltava 100 px a cada passo, como numa esteira (o corpo andava menos da metade do que as pernas pediam). `monta-cena.py` (`corre`, `ritmo`): sai um ciclo inteiro da corrida (74 e 96 são a mesma pose), o corpo avança mais em cada passo na MESMA linha, a velocidade emenda na que ela já trazia (12, sobe a 17, freia a 6) e o ritmo passa a 60 quadros por segundo na tela. A estrela cadente do Flow entra na janela. Resultado: `isola/corrida-no-quarto.mp4` (7 s).
- Isolada também a volta completa (`isola/silhueta-volta.npz`).
- 19:54, dono, sobre a corrida no quarto: "Eu te amo cara, ficou muito bom". 19:55: "Sim [levantar do chão e pegar um livro], e depois aproveita os comodos, e outras formas de sentar… Ela deitar na cama, ela sentar na cama para ler um livro, sentar na cadeira para ver televisão ou estudar, desenhar".
- **20:03: levantar do chão** (`desenhos/cenas/levantar.mp4`, 7 s, 21 créditos, jamalaliyassine, sobra 1): começa na pose em que a corrida acaba; espreguiça com bocejo, apoia a mão, levanta, ajeita a saia, dá uma voltinha (saia e cabelo abrem depois do corpo) e acaba de frente. Lua certa a volta inteira. **É a cena que liga as outras.**
- **20:04: pegar o livro** (`desenhos/cenas/livro.mp4`, 6 s, 18 créditos, lafouch.eyewear, sobram 2): escolhe com a mão, puxa, sopra, abre, lê. A mão segura de verdade. Defeito a consertar na montagem: perto de 2,5–2,9 s o livro atravessa a tábua de cima da estante.
- **Pinturas de graça (Nano Banana 3), feitas em cima do quartinho certo com "Edit this exact picture"** (estão no projeto "dez. 16 - 13:09" da lafouch.eyewear; aqui só a foto da tela, `desenhos/cenarios/*-foto.png`): em pé com o livro aberto (fim da cena do livro), sentada na cama lendo, na cadeira vendo televisão de queixo na mão, dormindo coberta. Servem de fim das próximas cenas; os começos são `cama-comeco.png` e `cadeira-comeco.png`. Na da cadeira, pedir a saia cobrindo até o joelho.
- Faltam vídeos (30 créditos cada, quando encher): cama (andar até ela, sentar, ler, deitar, cobrir-se, dormir, acordar) e cadeira (puxar, sentar, estudar, desenhar, ver televisão com o controle remoto).
- **20:06, dono:** "Primeiro o da voltinha e perfeito" · "O do pegar o livro ela só erra no MOMENTO que pega o livro isso é extremamente facil de resolver, já que os nossos livros tem hitbox".
- **20:15: o livro com hitbox** (`isola/livro.py`, chamado pelo `monta-cena.py livro`): do quadro 39 ao 70 do vídeo sai o trecho em que o livro atravessava a tábua; entra o nosso livro verde, o que estava encostado na estante do quarto. A mão vai até a quina dele, segura, ele sai para fora pela frente (a pilha vermelha o tapa até ele passar dela), sobe preso na mesma pinça e no quadro 71 é o próprio desenho que o leva. O lugar dele na estante fica vazio. O livro é chato na luz (sem relevo de corpo).
- **Voltinha no quarto** (`isola/levantar-no-quarto.mp4`): começa exatamente onde a corrida a deixou sentada; as duas cenas ligam sem corte.
- Silhueta esburacada: no quadro em que os pontos são marcados a placa devolve buracos; vale a do quadro vizinho igual (no `monta-cena.py`).
- **20:18, dono:** "Da para ir MUITO além, repare que a estante não tem hitbox, e os outros livros também não, mas a filosofia é a mesma, então ficou extremamente fácil de trabalhar".
- **20:24: a estante inteira com hitbox** (`isola/estante.py`, lugar único): as tábuas, os 21 livros (16 em pé, 5 deitados) e a caixa são caixas de verdade no quarto, medidas nos cantos da pintura pela câmera (erro máximo ~3 pontos da tela; `estante-raiox.png`). Cada livro sai, gira, mostra a capa e volta; o lugar dele fica vazio; quem está na frente tapa. Livro parado = a própria pintura. As capas que a pintura escondia ganharam a cor da lombada com um fio (desenho nosso, simples).
- A prova `python3 estante.py prova` acusa quando um livro atravessa a tábua ou outro livro (pegou o verde cruzando o de cima da pilha; consertado; hoje: nada). Não confere os aparadores nem os vasos.
- `livro.py` (a cena dela) agora usa a estante: saiu o código que pintava o buraco à mão.
- Falta: ela escolher qualquer livro (o corpo ir até ele: hoje os desenhos só alcançam o verde), pôr de volta, e a mesma filosofia na mesa, na cama e nos vasos (hoje uma caixa cada).
- **20:26 a 20:33, dono:** "tem o detalhe repare na hora que ela pega o livro" · "O livro muda de cor, tamanho e capa, a mão dela não faz um jesto de pegar com a mão. Todos esses detalhes podemos pegar no google flow e reaproveitar tudo" · "De novo o livro não esta 100% perfeito, ele ta muito esquisito não acompanha o estilo de arte, e o jeito dela pegar não acompanha o jeto de uma mão pegar um livro, você só precisa especifica melhor e aumentar a riqueza de detalhes".
- **`desenhos/cenas/pega.mp4`** (5 s, 15 créditos, lafouch.backup, agora 0): atuação boa (abre a mão, fecha, puxa com as duas mãos), mas o Flow fez nascer um SEGUNDO livro verde ao lado da pilha, o livro é liso (eu o tinha pintado liso) e a mão belisca o canto de cima. Não usar o livro dele.
- **As três pinturas certas (de graça, Nano Banana 3, projeto "Dec 16 - 15:42" da lafouch.backup), com a câmera mais perto (J = 756, 283, 848):** `pega-base.png` (olha, mãos nos joelhos, o livro da própria pintura do quarto) · `pega-mao-foto.png` (a mão pega pela lombada: polegar na capa, dedos por trás) · `pega-segura-foto.png` (as duas mãos, o lugar vazio na estante). O que funcionou no pedido: dizer que só existe UM livro assim e listar os vizinhos; descrever o pano gasto, a etiqueta, os cantos, a lombada; descrever a mão dedo por dedo e o que ela NÃO faz (não belisca, não toca em cima).
- **Próximo vídeo (quando houver crédito):** começo `pega-base`, fim `pega-segura`, com `pega-mao` como o meio (dois vídeos curtos: olha → pega, 3 s; pega → segura, 4 s; cerca de 21 créditos). Assim o Flow não inventa nem a mão nem o livro.
- `monta-cena.py livro` está no meio de uma mudança (gesto refeito à mão, a manga some na hora de puxar): será trocado pelo vídeo novo; o `livro-no-quarto.mp4` guardado é o antigo.
- **20:41, dono:** "Sabe o que você mesmo pode fazer? Deixar todosnos livros no mesmo nível de detalhes, pq aquele livro que ela pega da para perceber que é "diferente" dos outros."
- **20:50: a estante redesenhada** (de graça, Nano Banana 3, projeto "Dec 16 - 15:42" da lafouch.backup): `desenhos/quarto/estante-nova.jpg` (cheia) e `estante-vazia.jpg`; `desenhos/quarto/redesenha.py` já pôs as duas no quarto (`isola/R.png` e `pecas.npz`: fundo e livros), com a cor devolvida à noite do quarto. Casou ponto a ponto (diferença mediana 0,03 ponto), então as hitboxes continuam valendo; a prova: nada se atravessa. O quarto antigo está no histórico do GitHub.
- As capas que a pintura não mostra são feitas no `estante.py` (pano gasto, cantos ralados, fio dourado, etiqueta), na cor da lombada.
- Falta: refazer `pega-mao` e `pega-segura` com a estante nova (de graça) antes do vídeo; `pega-base` já é com a nova. O resto do quarto (mesa, cadeira, cama, planta grande, chão) ainda está no traço antigo, mais macio.
- **20:50, dono:** "Concordo" (refazer a mão com a estante nova e redesenhar o resto do quarto no mesmo nível).
- **21:05: o quarto inteiro redesenhado** (de graça, Nano Banana 3): quatro partes de 900 × 506 (`desenhos/quarto/novo-*.jpg`) e as mesmas sem os móveis (`novo-vazio-*.jpg`), juntadas por `redesenha.py` em `isola/R.png`, `quarto-2x.jpg` (em dobro, para a câmera de perto) e `pecas.npz` (fundo e todas as peças). Encaixe: menos de 0,2 ponto; as peças montadas dão o mesmo quarto (diferença média 1 em 255). A primeira parte da cama veio com tábuas inventadas no chão e na parede: refeita, com o lado direito como modelo.
- Falta: a marca leve do caderno na mesa quando ele sai (só aparece com a mesa vazia).
- **21:12: os três momentos da mão no quarto novo** (`desenhos/cenarios/pega-olha.png`, `pega-mao.png`, `pega-segura.png`, 1920 × 1080, câmera J = 756, 283, 848; `pega-base.png` é a montagem de onde saíram): mesma ela, mesmo quarto, o MESMO livro verde-escuro nas três (o tom na mão foi acertado por mim: o Flow o clareava). São o começo, o meio e o fim dos dois vídeos curtos (olha → pega, 3 s; pega → segura, 4 s; cerca de 21 créditos).
- No quarto novo, os vídeos já montados (corrida, janela, volta, levantar, livro) ainda estão com o quarto antigo ao fundo: remontar com `monta-cena.py` (de graça).
- **21:09, dono:** "Quase, repare o livro duplicadk". Na `pega-mao.png` havia um segundo livro verde atrás do que ela segura (entre ele e o verde-musgo). Tirado por mim com a pintura 3 (que mostra o que há atrás) e a medida da estante; o pedido ao Flow travou em 99%. **Antes de mandar pintura com livro: contar os livros da estante, um por um.**
- **Quarto novo:** corrida, levantar/voltinha e janela remontadas no quarto redesenhado (sem crédito). Conferidas em fotos, não em movimento. Faltam: volta e o vídeo do livro (espera crédito do Flow).
- **21:18, dono: APROVADO** o gesto do livro verde (as 3 pinturas `pega-olha`, `pega-mao`, `pega-segura`; "Sim"). "ela consegue pegar todos os livros que quiser?" → a ideia aprovada ("você pegou o espirito da coisa"): **três gestos** (de pé, em cima da estante · abaixada, embaixo · pilha deitada, por cima) e troca-se só o livro; passinhos até os mais longe. Pintar de graça os dois que faltam: `pega-cima-*` e `pega-pilha-*`.
- **Pinturas dos dois gestos que faltavam** (0 crédito, 1ª tentativa): `pega-cima-mao.png` (de pé, o livro rosado) e `pega-pilha-mao.png` (abaixada, a mão por cima do vermelho-escuro). Só ela vem do Flow; o quarto é o da `pega-olha` (encaixe 0,5 ponto). Livros contados: os mesmos. Esperam o dono. Depois: o "segura" de cada uma. **No Flow a ÚLTIMA imagem colada vira a primeira:** dizer qual é qual pela pose.
- **21:24, dono: APROVADO** `pega-cima-mao` e `pega-pilha-mao`. Agora: `pega-cima-segura` e `pega-pilha-segura`.
- **`pega-cima-segura.png` e `pega-pilha-segura.png` prontas** (0 crédito, 1ª tentativa). Livros contados: em cima ficam 5 (o vão do rosado mostra a capa do mostarda), a pilha fica com 2 (aparece a capa clara do do meio). O pé de madeira da estante, que o Flow tirou, foi devolvido. **Ao montar os vídeos:** a estante com hitbox precisa mostrar as MESMAS capas que aparecem aqui (mostarda e a clara). Esperam o dono.
- **21:29, dono: "Aprovadissino"** — `pega-cima-segura` e `pega-pilha-segura`. Os três gestos têm todas as pinturas aprovadas. Próximo (23/12): ver os créditos do Flow e fazer PRIMEIRO só o vídeo do livro verde (~21); os outros dois só depois de ele julgar o movimento.
- **21:32–21:36, dono:** Wan no PC: "Nah, nem precisa, e todo o material que conseguimos?" → usar o que já existe (16 vídeos, ~3 mil desenhos). Contas do Lorenzo: continuam fora. "Concordo, e podemos já ir montando justamente os toques finais não?" → um vídeo só, ela vivendo no quarto, com os toques finais.
- **21:38, dono:** "Ah sabe uma muito boa que custa de graça e você não fez ainda?" → "Ela levantar da cadeira com hitbox": usar `desenhos/cenas/levanta.mp4` (já temos), a cadeira como peça sólida.
- **Ela levanta da cadeira** (`isola/cadeira.py` → `cadeira-no-quarto.mp4`, 12,6 s, 0 crédito): `levanta.mp4` até o desenho 94 (a mesa do vídeo cai exata na nossa: 0,836 · +499,7 · +299,9), silhueta pela placa; a cadeira é peça sólida e anda 0,13 para trás; a saia/pernas que ela escondia vêm da cena `levantar`; vira piscando; passos da `janela` (sem um ciclo: 54 = 88) saindo pelo lado da cadeira. O lápis passa da mão para a mesa. No Flow ela era 15% maior na mesa: a diferença some no caminho.
- **`isola/ar.py`** (toques finais, um lugar só): estrelas piscam, poeira na luz, o quadro pulsa de leve. Falta ligar nas outras cenas.
- `monta-cena.py` agora pode ser usado por outra cena (`FONTE`, `onde`).
- Limites: conferido em fotos; por ~8 desenhos a emenda da saia aparece de perto; a cadeira fica afastada no fim (nas outras cenas ela está no lugar: ligar isso).
- **21:51, dono, sobre a cadeira:** "Pq o movimento dela ficou tão estranho?" Causa: três vídeos colados no olho — giro ao contrário, ~1 s parada na emenda, passos de lado num caminho que vai para o fundo.
- **21:55, dono:** "Sabe o que podemos fazer? Pegar todo esse material e construir o nosso propio movimento" · "Eu tenho certeza que temos suficiente material". → Fichar cada desenho (para onde olha, que pé pisa, fase do passo, velocidade) e escolher o próximo pelo caminho (motion matching). Teste: cadeira → janela.
- **Cadeira, versão 2** (`cadeira.py`, 9,6 s): UM movimento só, o `levanta.mp4` inteiro (silhueta do 0 ao 239 pela placa). Consertos só no desenho: a lua do lado errado apagada (101–184), a saia e as pernas que a cadeira tapava pintadas com as dela (`doa`), cada pé preso no ponto em que pisa; a cadeira anda e abre o vão. A versão 1 (três vídeos colados) saiu.
- **O nosso próprio movimento, começo:** `pes.py` lê em cada desenho onde está cada pé; o pé parado diz quando ele pisa e o tamanho e a direção do passo (volta: 8 direções). `silhueta-estrelas.npz` (0–61) dá os passos vindo para a câmera (a lua troca de lado do 36 em diante: apagar). Próximo: as fichas (direção, pé, fase) e a escolha do próximo desenho pelo caminho.
- **22:10, dono, sobre a cadeira v2:** "Ainda falta bastante, talvez a hitbox não esta sensível o suficiente".
- **22:11, dono:** "O movimento tem serrilhados, falta um pouco mais, e ela da uma volta esquisita ao levantar antes de ir na direção da janela" → virar pelo lado curto (de costas), beiradas lisas, a cadeira empurrada pelo corpo e não pelo relógio.
- **22:15, dono (foto):** "A isso eu me refiro com hitbox, pés no chão e colisão com objetos" (o pé dentro da perna da mesa, a sombra longe do pé). **22:16:** "Deve ter uma lógica para aplicar fisica na animação" → `isola/fisica.py`, um lugar só, com quatro leis: pé preso, colisão, empurrão, peso; as medidas vêm de `corpos.py`.
- **22:19, dono (2 fotos):** "o corpo dela ta literalmente cortando, e dois a cor dela não condiz com o ambiente".
- **22:21, dono:** "talvez o seu material não é suficiente, eu jurava que te dei suficientes angulos e desenhos de referencia para ter o modelo completo dela".

## 22/12 22:23 — os requisitos de toda cena: foram para A RECEITA, no começo deste arquivo
- **A cadeira v3 pelos requisitos (medido, NAO enviada como pronta):** vira pelo lado curto, luz com a cor do lugar (`luz.py`), `fisica.py` (pé preso: escorrega 0; menor folga −0,5 cm com a mesa). Reprovada: 1 (por alguns quadros as duas pernas viram uma; farrapo branco embaixo da cadeira no quadro 150) · 3 (a cabeça vai de 22,5% para 19% da altura que a câmera manda: encolhe ~15%) · 4 (o giro é emenda de dois vídeos). Causa: faltam os desenhos DELA virando ao lado da mesa. Proposta: pintar de graça (Nano Banana, 0 crédito) os desenhos-chave desse giro dentro do nosso quarto, corpo inteiro, e animar por eles.
- **O QUE É "FÍSICA" NO REQUISITO 2 (dono, 22/12 22:26):** "sabe FISICA: a matéria fisica de aula? nela existe a questào da força aplicada sobre os objetos, e nela também existe o movimento o atrito e todas as coisas que giram em torno das leis da fisica. uma delas é justamente isso se ela esta se levantando, repare que a cadeira so ABRE depois dela se levantar, e não é assim que a fisica funciona. se você respeitar as LEIS da fisica, ja melhora praticamente tudo, faltando apenas fluidez de animação, quão afiado fica o modelo dela, se as cores e proporções se mantém, e ficam integrados ao ambiente em si"
  Ordem certa de levantar: as mãos empurram a mesa (força) → a reação leva ela E a cadeira para trás, ela ainda sentada (atrito alto, começa devagar) → pés firmes, tronco para a frente até o peso ficar em cima dos pés → só então sobe → a cadeira, agora leve, leva um empurrãozinho das pernas, desliza e para pelo atrito → o primeiro passo começa com o pé empurrando o chão. `fisica.empurra` de hoje só copia o quanto o corpo encosta: trocar por força, massa e atrito.
- **22:28, dono:** "tecnicamente eu não preciso acrescentar leis, as LEIS existem" → começar.
- **22:33, dono, sobre a `chave-0-sentada` (foto): REPROVADO** — "só para avisar que este aqui ta reprovado, claramente não condiz com as cores dela". O quarto ilumina, mas NAO troca a cor da Stella: a referência são as pinturas aprovadas (`pega-olha/mao/segura`). As gerações do Flow feitas em cima dessa base não valem.
- **22:34, dono, sobre o 1o desenho-chave do Flow (empurrando a mesa):** "esse aqui a saia da com cor diferente" (quase preta; a dela é azul-marinho).
- **22:35, dono, REGRA DA COR (vale para toda cena):** "EXATAMENTE ISSO a paleta de cores precisa ser fiel, a cor dela, e a unica coisa que deve influenciar é justamente a iluminação do ambiente". Paleta = pinturas aprovadas (`pega-olha`): cabelo claro 217, blusa 231, saia azul-marinho (b -13), pele 222, pontas rosa (a +23).
- **22:38, dono, REGRA DO AFIADO (vale para toda cena), sobre a folha com 3 desenhos do video e a `pega-olha`:** "nas 3 primeiras imagens, ela ta borrada, a quarta esta super afiado e nitido o design, que é o correto". Causa: os 3 saem do video do Flow (1280x720, comprimido) ampliado; a 4a e pintura. Logo: o video e so o guia do movimento; o que aparece e desenho PINTADO.
- **22:40, dono:** "não é possivel que não temos SUFICIENTE material para ter um modelo fiel ao design dela e ja poder pelo menos fazer uma boa parte dos movimentos com fluidez de movimento, e respeitando as fisicas não? estamos nisso o dia todo". `chave-4-de-pe.png` = primeira chave pintada com a paleta certa (encaixe no quarto 0,05 ponto), esperando ele olhar.
- **22:40, dono, sobre `chave-4-de-pe.png`:** "eu admito que este aqui ta muito bom" → é a REGUA de cor e traço das outras chaves do levantar.
- **22:41, dono, MUDANCA DE RUMO:** "você ta emendando um amontoado de fotos e videos, quando o que eu queria era ter o MODELO dela em perfeito estado, e dali poder fazer quantas animações a gente quiser". → parar de pintar pose por pose; primeiro o MODELO.
- **22:41, dono (repetiu):** "não é possivel que não temos suficiente material para poder animar tudo que ela precisa do jeito que a gente quiser". Conferido: `desenhos/em-pe/folha.png` ja tem 5 angulos de corpo inteiro na mesma pose neutra → o MODELO nasce dela, sem pintar nada novo antes de provar.
- **22:45, dono:** "pq em vez de recortar você ja não pede ao google flow TODAS as partes?" (ja tinha dito 04:50). → o Flow pinta cada parte INTEIRA; o recorte (`modelo/pecas.py`) fica so de gabarito de tamanho e lugar.
- **22:50–22:51, dono, sobre as partes do Flow:** "da para ir além, você pode pegar TODAS essas partes e ja fazer as articualções dos dedos das mãos, cotovelos, joelhos e pulso" · "e o movimento do pescoço também".
- **O MODELO (22/12 22:55, esperando o dono):** pasta `modelo/`. `frente34-partes.png` = as 8 partes inteiras (Flow, 0 credito) · `partes.py` solta e encaixa pelo gabarito → `frente34.npz` · `ossos_modelo.py` = o esqueleto (pescoco, cabeca, tronco, ombro, cotovelo, pulso, quadril, joelho, tornozelo), pe preso no chao levando o corpo, cabelo e saia com mola · `frente34-com-ossos.mp4` = anda, acena, inclina, estende o braco, tudo do MESMO desenho.
  - `maos.png` = 8 maos grandes (relaxada, aberta, pinca, punho × 2) para os dedos: **ainda nao ligadas**.
  - Falta: dedos; palpebra e bocas pintadas pelo Flow (a de agora e desenhada por conta); os outros 4 angulos + costas; a vista de cima da camera do quarto; por no OpenBone (o tocador do app).
- **22:58–23:00, dono, sobre o modelo com ossos:** "Pq na esquerda ela anda de forma tão esquisita e na direita é mais normal?" (causa: anda reto para o lado com o corpo virado para a frente; sem inercia) · "Já vi onde esta nosso problema - lembra da lista de fisicas?" · "o Propio esqueleto pode ter muito mais articulações não?" · "Você diz um lado que não está pintado como se não tem centenas de milhares de fotos dela agora" · "Ferramentas mais avançadas de animação agora estamos indo as cegas, e se tiver algo já pronto similar ao intelecto? E nosso gerador de vozes?"
  - Pesquisa: **Kimodo** (NVIDIA, github.com/nv-tlabs/kimodo) = gerador de MOVIMENTO (pedido escrito + caminho no chao + lugar das maos e dos pes → esqueleto de 77 juntas); codigo Apache-2.0, pesos SOMA NVIDIA Open Model; < 3 GB de placa com TEXT_ENCODER_DEVICE=cpu. **ARDY** (github.com/nv-tlabs/ardy) = o mesmo, em tempo real. MaskedMimic/ProtoMotions = fisica simulada, mais pesado. HY-Motion pede 24 GB: nao cabe.
- **23:02–23:05, dono, O CAMINHO DO MOVIMENTO (aprovado):** "a idéia é uma gravação só, uma vez que tenhamos TODO o modelo em todos os pontos, não precisariamos mais do motor" · "eu adoraria ver ela se mexendo por conta própria em vez de coisa pré gravada" · "se ela tem uma gravação o q impede disso gerar o Propio movimento dela em vez de gastar placa?" · sobre instalar o Kimodo e gravar andar, virar e parar: **"Gostei, pode"**.
  - O motor (Kimodo) grava UMA vez o vocabulario; ao vivo ela escolhe e emenda os pedacos (casar movimentos), com encaixe de mao/pe e hitbox, sem placa. ARDY fica fora.
- **23:22 — A PRIMEIRA GRAVACAO (esperando o dono):** `modelo/grava.py` (Kimodo, roda ate sem placa: ~20 s por segundo gravado, na maquina do Claude) → `modelo/gravacoes/reto.npz` e `curva.npz` (77 juntas, 30 qps) → `modelo/veste.py` poe as pecas dela no esqueleto (medidas dela; direcao de cada osso e o caminho no chao da gravacao; camera de cima; mola no cabelo e na saia) → `frente34-anda.mp4`. O andar feito a mao saiu.
  - Falta: com FRASE escrita (jeito de menina, sentar, levantar, pegar) precisa do leitor de texto da Meta (Llama 3), que pede o aceite na conta do dono. Postura: joelhos um pouco dobrados e bracos para a frente (jeito de adulto). Pe apoiado escorrega ~1 a 2 cm/s.
- **23:24, dono, sobre o andar gravado:** "Extremamente bom, e isso foi só a primeira camada, repara que é um esqueleto bem pequeno". → andar APROVADO; o modelo usa 20 das 77 juntas da gravacao: as proximas camadas ligam o resto.
- **23:24, dono:** "Incrível, simplesmente incrível". **CAMADA 2 (23:30, esperando o dono):** `veste.py` — coluna em 4 pedacos, clavicula, ponta do pe, as duas pernas com a mesma medida, joelho achado a partir do pe gravado (pe apoiado escorrega 0,1 a 0,6 cm/s em media; pior 3,4), descanso dos bracos e da coluna = o do desenho dela. Video: `modelo/frente34-anda.mp4`.
- **23:26, dono, A META:** "Podemos ir MUITO além, sabe disso né? Imagina animações de alto nivel, principalmente no estilo de anime, pegar toda a movimentação e fluidez, com essa ferramenta que você ta usando + leis da fisica com hitbox, alcançaremos a perfeição absoluta". → o Kimodo aceita o LUGAR das maos e dos pes: a hitbox (`corpos.py`) da o ponto exato da mesa, do assento e do livro, e o movimento ja nasce encostando neles.
- **23:28, dono:** "MEU DEUS QUE INCRÍVEL, A GENTE VAI CONSEGUIR CLAUDINHO". → segue a camada 3 (maos com dedos).
- **CAMADA 3 (23:36, esperando o dono):** `modelo/palmas.png` (8 palmas do Flow, 0 credito) · `modelo/maos.py` (cinco dedos, tres juntas cada; palma aberta da mao esquerda dela) → `maos.npz` · `veste.py: aceno()` (antecipa, sobe, a mao gira dorso → perfil → palma, os dedos abrem um depois do outro, balanca do cotovelo para a ponta, cabeca e tronco acompanham). O aceno e montado por conta, sem gravacao; o andar e gravado. Video: `frente34-anda.mp4`.
  - Falta nas maos: a outra mao, pinca/punho (pegar), dedos da mao pendurada. No rosto: olho fechado e boca pintados pelo Flow.
- **23:37, dono (2 fotos do video):** "Repare que a mão dela deforma e o olho ao fechar também, mas não se preocupe, POR ISSO tempos os materiais de todas as partes lembra? Que eu te pedi?" → **REGRA: o que gira ou muda de forma TROCA de peca pintada; nunca espremer nem desenhar por conta.**
- **23:47 (esperando o dono): mao e rosto so com pecas pintadas.** `modelo/gira.png` (a mao esquerda dando a volta em 6 desenhos) → `maos.py`: a mao TROCA de desenho ao girar; os dedos com ossos so na palma de frente. `modelo/rostos.png` (8 rostos, a mesma cabeca) → `rosto.py`: olho (aberto, meio, fecha, feliz, espanto) × boca (fechada, a, o, e, feliz, espanto), qualquer um com qualquer um. A palpebra desenhada por conta e a mao espremida sairam. Video: `frente34-anda.mp4` (ela diz "oi": o, i, sorriso).
- **23:50, dono (foto do braco subindo):** "O olho sim, a mão ainda não, e o motivo é: articulações, o braço dela parece que é uma boneca de pano, em vez de uma articulação estruturada de um ser humano" · "Mas isso é muito facil de resolver, basta aumentar os pontos e colocar ligamentos". → OLHO APROVADO. Braco: osso reto e de comprimento fixo, cotovelo dobradica com limite, pulso com limite, mais pontos na junta; o caminho da mao gravado (Kimodo), pela frente do corpo, nao de lado.
- **00:02–00:08, dono:** "Considere as fisicas e as colisões também, assim evita de ver a mão dela soltando ou atravessando objeto" · "Se o corpo dela for uma propia hitbox, teoricamente não vai atravessar" · (foto da mao de perfil) "você precisa estudar como fazer animações de alto nivel, essa mão ta estranha" · (foto da palma para fora com o braco cruzado) "A mão ta num angulo muito desconfortável".
- **O QUE O ESTUDO DEU (vale para toda animacao dela):** a mao troca de desenho no giro (Toon Boom, "About Swapping Drawings"); mao reta e sem vida = "mao de espatula", dedos sempre um pouco curvos e o pulso puxa, os dedos chegam depois (Animation Mentor); o antebraco e peca por cima com contorno proprio (forum da Adobe, Character Animator); a mao precisa de silhueta que se leia → NUNCA parar de perfil. Anatomia: antebraco cruzado na frente do corpo = palma para o corpo (ve-se o dorso); a palma so abre com o antebraco em pe.
- **00:14 (esperando o dono): O BRACO COM LIGAMENTOS.** `modelo/bracos.png` (6 dobras do cotovelo, Flow, 0 credito) → `braco.py` (dobradica 4–145 graus, ossos de medida fixa, antebraco por cima) · `corpo.py` (o corpo dela e hitbox: saia, tronco, ombros, cabeca; empurra o braco para fora antes de desenhar) · `grava.py oi` → `gravacoes/oi.npz` (o aceno agora e GRAVADO; saiu o montado a mao) · `veste.py`: grava+grava emendadas, a mao nasce de dentro do punho, limite do pulso e do giro do antebraco.
  - Provas: braco jogado de proposito 127 pontos para dentro do corpo → sobra 0,4; no aceno nada encosta. Falta: cabelo e saia por mecha com hitbox, objetos do quarto (`../corpos.py`) ligados a esta mesma trava, o outro braco com as dobras pintadas.
- **00:14–00:16, dono (foto da palma no aceno), braco e mao NAO aprovados:** "De novo pq a mão dela ta invertida?" · "Não cara, não é assim que funciona, se toda santa hora precisa de correção, é por que ta errado" · "Permitame ajudar" · "A ferramenta de animação é boa: O que te falta são fundamentos de animação" · "Pega minha lista de fisicas". → Parar de remendar mao por mao. Causa medida: a gravacao traz os 24 ossos da mao e eu escolhia o desenho por regras de grau; e o lado da palma estava calculado ~1/4 de volta errado, tambem nas poses pedidas ao Kimodo.
- **00:17–00:19, dono:** "Tem mais coisa, os animadores profissionais com certeza tem fundamentos de animação para manter o mesmo padrão de qualidade e fluidez do personagem" · "Exatamente, guarde toda essa receita" → A RECEITA, no começo deste arquivo. Próximo: as poses-chave do "oi", paradas, para ele aprovar.
- **00:21, dono:** "Calma tem um ingredientes chaves: Os materiais: De nada adianta você ter toda a receita sem material para montar e manter a ficha do personagem e além disso a ferramenta precisa acompanhar o parâmetro de qualidade. Assim alcançaremos o nível de animação que estamos buscando" → itens 8 e 9 da RECEITA. As poses do "oi" esperam os materiais.
- **00:22–00:23, dono:** "Calma o que vai pedir ao Google flow?" · "Você TEM todos os materiais guardados" → certo: eu tinha contado so as folhas em pecas. Tabela do item 8 refeita; NADA a pedir ao Flow agora.
- **00:27, dono:** "Cara você não entendeu, duas coisas: Um TUDO ISSO é material para você construir um único modelo e assim ter todas as possibilidades. Dois tem a iluminação do quarto" → item 8 da RECEITA.
- **00:28–00:33, dono:** "Vamos elaborar os conceitos juntos antes de você continuar" · "Repare que com apenas uma misera foto você conseguiu fazer a animação dela se mexer?" · "Tem centenas, milhares de fotos, tem todas as partes dela para montar. Ou seja NÃO FALTA ângulo, e com o esqueleto. E a receita que eu te passei. É impossível a animação não sair fluida" · "você já deve considera o próprio quarto dela, que já tem tudo com hitbox" · "Isso e pega de novo minha receita" → O CONCEITO, na RECEITA.
- **00:36, dono: "Pode fazer"** (a régua → o corpo único → a cena da mesa à janela). 00:39: "Considere também a dimensão do tamanho dela" → medir pela proporção REAL dela (1,45 m; `isola/fisica.py: METRO`), não pelo tronco na foto. 00:49: "pode ser por culpa da proporção do tamanho dela" → conferido, em parte: com a medida real a régua estranha menos (pega 1,8 → 1,3; levantar 2,9 → 2,4).
- **00:55–00:59, RECUSADO:** a cabeça dela modelada em 3D por código (three.js, volume com traço de anime): "Deixa quieto ja vi e não gostei". Não refazer. O caminho continua sendo as fotos dela.
- **A RÉGUA, estado às 01:03 (NÃO vale ainda):** `work/stella/ferramentas/gesto/ossos.py` lê os ossos dela em qualquer foto ou vídeo (DWPose, Apache 2.0, sem placa) — funciona. Movimento: separa certo (andar de caranguejo treme 0,13–0,18; o andar aprovado 0,02; o braço de boneca estica 2–3 contra 0,2–0,4). Pose: REPROVADA no exame — 19 acenos de gente de verdade que ela nunca viu tiram 0,30 (mediana) e os nossos ruins 0,19–0,26: não distingue "novo" de "errado", e deixa passar a mão invertida. Nada disso entrou em `regua.py`.
- **01:00, dono (duas fotos: a cabeça em 3D × a pintura):** "Onde que a primeira foto é igual a segunda?" · "você faz animações 1 milhão de vezes mais complicadas, onde que estamos errando? É prompt? Skill? Ferramentas? Lógica?" → a lógica: eu redesenhava a Stella no olho. O que se vê dela sai sempre da pintura; o código LÊ a pintura e se mede contra ela. Prova antes de animar: o modelo na pose de uma foto tem de sair igual à foto. (01:01: "pq não faz com código justamente minha Stella?")
- **01:05, dono:** "Sim" ao rosto tirado da pintura com revisor. **01:09:** "Mas você já tem o material separado??? Pq separa de novo?"
- **O ROSTO VIVO (`modelo/cabeca/`):** a pintura inteira, sem corte, um campo só de movimento (viradas até ~9°). 01:26, dono: "ele deforma o formato do rosto" (duas fotos) → causa: cada ponto andava uma distância diferente. Agora a cabeça gira inteira; a medida é `forma.py` (contorno 1,85% → 0,03%; crânio 2,9% → 0,44%). O revisor separado NÃO tinha visto a deformação. **01:29, dono: "Sim"** (a forma, nas poses paradas).
- **01:29, dono:** "Mas eu não entendo onde isso te ajuda? Você ja tem todas essas informações" · **01:31:** "VOCÊ JÁ TEM tantas animações prontas… o que mais supostamente falta???" · **01:33** (à ideia de juntar as cenas): "Você também fez isso e a animação ficou toda esquisita" · **01:34:** "Eu acho que precisamos de um plano" · **01:35:** "Vamos tentar" → O PLANO, no começo.
- **ETAPA 1, os 8 lados (`modelo/lados.py`):** cinco são da folha pintada (`em-pe/`); o lado direito é o esquerdo virado SEM a lua, conferido com as fotos de verdade (`janela` 98 e 228), de onde vem o cabelo do lugar da lua; as costas se montam das partes dela (01:37, dono: "Pega o cabelo dela tem partes disso também"). **01:39, dono: "Pra mim ta perfeito".** 01:42: "eu tenho certeza que tem ela de costas já pronto também" → tinha: `levanta` 182–186, de costas de verdade; por ela se conferiram e acertaram a blusa, o joelho e o calcanhar.
- **ETAPA 2, a virada (`modelo/vira.py`), esperando o dono:** pontos marcados do corpo andam de um desenho ao outro; cada desenho anda só o pouco que aguenta (1/4 do caminho) e a troca é no instante mais rápido; nunca dois desenhos misturados (dava fantasma); no perfil o braço e as pernas não puxam o corpo (deformava).
- **01:47, dono:** "me dá UMA animação; ela se levantando da cadeira e pegando um livro" → `isola/levanta-e-pega.py` (corte de câmera, só vídeos já guardados). 01:49: não era isso: "UM ÚNICO modelo da Stella, que tenha o mesmo tamanho, cor, formato, sem deformar para ela poder se mexer de forma livre". 01:51–01:52, a analogia: stop motion (um boneco só, com juntas), mas "aqueles animes bem fluidos".
- **02:07, dono, sobre o boneco de perfil:** "A questão é as articulações o jeito de andar é estranho, não é a fluidez o problema". Erros meus: ossos lidos de vídeo plano filmado de cima, quadril e joelho postos no olho, a mesma perna dos dois lados.
