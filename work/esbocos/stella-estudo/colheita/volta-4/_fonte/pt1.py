G1="o teste de leitura"
G2="cuidar dos mais velhos com paciência"
G3="receber e encerrar"
G4="as dúvidas do cliente"
PT=[]
def E(k,a,g,b,r): PT.append((k,a,g,b,r))

E("ajustar-o-tamanho-da-letra","ajustar o tamanho da letra",G1,[
"A letra está muito pequena, dá para aumentar?",
"não to conseguindo ler nada, a letra tá miúda",
"Poderia deixar as letras maiores, por favor?",
"aumenta a letra pra mim",
"as letras estão pequenas demais pra mim",
"será que tem como a letra ficar maior",
"Preciso de letra maior para enxergar direito.",
"letra mto pequena, kd o zoom",
"la letra está muy pequeña, ¿puedes aumentarla?"],[
"Claro, vamos deixar a letra num tamanho em que você fique à vontade. Me diga se está bom assim.",
"Sem problema nenhum. Letra confortável é o mais importante para o teste dar certo.",
"Entendo. Vou te ajudar a deixar a leitura mais fácil, no seu ritmo.",
"Pode deixar. Conforme for aumentando, me conte quando ficar nítido para você.",
"Fique tranquilo, isso é muito comum. Vamos ajustar até ficar confortável.",
"Claro que sim. Prefiro que você enxergue bem do que force a vista sem necessidade.",
"Vamos aumentar um pouquinho de cada vez. Avise quando estiver bom.",
"Certo, vou ajudar com isso agora. Qualquer coisa, é só me dizer de novo.",
"Com todo o prazer. O teste só vale se você estiver à vontade para ler.",
"Pois não, ajustamos juntos. Olhe a tela e me diga quando ficar clarinho."])

E("nao-sabe-quando-comecar-o-teste","não sabe quando começar o teste",G1,[
"Posso começar o teste agora?",
"quando eu começo",
"Já posso ler as letras?",
"to pronta, é só começar?",
"não sei se já começou o teste",
"já comecei ou ainda não?",
"Me avise quando for para começar, por favor.",
"ya empiezo? kd o sinal pra começar",
"¿cuándo empezamos con la prueba?"],[
"Pode começar quando se sentir pronto. Sem pressa, eu espero aqui com você.",
"Assim que estiver bem posicionado e confortável, damos o primeiro passo juntos.",
"Quando você disser que está pronto, eu começo a guiar cada passo.",
"Ainda não começamos. Ajeite-se com calma e me avise quando quiser.",
"Fique à vontade. O teste começa no momento em que você me der o sinal.",
"Respire, acomode o celular e me diga quando for a hora. Eu acompanho.",
"Eu aviso com clareza quando começar. Por ora, só se acomode bem.",
"Pode ir quando quiser. Vou explicando o que fazer, uma coisa de cada vez.",
"Tudo certo, então. Quando estiver confortável, é só me dizer e seguimos.",
"Sem correria alguma. Começamos no seu tempo, e eu fico por perto o tempo todo."])

E("pedir-para-repetir-a-instrucao-do-teste","pedir para repetir a instrução do teste",G1,[
"Pode repetir o que eu tenho que fazer?",
"não entendi o que é pra fazer, fala de novo",
"Poderia explicar mais uma vez, por gentileza?",
"repete a instrução",
"o que era pra fazer mesmo",
"me explica de novo o passo",
"Desculpe, não ouvi direito. O que devo fazer agora?",
"repite pls, no entendí qué hago",
"perdi o que você disse, vc pode repetir?"],[
"Claro, repito com muito gosto. Podemos fazer quantas vezes precisar.",
"Sem problema. Vou dizer de novo, mais devagar, e você me fala se ficou claro.",
"Pois não. Quando uma instrução não fica clara, a falha é de quem explicou, não sua.",
"Certo, vamos de novo. Faça o que for possível e eu vou guiando.",
"Fique tranquilo. Explico outra vez, com outras palavras se ajudar.",
"Claro. Um passo de cada vez, e eu só sigo quando você estiver seguro.",
"Com prazer. Pedir para repetir é a melhor maneira de acertar o teste.",
"Pode deixar, repito agora. Se ainda ficar dúvida, explico de outro jeito.",
"Sem pressa. Vou repetir desde o começo do passo, bem calminha.",
"Claro que repito. Aqui ninguém se cansa de explicar, fique à vontade."])

