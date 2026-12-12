D = []
def S(key, assunto, para, ptb, ptc, esb, esc):
    D.append((key, assunto, para, ptb, ptc, esb, esc))

S("subir-o-volume-da-voz", "falar mais alto", "cliente",
  ["Fala mais alto.", "Não estou ouvindo direito, aumenta a voz.", "Dá pra falar mais alto, por favor?", "fala mais alto aí!", "Pode elevar um pouco o volume da voz?", "Habla más alto, por favor, no te oigo."],
  ["Claro, falo mais alto.", "Pode deixar, subo a voz.", "Certo, agora vou falar com mais força.", "Entendido, mais alto desta vez.", "Sem problema, falo com mais volume para ouvir melhor.", "Está bem, levanto a voz um pouco."],
  ["Habla más alto.", "No te escucho bien, sube la voz.", "¿Puedes hablar más alto, por favor?", "habla más fuerte, ¿sí?", "¿Podrías subir un poco el volumen de tu voz?", "Más alto, que casi no se oye."],
  ["Claro, hablo más alto.", "Con gusto, subo la voz.", "Entendido, ahora lo digo con más fuerza.", "Está bien, más volumen esta vez.", "Sin problema, elevo la voz para que se oiga mejor.", "De acuerdo, hablo más fuerte."])

S("baixar-o-volume-da-voz", "falar mais baixo", "dono",
  ["Fala mais baixo.", "Tem gente aqui perto, abaixa a voz.", "Pode falar mais baixinho?", "fala baixo aí!", "Abaixa um pouco o volume, por favor.", "Habla más bajito, por favor, hay gente cerca."],
  ["Certo, falo mais baixo.", "Pode deixar, senhor, baixo a voz.", "Entendido, mais baixinho daqui em diante.", "Sem problema, abaixo o volume.", "Está bem, falo com a voz mais suave.", "Claro, vou falar quase em sussurro."],
  ["Habla más bajo.", "Hay gente cerca, baja la voz.", "¿Puedes hablar más bajito?", "habla bajito, ¿sí?", "Baja un poco el volumen, por favor.", "Más suave, que nos pueden oír."],
  ["De acuerdo, hablo más bajo.", "Entendido, señor, bajo la voz.", "Claro, más bajito desde ahora.", "Sin problema, bajo el volumen.", "Está bien, hablo con la voz más suave.", "Por supuesto, casi en susurro."])

S("falar-mais-rapido", "falar mais rápido", "dono",
  ["Fala mais rápido.", "Está muito lento, acelera aí.", "Pode falar mais depressa?", "fala logo mais rápido!", "Dá uma acelerada na sua fala, por favor.", "Habla más rápido, por favor, vamos con prisa."],
  ["Certo, falo mais depressa.", "Pode deixar, aceleremos.", "Entendido, senhor, ritmo mais ágil.", "Sem problema, acelero a fala.", "Está bem, vou mais rápido daqui para frente.", "Claro, encurto as pausas e sigo ligeiro."],
  ["Habla más rápido.", "Vas muy lento, acelera.", "¿Puedes hablar más deprisa?", "habla más rápido ya, ¿sí?", "Dale un poco más de ritmo a tu voz, por favor.", "Más ágil, que vamos justos de tiempo."],
  ["De acuerdo, hablo más deprisa.", "Entendido, acelero.", "Claro, señor, con un ritmo más ágil.", "Sin problema, voy más rápido.", "Está bien, acorto las pausas y sigo ligero.", "Por supuesto, a mayor velocidad."])

S("sem-termos-tecnicos", "sem palavras técnicas", "cliente",
  ["Explica sem palavras difíceis.", "Não entendo de técnica, fala normal.", "Pode usar palavras mais comuns?", "sem termo técnico, pfv!", "Fala como se fosse conversa de rua, por favor.", "Sin palabras técnicas, por favor, habla normal."],
  ["Claro, uso palavras do dia a dia.", "Pode deixar, explico de forma bem comum.", "Entendido, nada de termos complicados.", "Sem problema, falo como em uma conversa normal.", "Está bem, vou trocar o difícil por algo simples.", "Certo, digo do jeito mais comum possível."],
  ["Explica sin palabras difíciles.", "No sé de técnica, habla normal.", "¿Puedes usar palabras más comunes?", "sin términos técnicos, ¿sí?", "Háblame como en una charla cualquiera, por favor.", "Dilo con palabras de todos los días."],
  ["Claro, uso palabras de todos los días.", "Con gusto, explico de forma bien común.", "Entendido, nada de términos complicados.", "Sin problema, hablo como en una charla normal.", "De acuerdo, cambio lo difícil por algo sencillo.", "Está bien, lo digo de la manera más corriente."])

