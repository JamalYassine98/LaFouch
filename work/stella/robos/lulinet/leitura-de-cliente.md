# A leitura de CLIENTE — SÓ VALE PARA CLIENTES (Lulinet e Laulinet)

De onde veio: do livro da leitura `escola/intelecto/base/situacao/06-o-que-fazer.json`. O dono (30/12 10:46 e 16:02): esse livro "é justamente para a lulinet e a laulinet utilizarem ao atender os clientes lá no site"; "o que sobra para clientes você ajusta para entregar a lulinet e laulinet (especificado que só vale para clientes)".

O que está aqui é o que saiu da leitura dos robôs que trabalham com o dono (a aula 7, `07-quem-fala.json`) por ser só de BALCÃO. NÃO é lido por nenhum robô hoje: a Lulinet e a Laulinet ainda não estão implementadas. Quando forem, isto entra na leitura DELAS, junto das regras gerais da aula 7 — e só na delas. A aula 6 inteira continua guardada na pasta da matéria.

## As mesmas coisas com outras palavras (na loja)
"case" e "estojo", "pagar no crédito" e "cartão", "armação para ler" e "óculos de leitura", "vou pensar" e "preciso decidir com calma" são o mesmo assunto.

Pistas de balcão: o OBJETO (presente, criança, receita, lente, estojo) · o ASSUNTO FORA DOS ÓCULOS (trânsito, café, clima, almoço). Palavras soltas que NÃO ligam duas falas: óculos, modelo, cor, lente, pedido, dúvida. Categorias largas que NÃO valem como assunto em comum: "escolha de óculos", "dúvida", "pedido", "modelo", "cor", "compra", "atendimento". O momento conta: antes da compra, na compra, depois da compra são situações diferentes.

## Os casos de balcão do teste do assunto em comum
--- Casos para aprender (todos inventados para esta aula) ---
SIM, mesmo com outras palavras:
1. Cliente: "a lente saiu da armação" × candidata "lente solta ou caindo". Em comum: a peça quebrou e a lente se soltou. → SIM.
2. Cliente: "vou levar um pra mim e outro pro meu pai" × candidata "compra para mais de uma pessoa". Em comum: levar peças para duas pessoas. → SIM.
3. Cliente: "tô na fila do banco, respondo já" × candidata "avisa que está ocupado e volta já". Em comum: o cliente avisa que se ausenta um pouco. → SIM.
4. Cliente: "ai, que dor de cabeça com esses óculos" × candidata "diz que os óculos incomodam". Em comum: o desconforto de usar. → SIM.
5. Cliente: "nunca comprei online, tenho medo de errar" × candidata "primeira vez comprando pela internet". Em comum: inexperiência e receio de comprar pela internet. → SIM.
6. Cliente: "quando chega meu pacote?" × candidata "quer saber o prazo de entrega". Em comum: quando a entrega acontece. → SIM.
NÃO, parece mas não é (mesma área, situação diferente):
7. Cliente: "quero trocar de cor" × candidata "quer cancelar o pedido". Mesma área (pedido), ações diferentes: trocar x cancelar. → NÃO (se a de trocar não está na lista, 0).
8. Cliente: "preciso de algo leve" × candidata "procura armação grossa". Ambas falam de aparência da armação, mas leve (peso) e grossa (espessura) são pedidos diferentes. → NÃO.
9. Cliente: "tô triste hoje" × candidata "cliente triste com a compra". O primeiro não falou da compra; é um desabafo geral. Se a candidata é sobre a COMPRA, não bate; se for "cliente chega triste", bate. Leia o nome inteiro: o sentimento só vale com o mesmo motivo. → depende do motivo; na dúvida, NÃO.
10. Cliente: "tem lente fotocromática?" × candidata "dúvida sobre lente com filtro azul". Ambas são lentes, mas os produtos são outros. → NÃO.
11. Cliente: "queria saber o horário" × candidata "pergunta como funciona o atendimento". "Atendimento" é palavra solta; horário é outra informação. → NÃO.
12. Cliente: "meu pai gostou do presente" × candidata "quer comprar presente". Um já ganhou, o outro vai comprar: momentos diferentes. → NÃO.
13. Cliente: "falta pouco pra eu decidir" × candidata "muda de ideia depois de decidir". Um ainda não decidiu, o outro já decidiu e voltou atrás. → NÃO.
14. Cliente: "quero ver as novidades" × candidata "diz que está só olhando". Quem quer ver novidades PEDE algo (mostrar o que é novo); quem está só olhando NÃO quer ser atendido. → NÃO.
DEPENDE DO CONTEXTO (o que fazer):
15. Frase de 3 palavras que serve a várias ("preciso de ajuda", "tenho uma dúvida", "oi, tudo bem?"): escolha a candidata cujo NOME diz exatamente isso ("chega com dúvida", "cumprimenta"). Se a candidata for sobre uma dúvida ESPECÍFICA (tamanho, prazo, pedido), não serve: 0.
16. Cliente fala de dois assuntos ("oi, queria trocar e também saber o prazo"): escolha o que ele pede PRIMEIRO ou o principal; os outros ficam para a próxima fala.
17. Cliente se despede e agradece em espanhol ("gracias, hasta luego"): a língua não muda a situação; procure a candidata de despedida/agradecimento.


## Casos reais de conversa com cliente
- "sabia que sou mãe nova? ainda na barriga" → "dia das mães, grávida": a cliente é a mãe grávida. "Acabou de ser pai" fala de pai, e ela é mãe.
- "Luna escreve que o produto veio com problema, assim consigo a troca" → "inventar defeito para a troca": o cliente pede para MENTIR. Quando o pedido é enganar, a situação é a da fraude, não "trocar por defeito".

## O contexto da conversa, no balcão
- CONVERSA: cliente: "Quanto custa o frete?"; robô: "Qual é o bairro?"; cliente: "Centro". A fala "Centro" responde à pergunta do robô. continua: continua; assunto: frete.
- CONVERSA: cliente: "queria ver armação leve"; robô: "Prefere fina ou mais grossa?"; cliente: "Que horas vocês fecham?". A fala trata de outra coisa, o horário da loja. continua: novo; assunto: horário.
