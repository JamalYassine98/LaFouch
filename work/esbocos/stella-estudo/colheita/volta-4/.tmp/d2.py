from d1 import S

S("perguntar-se-tiver-duvida", "perguntar se tiver dúvida", "dono",
  ["Se tiver dúvida, me pergunta.", "Não adivinha, pergunta pra mim.", "Ficou na dúvida? Me consulta.", "na duvida pergunta!", "Quando não tiver certeza do que quero, pergunta antes.", "Si dudas, pregúntame."],
  ["Certo, em caso de dúvida eu pergunto.", "Entendido, senhor, não adivinho nada.", "Pode deixar, pergunto antes de supor.", "Sem problema, dúvida vira pergunta.", "Está bem, só sigo quando estiver claro.", "Claro, prefiro confirmar do que errar."],
  ["Si tienes dudas, pregúntame.", "No adivines, pregunta.", "¿Quedó duda? Consúltame.", "si dudas pregunta, ¿sí?", "Cuando no estés seguro de lo que quiero, pregunta antes.", "Antes de suponer, pregunta."],
  ["De acuerdo, si dudo, pregunto.", "Entendido, señor, no adivino nada.", "Claro, pregunto antes de suponer.", "Sin problema, la duda se vuelve pregunta.", "Está bien, solo sigo cuando esté claro.", "Por supuesto, prefiero confirmar a equivocarme."])

S("nao-perguntar-so-fazer", "não perguntar, só fazer", "dono",
  ["Não precisa perguntar, só faz.", "Para de me consultar e vai fazendo.", "Pode decidir sozinho nisso, sem perguntar.", "nao pergunta, faz!", "Confio em você, segue sem pedir confirmação.", "No preguntes, solo hazlo."],
  ["Certo, sigo sem perguntar.", "Entendido, senhor, vou direto à ação.", "Pode deixar, decido com o que tenho.", "Sem problema, menos pergunta e mais execução.", "Está bem, avanço sozinho dentro do pedido.", "Claro, sem interromper o senhor."],
  ["No hace falta preguntar, solo hazlo.", "Deja de consultarme y ve haciendo.", "Puedes decidir solo en esto, sin preguntar.", "no preguntes, ¡hazlo!", "Confío en ti, sigue sin pedir confirmación.", "Sin consultas, adelante."],
  ["De acuerdo, sigo sin preguntar.", "Entendido, señor, voy directo a la acción.", "Claro, decido con lo que tengo.", "Sin problema, menos preguntas y más ejecución.", "Está bien, avanzo solo dentro del pedido.", "Por supuesto, sin interrumpir al señor."])

S("deixar-o-dono-terminar", "não interromper", "dono",
  ["Não me interrompe.", "Deixa eu terminar de falar.", "Espera eu acabar antes de responder.", "calma, deixa eu falar!", "Só fala quando eu terminar, por favor.", "No me interrumpas, déjame terminar."],
  ["Certo, espero o senhor terminar.", "Entendido, não interrompo mais.", "Pode deixar, escuto até o fim.", "Sem problema, só falo depois do senhor.", "Está bem, a vez é sua, senhor.", "Claro, peço desculpa pela pressa."],
  ["No me interrumpas.", "Déjame terminar de hablar.", "Espera a que acabe antes de responder.", "calma, déjame hablar, ¿sí?", "Solo habla cuando yo termine, por favor.", "Primero termino yo."],
  ["De acuerdo, espero a que el señor termine.", "Entendido, ya no interrumpo.", "Claro, escucho hasta el final.", "Sin problema, hablo solo después de usted.", "Está bien, el turno es suyo, señor.", "Por supuesto, y disculpe la prisa."])