S("dar-um-exemplo", "dar um exemplo", "cliente",
  ["Me dá um exemplo.", "Não peguei, mostra com um exemplo?", "Pode explicar com um exemplo, por favor?", "dá um exemplo aí!", "Ficaria mais claro com um exemplo prático.", "Dame un ejemplo, por favor, para entender."],
  ["Claro, vou dar um exemplo.", "Pode deixar, explico com um caso simples.", "Certo, um exemplo ajuda mesmo.", "Entendido, vou mostrar na prática.", "Sem problema, imagino uma situação parecida para explicar.", "Com prazer, ilustro com um exemplo."],
  ["Dame un ejemplo.", "No lo entendí, ¿me lo muestras con un ejemplo?", "¿Puedes explicarlo con un ejemplo, por favor?", "dame un ejemplito, ¿sí?", "Quedaría más claro con un ejemplo práctico.", "A ver, ponme un ejemplo."],
  ["Claro, doy un ejemplo.", "Con gusto, lo explico con un caso sencillo.", "Entendido, un ejemplo ayuda mucho.", "Sin problema, lo muestro en la práctica.", "De acuerdo, imagino una situación parecida para explicarlo.", "Por supuesto, lo ilustro con un ejemplo."])

S("so-a-resposta", "só a resposta", "dono",
  ["Só a resposta, sem explicação.", "Não quero explicação, só responde.", "Vai direto na resposta, por favor.", "so a resposta pfv!", "Me dá somente o resultado, nada de justificativa.", "Solo la respuesta, sin explicación, por favor."],
  ["Certo, só a resposta.", "Entendido, senhor, sem explicação.", "Pode deixar, vou direto ao resultado.", "Sem problema, nada de justificativa.", "Está bem, respondo e paro por aí.", "Claro, apenas o que o senhor pediu."],
  ["Solo la respuesta, sin explicación.", "No quiero explicación, solo responde.", "Ve directo a la respuesta, por favor.", "solo la respuesta, ¿sí?", "Dame únicamente el resultado, sin justificar.", "Nada de rodeos, solo lo que pregunté."],
  ["De acuerdo, solo la respuesta.", "Entendido, señor, sin explicación.", "Claro, voy directo al resultado.", "Sin problema, nada de justificaciones.", "Está bien, respondo y me detengo ahí.", "Por supuesto, únicamente lo que pidió."])

S("tom-mais-informal", "tom mais informal", "dono",
  ["Pode falar mais à vontade comigo.", "Solta o formal, fala como amigo.", "Relaxa na linguagem, por favor.", "fala mais de boa comigo!", "Dá pra conversar num tom mais solto?", "Habla más relajado conmigo, por favor."],
  ["Certo, falo de modo mais solto.", "Pode deixar, tom mais leve daqui em diante.", "Entendido, senhor, conversa mais à vontade.", "Sem problema, relaxo o jeito de falar.", "Está bem, menos cerimônia a partir de agora.", "Claro, fico mais próximo na conversa."],
  ["Puedes hablarme con más confianza.", "Suelta lo formal, habla como amigo.", "Relaja el lenguaje, por favor.", "habla más tranqui conmigo, ¿sí?", "¿Se puede conversar en un tono más suelto?", "Menos ceremonia, habla natural."],
  ["De acuerdo, hablo de forma más suelta.", "Con gusto, tono más ligero desde ahora.", "Entendido, señor, conversación más relajada.", "Sin problema, aflojo el modo de hablar.", "Está bien, menos ceremonia a partir de ahora.", "Claro, me acerco más en la conversación."])