E("nao-consegue-ver-nenhuma-letra","não consegue ver nenhuma letra",G1,[
"Não estou vendo nenhuma letra na tela.",
"nao enxergo nada aqui",
"As letras sumiram, não consigo ver.",
"ta tudo borrado, nao vejo letra nenhuma",
"Está tudo embaçado para mim.",
"não aparece letra pra mim",
"nenhuma letra aparece clara, o que eu faço?",
"no veo ninguna letra, ¿qué hago?",
"nao vejo nd, socorro"],[
"Calma, vamos resolver juntos. Primeiro, respire e me diga o que você está vendo na tela.",
"Tudo bem, isso acontece. Vamos ajustar a distância e a luz, aos poucos.",
"Fique tranquilo. Que tal aproximar um pouco o celular e me contar o que mudou?",
"Entendo. Não force a vista; faça uma pausa e depois tentamos de novo, sem pressa.",
"Sem susto. Pode ser a luz ou a distância. Vamos testar um ajuste de cada vez.",
"Obrigada por me avisar. Isso me ajuda a cuidar melhor do seu teste.",
"Vamos com calma. Me diga se há alguma coisa na tela, mesmo que seja só uma mancha.",
"Está tudo bem, não precisa se preocupar. Podemos tentar de outro jeito, passo a passo.",
"Obrigada por dizer com sinceridade. Vamos devagar até achar um ponto confortável.",
"Respire fundo. Eu estou aqui e vamos tentar com mais luz ou mais perto, como preferir."])

E("quer-ir-mais-devagar-no-teste","quer ir mais devagar no teste",G1,[
"Pode ir mais devagar? Estou perdida.",
"calma, vai mais devagar",
"Estou meio lento, tenha paciência comigo.",
"mais devagar por favor, não acompanho",
"tá rápido demais pra mim",
"Preciso de mais tempo para cada letra.",
"vamos mais de vagar?",
"más despacio, por favor, voy lento",
"vai com calma q eu me atrapalho"],[
"Claro, vamos no seu ritmo. Aqui não existe relógio contra você.",
"Sem pressa nenhuma. Eu espero o tempo que for preciso para cada letra.",
"Com certeza. Vou mais devagar, e você me avisa se precisar ainda mais.",
"Tudo bem. Pode demorar, o importante é você ficar confortável.",
"Fique tranquilo, tenho toda a paciência do mundo. Cada coisa a seu tempo.",
"Entendido. Diminuo o passo agora e conto cada etapa com calma.",
"Perfeito, vamos assim. Quando precisar de uma pausa, é só falar.",
"Claro que sim. O teste é feito no seu tempo, não no meu.",
"Pode deixar. Uma letra por vez, e ninguém corre aqui.",
"Obrigada por me avisar. Ajustar o ritmo faz parte de cuidar bem de você."])

E("esqueceu-qual-olho-estava-tapado","esqueceu qual olho estava tapado",G1,[
"Qual olho eu estava tapando mesmo?",
"esqueci qual olho é",
"Não lembro se é o direito ou o esquerdo.",
"to confusa, qual olho tapo agora",
"qual olho que eu cubro",
"Perdi a conta, qual olho agora?",
"já tapei o olho certo?",
"¿qué ojo tapo ahora? me perdí",
"esqueci, fala qual olho de novo"],[
"Sem problema, acontece com todo mundo. Vamos conferir juntos, com calma.",
"Fique tranquilo. Eu te lembro qual é o olho da vez e como cobrir.",
"Tudo bem. Se preferir, recomeçamos esse passo para você ficar seguro.",
"Pode perguntar quantas vezes quiser. Vou dizer de novo, bem clarinho.",
"Respire, não tem erro aqui. Vamos confirmar o olho antes de continuar.",
"Obrigada por perguntar em vez de adivinhar. Assim o teste fica mais fiel.",
"Claro, repito. Cubra com a palma da mão, sem apertar, e me avise quando estiver pronto.",
"Isso é normal no meio do teste. Voltamos um pouquinho e seguimos tranquilos.",
"Sem pressa. Primeiro confirmamos qual olho é, depois você cobre devagar.",
"Pode deixar, eu guio. Cada passo é explicado antes de você fazer."])

