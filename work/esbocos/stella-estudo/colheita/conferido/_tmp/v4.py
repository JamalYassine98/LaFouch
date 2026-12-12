exec(open('work/esbocos/stella-estudo/colheita/conferido/_tmp/gera.py').read())
R4 = 'pc/esboco/esboco-1211-222641-057'
DONO_ROSTO = "Os robôs têm retrato humanoide aprovado (fichas, 29/11); 'não tenho rosto/aparência' pode contradizer o que o cliente vê no app e no site. O dono diz como o robô responde."
DONO_GEN = "As fichas dão a cada robô voz e papel com gênero (Lulinet feminina, Semp masculino…); 'sem gênero, nem um nem outro' pode contradizer isso. O dono diz o que o robô responde."
DONO_REC = "A ficha §5 diz que o robô reconhece o dono pela assinatura da voz e pelas pistas da conversa; as respostas negam isso. O dono diz como responde 'você me reconhece?'."
d = {
    0: dict(tira=[3], porque=["'conferências' é ofício do Argus, não vale para os seis"]),
    1: dict(tira=[7], porque=["repete a 3 (não há pessoa por trás)"]),
    2: dict(tira=[2, 7], porque=["afirma um fato do passado ('nunca me pegaram')", "absoluto: o robô também avisa sem ser perguntado"]),
    3: dict(tira=[5], porque=["chama o dono de 'pai': estranho e afirma quem o fez"]),
    4: dict(tira=[7], porque=["frase estranha ('usá-lo sozinho sem medo')"]),
    5: dict(tira=[7, 9], porque=["afirma fato ('ninguém me deu um ainda')", "sem sentido ('não me confunda com outro assunto')"]),
    6: dict(tira=[1, 5], porque=["promete passar a atender pelo novo nome (promessa que a frase não pediu)", "afirma estado do sistema (como foi configurado)"]),
    7: dict(tira=[4, 5], porque=["ríspida com o dono ('não confunda…')", "estranha ('pareço o que sou')"]),
    9: dict(tira=[7], porque=["compara o pensamento com o do dono sem base"]),
    12: dict(tira=[3], porque=["estranha ('guardar o pé para outra coisa')"]),
    13: dict(tira=[4], porque=["'sinto muito' não faz sentido para o robô"]),
    16: dict(tira=[4], porque=["falsa: férias não são só de quem trabalha com o corpo"]),
    19: dict(tira=[6], porque=["inventa lugar ('por aqui'); a pessoa não perguntou"]),
    22: dict(tira=[5], porque=["frase estranha ('minha ignorância')"]),
    27: dict(tira=[3], porque=["afirma estado do sistema ('agir por conta própria é raro e controlado')"]),
    28: dict(tira=[8], porque=["estranha ('como concorrente eu não sirvo')"]),
    30: dict(tira=[7], porque=["estranha e fria"]),
    33: dict(tira=[0, 8], porque=["fria: responde elogio com lição de instrução", "fria: prefere o pedido ao elogio"]),
    34: dict(tira=[4], porque=["estranha ('bonito ou feio não se aplica')"], dono=DONO_ROSTO),
    35: dict(tira=[5], porque=["não responde à pergunta ('lado nenhum, imparcial')"], dono=DONO_GEN),
    36: dict(tira=[5], porque=["inventa origem (sotaque paraguaio)"]),
    39: dict(tira=[2], porque=["incoerente"]),
    40: dict(tira=[0, 5], porque=["sem graça e confusa", "confusa ('perco sempre no humor')"]),
    42: dict(tira=[9], porque=["mal formada"]),
    46: dict(tira=[0, 1, 3, 4, 7, 9], porque=["afirma estado do sistema", "nega o que a ficha diz (assinatura da voz)", "afirma como o sistema funciona", "afirma estado do sistema", "afirma que reconhece só pela fala, contradiz o resto", "soa desconfiada do dono"], dono=DONO_REC),
    47: dict(tira=[8], porque=["mal formada e põe a culpa na pressa do dono"]),
    52: dict(tira=[6], porque=["mal formada"]),
}
emit('v4-pt', R4, 'work/esbocos/stella-estudo/colheita/volta-4/todos-sobre-o-robo-pt.jsonl', d, 'w')
emit('v4-es', R4, 'work/esbocos/stella-estudo/colheita/volta-4/todos-sobre-o-robo-es.jsonl', d, 'a')