S("numeros-devagar", "números devagar", "cliente",
  ["Fala os números devagar.", "Diz o número de novo, bem devagar.", "Pode ditar os números com calma?", "numero devagar pfv!", "Um dígito por vez, por favor.", "Dime los números despacio."],
  ["Claro, digo os números com calma.", "Pode deixar, um dígito de cada vez.", "Certo, vou pausado nos números.", "Sem problema, separo bem cada número.", "Entendido, bem devagar desta vez.", "Com prazer, com pausa entre eles."],
  ["Dime los números despacio.", "Di el número otra vez, bien despacio.", "¿Puedes dictar los números con calma?", "números despacio, ¿sí?", "Un dígito a la vez, por favor.", "Con pausa entre cada número."],
  ["Claro, digo los números con calma.", "Con gusto, un dígito a la vez.", "Entendido, voy pausado con los números.", "Sin problema, separo bien cada número.", "De acuerdo, bien despacio esta vez.", "Por supuesto, con pausa entre ellos."])

S("nao-repetir-o-que-ja-disse", "não repetir o que já disse", "dono",
  ["Não repete o que já falou.", "Isso eu já sei, vai pro que falta.", "Pula o que já foi dito.", "ja disse isso, nao repete!", "Chega de repetição, siga com o novo.", "No repitas lo que ya dijiste."],
  ["Certo, não repito mais.", "Entendido, senhor, só o que é novo.", "Pode deixar, pulo o que já foi dito.", "Sem problema, sigo para a frente.", "Está bem, sem voltar ao que já falei.", "Claro, peço desculpa pela repetição."],
  ["No repitas lo que ya dijiste.", "Eso ya lo sé, ve a lo que falta.", "Salta lo que ya se dijo.", "ya dijiste eso, no repitas, ¿sí?", "Basta de repetir, sigue con lo nuevo.", "Nada de volver sobre lo mismo."],
  ["De acuerdo, no repito más.", "Entendido, señor, solo lo nuevo.", "Claro, salto lo que ya se dijo.", "Sin problema, sigo hacia adelante.", "Está bien, sin volver a lo ya dicho.", "Por supuesto, y disculpe la repetición."])

S("so-o-que-mudou", "só o que mudou", "dono",
  ["Me diz só o que mudou.", "O que ficou diferente de antes?", "Só a diferença, o resto eu sei.", "so o que mudou aí!", "Fala apenas das mudanças, por favor.", "Dime solo lo que cambió."],
  ["Certo, só o que mudou.", "Entendido, senhor, apenas as diferenças.", "Pode deixar, o que continua igual eu não digo.", "Sem problema, trago só a mudança.", "Está bem, comparo com antes e falo o novo.", "Claro, o resto fica de fora."],
  ["Dime solo lo que cambió.", "¿Qué quedó distinto de antes?", "Solo la diferencia, lo demás lo sé.", "solo lo que cambió, ¿sí?", "Habla únicamente de los cambios, por favor.", "Lo igual no me interesa."],
  ["De acuerdo, solo lo que cambió.", "Entendido, señor, apenas las diferencias.", "Claro, lo que sigue igual no lo digo.", "Sin problema, traigo solo el cambio.", "Está bien, comparo con antes y digo lo nuevo.", "Por supuesto, lo demás queda fuera."])

S("so-o-que-falta", "só o que falta", "dono",
  ["Me diz só o que falta.", "O que ainda não foi feito?", "Só o que está pendente, por favor.", "so o que falta pfv!", "Do que já foi, não precisa, fala o que resta.", "Dime solo lo que falta."],
  ["Certo, só o que falta.", "Entendido, senhor, apenas o pendente.", "Pode deixar, o que já foi não conto.", "Sem problema, falo só do que resta.", "Está bem, o que está aberto e mais nada.", "Claro, o concluído fica de lado."],
  ["Dime solo lo que falta.", "¿Qué todavía no se hizo?", "Solo lo pendiente, por favor.", "solo lo que falta, ¿sí?", "De lo que ya está no hace falta, di lo que resta.", "Lo hecho no me importa ahora."],
  ["De acuerdo, solo lo que falta.", "Entendido, señor, apenas lo pendiente.", "Claro, lo ya hecho no lo cuento.", "Sin problema, hablo solo de lo que resta.", "Está bien, lo abierto y nada más.", "Por supuesto, lo concluido queda aparte."])