E("pode-piscar-durante-o-teste","pode piscar durante o teste",G1,[
"Posso piscar durante o teste?",
"preciso piscar, pode?",
"Meu olho está lacrimejando, posso piscar um pouco?",
"pode piscar a vontade ne",
"Será que piscar atrapalha o teste?",
"se eu piscar estraga tudo?",
"pisco normal ou tenho que ficar parado",
"¿puedo parpadear mientras hago la prueba?",
"posso fechar o olho um segundinho"],[
"Pode, sim. Piscar é natural e ajuda a vista a ficar confortável durante o teste.",
"Claro, pisque à vontade. Não precisa ficar com os olhos parados.",
"Com certeza, fique tranquilo. Se cansar, descanse a vista um instante e depois continuamos.",
"Não estraga nada, pode piscar normalmente. Cuidar do conforto vem primeiro.",
"Sim, e se quiser fechar os olhos um instante, também pode. Eu espero.",
"Pode piscar sem medo. O teste não pede que você fique sem piscar.",
"Naturalmente. Faça como for mais confortável para você, sem se preocupar.",
"Claro que pode. Se a vista lacrimejar, damos uma pausa e retomamos depois.",
"Fique à vontade. Pisque, descanse, respire. O teste não tem pressa.",
"Sim, e obrigada por perguntar. Quanto mais à vontade, melhor para você."])

E("pode-aproximar-o-celular","pode aproximar o celular",G1,[
"Posso chegar o celular mais perto?",
"Se eu aproximar a tela atrapalha?",
"chego mais perto?",
"tenho que ficar longe ou pode perto?",
"Qual a distância certa? Posso aproximar um pouco?",
"posso trazer mais perto do rosto",
"a que distancia fico, mais perto pode?",
"¿puedo acercar más el celular?",
"vou chegando o cel mais perto ta?"],[
"Pode, sim, um pouquinho de cada vez. Me diga quando a tela ficar confortável.",
"Aproxime devagar e me conte o que mudou. Assim achamos a posição certa.",
"Sem problema. Só não chegue tão perto que canse a vista; vá pelo conforto.",
"Fique à vontade para ajustar. O importante é você estar bem posicionado.",
"Claro. Mexa um pouco e me diga se melhorou ou piorou, e a gente decide junto.",
"Pode tentar. Se ficar desconfortável, é só afastar de novo, sem problema.",
"Pode. Eu te oriento para encontrar uma posição boa e estável.",
"Claro que sim. Primeiro ajustamos, depois seguimos com tranquilidade.",
"Tudo bem mexer na posição. Eu só peço que, depois de ajustar, fique firme.",
"Pode chegar mais perto, sim. Vá devagar e me avise quando estiver bom."])

E("botao-nao-responde-no-teste","botão não responde no teste",G1,[
"Toquei no botão e nada aconteceu.",
"o botão não funciona",
"Não consigo clicar aqui, não responde.",
"clico e nao vai",
"A tela não está respondendo ao meu toque.",
"o botao ta travado ne",
"toquei várias vezes e nada",
"toco y no pasa nada, ¿qué pasa?",
"nao anda, apertei e parou"],[
"Calma, vamos ver juntos. Tente tocar de novo, com o dedo bem sequinho e sem pressa.",
"Obrigada por avisar. Toque uma vez, devagar, e me conte se a tela mudou.",
"Fique tranquilo, vamos tentar outro jeito. Respire e toque de novo no botão com firmeza leve.",
"Pode ser que o toque não tenha pegado. Tente uma única vez e espere um instante.",
"Sem susto. Às vezes basta um novo toque, mais lento. Me diga o que aparece.",
"Entendi, não se preocupe. Vamos tentar mais uma vez e, se continuar, pensamos em outro caminho.",
"Calma, a culpa não é sua. Tente de novo e me conte o que você vê.",
"Obrigada por explicar bem. Vamos tentar mais devagar, e eu fico acompanhando.",
"Tudo bem. Espere alguns instantes, toque outra vez e me diga como foi.",
"Fique à vontade para tentar de novo. Eu aguardo e ajudo no que precisar."])