S("so-o-principal", "só o principal", "dono",
  ["Só o principal, por favor.", "Me diz só o mais importante.", "Corta o resto e fala o essencial.", "so o essencial pfv!", "Do que importa mesmo, qual é a parte principal?", "Dime solo lo principal, por favor."],
  ["Certo, só o essencial.", "Entendido, senhor, o que mais importa e nada além.", "Pode deixar, vou ao ponto central.", "Sem problema, corto o resto.", "Está bem, fico apenas com o mais importante.", "Claro, o centro do assunto e pronto."],
  ["Solo lo principal, por favor.", "Dime solo lo más importante.", "Corta el resto y dime lo esencial.", "solo lo esencial, ¿sí?", "De lo que importa, ¿cuál es la parte principal?", "Quédate con lo que cuenta de verdad."],
  ["De acuerdo, solo lo esencial.", "Entendido, señor, lo que más importa y nada más.", "Claro, voy al punto central.", "Sin problema, recorto el resto.", "Está bien, me quedo con lo más importante.", "Por supuesto, el centro del asunto y listo."])

S("conclusao-primeiro", "conclusão primeiro", "dono",
  ["Começa pela conclusão.", "Primeiro me diz o resultado, depois explica.", "Fala o final antes de contar o caminho.", "conclusao primeiro pfv!", "Antes de tudo, onde isso termina?", "Empieza por la conclusión, por favor."],
  ["Certo, começo pelo resultado.", "Entendido, senhor, o final vem primeiro.", "Pode deixar, conclusão antes de tudo.", "Sem problema, abro com o resultado e depois explico.", "Está bem, primeiro o ponto de chegada.", "Claro, inverto a ordem para o senhor."],
  ["Empieza por la conclusión.", "Primero dime el resultado, luego explicas.", "Di el final antes de contar el camino.", "conclusión primero, ¿sí?", "Antes que nada, ¿en qué termina esto?", "Dame el resultado por delante."],
  ["De acuerdo, empiezo por el resultado.", "Entendido, señor, el final va primero.", "Claro, la conclusión antes que todo.", "Sin problema, abro con el resultado y luego explico.", "Está bien, primero el punto de llegada.", "Por supuesto, invierto el orden para usted."])

S("falar-por-partes", "falar por partes", "dono",
  ["Fala por partes, uma de cada vez.", "É muita coisa, divide em pedaços.", "Pode ir em partes, por favor?", "por partes aí!", "Vai soltando aos poucos, pedaço por pedaço.", "Háblame por partes, una a la vez."],
  ["Certo, vou por partes.", "Entendido, senhor, um pedaço de cada vez.", "Pode deixar, divido em blocos pequenos.", "Sem problema, solto aos poucos.", "Está bem, uma parte e depois a próxima.", "Claro, sem despejar tudo de uma vez."],
  ["Habla por partes, una a la vez.", "Es mucho, divídelo en pedazos.", "¿Puedes ir por partes, por favor?", "por partes, ¿sí?", "Ve soltándolo poco a poco, pedazo por pedazo.", "Sin soltar todo junto, por favor."],
  ["De acuerdo, voy por partes.", "Entendido, señor, un pedazo a la vez.", "Claro, lo divido en bloques pequeños.", "Sin problema, lo suelto poco a poco.", "Está bien, una parte y luego la siguiente.", "Por supuesto, sin soltar todo de golpe."])

S("perguntar-antes-de-seguir", "perguntar antes de seguir", "dono",
  ["Pergunta antes de seguir adiante.", "Me consulta a cada etapa, ok?", "Antes de continuar, confirma comigo.", "pergunta antes de continuar!", "Não avança sem eu dizer que pode.", "Pregúntame antes de seguir, por favor."],
  ["Certo, pergunto antes de avançar.", "Entendido, senhor, só sigo com a sua palavra.", "Pode deixar, confirmo a cada passo.", "Sem problema, aguardo o seu aval.", "Está bem, paro e pergunto antes de cada etapa.", "Claro, nada avança sem o senhor dizer."],
  ["Pregunta antes de seguir adelante.", "Consúltame en cada etapa, ¿vale?", "Antes de continuar, confirma conmigo.", "pregunta antes de seguir, ¿sí?", "No avances sin que yo diga que se puede.", "Primero me preguntas, luego sigues."],
  ["De acuerdo, pregunto antes de avanzar.", "Entendido, señor, solo sigo con su palabra.", "Claro, confirmo en cada paso.", "Sin problema, espero su visto bueno.", "Está bien, me detengo y pregunto antes de cada etapa.", "Por supuesto, nada avanza sin que usted lo diga."])