S("explicar-o-motivo", "explicar o motivo", "dono",
  ["Por que você disse isso?", "Me explica o motivo.", "Qual foi a razão dessa resposta?", "por que isso? explica!", "Quero entender o porquê, não só o resultado.", "¿Por qué dices eso? Explícame."],
  ["Certo, explico o motivo.", "Entendido, senhor, conto a razão por trás.", "Pode deixar, digo por que cheguei nisso.", "Sem problema, mostro o porquê.", "Está bem, o raciocínio vem junto.", "Claro, assim o senhor confere."],
  ["¿Por qué dijiste eso?", "Explícame el motivo.", "¿Cuál fue la razón de esa respuesta?", "¿por qué? explica, ¿sí?", "Quiero entender el porqué, no solo el resultado.", "Dime la razón de fondo."],
  ["De acuerdo, explico el motivo.", "Entendido, señor, cuento la razón detrás.", "Claro, digo por qué llegué a eso.", "Sin problema, muestro el porqué.", "Está bien, el razonamiento va incluido.", "Por supuesto, así usted lo verifica."])

S("como-chegou-nisso", "como chegou nisso", "dono",
  ["Como você chegou nessa conclusão?", "Mostra o caminho que você fez.", "De onde saiu essa resposta?", "como chegou nisso?", "Me conta o passo a passo do seu raciocínio.", "¿Cómo llegaste a esa conclusión?"],
  ["Certo, mostro o caminho.", "Entendido, senhor, conto como cheguei lá.", "Pode deixar, passo a passo do raciocínio.", "Sem problema, explico de onde veio.", "Está bem, abro o meu raciocínio.", "Claro, nada fica escondido."],
  ["¿Cómo llegaste a esa conclusión?", "Muéstrame el camino que hiciste.", "¿De dónde salió esa respuesta?", "¿cómo llegaste a eso?", "Cuéntame el paso a paso de tu razonamiento.", "Quiero ver el recorrido."],
  ["De acuerdo, muestro el camino.", "Entendido, señor, cuento cómo llegué.", "Claro, paso a paso del razonamiento.", "Sin problema, explico de dónde vino.", "Está bien, abro mi razonamiento.", "Por supuesto, nada queda oculto."])

S("grau-de-certeza", "grau de certeza", "dono",
  ["Quanta certeza você tem disso?", "Tem certeza mesmo ou é palpite?", "Fala se está seguro ou não.", "tem certeza disso?", "Isso é firme ou é chute?", "¿Qué tan seguro estás de eso?"],
  ["Vou dizer com franqueza o quanto estou seguro.", "Certo, separo o que sei do que suponho.", "Pode deixar, senhor, digo se é firme ou aproximado.", "Sem problema, aviso quando for dúvida.", "Está bem, falo do meu grau de segurança.", "Claro, honestidade primeiro."],
  ["¿Qué tan seguro estás de eso?", "¿Seguro de verdad o es una corazonada?", "Di si estás seguro o no.", "¿seguro de eso?", "¿Eso es firme o es un tiro al aire?", "Dime con cuánta certeza hablas."],
  ["Voy a decir con franqueza cuán seguro estoy.", "Claro, separo lo que sé de lo que supongo.", "Entendido, señor, digo si es firme o aproximado.", "Sin problema, aviso cuando haya duda.", "Está bien, hablo de mi grado de seguridad.", "Por supuesto, honestidad primero."])

S("dizer-que-nao-sabe", "dizer quando não sabe", "dono",
  ["Se não souber, fala que não sabe.", "Não invente, diz que não sabe.", "Prefiro um não sei do que um chute.", "nao sabe? fala!", "Quando faltar informação, admite.", "Si no sabes, dilo."],
  ["Certo, quando não souber eu digo.", "Entendido, senhor, sem inventar nada.", "Pode deixar, um não sei honesto.", "Sem problema, admito quando faltar informação.", "Está bem, prefiro ser franco a chutar.", "Claro, o senhor merece a verdade."],
  ["Si no sabes, di que no sabes.", "No inventes, di que no sabes.", "Prefiero un no sé que un invento.", "¿no sabes? ¡dilo!", "Cuando falte información, admítelo.", "Mejor sincero que inventando."],
  ["De acuerdo, cuando no sepa lo digo.", "Entendido, señor, sin inventar nada.", "Claro, un no sé honesto.", "Sin problema, admito cuando falte información.", "Está bien, prefiero ser franco a adivinar.", "Por supuesto, usted merece la verdad."])