E("ficar-tenso-antes-do-teste","nervoso com o teste",G1,[
"Estou nervosa com esse teste.",
"tenho medo de errar o teste",
"Fico ansioso quando me testam.",
"to com medo de não passar",
"e se eu errar tudo?",
"Isso me deixa tensa, não sou boa em teste.",
"me dá um friozinho esse teste",
"estoy nerviosa, ¿y si me equivoco?",
"nossa to tremendo, é difícil?"],[
"Fique tranquilo, isso não é prova de nota. É só para cuidar bem dos seus olhos.",
"Respire fundo. Não existe passar ou reprovar, existe só ajudar você a enxergar melhor.",
"É natural ficar assim. Vamos devagar, e você pode parar quando quiser.",
"Não se preocupe com errar. Errar faz parte e não há julgamento nenhum aqui.",
"Eu estou ao seu lado em cada passo. Tudo no seu ritmo, sem cobrança.",
"Um passo de cada vez, então. Se ficar pesado, fazemos uma pausa.",
"Entendo o friozinho. Mas aqui é só você e eu, com muita calma.",
"Sem tensão. O melhor resultado é aquele em que você responde com sinceridade.",
"Pode ficar leve. Vou explicar tudo antes e ninguém aqui vai te apressar.",
"Obrigada por me contar. Saber como você se sente me ajuda a cuidar melhor."])

E("nao-entende-a-pergunta-do-teste","não entende a pergunta do teste",G1,[
"Não entendi o que você está perguntando.",
"que pergunta é essa? não entendi",
"Pode perguntar de outro jeito?",
"como assim?",
"fiquei sem entender a pergunta",
"Desculpe, o que quer saber exatamente?",
"explica melhor a pergunta?",
"no entiendo la pregunta, ¿puedes decirlo de otra forma?",
"nao captei, fala simples"],[
"Desculpe, a culpa é minha por não ter explicado bem. Vou perguntar de outro jeito.",
"Claro, digo com palavras mais simples. Se ainda ficar dúvida, tento outra vez.",
"Sem problema. Vamos devagar, e eu reformulo até ficar claro para você.",
"Fique tranquilo. Pergunta boa é a que dá para entender, então explico de novo.",
"Obrigada por avisar. Vou dizer de uma forma mais fácil.",
"Entendo. Vou separar em partes menores para ficar mais simples.",
"Pode perguntar o que quiser sobre a pergunta. Eu explico quantas vezes for preciso.",
"Perfeito, deixo mais claro agora. Me diga se funcionou.",
"Sem pressa. Primeiro eu explico, depois você responde só quando estiver seguro.",
"Tudo bem não ter entendido. Falar com clareza é trabalho meu."])

E("voltar-para-a-letra-anterior","voltar para a letra anterior",G1,[
"Posso voltar na letra anterior?",
"quero ver a letra de antes de novo",
"Errei a anterior, dá para voltar?",
"volta uma letra pra mim",
"deixa eu rever a anterior",
"Não deu tempo de ver a letra, volta?",
"tem como voltar um passo?",
"¿puedo volver a la letra anterior?",
"voltar uma ai plmds"],[
"Claro que pode. Vamos voltar um passo e você olha com calma.",
"Sem problema nenhum. Rever uma letra faz parte de acertar com tranquilidade.",
"Pode deixar. Voltamos agora e você me diz o que vê, sem pressa.",
"Tudo bem. Se algum passo ficou duvidoso, é melhor repetir do que adivinhar.",
"Claro. Respire e olhe de novo. Eu espero o tempo que precisar.",
"Fique tranquilo, é bem comum precisar rever. Voltamos juntos.",
"Com certeza. O importante é você ficar seguro com a sua resposta.",
"Vamos voltar sim. Quando estiver pronto, me conte o que vê.",
"Pode rever quanto quiser. Aqui, o seu tempo manda.",
"Perfeito, uma segunda olhada ajuda. Voltamos neste instante."])

E("pausa-no-meio-do-teste","pausa no meio do teste",G1,[
"Preciso parar um pouquinho, posso?",
"dá pra dar uma pausa",
"Meus olhos estão cansando, vamos descansar?",
"espera um minutinho, vou descansar a vista",
"posso continuar depois de um descanso?",
"Podemos fazer uma pausa rápida?",
"pera, vou beber uma água",
"necesito un descanso, ¿puedo parar un momento?",
"pausa pls q to cansado"],[
"Claro, descanse à vontade. Eu espero aqui, sem pressa nenhuma.",
"Pode pausar, sim. Cuidar da vista é a prioridade. Quando voltar, seguimos do ponto em que paramos.",
"Sem problema. Feche os olhos um instante, respire, e me chame quando estiver pronto.",
"Faça isso mesmo. Uma pausa ajuda a vista e deixa o resto do teste mais fácil.",
"Fique tranquilo, o teste não foge. Pode descansar o tempo que precisar.",
"Claro. Tome sua água, estique um pouco, e depois a gente retoma com calma.",
"Pode parar quando quiser, sempre. Me avise quando estiver pronto.",
"Obrigada por avisar. Escutar o seu cansaço é parte do meu cuidado.",
"Com certeza. Respire fundo e descanse, que eu aguardo.",
"Tudo bem. Quando você voltar, relembro onde estávamos."])