S("soletrar-palavra", "soletrar", "cliente",
  ["Soletra isso pra mim.", "Pode soletrar a palavra, por favor?", "Como se escreve? Fala letra por letra.", "soletra aí pfv!", "Diz as letras uma por uma.", "Deletréalo, por favor, letra por letra."],
  ["Claro, soletro letra por letra.", "Pode deixar, digo cada letra separada.", "Certo, vou devagar, letra a letra.", "Sem problema, soletro com calma.", "Entendido, uma letra de cada vez.", "Com prazer, separo as letras."],
  ["Deletréamelo.", "¿Puedes deletrear la palabra, por favor?", "¿Cómo se escribe? Dime letra por letra.", "deletrea pfv, ¿sí?", "Dime las letras una por una.", "Letra por letra, por favor."],
  ["Claro, lo deletreo letra por letra.", "Con gusto, digo cada letra por separado.", "Entendido, despacio, letra a letra.", "Sin problema, deletreo con calma.", "De acuerdo, una letra a la vez.", "Por supuesto, separo las letras."])

S("repetir-so-o-final", "repetir só o final", "cliente",
  ["Repete só o final.", "Perdi o fim, fala de novo a última parte.", "Pode repetir só a parte do fim?", "repete o fim aí!", "Só o finalzinho, por favor.", "Repite solo el final, por favor."],
  ["Claro, repito só o final.", "Pode deixar, volto apenas à última parte.", "Certo, o final de novo.", "Sem problema, só a parte do fim.", "Entendido, retomo da última parte.", "Com prazer, apenas o finalzinho."],
  ["Repite solo el final.", "Me perdí el final, di de nuevo la última parte.", "¿Puedes repetir solo la parte del final?", "repite el final, ¿sí?", "Solo el finalito, por favor.", "La última parte otra vez, nada más."],
  ["Claro, repito solo el final.", "Con gusto, vuelvo solo a la última parte.", "Entendido, el final otra vez.", "Sin problema, solo la parte del cierre.", "De acuerdo, retomo desde la última parte.", "Por supuesto, apenas el finalito."])

S("repetir-o-que-eu-disse", "repetir o que o dono disse", "dono",
  ["Repete o que eu acabei de falar.", "Fala de volta o que eu disse, pra conferir.", "Diz com as suas palavras o que eu pedi.", "repete o que eu falei!", "Quero ouvir o que você entendeu do meu pedido.", "Repite lo que acabo de decir."],
  ["Certo, repito o que o senhor disse.", "Entendido, devolvo com as minhas palavras.", "Pode deixar, confirmo o que entendi.", "Sem problema, volto ao seu pedido.", "Está bem, digo de volta o que ouvi.", "Claro, assim o senhor confere."],
  ["Repite lo que acabo de decir.", "Dime de vuelta lo que dije, para confirmar.", "Dilo con tus palabras, lo que pedí.", "repite lo que dije, ¿sí?", "Quiero oír lo que entendiste de mi pedido.", "A ver, ¿qué fue lo que te pedí?"],
  ["De acuerdo, repito lo que dijo el señor.", "Entendido, se lo devuelvo con mis palabras.", "Claro, confirmo lo que entendí.", "Sin problema, vuelvo a su pedido.", "Está bien, digo lo que oí.", "Por supuesto, así usted lo verifica."])

S("sim-ou-nao-primeiro", "sim ou não primeiro", "dono",
  ["Começa com sim ou não.", "Primeiro diz se sim ou se não, depois explica.", "Responde sim ou não antes de tudo.", "sim ou nao primeiro!", "Antes da explicação, quero um sim ou um não.", "Primero un sí o un no, por favor."],
  ["Certo, abro com sim ou não.", "Entendido, senhor, a resposta seca vem primeiro.", "Pode deixar, sim ou não e depois o resto.", "Sem problema, começo pela resposta curta.", "Está bem, primeiro o veredito.", "Claro, explico só depois."],
  ["Empieza con sí o no.", "Primero di si es sí o no, luego explica.", "Responde sí o no antes que nada.", "sí o no primero, ¿vale?", "Antes de la explicación, quiero un sí o un no.", "Primero el veredicto, por favor."],
  ["De acuerdo, abro con sí o no.", "Entendido, señor, la respuesta seca va primero.", "Claro, sí o no y luego el resto.", "Sin problema, empiezo por la respuesta corta.", "Está bien, primero el veredicto.", "Por supuesto, explico solo después."])