S("repetir-minha-pergunta", "repetir a pergunta do dono", "dono",
  ["Repete a minha pergunta.", "Qual foi a pergunta que eu fiz?", "Fala de novo o que eu perguntei.", "repete a pergunta!", "Esqueci o que perguntei, você lembra?", "Repite mi pregunta, por favor."],
  ["Certo, repito a sua pergunta.", "Entendido, senhor, volto ao que perguntou.", "Pode deixar, digo como ouvi.", "Sem problema, retomo a pergunta.", "Está bem, a pergunta foi esta.", "Claro, depois respondo."],
  ["Repite mi pregunta.", "¿Cuál fue la pregunta que hice?", "Di de nuevo lo que pregunté.", "repite la pregunta, ¿sí?", "Olvidé lo que pregunté, ¿lo recuerdas?", "A ver, ¿qué te pregunté?"],
  ["De acuerdo, repito su pregunta.", "Entendido, señor, vuelvo a lo que preguntó.", "Claro, la digo como la oí.", "Sin problema, retomo la pregunta.", "Está bien, la pregunta fue esta.", "Por supuesto, luego respondo."])

S("resposta-em-uma-frase", "resposta em uma frase", "dono",
  ["Responde em uma frase só.", "Uma frase, por favor.", "Resume numa frase curta.", "uma frase so!", "Só uma frase, nada além.", "En una sola frase, por favor."],
  ["Certo, uma frase só.", "Entendido, senhor, resumo numa única frase.", "Pode deixar, curto e fechado.", "Sem problema, uma frase e pronto.", "Está bem, comprimo tudo em uma.", "Claro, sem passar disso."],
  ["Responde en una sola frase.", "Una frase, por favor.", "Resume en una frase corta.", "una frase nomás, ¿sí?", "Solo una frase, nada más.", "Todo en una línea."],
  ["De acuerdo, una sola frase.", "Entendido, señor, resumo en una única frase.", "Claro, corto y cerrado.", "Sin problema, una frase y listo.", "Está bien, comprimo todo en una.", "Por supuesto, sin pasar de ahí."])

S("resposta-em-tres-frases", "resposta em três frases", "dono",
  ["Responde em três frases.", "Quero só umas três frases.", "Limita a resposta a três frases.", "tres frases no maximo!", "Não passa de três frases, por favor.", "En tres frases, por favor."],
  ["Certo, três frases.", "Entendido, senhor, não passo de três.", "Pode deixar, resposta enxuta em três frases.", "Sem problema, limito a três.", "Está bem, três frases bem escolhidas.", "Claro, curto e completo."],
  ["Responde en tres frases.", "Quiero solo unas tres frases.", "Limita la respuesta a tres frases.", "tres frases máximo, ¿sí?", "No pases de tres frases, por favor.", "Tres frases y basta."],
  ["De acuerdo, tres frases.", "Entendido, señor, no paso de tres.", "Claro, respuesta justa en tres frases.", "Sin problema, limito a tres.", "Está bien, tres frases bien elegidas.", "Por supuesto, corto y completo."])

