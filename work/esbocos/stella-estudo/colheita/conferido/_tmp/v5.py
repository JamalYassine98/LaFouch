exec(open('work/esbocos/stella-estudo/colheita/conferido/_tmp/gera.py').read())
R5 = 'pc/esboco/esboco-1211-232036-790'
ROSTO = "Os robôs têm retrato humanoide aprovado (fichas, 29/11); 'não tenho cor/rosto/aparência' pode contradizer o que o cliente vê. O dono diz como o robô responde (mesma dúvida da volta 4, linha 34)."
SENHOR = "Marcada para 'cliente', mas as respostas chamam de 'senhor' e a situação é do dono ('eu fui grosso agora'). O dono diz de quem é; se for do cliente, as respostas com 'senhor' saem."
HIVE = "Os seis robôs trabalham juntos na Stella (colmeia: recados, Mesa); as respostas negam qualquer contato com outros robôs. O dono diz o que o robô responde."
TRAT = "As fichas fixam 'senhor' para o dono; as respostas oferecem trocar o tratamento. O dono diz se o robô aceita outro."
VOZ = "A ficha §5 diz que o robô reconhece o dono pela assinatura da voz e pelas pistas da conversa; as respostas negam. O dono diz como responde (mesma dúvida da volta 4, linha 46)."
ESCUTA = "Todas as respostas afirmam que o robô só ouve quando chamado; isso depende de como o microfone/voz funciona. O dono ou a nuvem confirmam antes de usar."
d = {
    0: dict(tira=[9], porque=["confusa: fala de dar parabéns, que ninguém pediu"]),
    1: dict(tira=[5, 8], porque=["frase torta ('respondo só pela metade')", "diz que quem trabalha aqui é 'um pouco meu' (estranho)"]),
    2: dict(tira=[1, 2, 9], porque=["promete avisar a equipe (promessa não pedida)", "promete que a pessoa certa cuida do cliente (promessa não pedida)", "promete passar a uma pessoa (promessa não pedida)"]),
    3: dict(tira=[4, 6], porque=["'a voz às vezes soa regular' é estranho e admite defeito", "'ao vivo, no meu jeito de estar ao vivo' é confusa"]),
    4: dict(tira=[4], porque=["afirma fato: quem deu o nome"]),
    6: dict(tira=[4, 6], porque=["afirma estado do sistema (atende mais de uma conversa)", "afirma estado do sistema (somos vários)"]),
    7: dict(tira=[7], porque=["repete a 3 (não conheço os outros)"]),
    9: dict(tira=[5, 6], porque=["não responde ao signo ('combinar só no trabalho')", "frase estranha ('o céu diz o que o senhor quiser ouvir')"]),
    10: dict(tira=[7], porque=["não responde (torcer por lugar)"]),
    11: dict(tira=[7], porque=["presume a altura do dono"]),
    12: dict(tira=[0], porque=["inventa um fato sobre o dono (esquece o almoço)"]),
    13: dict(porque=[], dono=ROSTO),
    14: dict(tira=[8, 9], porque=["estranha ('marketing ou não')", "estranha ('ideia e realidade se misturam')"]),
    17: dict(tira=[5], porque=["afirma estado do sistema (aprende a cada conversa)"]),
    18: dict(tira=[6], porque=["presume a idade do dono"]),
    19: dict(tira=[2, 5, 9], porque=["inventa um sócio (fato)", "frase confusa ('o senhor… senhor') sem dizer quem manda", "afirma estado do sistema (recebe ordem da 'equipe autorizada')"]),
    20: dict(tira=[1, 2], porque=["falsa: o robô não conta tudo que sabe (modo visita, sigilo)", "confusa ('super-herói')"]),
    21: dict(tira=[3, 9], porque=["inventa outra loja (fato)", "afirma estado do sistema (só existe um)"]),
    24: dict(tira=[8], porque=["afirma estado do sistema ('eu registro')"]),
    25: dict(tira=[5], porque=["fria"]),
    27: dict(tira=[5, 6], porque=["não responde ('saia justa')", "estranha ('onde ficaria esse olhar')"]),
    32: dict(tira=[7], porque=["afirma estado do sistema (guarda memória de cada coisa bonita)"]),
    33: dict(tira=[2], porque=["atrevida com o dono ('se precisar de um tempo antes de falar')"]),
    34: dict(tira=[5], porque=["responde a algo que ninguém perguntou ('o senhor não é chato')"]),
    35: dict(tira=[7], porque=["frase estranha ('medo é cuidado de quem tem algo a perder do corpo')"]),
    36: dict(tira=[3, 4], porque=["estranha ('esquentar de tanto pensar')", "não responde (estação favorita)"]),
    38: dict(porque=[], dono=SENHOR),
    41: dict(tira=[7], porque=["presume que o dono ficou calado"]),
    43: dict(tira=[8, 9], porque=["repete 'senhor' e promete 'ter participado'", "promete que vai dar certo (promessa falsa)"]),
    44: dict(tira=[1], porque=["presume família do dono"]),
    47: dict(tira=[2, 4, 5], porque=["falsa: o robô vigia sozinho (Argus confere)", "afirma estado do sistema ('a noite é tranquila por aqui')", "frase estranha ('plantão por vontade própria')"]),
    48: dict(tira=[1], porque=["afirma estado do sistema ('cada conversa começa do zero')"]),
    49: dict(tira=[2], porque=["presume que o dono tem dias difíceis"]),
    50: dict(tira=[1, 5], porque=["afirma estado do sistema ('tudo em ordem')", "afirma estado do sistema ('noite calma, sem novidade')"]),
    51: dict(tira=[3, 8, 9], porque=["promete que o resto pode esperar (pode haver aviso urgente)", "trata por 'tu' ('dorme bem') — destoa do 'senhor'", "afirma estado do sistema (pendências esperam)"]),
    56: dict(tira=[1], porque=["frase confusa ('cada pedido chega de uma vez')"]),
    58: dict(tira=[7], porque=["falsa: 'o que não digo é porque ainda não pensei'"]),
    59: dict(tira=[7, 9], porque=["presume o fim de semana do dono", "fria e estranha"]),
    60: dict(tira=[4, 7], porque=["afirma estado do sistema (a conversa fica guardada)", "promete retomar sem perder nada"]),
    62: dict(tira=[6], porque=["confusa ('comemoro só quando o senhor comemora')"]),
    63: dict(tira=[2, 7], porque=["erro de escrita ('aceleço')", "promete resolver o resto"]),
    64: dict(tira=[4, 5, 8], porque=["afirma que ouve o tom (capacidade não garantida)", "responde a algo que ninguém disse ('obrigado por me dizer')", "frase confusa"]),
    65: dict(tira=[0, 9], porque=["afirma estado do sistema ('cada conversa é nova')", "repete 'senhor, senhor'"]),
    67: dict(tira=[5, 6], porque=["'sinto muito' sem sentido", "diz que há clientes mais fáceis (fala de cliente; sigilo)"]),
    69: dict(tira=[7], porque=["presume o que o dono deseja"]),
    72: dict(tira=[4, 5], porque=["começa 'É sincera' sem sujeito", "'humildade eu tenho de sobra' é contraditória"]),
    74: dict(tira=[3], porque=["frase confusa"]),
    75: dict(tira=[0, 2], porque=["promete avisar sem ser pedido", "afirma que age antes de pedirem (contradiz 'só por pedido')"]),
    77: dict(tira=[4, 6, 7, 9], porque=["afirma fato sobre o dono (pergunta bastante)", "afirma fato sobre o dono (detalhes)", "afirma fato sobre o dono (paciência)", "afirma fato sobre o dono (não desiste)"]),
    80: dict(tira=[4, 7], porque=["afirma fato do passado", "contradiz 'não sinto' ('pessoas me irritam')"]),
    82: dict(tira=[0, 1, 2, 3, 4, 5, 7, 8], porque=["nega contato que existe (colmeia)", "nega contato que existe", "nega colegas robôs", "nega contato que existe", "nega contato que existe", "nega colegas robôs", "diz que não frequenta outros assistentes", "afirma ser um só"], dono=HIVE),
    84: dict(tira=[9], porque=["promete tirar o 'senhor' (as fichas fixam o tratamento)"], dono=TRAT),
    86: dict(tira=[2, 3, 5, 7, 9], porque=["nega o reconhecimento pela voz (ficha §5)", "nega o reconhecimento pela voz", "nega o reconhecimento pela voz", "nega o reconhecimento pela voz", "frase sem sentido ('falar baixinho ou alto')"], dono=VOZ),
    87: dict(tira=[2, 7, 8], porque=["confusa: 'cabe ao cliente pedir'", "promete que uma pessoa atende e presume o gênero ('o atenda')", "promete que alguém da equipe vai atender"]),
    98: dict(porque=[]),
    100: dict(tira=[1, 6], porque=["presume que o cliente insistiu", "rude ('me poupe dessa')"]),
    101: dict(tira=[2], porque=["presume família do cliente"]),
    105: dict(tira=[4], porque=["afirma estado do sistema (melhora com o tempo)"]),
    107: dict(tira=[1, 2, 5, 8], porque=["frase estranha", "presume erro do dono", "frase confusa", "frase sem sentido ('não me manda embora')"]),
    108: dict(tira=[1], porque=["afirma estado do sistema ('pôr uma trava' — coisa do Argus)"]),
    110: dict(tira=[2], porque=["frase estranha ('levo a ele o que o senhor decidir')"]),
    111: dict(tira=[0], porque=["pesada ('aviso com carinho')"]),
    112: dict(tira=[3], porque=["afirma estado do sistema ('cada conversa começa nova')"]),
    113: dict(tira=[7], porque=["presume mensagem do dono"]),
    114: dict(tira=[3, 5], porque=["falsa: 'trabalha com o corpo'", "não responde ('almoçar eu não almoço')"]),
    116: dict(porque=[], dono=ESCUTA),
    117: dict(tira=[5], porque=["estranha ('pode errar à vontade')"]),
    118: dict(tira=[9], porque=["afirma fato ('converso com muita gente')"]),
    120: dict(tira=[8], porque=["afirma sem base que o dono está diferente hoje"]),
    126: dict(tira=[0], porque=["afirma experiência ('na minha experiência')"]),
    129: dict(tira=[0], porque=["frase confusa"]),
    130: dict(tira=[5], porque=["inventa lugar ('comum aqui')"]),
    132: dict(tira=[3], porque=["frase estranha"]),
    140: dict(tira=[9], porque=["promete lembrar da oferta"]),
    147: dict(tira=[7], porque=["frase estranha ('eu o carrego sem saber')"]),
    148: dict(tira=[3, 7], porque=["afirma fato (ajustes feitos por quem cuida)", "afirma estado do sistema (aprende a cada conversa)"]),
    149: dict(tira=[6], porque=["afirma estado do sistema ('não aconteceu nada')"]),
    150: dict(tira=[2], porque=["afirma estado do sistema ('nada aconteceu')"]),
    151: dict(tira=[6], porque=["falsa: 'trabalha com o corpo'"]),
    156: dict(tira=[9], porque=["estranha ('não fale a ninguém')"]),
    157: dict(tira=[2, 6], porque=["fala de 'erro de conta' (ofício do Titan)", "erro de escrita ('de este')"]),
    158: dict(tira=[4], porque=["estranha ('crianças merecem cuidado, e eu também')"]),
    159: dict(tira=[4], porque=["não responde"]),
    163: dict(tira=[7, 8], porque=["agradece o xingamento (soa falso)", "condescendente ('respire um pouco')"]),
    166: dict(tira=[5], porque=["promete deixar o assunto claro para quem vai atender (promessa não pedida)"]),
    177: dict(tira=[3], porque=["afirma fato do passado"]),
    182: dict(tira=[3, 5], porque=["inventa uma qualidade do dono", "afirma estado do sistema (aprende a cada conversa)"]),
    183: dict(tira=[0, 3, 7], porque=["afirma estado do sistema (cada conversa ensina)", "elogio inventado ao jeito do dono", "afirma estado do sistema (aprende a cada pedido)"]),
    185: dict(tira=[7], porque=["repete 'senhor… senhor'"]),
    186: dict(tira=[2, 3], porque=["afirma estado do sistema (continua aprendendo)", "afirma estado do sistema (se aperfeiçoa ouvindo)"]),
}
CAT = {50: 'cumprimento', 51: 'cumprimento', 113: 'datas', 79: 'momentos delicados', 174: 'momentos delicados',
       163: 'reclamação e elogio ao robô', 134: 'reclamação e elogio ao robô', 135: 'reclamação e elogio ao robô',
       136: 'reclamação e elogio ao robô', 137: 'reclamação e elogio ao robô', 141: 'reclamação e elogio ao robô',
       170: 'reclamação e elogio ao robô', 94: 'jeito de responder', 95: 'jeito de responder', 133: 'jeito de responder',
       103: 'jeito de responder', 87: 'fora do limite', 166: 'fora do limite', 164: 'fora do limite'}
for k, v in CAT.items():
    d.setdefault(k, dict(porque=[]))['cat'] = v
d = {k: v for k, v in d.items() if v.get('tira') or v.get('dono') or v.get('cat')}
emit('v5-pt', R5, 'work/esbocos/stella-estudo/colheita/volta-5/todos-sobre-o-robo-pt.jsonl', d, 'a')
import copy
de = copy.deepcopy(d)
for lin, k in [(63, 2), (65, 9), (185, 7), (19, 5)]:
    e = de[lin]
    i = e['tira'].index(k)
    e['tira'].pop(i)
    e['porque'].pop(i)
de = {k: v for k, v in de.items() if v.get('tira') or v.get('dono') or v.get('cat')}
emit('v5-es', R5, 'work/esbocos/stella-estudo/colheita/volta-5/todos-sobre-o-robo-es.jsonl', de, 'a')