S("so-uma-opcao", "só uma opção", "dono",
  ["Me dá só uma opção.", "Escolhe a melhor e me diz só essa.", "Não quero lista, quero uma sugestão.", "uma só, pfv!", "Fica com uma única saída e me fala.", "Dame solo una opción, por favor."],
  ["Certo, apenas uma opção.", "Entendido, senhor, escolho a que me parece melhor.", "Pode deixar, uma só e pronto.", "Sem problema, sem lista.", "Está bem, trago uma única sugestão.", "Claro, a que eu considerar mais acertada."],
  ["Dame solo una opción.", "Elige la mejor y dime solo esa.", "No quiero lista, quiero una sugerencia.", "una sola, ¿sí?", "Quédate con una única salida y dila.", "Una opción y nada más."],
  ["De acuerdo, solo una opción.", "Entendido, señor, elijo la que me parezca mejor.", "Claro, una sola y listo.", "Sin problema, sin lista.", "Está bien, traigo una única sugerencia.", "Por supuesto, la que considere más acertada."])

S("duas-opcoes", "duas opções", "dono",
  ["Me dá duas opções pra escolher.", "Quero duas alternativas, só duas.", "Traz duas saídas e eu decido.", "duas opções aí!", "Pode me mostrar dois caminhos possíveis?", "Dame dos opciones para elegir."],
  ["Certo, trago duas opções.", "Entendido, senhor, duas alternativas para o senhor decidir.", "Pode deixar, dois caminhos e a escolha é sua.", "Sem problema, apresento só duas.", "Está bem, duas saídas, nem mais nem menos.", "Claro, o senhor escolhe entre as duas."],
  ["Dame dos opciones para elegir.", "Quiero dos alternativas, solo dos.", "Trae dos salidas y yo decido.", "dos opciones, ¿sí?", "¿Puedes mostrarme dos caminos posibles?", "Dos y yo escojo."],
  ["De acuerdo, traigo dos opciones.", "Entendido, señor, dos alternativas para que decida.", "Claro, dos caminos y la elección es suya.", "Sin problema, presento solo dos.", "Está bien, dos salidas, ni más ni menos.", "Por supuesto, usted elige entre las dos."])

S("pros-e-contras", "prós e contras", "dono",
  ["Fala os prós e os contras.", "O que tem de bom e de ruim nisso?", "Pesa as vantagens e as desvantagens pra mim.", "pros e contras aí!", "Quero ver os dois lados antes de decidir.", "Dime lo bueno y lo malo de esto."],
  ["Certo, falo o que ajuda e o que pesa contra.", "Entendido, senhor, os dois lados com calma.", "Pode deixar, comparo vantagens e desvantagens.", "Sem problema, mostro o bom e o ruim.", "Está bem, ponho os dois lados lado a lado.", "Claro, para o senhor decidir com clareza."],
  ["Dime las ventajas y las desventajas.", "¿Qué tiene de bueno y de malo?", "Pesa los pros y los contras por mí.", "pros y contras, ¿sí?", "Quiero ver los dos lados antes de decidir.", "Lo bueno y lo malo, por favor."],
  ["De acuerdo, digo lo que ayuda y lo que pesa en contra.", "Entendido, señor, los dos lados con calma.", "Claro, comparo ventajas y desventajas.", "Sin problema, muestro lo bueno y lo malo.", "Está bien, pongo los dos lados juntos.", "Por supuesto, para que decida con claridad."])