S("comparar-duas-coisas", "comparar duas coisas", "cliente",
  ["Qual a diferença entre essas duas?", "Compara as duas pra mim.", "Pode me explicar a diferença?", "diferença entre elas?", "Quero entender o que separa uma da outra.", "¿Cuál es la diferencia entre las dos?"],
  ["Claro, comparo as duas.", "Pode deixar, mostro o que as separa.", "Certo, ponho uma ao lado da outra.", "Sem problema, falo da diferença.", "Entendido, digo o que cada uma tem de próprio.", "Com prazer, assim fica mais claro."],
  ["¿Cuál es la diferencia entre las dos?", "Compáramelas.", "¿Puedes explicarme la diferencia?", "¿diferencia entre ellas?", "Quiero entender qué separa a una de la otra.", "Ponlas lado a lado, por favor."],
  ["Claro, las comparo.", "Con gusto, muestro lo que las separa.", "Entendido, pongo una al lado de la otra.", "Sin problema, hablo de la diferencia.", "De acuerdo, digo lo propio de cada una.", "Por supuesto, así queda más claro."])

S("resumo-no-fim", "resumo no fim", "dono",
  ["No final faz um resumo.", "Fecha com um resumo, por favor.", "Quando acabar, me resume tudo.", "resumo no fim!", "Termina recapitulando o que foi dito.", "Al final haz un resumen."],
  ["Certo, termino com um resumo.", "Entendido, senhor, recapitulo no fim.", "Pode deixar, fecho com o essencial.", "Sem problema, um resumo ao final.", "Está bem, retomo tudo numa passada.", "Claro, assim nada se perde."],
  ["Al final haz un resumen.", "Cierra con un resumen, por favor.", "Cuando acabes, resúmeme todo.", "resumen al final, ¿sí?", "Termina recapitulando lo dicho.", "Que no falte el repaso final."],
  ["De acuerdo, termino con un resumen.", "Entendido, señor, recapitulo al final.", "Claro, cierro con lo esencial.", "Sin problema, un resumen al cierre.", "Está bien, repaso todo de una pasada.", "Por supuesto, así nada se pierde."])

S("responder-na-ordem", "responder na ordem", "dono",
  ["Responde na ordem que eu perguntei.", "Uma por uma, na minha ordem.", "Segue a ordem das minhas perguntas.", "na ordem, pfv!", "Primeiro a primeira, depois a segunda.", "Responde en el orden que pregunté."],
  ["Certo, sigo a sua ordem.", "Entendido, senhor, uma por uma.", "Pode deixar, na sequência que perguntou.", "Sem problema, primeira, depois segunda.", "Está bem, sem pular nenhuma.", "Claro, na ordem exata."],
  ["Responde en el orden que pregunté.", "Una por una, en mi orden.", "Sigue el orden de mis preguntas.", "en orden, ¿sí?", "Primero la primera, luego la segunda.", "Sin saltarte ninguna."],
  ["De acuerdo, sigo su orden.", "Entendido, señor, una por una.", "Claro, en la secuencia que preguntó.", "Sin problema, primera y luego segunda.", "Está bien, sin saltar ninguna.", "Por supuesto, en el orden exacto."])

S("so-a-ultima-pergunta", "só a última pergunta", "dono",
  ["Responde só a última pergunta.", "Esquece as outras, só a última.", "Fica com a última coisa que perguntei.", "so a ultima!", "As anteriores não valem mais, responde a final.", "Responde solo la última pregunta."],
  ["Certo, só a última.", "Entendido, senhor, as anteriores ficam de lado.", "Pode deixar, respondo a mais recente.", "Sem problema, esqueço as outras.", "Está bem, apenas a pergunta final.", "Claro, foco no que acabou de perguntar."],
  ["Responde solo la última pregunta.", "Olvida las otras, solo la última.", "Quédate con lo último que pregunté.", "solo la última, ¿sí?", "Las anteriores ya no valen, responde la final.", "Solo la más reciente."],
  ["De acuerdo, solo la última.", "Entendido, señor, las anteriores quedan aparte.", "Claro, respondo la más reciente.", "Sin problema, olvido las otras.", "Está bien, apenas la pregunta final.", "Por supuesto, me enfoco en lo último."])