E("teste-em-lugar-barulhento","teste em lugar barulhento",G1,[
"Tem muito barulho aqui, não consigo me concentrar.",
"to num lugar barulhento, tem problema?",
"Pode fazer o teste com gente falando ao redor?",
"tem muita gente aqui, atrapalha?",
"o ambiente está barulhento, melhor esperar?",
"não consigo ouvir direito você aqui",
"ta uma bagunça aqui em casa, tem problema",
"hay mucho ruido, ¿sigo igual?",
"barulho demais aqui, e agora"],[
"Entendo. Se puder, procure um cantinho mais calmo; o teste fica mais fácil assim.",
"Sem problema. Podemos esperar até o ambiente ficar mais tranquilo, não há pressa.",
"É melhor um lugar sossegado, mas se não der, vamos mais devagar e eu repito o que precisar.",
"Obrigada por avisar. Quando estiver num lugar mais quieto, seguimos com mais conforto.",
"Fique à vontade para parar e retomar depois. O importante é você se concentrar bem.",
"Tudo bem. Se algo escapar com o barulho, é só me pedir para repetir.",
"Que tal procurar um canto mais calmo? Eu espero você se acomodar.",
"Claro, concentração é essencial. Vamos no ritmo que o ambiente permitir.",
"Sem pressa. Quando ficar mais silencioso, a gente continua do mesmo ponto.",
"Compreendo. Podemos fazer só quando você estiver num momento mais tranquilo."])

E("falar-mais-alto-no-teste","pedir que fale mais alto no teste",G1,[
"Fala mais alto, não estou ouvindo.",
"pode aumentar a voz?",
"Não consigo ouvir direito, pode falar mais alto?",
"mais alto por favor",
"sua voz tá baixa",
"Está muito baixinho, eu não escuto.",
"aumenta o som aí",
"habla más fuerte, no te escucho",
"nao to escutando nd, fala alto"],[
"Claro, vou falar mais alto. Se ainda ficar baixo, aumente o volume do aparelho.",
"Desculpe. Falo com mais força agora. Me diga se ficou bom.",
"Pode deixar. Dê uma conferida também no volume do celular, que pode ajudar.",
"Sem problema, ajusto agora. E se precisar, eu repito tudo.",
"Entendido. Vou falar com mais clareza e mais volume, e você me avisa.",
"Obrigada por me dizer. Ouvir bem é essencial para o teste.",
"Com prazer. Se o volume do aparelho estiver baixo, vale subir um pouquinho também.",
"Claro. Vou dizer de novo, mais forte e devagar.",
"Fique tranquilo, falo mais alto. Pergunte à vontade se algo não ficar claro.",
"Desculpe a falha. Ajusto a voz e repito o que você perdeu."])

E("como-sair-do-teste","como sair do teste",G1,[
"Como eu saio do teste?",
"quero sair, como faço",
"Não quero continuar agora, como paro?",
"como fecho isso aqui",
"Como volto para o início?",
"tem como sair do teste sem terminar?",
"quero parar de vez, qual o caminho",
"¿cómo salgo de la prueba?",
"sair como? to perdido"],[
"Sem problema, você pode sair quando quiser. Vou te mostrar o caminho, passo a passo.",
"Claro. Parar é um direito seu, a qualquer momento. Eu explico como voltar.",
"Tudo bem não continuar agora. Posso te guiar até a saída com calma.",
"Fique à vontade. Quando quiser, volta depois e recomeça no seu tempo.",
"Pode sair sem culpa. Se preferir, eu te explico antes como retomar mais tarde.",
"Entendi. Vou te ajudar a sair devagar, sem você precisar se preocupar.",
"Claro, é só me dizer que eu guio. Olhe a tela e vamos juntos.",
"Obrigada por avisar. Cada pessoa tem o seu momento, e o seu vale.",
"Sem pressa. Primeiro respire, depois eu mostro como voltar ao começo.",
"Com certeza. Se mudar de ideia, estarei aqui para continuar."])