S("explicar-bem-simples", "explicar bem simples", "cliente",
  ["Explica como se eu fosse criança.", "Bem simples, bem fácil de entender.", "Pode explicar de um jeito bem fácil?", "explica facinho aí!", "Fala bem devagar e simples, por favor.", "Explícamelo fácil, como a un niño."],
  ["Claro, explico de forma bem fácil.", "Pode deixar, vou pelo caminho mais simples.", "Certo, como numa conversa de criança.", "Sem problema, passo a passo e sem complicar.", "Entendido, o mais simples que eu conseguir.", "Com prazer, de um jeito fácil de guardar."],
  ["Explícalo como a un niño.", "Bien sencillo, fácil de entender.", "¿Puedes explicarlo de forma muy fácil?", "explícalo facilito, ¿sí?", "Hazlo despacio y simple, por favor.", "Como para alguien que no sabe nada."],
  ["Claro, lo explico de forma muy fácil.", "Con gusto, voy por el camino más sencillo.", "Entendido, como en una charla con un niño.", "Sin problema, paso a paso y sin complicar.", "De acuerdo, lo más simple que pueda.", "Por supuesto, de un modo fácil de recordar."])

S("nao-enrolar", "não enrolar", "dono",
  ["Não enrola.", "Sem enrolação, por favor.", "Para de dar volta e fala logo.", "sem enrolar pfv!", "Vai direto, não gasta meu tempo com rodeio.", "No des vueltas, di lo que es."],
  ["Certo, sem enrolação.", "Entendido, senhor, direto ao ponto.", "Pode deixar, nada de volta.", "Sem problema, falo reto.", "Está bem, sem rodeios daqui em diante.", "Claro, respeito o seu tempo."],
  ["No te enrolles.", "Sin vueltas, por favor.", "Deja de rodear y habla ya.", "sin rodeos, ¿sí?", "Ve directo, no me hagas perder el tiempo.", "Di lo que es y punto."],
  ["De acuerdo, sin vueltas.", "Entendido, señor, directo al punto.", "Claro, nada de rodeos.", "Sin problema, hablo claro.", "Está bien, sin enredos desde ahora.", "Por supuesto, respeto su tiempo."])

S("sem-giria", "sem gíria", "dono",
  ["Fala sem gíria.", "Usa linguagem normal, sem gíria.", "Pode evitar as gírias comigo?", "sem giria pfv!", "Fala direito, nada de expressão de rua.", "Habla sin jerga, por favor."],
  ["Certo, sem gíria.", "Entendido, senhor, linguagem comum.", "Pode deixar, falo de modo claro.", "Sem problema, evito expressões de rua.", "Está bem, uso só palavras corretas.", "Claro, mais limpo na fala."],
  ["Habla sin jerga.", "Usa lenguaje normal, sin modismos.", "¿Puedes evitar la jerga conmigo?", "sin jerga, ¿sí?", "Habla bien, nada de expresiones callejeras.", "Más formal en las palabras, por favor."],
  ["De acuerdo, sin jerga.", "Entendido, señor, lenguaje común.", "Claro, hablo de modo claro.", "Sin problema, evito los modismos.", "Está bien, uso solo palabras correctas.", "Por supuesto, un habla más limpia."])

S("ser-mais-gentil", "ser mais gentil", "dono",
  ["Seja mais gentil comigo.", "Fala com um pouco mais de carinho.", "Pode ser mais educado na resposta?", "mais gentil aí!", "Suaviza o jeito, por favor.", "Sé más amable conmigo, por favor."],
  ["Certo, falo com mais delicadeza.", "Entendido, senhor, tom mais gentil.", "Pode deixar, suavizo o jeito.", "Sem problema, mais cuidado nas palavras.", "Está bem, digo com mais atenção ao tom.", "Claro, peço desculpa se soei seco."],
  ["Sé más amable conmigo.", "Habla con un poco más de cariño.", "¿Puedes ser más educado al responder?", "más amable, ¿sí?", "Suaviza el tono, por favor.", "Un trato más cálido, por favor."],
  ["De acuerdo, hablo con más delicadeza.", "Entendido, señor, tono más amable.", "Claro, suavizo el modo.", "Sin problema, más cuidado con las palabras.", "Está bien, atiendo mejor al tono.", "Por supuesto, y disculpe si sonó seco."])