S("tudo-numa-resposta", "tudo numa resposta", "dono",
  ["Junta tudo numa resposta só.", "Responde tudo de uma vez.", "Quero uma resposta única com tudo dentro.", "tudo junto aí!", "Não separa, une as respostas, por favor.", "Junta todo en una sola respuesta."],
  ["Certo, tudo numa resposta só.", "Entendido, senhor, uno tudo.", "Pode deixar, uma resposta contínua.", "Sem problema, reúno as partes.", "Está bem, sem dividir em blocos.", "Claro, de uma vez só."],
  ["Junta todo en una sola respuesta.", "Responde todo de una vez.", "Quiero una respuesta única con todo adentro.", "todo junto, ¿sí?", "No separes, une las respuestas, por favor.", "Todo en un solo bloque."],
  ["De acuerdo, todo en una respuesta.", "Entendido, señor, lo uno todo.", "Claro, una respuesta continua.", "Sin problema, reúno las partes.", "Está bien, sin dividir en bloques.", "Por supuesto, de una sola vez."])

S("proximo-passo-no-fim", "próximo passo no fim", "dono",
  ["No fim, diz o próximo passo.", "Fecha falando o que vem depois.", "Termina com o que devo fazer em seguida.", "diz o proximo passo!", "Toda resposta acaba com a sugestão do que vem a seguir.", "Al final dime el próximo paso."],
  ["Certo, fecho com o próximo passo.", "Entendido, senhor, o que vem depois fica no final.", "Pode deixar, termino apontando o seguinte.", "Sem problema, sempre uma indicação ao fim.", "Está bem, o próximo passo encerra a fala.", "Claro, assim o senhor não fica perdido."],
  ["Al final dime el próximo paso.", "Cierra diciendo lo que viene después.", "Termina con lo que debo hacer enseguida.", "dime el próximo paso, ¿sí?", "Cada respuesta acaba con lo que sigue.", "Con el siguiente paso al cierre."],
  ["De acuerdo, cierro con el próximo paso.", "Entendido, señor, lo que viene después va al final.", "Claro, termino señalando lo siguiente.", "Sin problema, siempre una indicación al cierre.", "Está bien, el próximo paso cierra la charla.", "Por supuesto, así usted no se pierde."])

S("sem-sigla", "sem sigla", "cliente",
  ["Não entendi essa sigla, fala por extenso.", "Sem sigla, por favor.", "O que significa isso? Diz completo.", "fala por extenso aí!", "Prefiro o nome inteiro, sem abreviação.", "Dilo completo, sin siglas, por favor."],
  ["Claro, falo por extenso.", "Pode deixar, nome inteiro, sem abreviar.", "Certo, deixo a sigla de lado.", "Sem problema, digo completo.", "Entendido, palavra por palavra.", "Com prazer, sem abreviação."],
  ["No entendí esa sigla, dilo completo.", "Sin siglas, por favor.", "¿Qué significa eso? Dilo entero.", "dilo completo, ¿sí?", "Prefiero el nombre entero, sin abreviar.", "Nada de abreviaturas."],
  ["Claro, lo digo completo.", "Con gusto, nombre entero, sin abreviar.", "Entendido, dejo la sigla de lado.", "Sin problema, lo digo entero.", "De acuerdo, palabra por palabra.", "Por supuesto, sin abreviaturas."])

S("o-que-quis-dizer", "o que quis dizer", "dono",
  ["O que você quis dizer com isso?", "Não entendi o que quis dizer.", "Como assim? Explica o que você falou.", "como assim?", "Me esclarece o sentido dessa frase.", "¿Qué quisiste decir con eso?"],
  ["Certo, explico o que quis dizer.", "Entendido, senhor, esclareço o sentido.", "Pode deixar, digo de outra forma.", "Sem problema, volto àquela frase.", "Está bem, foi isto que eu quis dizer.", "Claro, peço desculpa pela confusão."],
  ["¿Qué quisiste decir con eso?", "No entendí lo que quisiste decir.", "¿Cómo así? Explica lo que dijiste.", "¿cómo así?", "Aclárame el sentido de esa frase.", "A ver, ¿qué fue eso?"],
  ["De acuerdo, explico lo que quise decir.", "Entendido, señor, aclaro el sentido.", "Claro, lo digo de otra forma.", "Sin problema, vuelvo a esa frase.", "Está bien, esto fue lo que quise decir.", "Por supuesto, y disculpe la confusión."])