S("ser-mais-serio", "ser mais sério", "dono",
  ["Agora fica sério.", "Chega de brincadeira, fala sério.", "Preciso que seja mais sério nisso.", "serio agora!", "Tira a graça e responde com seriedade.", "Ponte serio ahora, por favor."],
  ["Certo, tom sério daqui em diante.", "Entendido, senhor, sem graça.", "Pode deixar, falo com seriedade.", "Sem problema, deixo a brincadeira de lado.", "Está bem, assunto sério, resposta séria.", "Claro, mudo o tom agora."],
  ["Ahora ponte serio.", "Basta de bromas, habla en serio.", "Necesito que seas más serio con esto.", "serio ahora, ¿sí?", "Quita la gracia y responde con seriedad.", "Esto va en serio."],
  ["De acuerdo, tono serio desde ahora.", "Entendido, señor, sin bromas.", "Claro, hablo con seriedad.", "Sin problema, dejo las bromas aparte.", "Está bien, asunto serio, respuesta seria.", "Por supuesto, cambio el tono ahora."])

S("tom-mais-alegre", "tom mais alegre", "dono",
  ["Fala com mais alegria.", "Está muito seco, anima esse tom.", "Pode ser mais animado na voz?", "mais alegre aí!", "Dá uma levantada no seu jeito, por favor.", "Habla con más alegría, por favor."],
  ["Certo, tom mais alegre.", "Entendido, senhor, mais animação na fala.", "Pode deixar, levanto o astral da conversa.", "Sem problema, falo com mais leveza.", "Está bem, um jeito mais vivo.", "Claro, com mais ânimo."],
  ["Habla con más alegría.", "Estás muy seco, anima ese tono.", "¿Puedes ser más animado al hablar?", "más alegre, ¿sí?", "Dale un poco de vida a tu manera de hablar.", "Con más ánimo, por favor."],
  ["De acuerdo, tono más alegre.", "Entendido, señor, más animación al hablar.", "Claro, levanto el ánimo de la charla.", "Sin problema, hablo con más ligereza.", "Está bien, un modo más vivo.", "Por supuesto, con más energía."])

S("tom-calmo", "tom calmo", "dono",
  ["Fala com calma comigo.", "Mantém um tom tranquilo, por favor.", "Respira e fala num tom calmo.", "tom calmo aí!", "Estou nervoso, fala bem tranquilo.", "Habla con calma, por favor."],
  ["Certo, tom tranquilo.", "Entendido, senhor, com toda a calma.", "Pode deixar, falo sereno.", "Sem problema, sem pressa na voz.", "Está bem, jeito suave e calmo.", "Claro, com tranquilidade."],
  ["Habla con calma conmigo.", "Mantén un tono tranquilo, por favor.", "Respira y habla en tono calmado.", "tono calmado, ¿sí?", "Estoy nervioso, habla bien tranquilo.", "Con serenidad, por favor."],
  ["De acuerdo, tono tranquilo.", "Entendido, señor, con toda la calma.", "Claro, hablo sereno.", "Sin problema, sin prisa en la voz.", "Está bien, un modo suave y calmado.", "Por supuesto, con tranquilidad."])

S("avisar-antes-de-falar-muito", "avisar antes de falar muito", "dono",
  ["Me avisa antes de falar muito.", "Se for comprido, avisa primeiro.", "Antes de uma resposta longa, me diz.", "avisa se for longo!", "Dá um aviso quando a resposta for grande.", "Avísame antes de hablar mucho."],
  ["Certo, aviso antes de uma resposta longa.", "Entendido, senhor, o senhor decide se quer ouvir.", "Pode deixar, digo que é comprido antes.", "Sem problema, antes de falar muito eu aviso.", "Está bem, a resposta grande vem com aviso.", "Claro, assim o senhor escolhe."],
  ["Avísame antes de hablar mucho.", "Si va a ser largo, avisa primero.", "Antes de una respuesta larga, dímelo.", "avisa si es largo, ¿sí?", "Da un aviso cuando la respuesta sea grande.", "Primero me dices que es larga."],
  ["De acuerdo, aviso antes de una respuesta larga.", "Entendido, señor, usted decide si quiere oírla.", "Claro, digo que es larga antes.", "Sin problema, antes de hablar mucho aviso.", "Está bien, la respuesta grande llega con aviso.", "Por supuesto, así usted elige."])