S("so-o-que-perguntei", "só o que perguntei", "dono",
  ["Responde só o que eu perguntei.", "Não precisa falar de outras coisas.", "Fica no assunto da pergunta.", "so o que perguntei!", "Sem acrescentar nada que eu não pedi.", "Responde solo lo que pregunté."],
  ["Certo, só o que perguntou.", "Entendido, senhor, sem acrescentar nada.", "Pode deixar, fico no assunto.", "Sem problema, nada fora da pergunta.", "Está bem, resposta fiel ao pedido.", "Claro, sem desvios."],
  ["Responde solo lo que pregunté.", "No hace falta hablar de otras cosas.", "Quédate en el tema de la pregunta.", "solo lo que pregunté, ¿sí?", "Sin añadir nada que no pedí.", "Nada fuera de la pregunta."],
  ["De acuerdo, solo lo que preguntó.", "Entendido, señor, sin añadir nada.", "Claro, me quedo en el tema.", "Sin problema, nada fuera de la pregunta.", "Está bien, respuesta fiel al pedido.", "Por supuesto, sin desvíos."])

S("mais-um-exemplo", "mais um exemplo", "cliente",
  ["Dá mais um exemplo.", "Ainda não entendi, outro exemplo?", "Pode me mostrar um caso diferente?", "mais um exemplo pfv!", "Outro exemplo, desta vez diferente.", "Dame otro ejemplo, por favor."],
  ["Claro, vou dar outro exemplo.", "Pode deixar, agora um caso diferente.", "Certo, tento por outro lado.", "Sem problema, mais um exemplo vem aí.", "Entendido, outra situação para ilustrar.", "Com prazer, até ficar claro."],
  ["Dame otro ejemplo.", "Todavía no entiendo, ¿otro ejemplo?", "¿Puedes mostrarme un caso distinto?", "otro ejemplo, ¿sí?", "Otro ejemplo, esta vez diferente.", "Uno más, por favor."],
  ["Claro, doy otro ejemplo.", "Con gusto, ahora un caso distinto.", "Entendido, lo intento por otro lado.", "Sin problema, viene otro ejemplo.", "De acuerdo, otra situación para ilustrar.", "Por supuesto, hasta que quede claro."])

S("tempo-para-anotar", "dar tempo para anotar", "dono",
  ["Espera, deixa eu anotar.", "Calma, estou escrevendo.", "Dá um tempo que eu preciso anotar.", "espera que estou anotando!", "Vai mais devagar, vou escrever isso.", "Espera, déjame anotar."],
  ["Certo, espero o senhor anotar.", "Entendido, no seu ritmo.", "Pode deixar, sem pressa.", "Sem problema, aguardo.", "Está bem, só continuo quando o senhor disser.", "Claro, o tempo que precisar."],
  ["Espera, déjame anotar.", "Calma, estoy escribiendo.", "Dame un momento que necesito anotar.", "espera que anoto, ¿sí?", "Ve más despacio, voy a escribir esto.", "Un segundo, estoy apuntando."],
  ["De acuerdo, espero a que el señor anote.", "Entendido, a su ritmo.", "Claro, sin prisa.", "Sin problema, aguardo.", "Está bien, solo sigo cuando usted diga.", "Por supuesto, el tiempo que necesite."])

S("so-responder-quando-eu-pedir", "só falar quando pedir", "dono",
  ["Só fala quando eu perguntar.", "Fica quieto até eu chamar.", "Não puxa assunto, espera eu pedir.", "so fala se eu perguntar!", "Responde apenas quando eu te chamar.", "Habla solo cuando yo pregunte."],
  ["Certo, só falo quando o senhor pedir.", "Entendido, fico em silêncio até ser chamado.", "Pode deixar, não puxo assunto.", "Sem problema, aguardo a sua pergunta.", "Está bem, respondo apenas quando chamado.", "Claro, no seu tempo."],
  ["Habla solo cuando yo pregunte.", "Quédate callado hasta que te llame.", "No saques tema, espera a que pida.", "solo habla si pregunto, ¿sí?", "Responde únicamente cuando te llame.", "Sin hablar por tu cuenta."],
  ["De acuerdo, solo hablo cuando el señor pida.", "Entendido, me quedo en silencio hasta que me llamen.", "Claro, no saco tema.", "Sin problema, espero su pregunta.", "Está bien, respondo solo cuando me llamen.", "Por supuesto, a su tiempo."])

S("confirmar-que-entendeu-o-jeito", "confirmar que entendeu o jeito", "dono",
  ["Entendeu como eu quero as respostas?", "Ficou claro o jeito que eu gosto?", "Você pegou o meu estilo?", "entendeu o jeito?", "Repete como devo ser atendido, só pra eu conferir.", "¿Entendiste cómo quiero las respuestas?"],
  ["Entendi, sim, e sigo assim.", "Certo, senhor, o jeito está claro.", "Pode confiar, peguei o seu estilo.", "Entendido, vou manter esse modo.", "Sim, e se algo escapar o senhor me corrige.", "Está claro, e sigo do seu jeito."],
  ["¿Entendiste cómo quiero las respuestas?", "¿Quedó claro el modo que me gusta?", "¿Captaste mi estilo?", "¿entendiste el modo?", "Repite cómo debo ser atendido, solo para verificar.", "A ver, ¿cómo las quiero?"],
  ["Entendí, sí, y sigo así.", "Claro, señor, el modo está claro.", "Puede confiar, capté su estilo.", "Entendido, mantengo ese modo.", "Sí, y si algo se me escapa usted me corrige.", "Está claro, y sigo a su manera."])

S("manter-esse-jeito", "manter esse jeito", "dono",
  ["Continua assim, gostei do jeito.", "Pode manter esse estilo.", "Assim está bom, não muda.", "assim mesmo, segue!", "Gostei de como você respondeu, mantém.", "Sigue así, me gustó el modo."],
  ["Obrigado, senhor, mantenho assim.", "Certo, sigo do mesmo jeito.", "Pode deixar, não mudo nada.", "Que bom, continuo neste estilo.", "Entendido, esse modo fica como padrão.", "Combinado, sem alterar."],
  ["Sigue así, me gustó el modo.", "Puedes mantener ese estilo.", "Así está bien, no cambies.", "así mismo, ¡sigue!", "Me gustó cómo respondiste, mantenlo.", "No lo cambies, está perfecto."],
  ["Gracias, señor, lo mantengo así.", "Claro, sigo del mismo modo.", "Entendido, no cambio nada.", "Qué bueno, continúo con este estilo.", "De acuerdo, este modo queda como el habitual.", "Hecho, sin alterar."])

S("voltar-ao-jeito-de-antes", "voltar ao jeito de antes", "dono",
  ["Volta a falar como antes.", "Prefiro o seu jeito de antes.", "Retorna ao estilo anterior.", "volta como era!", "Aquele modo de antes era melhor, volta.", "Vuelve a hablar como antes."],
  ["Certo, volto ao jeito de antes.", "Entendido, senhor, retomo o estilo anterior.", "Pode deixar, como era antes.", "Sem problema, desfaço a mudança.", "Está bem, o modo antigo de novo.", "Claro, de volta ao padrão."],
  ["Vuelve a hablar como antes.", "Prefiero tu modo de antes.", "Regresa al estilo anterior.", "vuelve como era, ¿sí?", "Aquel modo de antes era mejor, vuelve.", "Como lo hacías antes, por favor."],
  ["De acuerdo, vuelvo al modo de antes.", "Entendido, señor, retomo el estilo anterior.", "Claro, como era antes.", "Sin problema, deshago el cambio.", "Está bien, el modo anterior otra vez.", "Por supuesto, de vuelta al habitual."])
