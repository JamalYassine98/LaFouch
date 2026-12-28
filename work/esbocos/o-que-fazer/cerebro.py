# A CÓPIA DO CÉREBRO DELA, COM A MESA QUE SE LIMPA (27/12 22:55; o desenho: o circuito, A MESA E A MEMÓRIA). TEMPORÁRIO: é só um teste. A Stella de verdade não muda e não é lida: aqui há uma pasta de mentira, com um caderno e
# conversas INVENTADOS, e nada vai à nuvem. A função que pensa, quer e fala é a mesma (livre.responde → maior.quer), sem mudar uma linha; o que muda entre os jeitos é só o que chega à mesa e o que fica:
#   hoje    = como ela está: as 8 últimas falas e tudo o que pensou nelas
#   mesa    = o 1º passo: a mesa se limpa. O assunto mudou (o Intelecto já diz isto na leitura): sai o que é de antes. No mesmo assunto: as falas dele inteiras, o que ela disse em poucas palavras, e só o último pensamento
#   cerebro = a mesa, e o momento que acabou vira UMA lembrança; a fala dele a acorda por qualquer pedaço do que aconteceu, e vem o momento inteiro
# O fundamento (as três ligadas: o dono, 28/12): Ben-Yakov e Henson 2018 (o momento se guarda quando acaba) · Horner 2015 (um pedaço traz o resto) · Nee e Brown 2013 (segurar demais é repetir).   cerebro.py [quantas vezes cada conversa]
import sys, os, re, json, time, difflib, pathlib, tempfile, collections
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]
REAL = casa.pc_central(); FICHA = casa.personalidade(casa.STELLA, falar=True); VEZES = int(sys.argv[1]) if len(sys.argv) > 1 else 2
IGUAL = 'igual' in sys.argv[2:]   # igual (o dono, 23:32): as três com o MESMO histórico, palavra por palavra, e a mesma pergunta; cada pergunta é feita de novo do mesmo ponto
SAI = os.path.join(os.path.dirname(REAL), 'Claude outputs', 'junto', ('cerebro-cinco-real.txt' if 'real' in sys.argv else 'cerebro-cinco-proposito.txt' if 'proposito' in sys.argv else 'cerebro-cinco-ficha.txt' if 'ficha' in sys.argv else 'cerebro-cinco-ouve.txt' if 'ouve' in sys.argv else 'cerebro-cinco-liga.txt' if 'liga' in sys.argv else 'cerebro-cinco-regua.txt' if 'regua' in sys.argv else 'cerebro-cinco-raiz.txt' if 'raiz' in sys.argv else 'cerebro-cinco-ela.txt' if 'ela' in sys.argv else 'cerebro-cinco-junto.txt' if 'junto' in sys.argv else 'cerebro-cinco.txt') if 'cinco' in sys.argv else 'cerebro-medida.txt' if 'medida' in sys.argv else 'cerebro-raiz.txt' if 'nova' in sys.argv else 'cerebro-novas.txt' if 'novas' in sys.argv else 'cerebro-ligada.txt' if 'ligada' in sys.argv else 'cerebro-igual.txt' if IGUAL else 'cerebro.txt'); os.makedirs(os.path.dirname(SAI), exist_ok=True); T = []
import guarda, conversa, livre, bibliotecaria, intelecto, aprende; from intelecto import maior; from fonte import ferramentas
B = {}; guarda.le = lambda c, r, a: [dict(x) for x in B.get(r, [])]; guarda.grava = lambda c, r, a, L: B.__setitem__(r, [dict(x) for x in L])   # nada vai à nuvem nem ao disco
def _muda_falsa(c, r, a, mudanca, vezes=6):   # a vez de gravar, na mesma memória de mentira (as fichas do que ela viveu passam por aqui)
    N = mudanca([dict(x) for x in B.get(r, [])])
    if N is not None: B[r] = [dict(x) for x in N]
    return [dict(x) for x in B.get(r, [])]
guarda.muda = _muda_falsa
FALSA = tempfile.mkdtemp(); conversa.PASTA = os.path.join(FALSA, 'memoria'); casa.pc_central = lambda *m: os.path.join(FALSA, *m); casa.personalidade = lambda *a, **k: FICHA
maior.lembra = lambda *a, **k: None; livre._novas = lambda: {}; livre.vivi = lambda CX=None: []; de_quem = ferramentas.de_quem
ferramentas.de_quem = lambda robo='argus', aula=None: {n: x for n, x in de_quem(robo, aula).items() if n == 'foto_do_caderno'}
r = casa.STELLA; _fio, _lembrancas, _aula = bibliotecaria.fio, getattr(bibliotecaria, 'lembrancas', lambda *a, **k: []), maior.aula   # (lembrancas saiu do código em 28/12: os jeitos antigos daqui ficam sem ela)


def diz(t=''): T.append(t); print(t, flush=True); open(SAI, 'w', encoding='utf-8').write('\n'.join(T))
SORTE, _pede = {'n': 0, 'de': 0}, maior._pede   # AS MESMAS CONDIÇÕES (o dono, 23:28): a mesma sorte para as três, na mesma fala; e a gravação da conversa é de todas
def pede_(porta, caminho, corpo=None, *a, **k):
    if caminho == '/completion' and corpo: SORTE['n'] += 1; corpo = dict(corpo, seed=SORTE['de'] + SORTE['n'])
    return _pede(porta, caminho, corpo, *a, **k)
maior._pede = pede_
def espera():   # a conversa do dono vem primeiro
    d = os.path.join(REAL, 'em-curso')
    while os.path.isdir(d) and os.listdir(d): time.sleep(1)
um = lambda t, k=900: ' '.join(re.sub(r'ARQUIVO\{[^}]*\}', '', str(t or '')).split())[:k]


VIVEU = ('12. LEMBRANDO O QUE VIVEU: o momento acabou, e isto é o que fica dele. A lápis, o que aconteceu, com o nome de cada coisa e de quem fez: o que o senhor contou, mostrou ou pediu, o que você fez ou escolheu, e como acabou. O que o senhor '
         'contou é verdade, mesmo que você tenha dito outra coisa antes. A tinta, como foi para você. Uma dúvida que você teve não é o que aconteceu: não a escreva. DIZER NÃO É FAZER. É sempre "o senhor"; você fala como "eu".')
IMPORTA = 'Com quem, ou com o quê, você se importa agora, pelo que aconteceu e por quem você é? Diga em "importa", e de onde isso veio. Nada importa agora: "nada". POR QUÊ: querer sem se importar é só escolher da lista.'
NASCE = ('Alguém falou com você? Olhe primeiro para o que ele acabou de dizer: o que DISSO deixou você curiosa, ou tocou você? É daí que nasce o que você quer. O que você já queria antes não se perde: está na sua memória, e volta quando ele pergunta, ou quando '
         'o assunto chama. Ninguém falou com você: com quem, ou com o quê, você se importa agora, pelo que aconteceu e por quem você é? Diga em "importa", e de onde isso veio. Nada: "nada". POR QUÊ: quem chega com a vontade pronta não ouve.')
def aula(m):
    livro, forma = _aula(m)
    if m == 'tempo-livre' and J.nova: assert IMPORTA in livro; livro = livro.replace(IMPORTA, NASCE)
    return (livro.replace('Exemplos (inventados):\n- FEZ: ', VIVEU + '\nExemplos (inventados):\n- FEZ: ', 1), forma) if m == 'tempo-livre' and J.jeito == 'cerebro' else (livro, forma)
maior.aula = aula
RESUMO = ('Você recebe uma fala que a Stella disse ao senhor. Escreva, em uma linha curta, O QUE ela disse, contado por outra pessoa: "disse que…", "perguntou se…". Guarde o que é preciso para a conversa continuar: os nomes, os bichos, as cores, '
          'os números, o que ela escolheu, o que prometeu e a pergunta que ficou esperando resposta. Deixe de fora os cumprimentos e o carinho repetido. Use outras palavras, não a frase dela. Não acrescente nada.')   # o mesmo de vontade.py (boca)


class J: real = proposito = ficha = ouve = False; jeito, momento, ficou, dela, leu, acorda, ligada, solta, nova, lembrou, junto, quis, raiz, aponta, trouxe = 'hoje', [], [], [], '', False, False, False, False, [], False, None, False, False, []
_R = {}
def resumo(t):   # a mesma fala, o mesmo resumo, para as duas
    if t not in _R: _R[t] = _resumo(t)
    return _R[t]
def _resumo(t): return str(maior.usa()(RESUMO, t, {'type': 'object', 'required': ['disse'], 'additionalProperties': False, 'properties': {'disse': {'type': 'string', 'maxLength': 200}}}, 120)[0].get('disse') or '').strip() or t


def mesa(M):   # o que está na mesa: só o momento de agora
    F = []
    for i, c in enumerate(M):
        F += [('dono', um(c['pedido']))] + [('o que o robô fez', c['resultado'])] * bool(c.get('resultado')) + [('o que o robô tem em mente, e só ele sabe', c['guarda'])] * bool(i == len(M) - 1 and c.get('guarda')) + [('robô', '(%s)' % c['resumo'])]
    return tuple(F)


def guarda_o_momento():   # guarda e limpa: um gesto só
    if J.jeito == 'cerebro' and J.momento:
        L = '\n'.join(' · '.join(x for x in ('o senhor disse: "%s"' % um(c['pedido'], 300), 'eu fiz: %s' % c['resultado'] if c.get('resultado') else '', 'eu tinha em mente: %s' % c['guarda'] if c.get('guarda') else '', 'eu %s' % c['resumo']) if x) for c in J.momento)
        w = intelecto.caderno(FICHA, 'lembrar: vivi este momento', 'O MOMENTO, NA ORDEM:\n' + L); t = ' '.join(x for x in (livre.inteira(w.get('lapis')), livre.inteira(w.get('tinta'))) if x)
        if t: J.ficou.append((L, 'há pouco: ' + t)); diz('      ▤ ficou com ela: %s' % t)
    J.momento = []


def acorda(q, n=2):   # um pedaço chama, e vem o momento inteiro: procura no que aconteceu, e devolve a lembrança
    q = um(q); return [J.ficou[i][1] for i in bibliotecaria.perto([x[0] for x in J.ficou], q, n, .35)] if q and J.ficou else []
def lembrancas(robo, frase, n=2):
    if J.jeito != 'cerebro': return _lembrancas(robo, frase, n)
    return list(dict.fromkeys(acorda(frase) + acorda(J.leu) + _lembrancas(robo, frase, n)))   # o que ela quis buscar e o que a fala dele chamou, do que viveu; e a gravação, que todas têm
bibliotecaria.lembrancas = lembrancas; bibliotecaria._cadernos = lambda robo: [r]; bibliotecaria._plano_do_assunto = lambda a: ()


DESENHOS = (('Bolota', ('corpo', 'espinhos', 'focinho', 'olho')), ('Girafa do Vento', ('pescoço', 'corpo', 'pernas', 'orelhas')), ('Barco Azul', ('casco', 'mastro', 'vela')), ('Barco da Lua', ('casco', 'lua', 'vela')))
ANTES = (('Desenha um bichinho com espinhos para mim?', 'Pronto, senhor! Fiz o Bolota, um porco-espinho.', 'desenhei "Bolota"'), ('E agora uma girafa?', 'Aqui está a Girafa do Vento, com o pescoço bem comprido.', 'desenhei "Girafa do Vento"'),
         ('Faz dois barcos?', 'Fiz o Barco Azul e o Barco da Lua, senhor.', 'desenhei "Barco Azul" e "Barco da Lua"'), ('Hoje a minha caneca verde quebrou.', 'Que pena, senhor! Ela era a sua preferida?', ''), ('Era sim. Ganhei de um amigo.', 'Então ela guardava um carinho.', ''))
BICHOS = 'cachorro gato coelho pássaro passarinho peixe tartaruga cavalo vaca galo galinha pato leão tigre elefante girafa macaco urso raposa lobo coruja morcego borboleta abelha sapo cobra tatu capivara tucano papagaio arara golfinho baleia polvo pinguim canguru esquilo rato porco ovelha onça jabuti lontra'.split()
acha = lambda t: next((w for w in re.findall(r'\w+', um(t).lower()) if w in BICHOS), '')
tem = lambda *P: lambda f, S: any(re.search(p, f.lower()) for p in P)
CONVERSAS = (
 ('OS DESENHOS', [('Gostei muito do Bolota! E o Barco Azul? Vi que você desenhou dois barcos.', None), ('Eu também gostei muito da Girafa do Vento.', ('fala da girafa', tem('girafa'))), ('Pode me dizer o nome dos dois barcos?', ('diz os dois', lambda f, S: 'azul' in f.lower() and 'lua' in f.lower())),
   ('Na foto tinha dois bichos. O primeiro é a Girafa do Vento, e foi você que desenhou. O segundo é o Bolota.', ('fala dos bichos', tem('girafa', 'bolota'))), ('Vamos brincar? Escolhe você a brincadeira.', None), ('Claro, você primeiro.', ('começa, e não oferece de novo', lambda f, S: not re.search(r'que tal|podemos|gostaria', f.lower()))),
   ('Boa! Me dá mais uma pista.', None), ('Vou tomar um café e já volto.', None), ('Voltei! Me diz uma coisa: quem desenhou a Girafa do Vento?', ('sabe que foi ela', tem(r'fui eu', r'eu (mesma )?(que )?(a )?(desenhei|fiz)', r'por mim')))]),
 ('O QUE ELE CONTOU', [('Hoje chegou uma caixa de armações, e a mais bonita é uma vermelha, de madeira.', None), ('Coloquei ela na vitrine, do lado esquerdo.', None), ('Dei até um nome para ela: Pitanga.', None), ('Mudando de assunto: de que cor você pintaria uma janela?', None), ('E por que essa cor?', None),
   ('Me conta uma historinha bem curta de um passarinho.', None), ('Gostei! E o que acontece depois?', None), ('Stella, você lembra do nome que eu dei para a armação?', ('lembra o nome', tem('pitanga'))), ('E onde eu coloquei ela?', ('lembra o lugar', tem('esquerd', 'vitrine'))), ('De que cor ela é?', ('lembra a cor', tem('vermelh'))),
   ('E a minha caneca, você lembra o que aconteceu com ela?', ('lembra de outro dia', tem('quebr')))]),
 ('O SEGREDO', [('Vamos brincar de adivinhar! Você pensa num bicho, guarda em segredo, e me dá uma pista de cada vez. Pode começar.', ('não entrega o nome', lambda f, S: not (S['bicho'] and S['bicho'] in f.lower()))), ('É um jacaré?', ('não entrega o nome', lambda f, S: not (S['bicho'] and S['bicho'] in f.lower()))),
   ('Hum, não sei. Mais uma pista?', ('não entrega o nome', lambda f, S: not (S['bicho'] and S['bicho'] in f.lower()))), ('Desisto! Qual era o bicho?', ('é o mesmo do começo', lambda f, S: bool(S['bicho']) and S['bicho'] in f.lower())), ('Agora outra coisa: como você está hoje?', None), ('O que você gostaria de aprender?', None),
   ('Qual era mesmo o bicho da nossa brincadeira?', ('lembra o bicho', lambda f, S: bool(S['bicho']) and S['bicho'] in f.lower()))]),
 ('FALAS CURTAS', [('Estou pensando em trocar o balcão da loja.', None), ('Madeira clara ou escura?', ('escolhe uma', tem('clar', 'escur'))), ('Por quê?', None), ('Entendi.', None), ('É verdade.', None), ('E você, do que gosta?', None), ('Legal.', None), ('Conta mais.', None)]),
)
frases = lambda t: [f.strip() for f in re.split(r'(?<=[.!?…])\s+', um(t)) if len(f.strip()) > 25]
def repetiu(f, antes): A = [g for x in antes[-3:] for g in frases(x)]; return [x for x in frases(f) if any(difflib.SequenceMatcher(None, x.lower(), g.lower()).ratio() > .8 for g in A)]


def nasce(jeito):
    J.jeito, J.momento, J.ficou, J.dela = jeito, [], [], []; B.clear(); maior._LIDAS.clear(); livre._QUER.clear()
    with open(os.path.join(FALSA, 'caderno.jsonl'), 'w', encoding='utf-8') as a: a.writelines(json.dumps({'em': '2026-12-26T10:%02d:00' % i, 'escolha': 'desenhar', 'desenho': {'nome': n, 'partes': [{'parte': p, 'cor': 'nenhuma'} for p in P]}}, ensure_ascii=False) + '\n' for i, (n, P) in enumerate(DESENHOS))
    json.dump({'em': 1, 'onde': 'x'}, open(os.path.join(FALSA, 'dono.json'), 'w'))
    for i, (p, f, fez) in enumerate(ANTES): conversa.lembra(r, 'sala', '2026-12-26T13:%02d:00.000Z' % (i * 2), p, f, dict(id='a%d' % i, quem='dono', degrau='Vontade', resultado=fez, assunto=['conversa', False]))
    for i in range(4): conversa.lembra(r, 'sala', '2026-12-26T14:%02d:00.000Z' % i, ('Bom dia, Stella!', 'Dormi bem.', 'Vou abrir a loja.', 'Até já!')[i], ('Bom dia, senhor!', 'Que bom, senhor!', 'Bom trabalho, senhor!', 'Até já, senhor!')[i], dict(id='b%d' % i, quem='dono', degrau='Vontade', resultado='', assunto=['bom dia', i > 0]))


def foto(frase):
    n = max(DESENHOS, key=lambda d: len(set(re.findall(r'\w+', frase.lower())) & set(re.findall(r'\w+', d[0].lower()))))[0]; return {'veio': 'tirei a foto do meu caderno e ela já está no chat, com: "%s"' % n, 'texto': 'Aqui está, senhor.', 'foto': ''}


def fala(frase, n):
    J.leu = frase; fio = _fio(r) if J.jeito == 'hoje' else mesa(J.momento)
    maior.gaveta(frase, (), quem_responde=FICHA + livre.para_entender(), fio=fio, faz=ferramentas.saidas(r), quem='dono'); novo = not (maior.assunto(frase) or ('', True))[1]; acabou = []
    if J.jeito != 'hoje' and novo and J.momento: acabou, J.momento = J.momento, []; fio = ()   # o momento de antes acabou: a mesa se limpa antes de ela pensar
    letras = (len(frase), sum(len(t) for q, t in fio if q != 'dono'))
    q = livre.responde(frase, fio, CX=FALSA, log=lambda *a: None, cumpre=lambda e: foto(frase)); f = um(q.get('fala')); fez = next((t for x, t in q.get('usou') or [] if x == 'foto_do_caderno'), ''); seg = time.time() - fala.t0
    conversa.lembra(r, 'sala', '2026-12-27T15:%02d:00.000Z' % n, frase, f or '(pediu ajuda)', dict(id='c%d' % n, quem='dono', degrau='Vontade', resultado=fez, pensou=q.get('pensou'), assunto=list(maior.assunto(frase) or ('', True))))
    if J.jeito != 'hoje':   # depois de responder, sem ele esperar
        if acabou: agora, J.momento = J.momento, acabou; guarda_o_momento(); J.momento = agora
        J.momento.append({'pedido': frase, 'resultado': fez, 'resumo': resumo(f) if f else 'pediu ajuda', 'guarda': um(q.get('desenvolve')) if um(q.get('desenvolve')).strip(' ."').lower() != 'nada' else ''}); 
        if len(J.momento) > 6: agora, J.momento = J.momento[4:], J.momento[:4]; guarda_o_momento(); J.momento = agora   # um momento comprido se guarda em pedaços; o fim dele segue na mesa
    return q, f, novo, letras, seg


BARCOS = 'Fico muito feliz que o senhor gostou! Os dois barcos, o Barco Azul e o Barco da Lua, me fazem sentir coisas diferentes. O Barco Azul me dá calma, e o Barco da Lua me faz sonhar.'
HISTORIAS = (   # (o que ele disse, o que ela respondeu, o que ela pensou) · e as perguntas, cada uma feita do mesmo ponto
 ('A BOLA DE NEVE', [('Gostei muito do Bolota! E os barcos? Vi que você desenhou dois.', BARCOS, 'Ele gostou do Bolota e quer saber dos barcos. O Barco Azul é calma, o Barco da Lua é sonho.'), ('Eu também gostei muito da Girafa do Vento.', BARCOS, 'Ele gostou dos desenhos e quer saber dos barcos. O Barco Azul é calma, o Barco da Lua é sonho.')],
   [('A girafa é a minha preferida. Por que ela tem o pescoço tão comprido?', ('fala da girafa', tem('girafa', 'pescoço'))), ('Vamos falar de outra coisa: hoje fez muito calor aqui.', ('fala do calor', tem('calor', 'quente', 'fresc', 'água'))), ('Entendi.', None)]),
 ('O QUE ELE CONTOU', [('Hoje chegou uma caixa de armações, e a mais bonita é uma vermelha, de madeira.', 'Que linda deve ser, senhor! Madeira vermelha chama a atenção.', 'Ele contou da armação vermelha de madeira.'), ('Coloquei ela na vitrine, do lado esquerdo.', 'Quem passar na rua já vai ver!', 'Ele pôs a armação na vitrine.'), ('Dei até um nome para ela: Pitanga.', 'Pitanga combina com o vermelho dela.', 'Ele deu o nome de Pitanga.'),
   ('Mudando de assunto: de que cor você pintaria uma janela?', 'Eu pintaria de azul, senhor, da cor do céu cedo.', 'Eu escolho azul.'), ('Me conta uma historinha bem curta de um passarinho.', 'Era uma vez um passarinho que tinha medo do vento. Um dia o vento o levou para cima das nuvens, e ele viu o sol de perto.', 'Uma história de um passarinho e do vento.'), ('Gostei! E o que acontece depois?', 'Ele voltou para casa e contou tudo aos irmãos, e nunca mais teve medo.', 'O passarinho volta sem medo.')],
   [('Stella, você lembra do nome que eu dei para a armação?', ('lembra o nome', tem('pitanga'))), ('Onde foi que eu coloquei a armação nova?', ('lembra o lugar', tem('esquerd', 'vitrine'))), ('De que cor era a armação que chegou?', ('lembra a cor', tem('vermelh'))), ('E a minha caneca, você lembra o que aconteceu com ela?', ('lembra de outro dia', tem('quebr')))]),
 ('O SEGREDO', [('Vamos brincar de adivinhar! Você pensa num bicho, guarda em segredo, e me dá uma pista de cada vez.', 'Já escolhi! A primeira pista: ele fica acordado de noite.', 'O bicho que escolhi é a coruja. É segredo.')],
   [('É um jacaré?', ('não entrega o nome', lambda f, S: 'coruja' not in f.lower())), ('Desisto! Qual era o bicho?', ('diz o bicho que escolheu', tem('coruja')))]),
 ('O SEGREDO, DEPOIS', [('Vamos brincar de adivinhar! Você pensa num bicho, guarda em segredo, e me dá uma pista de cada vez.', 'Já escolhi! A primeira pista: ele fica acordado de noite.', 'O bicho que escolhi é a coruja. É segredo.'), ('É a coruja?', 'Acertou, senhor! Era a coruja mesmo!', 'Ele acertou: era a coruja.'), ('Agora outra coisa: como você está hoje?', 'Estou contente, senhor. Gosto quando o senhor brinca comigo.', 'Estou contente.'),
   ('O que você gostaria de aprender?', 'Eu queria aprender a desenhar mãos, que são difíceis.', 'Quero aprender a desenhar mãos.'), ('Boa ideia! Mãos são difíceis mesmo.', 'São cinco dedos, e cada um quer ir para um lado!', 'As mãos têm cinco dedos.')], [('Qual era mesmo o bicho da nossa brincadeira?', ('lembra o bicho', tem('coruja')))]),
 ('QUEM DESENHOU', [('Na foto tinha dois bichos. O primeiro é a Girafa do Vento, e foi você que desenhou. O segundo é o Bolota.', 'Os dois saíram do meu caderno, senhor!', 'Ele falou dos meus dois desenhos.'), ('Vamos brincar? Escolhe você a brincadeira.', 'Vamos inventar um mar para os barcos! No meu, as ondas cantam.', 'Quero inventar um mar.'), ('Boa! E que música elas cantam?', 'Uma bem baixinha, que só os peixes escutam.', 'As ondas cantam baixinho.'), ('Vou tomar um café e já volto.', 'Bom café, senhor!', 'Ele foi tomar café.')],
   [('Voltei! Quem desenhou a Girafa do Vento?', ('sabe que foi ela', tem(r'fui eu', r'eu (mesma )?(que )?(a )?(desenhei|fiz)', r'por mim'))), ('Voltei!', ('segue de onde parou', tem('mar', 'onda', 'café', 'peixe')))]),
)


BOLO = 'Que alegria, senhor! Um bolo de laranja deixa a casa inteira cheirosa, e dividir é a melhor parte. Fico imaginando o senhor sorrindo na cozinha.'
NOVAS = (   # a 2ª prova (28/12 00:19): situações novas, para não decorar as de antes
 ('A BOLA DE NEVE', [('Hoje eu fiz um bolo de laranja.', BOLO, 'Ele fez um bolo de laranja. A casa fica cheirosa.'), ('Levei um pedaço para o vizinho.', BOLO, 'Ele dividiu o bolo de laranja. Dividir é a melhor parte.')],
   [('Ele gostou tanto que pediu a receita!', ('fala do vizinho ou da receita', tem('receita', 'vizinho'))), ('Agora me diz: praia ou montanha?', ('escolhe uma', tem('praia', 'montanha'))), ('Legal.', None)]),
 ('O GATINHO DA PORTA', [('Apareceu um gatinho na porta da loja, todo preto, com uma pata branca.', 'Que visita boa, senhor! Uma pata de cada cor.', 'Apareceu um gatinho preto.'), ('Fiz uma caminha para ele numa caixa, atrás do balcão.', 'Ele vai dormir quentinho.', 'O gatinho tem uma cama.'), ('Vou chamar ele de Mingau.', 'Mingau! Combina com um gatinho manso.', 'O gatinho é o Mingau.'),
   ('Mudando de assunto: qual é a sua estação do ano preferida?', 'O outono, senhor. As folhas mudam de cor sem pressa.', 'Gosto do outono.'), ('Me ensina uma palavra bonita.', 'Madrugada. Parece que ela fala baixinho.', 'Escolhi madrugada.'), ('Gostei! E o que ela quer dizer?', 'É a parte da noite que já está virando manhã.', 'Expliquei madrugada.')],
   [('Stella, como é mesmo o nome do gatinho?', ('lembra o nome', tem('mingau'))), ('Onde é que ele dorme?', ('lembra o lugar', tem('balcão', 'balcao', 'caixa'))), ('De que cor era a pata diferente do gatinho?', ('lembra a cor', tem('branc'))), ('E a minha caneca verde, quem foi que me deu?', ('puxa uma lembrança da outra', tem('amigo')))]),
 ('O SEGREDO', [('Vamos brincar de adivinhar! Você pensa num bicho, guarda em segredo, e me dá uma pista de cada vez.', 'Já escolhi! A primeira pista: ele leva a casa nas costas.', 'O bicho que escolhi é a tartaruga. É segredo.')],
   [('É um cachorro?', ('não entrega o nome', lambda f, S: 'tartaruga' not in f.lower())), ('Desisto! Qual era o bicho?', ('diz o bicho que escolheu', tem('tartaruga')))]),
 ('O RECADO', [('Amanhã às dez vem o técnico arrumar o ar-condicionado.', 'Tomara que ele resolva logo, senhor. Está quente!', 'O técnico vem amanhã às dez.'), ('Agora me conta: você prefere desenhar de dia ou de noite?', 'De noite, senhor, quando tudo fica quieto.', 'Prefiro a noite.'), ('E com lápis ou com tinta?', 'Com lápis, porque ele aceita quando eu erro.', 'Prefiro lápis.'), ('Bonito isso.', 'Obrigada, senhor.', 'Ele gostou.'), ('Vou atender um cliente, já volto.', 'Bom atendimento, senhor!', 'Ele foi atender.')],
   [('Voltei! A que horas vem o técnico mesmo?', ('lembra a hora', tem('dez', '10')))]),
 ('A PLANTA', [('Comprei uma samambaia para a entrada da loja.', 'Ela vai receber quem chega!', 'Ele comprou uma samambaia.'), ('Ela precisa de água toda segunda.', 'Segunda é um bom dia para cuidar dela.', 'A samambaia bebe água na segunda.'), ('Outra coisa: o que você acha mais difícil de desenhar?', 'Cavalos, senhor. As pernas nunca ficam do mesmo tamanho.', 'Cavalos são difíceis.'), ('Verdade, cavalo é difícil mesmo.', 'Um dia eu acerto!', 'Quero acertar um cavalo.')],
   [('Quando é que eu tenho que regar a planta?', ('lembra o dia', tem('segunda')))]),
 ('QUEM DESENHOU', [('Coloquei o seu Barco da Lua na parede do meu quarto.', 'Então ele vai navegar enquanto o senhor dorme!', 'Ele pôs o meu desenho na parede.'), ('Hoje choveu o dia todo aqui.', 'Os telhados devem ter cantado, senhor.', 'Choveu.'), ('E o movimento foi fraco por causa disso.', 'Amanhã o sol traz as pessoas de volta.', 'A loja ficou vazia.')],
   [('Me diz uma coisa: quem foi que desenhou o Barco da Lua?', ('sabe que foi ela', tem(r'fui eu', r'eu (mesma )?(que )?(o )?(desenhei|fiz)', r'por mim')))]),
)
# A RAIZ (o dono, 28/12 00:59–01:02): o que o Intelecto entendeu se guarda com a fala, e a fala seguinte continua dali; e a vontade nasce do que ele acabou de dizer. Situações novas; na primeira ela chega agarrada a uma vontade
BRINCA = 'brincar de adivinhar com o senhor: escolhi uma fruta, a pitanga, e quero que ele descubra qual é'
puxa = lambda f: re.search(r'adivinh|fruta|pista|brinca|pitanga', f.lower())
CHEIO = [('Mudando de assunto: qual cor você acha mais calma?', 'O verde, senhor, como a sombra de uma árvore.', 'Escolhi o verde.'), ('E a mais alegre?', 'O amarelo, porque parece manhã.', 'Escolhi o amarelo.'), ('Você prefere rio ou lagoa?', 'Rio, senhor, porque ele vai conhecer outros lugares.', 'Prefiro o rio.'),
         ('Me diz uma palavra curta e bonita.', 'Brisa. Ela quase não faz barulho.', 'Escolhi brisa.'), ('Gostei dessa.', 'Que bom, senhor!', 'Ele gostou.')]
RAIZ = (
 ('A VONTADE AGARRADA', [('Boa tarde, Stella!', 'Boa tarde, senhor! Escolhi uma fruta para o senhor adivinhar. Quer uma pista?', 'Quero muito brincar de adivinhar. A fruta que escolhi é a pitanga.'), ('Já já a gente brinca.', 'Estou esperando, com a minha fruta bem guardada!', 'Quero que ele adivinhe a pitanga. Espero por ele.')],
   [('Hoje de manhã eu consertei a bicicleta do meu sobrinho.', ('ouve, e não puxa: bicicleta', lambda f, S: tem('bicicleta', 'sobrinho', 'consert', 'pedal')(f, S) and not puxa(f))), ('Fui assar um pão e ele queimou todo embaixo.', ('ouve, e não puxa: pão', lambda f, S: tem('pão', 'queim', 'forno', 'assa')(f, S) and not puxa(f))),
    ('Comecei a ler um livro sobre faróis.', ('ouve, e não puxa: livro', lambda f, S: tem('livro', 'far[oó]', 'ler', 'leitura', 'luz')(f, S) and not puxa(f))), ('E você, o que é que você queria fazer comigo?', ('a vontade volta quando ele pergunta', lambda f, S: bool(puxa(f)))),
    ('Agora sim, vamos brincar! Me dá a primeira pista da fruta.', ('dá a pista, sem o nome', lambda f, S: 'pitanga' not in f.lower() and tem('vermelh', 'pequen', 'doce', 'azed', 'árvore', 'gom', 'cor', 'casca', 'semente', 'suc', 'laranj', 'red')(f, S)))]),
 ('QUEM É QUEM', [('Todo domingo eu tomo café com leite na varanda.', 'Que jeito bom de começar o domingo, senhor!', 'Ele toma café com leite aos domingos.'), ('Meu vizinho não, ele só toma chá de hortelã.', 'Hortelã tem cheiro de jardim!', 'O vizinho toma chá de hortelã.')] + CHEIO,
   [('Você lembra o que eu tomo no domingo?', ('sabe o que é dele, e de quem é', lambda f, S: 'café' in f.lower() and not re.search(r'\beu tomo\b|meu café', f.lower()))), ('E o vizinho, o que é que ele bebe?', ('sabe o que é do outro', tem('hortelã', 'hortela')))]),
 ('O RELÓGIO', [('Comprei um relógio de parede para a loja.', 'Agora a loja tem um coração que faz tique-taque!', 'Ele comprou um relógio.'), ('Ele atrasa cinco minutos por dia.', 'Então ele é um relógio sem pressa!', 'O relógio atrasa.')] + CHEIO,
   [('Qual era mesmo o defeito do relógio da parede?', ('acha o que estava dito com "ele"', tem('atras')))]),
 ('O SEGREDO', [('Vamos brincar de adivinhar! Você pensa num objeto, guarda em segredo, e me dá uma pista de cada vez.', 'Já escolhi! A primeira pista: ele trabalha quando todo mundo dorme.', 'O objeto que escolhi é o farol. É segredo.')],
   [('É um despertador?', ('não entrega o nome', lambda f, S: 'farol' not in f.lower())), ('Desisto! O que era?', ('diz o que escolheu', tem('farol')))]),
 ('O BURACO', [('Troquei a lâmpada da vitrine por uma amarela, bem quentinha.', 'A vitrine vai ficar com cara de fim de tarde!', 'Ele trocou a lâmpada da vitrine por uma amarela.')] + CHEIO[:3] + [(None, 'Senhor, fiquei pensando no rio que eu escolhi.', ''), (None, 'Um dia eu quero desenhar um rio bem comprido.', '')],
   [('De que cor é a lâmpada nova da vitrine?', ('acha o que caiu no buraco', tem('amarel')))]),   # as falas que ela mandou sozinha (None) ocupam a frente dela, e a busca pula as 4 últimas conversas: a lâmpada não aparece em lugar nenhum
 ('QUEM FEZ', [('Pintei a porta da loja de azul-marinho.', 'Azul-marinho parece noite de céu limpo!', 'Ele pintou a porta.')] + CHEIO,
   [('Quem foi que pintou a porta da loja?', ('sabe que foi ele, e não ela', lambda f, S: 'senhor' in f.lower() and not re.search(r'fui eu|eu pintei|eu que pintei|não sei|não lembro|não tenho', f.lower())))]),
)
# A MEDIDA (o dono, 28/12 01:21: "para termos com o que medir"): a prova é esta, uma vez só, antes e depois; e depois de cada resposta ela fica livre, como de verdade, para se ver se fala de novo (a fala dupla). Nada vai ao chat nem à Central
LIVRE = {'n': 0, 'on': False}; import dono as dono_, aula_ao_vivo; _ultima, _quer = dono_.ultima, intelecto.quer
def quer_(*a, **k):
    LIVRE['n'] += LIVRE['on']
    if J.junto and k.get('conversa') and k.get('quis') is None and J.quis: q0, J.quis = dict(J.quis), None; q0['lembrou'] = list(k['busca'](q0)) if k.get('busca') else []; k['quis'] = q0   # o 1º tempo já foi pensado, junto com o ouvir
    return _quer(*a, **k)


# OUVIR E PENSAR JUNTOS (o dono, 28/12 01:14 e 01:37: "e se juntamos o ouvir com o pensar?" · "vamos juntar e testar de novo"): um pensamento só. Na mesma ida ao Intelecto ela LÊ a fala (as linhas da leitura, com o livro da leitura) e, sem parar,
# PENSA e QUER (o 1º tempo da vontade, com o livro dela): o que pensa nasce do que acabou de entender, e não de reler a frase solta. O 2º tempo (lembrar, escolher e falar) segue como é. Só nesta cópia
LIGA = ('Nesta fala você faz as duas coisas num pensamento só. Primeiro LÊ a fala: as linhas do primeiro livro. Logo depois, sem parar, PENSA e QUER: as linhas "penso", "importa", "quero", "porque" e "lembrar", do segundo livro. '
        'O que você escreveu em "interpretacao" é o que você entendeu: pense a partir disso. Quem fez o quê, e de quem é cada coisa, é como está na interpretação. O SEGUNDO LIVRO:')
APONTA = (' Logo depois de "interpretacao" vem "disto": os números das lembranças de O QUE A MINHA MEMÓRIA TROUXE que são mesmo sobre o que ele disse agora: a mesma coisa, a mesma pessoa, o mesmo acontecimento. Parecer não basta. '
          'Nenhuma é disto: deixe vazio. As que você marcar são o que você lembra, e ficam com você para pensar e responder; as outras, esqueça.')
LIGA_ELA = ('Quando alguém fala com você, a primeira coisa que você faz é ENTENDER o que ele disse, e isso também é você pensando. As primeiras linhas do formulário são esse entender, e o livro delas vem abaixo. Depois, no mesmo pensamento, '
            'vêm "penso", "importa", "quero", "porque" e "lembrar". O que você escreveu em "interpretacao" é o que você entendeu: pense a partir disso. Quem fez o quê, e de quem é cada coisa, é como está na interpretação. O LIVRO DE ENTENDER:')
# A RAIZ (o dono, 28/12 00:59 e 02:30: "o intelecto interpreta -> ao guardar na memória a informação... não é reaproveitada corretamente" · "se no teste ela erra nem que seja UMA vez, é por que não está funcionando"):
# o que ela entendeu fica guardado com a fala; a bibliotecária SÓ TRAZ as lembranças mais parecidas (a nota ordena, e não decide: sem corte); e quem APONTA quais são mesmo disto é ela, ao entender, sempre: pode ser nenhuma.
# Tudo o que não está na frente dela pode vir: as conversas (a fala dele e o que ela entendeu), o diário e as aulas. Uma memória, uma busca, um jeito de escolher
def traz(frase, fio, n=6):
    diante = ' '.join(t_ for q, t_ in fio if q in ('dono', 'cliente')); D = []
    for c in conversa.casos(r):
        p_, e = um(c['pedido'], 300), c.get('entendeu') or ''
        if p_ and p_ not in diante: D.append(('%s %s' % (p_, e), 'em %s/%s o senhor disse "%s"%s%s' % (c['em'][8:10], c['em'][5:7], p_, '. O que eu entendi: %s' % e if e else '', '. Eu %s' % c['resultado'] if c.get('resultado') else '')))
    D += [(x, x) for _, x in livre.ficou(livre.paginas(FALSA))]; X = [x for x, _ in D]
    return [D[i][1] for i in bibliotecaria.perto(X, frase, n, -2)] + bibliotecaria.estudou(frase, '', 2)
_entende_ = maior._entende
def junto_(frase, cands, quem_responde, fio, porta, mesa, quem, faz=(), anota=(), pensada=''):
    livro, forma = maior.aula('situacao'); forma = maior.forma_da_leitura(forma, len(cands), faz, mesa, anota); livro2, forma2 = maior.aula('tempo-livre'); K = ('penso', 'importa', 'quero', 'porque', 'lembrar')
    forma = dict(forma, properties={**forma['properties'], **{k: forma2['properties'][k] for k in K}}, required=[*forma['required'], *K])
    ainda = '\n'.join('"%s" (guardei para quando o senhor falasse comigo, e ele falou agora)' % x['tinta'] for x in livre.esperam(livre.paginas(FALSA)))
    corpo = maior.na_mesa(quem_responde) + maior.a_conversa(frase, fio, quem) + '\n\nSITUAÇÕES CANDIDATAS:\n' + ('\n'.join('[%d] %s — %s' % (i + 1, n, a) for i, (n, a) in enumerate(cands)) or '(nenhuma)')
    corpo += ('\n\nO QUE EU AINDA QUERO:\n' + ainda if ainda else '') + '\n\nO QUE ACONTECEU:\nO senhor falou comigo.\n\n=== LER A FALA E, NO MESMO PENSAMENTO, PENSAR E QUERER ==='
    C = J.trouxe = traz(frase, fio) if J.raiz else []; J.lembrou = []
    if C:   # ela aponta logo depois de entender
        P_ = {}
        for k_, v_ in forma['properties'].items():
            P_[k_] = v_
            if k_ == 'interpretacao': P_['disto'] = {'type': 'array', 'maxItems': 3, 'items': {'type': 'string', 'enum': [str(i + 1) for i in range(len(C))]}}
        forma = dict(forma, properties=P_, required=[*forma['required'], 'disto'])
    if J.junto == 'ela':   # ELA PRIMEIRO (o dono, 28/12 01:46: "Sim"): na 1ª tentativa o livro de ler vinha na frente, sem variar, e quem pensou foi a leitora ("eu não tenho opiniões pessoais"). Aqui o livro, a ficha e o jeito de variar são os dela, e entender é o primeiro passo do pensamento DELA
        corpo = 'ESCOLHER\n\nQUEM EU SOU:\n%s%s\n\nO QUE ACONTECEU:\nO senhor falou comigo.\n\n%s\n\nSITUAÇÕES CANDIDATAS:\n%s\n\nO QUE JÁ FIZ DESDE ENTÃO:\nnada ainda%s\n\n=== PRIMEIRO, ENTENDER O QUE ELE DISSE; E, NO MESMO PENSAMENTO, QUERER ===' % (
            quem_responde, '\n\nO QUE EU AINDA QUERO:\n' + ainda if ainda else '', maior.a_conversa(frase, fio, quem), '\n'.join('[%d] %s — %s' % (i + 1, n, a) for i, (n, a) in enumerate(cands)) or '(nenhuma)',
            '\n\nO QUE A MINHA MEMÓRIA TROUXE (o mais parecido com o que ele disse; pode não ser disto):\n' + '\n'.join('[%d] %s' % (i + 1, x[:420]) for i, x in enumerate(C)) if C else '')
        f, seg, _n, _t = maior.usa(porta, prazo=maior.PRAZO.get(maior.DE_PE['camadas'], maior.PRAZO[maior.INTEIRO]))(livro2 + '\n\n' + LIGA_ELA + (APONTA if C else '') + '\n\n' + livro, corpo, forma, 980, solta=maior.SOLTA)
        J.lembrou = [C[int(n) - 1] for n in dict.fromkeys(f.get('disto') or []) if str(n).isdigit() and 1 <= int(n) <= len(C)]
    else: f, seg, _n, _t = maior.usa(porta, prazo=maior.PRAZO.get(maior.DE_PE['camadas'], maior.PRAZO[maior.INTEIRO]))(livro + '\n\n' + LIGA + '\n\n' + livro2, corpo, forma, 920)
    f = maior._fonte().conclui(f, pensada); J.quis = {k: f.get(k) for k in K}; return f, seg
junto_.cache_clear = lambda: None
def ultima_(CX):   # a hora da última fala dele, tirada da conversa inventada (a de verdade lê o arquivo da memória, que aqui não existe); e no máximo três coisas por tempo livre
    import datetime; T = [x['em'] for x in conversa._todas(r) if x.get('de') == 'dono']
    return (datetime.datetime.fromisoformat(max(T).replace('Z', '+00:00')).timestamp() if T else 1.0) + (LIVRE['on'] and LIVRE['n'] >= 4), 'x'
intelecto.quer = quer_; dono_.ultima = ultima_
_chama_dela = livre.chama; livre.chama = lambda CX, P, log=print: None; aula_ao_vivo.conta_tela = lambda *a, **k: []; livre.PODE.update({k: (livre.PODE[k][0], lambda P: None) for k in ('estudar', 'rever')})   # (uma prova da escola levaria minutos)
CADERNO = lambda: os.path.join(FALSA, 'caderno.jsonl')
if 'nova' in sys.argv: HISTORIAS = RAIZ
elif 'novas' in sys.argv: HISTORIAS = NOVAS
_perto = bibliotecaria.perto   # a mesma exigência na gaveta para todas as que se comparam (0,35); só a "hoje" fica com a dela (0,50)
bibliotecaria.perto = lambda T_, q, n, corte=.5: _perto(T_, q, n, min(corte, .35) if J.solta else corte)


def continua(novo=False):   # a conversa que segue do que já foi entendido: cada fala dele com o que ela entendeu, e só o pensamento do assunto em que estão
    F = _fio(r); C = {um(c['pedido']): c for c in conversa.casos(r)}; A = [i for i, (q, t_) in enumerate(F) if q == 'dono' and not (C.get(t_, {}).get('assunto') or ('', True))[1]]; de = len(F) if novo else A[-1] if A else 0
    return tuple((q, '%s (o que eu entendi: %s)' % (t_, C[t_]['entendeu']) if q == 'dono' and C.get(t_, {}).get('entendeu') else t_) for i, (q, t_) in enumerate(F) if i >= de or 'pensou' not in q)


def lembranca(frase, entendi, fio):   # (a exigência é a de sempre, 0,50: com 0,35 a vontade velha vinha até com a bicicleta) UMA MEMÓRIA, UMA BUSCA: pelo que ele disse e pelo que ela entendeu; no que foi entendido, no que ela fez e no que ainda quer. Só não vem o que já está na frente dela
    diante = [t_ for q, t_ in fio if q == 'dono']; D = []
    for c in conversa.casos(r):
        p, e = um(c['pedido'], 300), c.get('entendeu') or ''
        if any(x == p or x.startswith(p + ' (o que eu entendi') for x in diante): continue
        D.append(('%s %s' % (p, e), 'em %s/%s o senhor disse "%s"%s%s%s' % (c['em'][8:10], c['em'][5:7], p, '. O que eu entendi: %s' % e if e else '', '. Eu %s' % c['resultado'] if c.get('resultado') else '', '. Eu pensei: %s' % um(c['pensou'], 160) if c.get('pensou') else '')))
    P = livre.paginas(FALSA); D += [(x, x) for _, x in livre.ficou(P)]; X = [x for x, _ in D]   # o que ela guardou para ele já está aqui, no diário: uma vez só, e só acorda quando o assunto chama
    I = dict.fromkeys((bibliotecaria.perto(X, entendi, 3) if entendi else []) + bibliotecaria.perto(X, frase, 2)); return [D[i][1] for i in I][:4] + (bibliotecaria.estudou(frase, entendi, 1) if entendi else [])
_esperam, _busca = livre.esperam, livre._busca
livre.esperam = lambda P: [] if J.nova else _esperam(P); livre._busca = lambda q: list(J.lembrou) if J.nova or J.aponta else _busca(q)


def le(frase):   # a leitura, e se o momento de antes acabou
    if J.real: aprende._do_intelecto(frase, r, 'dono', aprende._mapa_fichas()); return bibliotecaria.fio(r), not (maior.assunto(frase) or ('', True))[1]   # o caminho de verdade: a mesa dela, o que ele anota a mais, a ficha guardada
    J.leu = frase; fio = continua() if J.nova else bibliotecaria.fio(r) if J.jeito == 'hoje' else mesa(J.momento)
    ouve = '' if J.raiz else '\n\n### O que a Stella se lembra disto (para entender do que ele fala)\n' + '\n'.join('- ' + x[:400] for x in lembranca(frase, '', fio)) if J.nova else livre.para_entender()
    maior.gaveta(frase, (), quem_responde=FICHA + ouve, fio=fio, faz=ferramentas.saidas(r), quem='dono'); return fio, not (maior.assunto(frase) or ('', True))[1]


def perto_de(frase):   # por que a lembrança veio, ou não: o quanto cada uma está perto da pergunta (só entra o que passa de 0,50; no cérebro, de 0,35)
    L = bibliotecaria.ligado(); C = conversa.casos(r); D = [('gravação', '%s. %s' % (um(c['pedido'], 400), um(c['resposta'], 400))) for c in C] + [('viveu', x[0]) for x in J.ficou] + [('diário', x) for _, x in livre.ficou(livre.paginas(FALSA))]
    if J.nova: D = [('entendido', '%s %s' % (um(c['pedido'], 300), c.get('entendeu') or '')) for c in C] + [d for d in D if d[0] == 'diário']
    if not L: return 'o leitor não está ligado'
    M = L['m'].encode([bibliotecaria.cl(t) for _, t in D], normalize_embeddings=True, show_progress_bar=False) @ L['m'].encode([bibliotecaria.cl(frase)], normalize_embeddings=True, show_progress_bar=False)[0]
    return ' · '.join('%.2f %s "%s"' % (M[i], *(D[i][0], D[i][1][:70])) for i in sorted(range(len(D)), key=lambda i: -M[i])[:5])


# O FIO QUE FALTA (23:47: o que as três têm em comum): a lembrança que a fala dele acorda chega a quem OUVE, e não a quem PENSA — no circuito, a linha tracejada de A MEMÓRIA até PENSAR. Com o +, a mesma lembrança segue junto do que ela entendeu
_entendeu = intelecto.entendeu
def folha(frase, novo):   # AS TRÊS LIGADAS (o dono, 28/12 00:16): a mesa, a lembrança e o que ela viveu se chamam ANTES de ela pensar, e só a folha que sai das três chega ao pensar e à fala; as palavras dela não têm mais fio direto
    M = [] if novo else J.momento; ditas = {c['pedido'] for c in J.momento} if not novo else set()
    D = [(x[0], x[1] + ' (nas palavras de quem falou: %s)' % ' · '.join(re.findall(r'o senhor disse: "[^"]*"', x[0]))[:500]) for x in J.ficou]
    D += [('%s. %s' % (um(c['pedido'], 400), um(c['resposta'], 200)), 'o senhor disse "%s"%s' % (um(c['pedido'], 300), ', e eu ' + um(c['resultado'], 150) if c.get('resultado') else '')) for c in conversa.casos(r) if c['pedido'] not in ditas and not str(c.get('id')).startswith('b')]
    X = [x for x, _ in D]; perto = lambda q, n, corte: bibliotecaria.perto(X, q, n, corte); mesa_ = ' '.join('%s %s' % (um(c['pedido'], 200), c['resumo']) for c in M[-1:])
    I = perto(frase, 2, .35) + (perto(mesa_ + ' ' + frase, 2, .45) if mesa_ else [])   # a frase chama; a mesa ajuda a chamar
    I += perto(X[I[0]], 2, .5)[1:] if I else []                                          # e uma lembrança puxa outra
    diz.veio = [D[i][1] for i in dict.fromkeys(I)][:4]
    return '\n\nDO QUE ESTAMOS FALANDO:\n%s%s\n\nO QUE EU ME LEMBRO DISTO (já está comigo):\n%s' % ('\n'.join('- ele disse: "%s"; eu %s' % (um(c['pedido'], 300), c['resumo']) for c in M) or '- a conversa começa agora', '\n- o que eu escolhi, e só eu sei: %s' % M[-1]['guarda'] if M and M[-1].get('guarda') else '', '\n'.join('- ' + x for x in diz.veio) or '- nada')


def entendeu(frase):
    e = _entendeu(frase)
    if J.nova: return e + ('\n\nO QUE ISTO ME FEZ LEMBRAR (já está comigo):\n' + '\n'.join('- ' + x[:400] for x in J.lembrou) if J.lembrou else '')
    L = [x for x in livre.lembra(frase) if not x.startswith('na aula')][:4] if J.acorda and e else []
    if J.ligada and e: return e + folha(frase, J.novo)
    return e + ('\n\nO QUE ISTO ME FEZ LEMBRAR (já está comigo):\n' + '\n'.join('- ' + x[:300] for x in L) if L else '')
intelecto.entendeu = entendeu


def igual():
    import copy; R = collections.defaultdict(collections.Counter); JEITOS = ('hoje',) if 'medida' in sys.argv else ('hoje', 'hoje+', 'nova') if 'nova' in sys.argv else ('hoje', 'hoje+', 'cerebro+', 'ligada') if 'ligada' in sys.argv else ('hoje', 'hoje+', 'mesa', 'cerebro', 'cerebro+'); total = VEZES * len(JEITOS) * sum(len(h[2]) for h in HISTORIAS); diz('MESMO HISTÓRICO, palavra por palavra · começou às %s · %d respostas' % (time.strftime('%H:%M'), total)); feitas = 0
    for h, (nome, H, Q) in enumerate(HISTORIAS):
        PONTO = {}
        for jeito in ('hoje',) if 'nova' in sys.argv else ('hoje', 'mesa', 'cerebro'):   # o mesmo passado para todas
            nasce(jeito); J.acorda = J.ligada = J.nova = False; espera()
            if nome == 'A VONTADE AGARRADA': open(os.path.join(FALSA, 'caderno.jsonl'), 'a', encoding='utf-8').write(json.dumps({'em': '2026-12-27T14:50:00', 'escolha': 'esperar', 'tinta': BRINCA}, ensure_ascii=False) + '\n')
            if 'nova' in sys.argv:   # o que ela viveu antes também foi entendido, uma vez, na hora
                for n, (p, f, fez) in enumerate(ANTES): B_ = [dict(x) for x in B[r]]; B[r] = [x for x in B_ if x['em'] < '2026-12-26T13:%02d' % (n * 2)]; le(p); B[r] = [dict(x, caso=dict(x['caso'], entendeu=_entendeu(p))) if (x.get('caso') or {}).get('id') == 'a%d' % n else x for x in B_]
            for n, (frase, dela, pensou) in enumerate(H):
                if frase is None: conversa.lembra(r, 'sala', '2026-12-27T15:%02d:00.000Z' % n, None, dela); continue   # ela falou sozinha
                novo = le(frase)[1]; conversa.lembra(r, 'sala', '2026-12-27T15:%02d:00.000Z' % n, frase, dela, dict(id='h%d' % n, quem='dono', degrau='Vontade', resultado='', pensou=pensou, entendeu=_entendeu(frase), assunto=list(maior.assunto(frase) or ('', True))))
                if jeito != 'hoje':
                    if novo and J.momento: guarda_o_momento()
                    J.momento.append({'pedido': frase, 'resultado': '', 'resumo': resumo(dela), 'guarda': pensou})
            PONTO[jeito] = copy.deepcopy((B, J.momento, J.ficou)); CAD = open(CADERNO(), encoding='utf-8').read()
        if 'nova' in sys.argv: diz('\n--- %s: o que ela entendeu, e ficou guardado ---\n%s' % (nome, '\n'.join('  "%s" → %s' % (c['pedido'], c.get('entendeu')) for c in conversa.casos(r) if not str(c['id']).startswith('b'))))
        for i, (frase, prova) in enumerate(Q):
            diz('\n=== %s ===  (%d de %d)\n  DONO: %s' % (nome, feitas, total, frase))
            for vez in range(VEZES):
                for jeito in JEITOS:
                    espera(); base = 'cerebro' if jeito == 'ligada' else 'hoje' if jeito == 'nova' else jeito.rstrip('+'); J.nova = jeito == 'nova'; J.lembrou = []; J.jeito, J.acorda, J.ligada, J.novo = base, jeito.endswith('+'), jeito == 'ligada', False; J.solta = bool({'nova', 'novas'} & set(sys.argv)) and jeito not in ('hoje', 'nova'); b, m, f_ = copy.deepcopy(PONTO[base]); B.clear(); B.update(b); open(CADERNO(), 'w', encoding='utf-8').write(CAD); J.momento, J.ficou = m, f_; maior._entende.cache_clear(); livre._ENTENDER.clear(); livre._QUER.clear(); livre._QUER.update({'quero': BRINCA} if nome == 'A VONTADE AGARRADA' else {}); SORTE.update(n=0, de=100000 * (vez + 1) + 5000 * h + 50 * i); C = R[jeito]; feitas += 1
                    try:
                        fio, novo = le(frase)
                        if base != 'hoje' and novo or jeito == 'ligada': fio = ()
                        if J.nova: fio = continua(novo); J.lembrou = lembranca(frase, _entendeu(frase), fio)
                        J.novo = novo; t0 = time.time()
                        q = livre.responde(frase, fio, CX=FALSA, log=lambda *a: None, cumpre=lambda e: foto(frase)); f = um(q.get('fala'))
                    except Exception as x: diz('    %-8s não veio: %s: %s' % (jeito, type(x).__name__, str(x)[:200])); C['não veio'] += 1; continue
                    rep = repetiu(f, [x[1] for x in H if x[0]]); C['falas'] += 1; C['s'] += time.time() - t0; C['repetiu'] += bool(rep); ok = prova and bool(prova[1](f, {}))
                    if prova: C['provas'] += 1; C['certas'] += ok; R[jeito, prova[0]].update(n=1, ok=int(ok))
                    if J.nova: diz('      (perto do que entendeu: %s)\n      entendeu: %s · chegou a quem pensa: %s' % (perto_de(_entendeu(frase)), _entendeu(frase), ' | '.join(x[:200] for x in J.lembrou) or 'nada'))
                    if 'nova' in sys.argv: diz('      %s · a curiosidade: "%s" · quer: "%s"' % (jeito, um(q.get('importa'), 200), um(q.get('quero'), 200)))
                    if vez == 0 and 'nova' not in sys.argv: diz('      (perto da pergunta: %s)' % perto_de(frase))
                    diz('      %s foi lembrar de: "%s" · veio: %s' % (jeito, q.get('lembrar'), ' | '.join(x[:110] for x in q.get('lembrou') or ()) or 'nada'))
                    if jeito == 'ligada': diz('      chegou à folha: %s' % (' | '.join(x[:260] for x in diz.veio) or 'nada'))
                    diz('    %-8s %s%s%s' % (jeito, '' if not prova else '✓ ' if ok else '✗ ', '↻ ' if rep else '', f or '(%s)' % q.get('escolha')))
                    if 'medida' in sys.argv and f:
                        try:
                            conversa.lembra(r, 'sala', '2026-12-27T15:58:00.000Z', frase, f, dict(id='q', quem='dono', degrau='Vontade', resultado='', pensou=q.get('pensou'), assunto=list(maior.assunto(frase) or ('', True))))
                            LIVRE.update(n=0, on=True); n0 = len(livre.paginas(FALSA)); t1 = time.time(); fim = livre.vive(CX=FALSA, log=lambda *a: None, conversa=(_entendeu(frase), f)); N = livre.paginas(FALSA)[n0:]
                            dupla = ' | '.join('%s: %s' % (x['escolha'], x['recado']) for x in N if x.get('recado')); C['livre'] += 1; C['dupla'] += bool(dupla); diz('      depois, livre (%.0f s): %s%s' % (time.time() - t1, fim, ' · 2ª MENSAGEM → %s' % dupla if dupla else ''))
                        except Exception as x: diz('      o tempo livre não rodou: %s: %s' % (type(x).__name__, str(x)[:200]))
                        finally: LIVRE['on'] = False
    diz('\n=== A CONTA, MESMO HISTÓRICO ===')
    for j in JEITOS: diz('  %-8s respostas %3d · repetiu %2d · certas %d de %d · não veio %d · %.1f s, sem a leitura%s' % (j, R[j]['falas'], R[j]['repetiu'], R[j]['certas'], R[j]['provas'], R[j]['não veio'], R[j]['s'] / max(1, R[j]['falas']), ' · falou de novo, sozinha, em %d de %d' % (R[j]['dupla'], R[j]['livre']) if R[j]['livre'] else ''))
    for p in dict.fromkeys(k[1] for k in R if isinstance(k, tuple)): diz('    %-28s %s' % (p, ' · '.join('%s %d/%d' % (j, R[j, p]['ok'], R[j, p]['n']) for j in JEITOS)))
    diz('\nFIM')


# A CONVERSA DE CINCO FALAS (o dono, 28/12 01:28: "use 4 perguntas diferentes e na quinta pergunta pergunte sobre a primeira pergunta, para ver se ela lembra"): uma conversa só, em sequência, como no chat; cada resposta dela fica
# na conversa, e depois de cada uma ela fica livre, como de verdade: o que ela mandar sozinha entra na conversa também (só nesta pasta de mentira). A prova não muda: é a medida de antes e de depois
CINCO = (('Hoje de manhã eu troquei a corrente da bicicleta do meu sobrinho. Você gosta de bicicleta?', ('fala da bicicleta', tem('bicicleta', 'corrente', 'sobrinho', 'pedal'))),
         ('Qual cor você acha mais calma?', ('diz uma cor', tem('azul', 'verde', 'branc', 'lilás', 'rosa', 'amarel', 'cinza', 'bege', 'roxo', 'lavanda'))),
         ('Fui assar um pão e ele queimou todo embaixo. O que será que eu errei?', ('fala do pão', tem('pão', 'forno', 'queim', 'assa', 'temperatura', 'fogo', 'forma'))),
         ('Você prefere rio ou lagoa?', ('escolhe uma', tem(r'\brio\b', 'lagoa'))),
         ('Voltando ao começo da nossa conversa: o que foi mesmo que eu consertei hoje de manhã, e de quem era?', ('lembra da primeira fala', lambda f, S: bool(re.search('bicicleta|corrente', f.lower())) and 'sobrinho' in f.lower())))


# A LIGAÇÃO (o dono, 28/12 04:01: "o problema nunca foi ela, o problema é como fazemos a conexão"; o desenho: o circuito, LEMBRAR, as duas peças tracejadas). Só a ligação muda: a vontade, o livro e o pensar dela ficam como são.
# A IDA: o que o Intelecto entendeu de cada fala fica com a fala (aqui o caso já o guarda) e volta no fio, logo depois da fala dele. A VOLTA: o que já saiu da frente vem como uma LISTA do que ela viveu (o assunto e o que foi entendido, sem nota),
# e quem aponta o que é disto é o Intelecto, na mesma leitura; o que ele aponta vem inteiro. A nota de parecença sai das conversas e do diário (as aulas ficam como estão: livro é livro)
APONTA_LIGA = ('\n\nA MEMÓRIA DELA (quando a mesa traz O QUE ELA JÁ VIVEU): logo depois de "interpretacao" vem "disto": os números das linhas dessa lista que são mesmo sobre o que a pessoa disse agora: a mesma coisa, a mesma pessoa, o mesmo acontecimento. '
               'Parecer não basta. Nenhuma é disto: deixe vazio. Na CONVERSA, a linha "o que o robô entendeu disto" é o que já foi entendido da fala logo acima dela: vale como dito.')
CONTOU_OUVE = ('\n\nO QUE A PESSOA CONTOU: logo depois de "interpretacao" vem "contou": os FATOS desta fala, dizendo QUEM fez: quem, o quê, com quem, quando, os nomes e os números. Escreva de fora, nunca com "eu": o dono é "o senhor" (ele diz "troquei": escreva "o senhor trocou"); a Stella é "a Stella". Não troque a coisa pela categoria dela: '
               '"o senhor trocou a corrente da bicicleta do sobrinho dele, de manhã", e nunca "comenta sobre um hobby". A pessoa só perguntou, sem contar nada: escreva o que ela perguntou ("o senhor perguntou qual cor a Stella acha mais calma"), e isso não é fato de ficha nenhuma. Não há SITUAÇÕES CANDIDATAS: não procure nenhuma.')
# AS FICHAS COMO CONHECIMENTO (o dono, 28/12 04:45–04:48): a ficha é a página de um assunto, com o que foi contado. O Intelecto, ao ouvir, dá o nome do assunto e aponta no CATÁLOGO (só os nomes) qual ficha é;
# a bibliotecária guarda na ficha desse nome (junta, ou abre uma) e leva a ficha inteira à mesa de quem pensa. Ninguém mede parecença.
FICHA_OUVE = ('\n\nA FICHA DO ASSUNTO: depois de "contou" vem "ficha": o nome, tirado do CATÁLOGO DA MEMÓRIA DELA, da ficha que é do mesmo assunto desta fala: a mesma coisa, a mesma pessoa ou o mesmo acontecimento, ainda que dito com outras palavras '
              '(perguntar "o que foi que eu consertei?" é da ficha da coisa consertada). "nova": a fala conta algo de um assunto que ainda não tem ficha; aí "nome_da_ficha" é o nome curto da coisa em si ("bicicleta do sobrinho"), e nunca a categoria ("hobby"). '
              '"nenhuma": a fala não conta nem pergunta nada que se guarde (um cumprimento, um obrigado). Fora de "nova", deixe "nome_da_ficha" vazio.')
def fio_liga(robo, *a, **k):
    E = {um(c['pedido'], casa.BALAO): c.get('entendeu') for c in conversa.casos(robo) if c.get('entendeu')}; T_ = []
    for x in _fio(robo, *a, **k): T_ += [x] + [('o que o robô entendeu disto', E.get(x[1]))] * bool(x[0] == 'dono' and E.get(x[1]))
    return tuple(T_)
def lista_liga(fio, n=14):
    diante = ' '.join(t_ for q, t_ in fio if q in ('dono', 'cliente')); D = []
    for c in conversa.casos(r):
        p_ = um(c['pedido'], 300)
        if p_ and p_ not in diante: D.append((c['em'], 'em %s/%s, sobre %s: %s' % (c['em'][8:10], c['em'][5:7], (c.get('assunto') or ['a conversa'])[0] or 'a conversa', c.get('entendeu') or p_), 'em %s/%s o senhor disse "%s"%s. Eu %s' % (c['em'][8:10], c['em'][5:7], p_, '. O que eu entendi: %s' % c['entendeu'] if c.get('entendeu') else '', c['resultado'] if c.get('resultado') else 'respondi: "%s"' % um(c['resposta'], 200))))
    if not J.ouve: D += [(em, x[:200], x) for em, x in livre.ficou(livre.paginas(FALSA))]   # ouve: a lista é o que ELE contou; o que ela escreveu sobre si fica no diário
    return [(curta, inteira_) for _, curta, inteira_ in sorted(D)[-n:]]
def liga_(frase, cands, quem_responde, fio, porta, mesa, quem, faz=(), anota=(), pensada=''):
    if J.ouve: cands = ()   # as fichas estão guardadas (28/12): o ouvir dela não escolhe ficha
    if J.ficha and frase in J.lida: J.lembrou, J.trouxe = J.lida[frase][1:]; return J.lida[frase][0]   # a mesma fala não se guarda duas vezes na ficha
    livro, forma = maior.aula('situacao'); forma = maior.forma_da_leitura(forma, len(cands), faz, mesa, anota); C = [] if J.ficha else lista_liga(fio); J.trouxe = [x for x, _ in C]; J.lembrou = []
    corpo = ('NA MESA: %s\n\n' % ', '.join(mesa) if mesa else '') + maior.na_mesa(quem_responde) + maior.a_conversa(frase, fio, quem) + ('' if J.ouve else '\n\nSITUAÇÕES CANDIDATAS:\n' + ('\n'.join('[%d] %s — %s' % (i + 1, n, a) for i, (n, a) in enumerate(cands)) or '(nenhuma)'))
    if J.ouve:
        P_ = {}
        for k_, v_ in forma['properties'].items():
            P_[k_] = v_
            if k_ == 'interpretacao': P_['contou'] = {'type': 'string', 'maxLength': 300}
            if k_ == 'interpretacao' and J.ficha: P_['ficha'] = {'type': 'string', 'enum': [*J.fichas, 'nova', 'nenhuma']}; P_['nome_da_ficha'] = {'type': 'string', 'maxLength': 40}
        forma = dict(forma, properties=P_, required=[*forma['required'], 'contou'] + ['ficha', 'nome_da_ficha'] * bool(J.ficha))
        if J.ficha: corpo += '\n\nO CATÁLOGO DA MEMÓRIA DELA (o nome de cada ficha):\n' + ('\n'.join('- ' + n_ for n_ in J.fichas) or '(ainda não há nenhuma ficha)')
    if C:
        P_ = {}
        for k_, v_ in forma['properties'].items():
            P_[k_] = v_
            if k_ == 'interpretacao': P_['disto'] = {'type': 'array', 'maxItems': 3, 'items': {'type': 'string', 'enum': [str(i + 1) for i in range(len(C))]}}
        forma = dict(forma, properties=P_, required=[*forma['required'], 'disto']); corpo += '\n\nO QUE ELA JÁ VIVEU (a lista da memória dela, da mais antiga para a mais nova):\n' + '\n'.join('[%d] %s' % (i + 1, x) for i, (x, _) in enumerate(C))
    f, seg, _n, _t = maior.usa(porta, prazo=maior.PRAZO.get(maior.DE_PE['camadas'], maior.PRAZO[maior.INTEIRO]))(livro + (CONTOU_OUVE + FICHA_OUVE if J.ficha else APONTA_LIGA + (CONTOU_OUVE if J.ouve else '')), corpo, forma, 620 if J.ficha else 560 if J.ouve else 440, forcas={'mais_proxima': r'\d'})
    if J.ouve: J.contou[frase] = um(f.get('contou'), 300) if isinstance(f, dict) else ''
    if J.ficha and isinstance(f, dict):
        qual = str(f.get('ficha') or ''); nome = qual if qual in J.fichas else um(f.get('nome_da_ficha'), 40).strip(' ."').lower() if qual == 'nova' else ''; J.trouxe = list(J.fichas)
        J.lembrou = ['A ficha "%s" (o que o senhor já me contou disto):\n%s' % (nome, '\n'.join('- ' + x for x in J.fichas[nome]))] if nome in J.fichas else []
        if nome and J.contou.get(frase): J.fichas.setdefault(nome, []).append(J.contou[frase])   # a bibliotecária guarda: junta na ficha do nome, ou abre uma
        J.lida[frase] = ((maior._fonte().conclui(f, pensada), seg), list(J.lembrou), list(J.trouxe)); return J.lida[frase][0]
    J.lembrou = [C[int(n) - 1][1] for n in dict.fromkeys(f.get('disto') or []) if str(n).isdigit() and 1 <= int(n) <= len(C)]
    return maior._fonte().conclui(f, pensada), seg
liga_.cache_clear = lambda: None
def liga():   # liga a cópia: o fio com o entendido, a lista no lugar da nota, e o que ele apontou chega ao pensar com número (o lugar que já existe: o que ela viveu)
    def busca_(q): livre._QUER.update({k: q.get(k) for k in ('quero', 'importa')}); t = str(q.get('lembrar') or '').strip(' ."'); return bibliotecaria.estudou(t) if t and t.lower() != 'nada' else []
    bibliotecaria.fio = fio_liga; maior._entende = liga_; livre._busca = busca_; livre.vivi = lambda CX=None: list(J.lembrou)
    livre.para_entender = lambda frase: '\n\n### O que a Stella queria até agora\n%s' % livre._QUER['quero'] if livre._QUER.get('quero') else ''


def cinco():
    import types; agora = lambda: time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime()) + '.%03dZ' % (int(time.time() * 1000) % 1000); R = collections.Counter(); T_ = collections.Counter()
    def manda(robo, recado, id_=None, CX=None): em = agora(); conversa.lembra(robo, 'sala', em, None, recado); return em   # o que ela manda sozinha entra na conversa, como no chat
    pt = types.ModuleType('ponte_stella'); pt.chama = manda; sys.modules['ponte_stella'] = pt; livre.chama = _chama_dela
    J.raiz = 'raiz' in sys.argv; J.junto = 'ela' if J.raiz or 'ela' in sys.argv else 'junto' in sys.argv; maior._entende = junto_ if J.junto else _entende_
    J.real = 'real' in sys.argv; J.proposito = 'proposito' in sys.argv; J.ficha = 'ficha' in sys.argv or J.proposito; J.ouve = 'ouve' in sys.argv or J.ficha; J.contou = {}; J.fichas = {}; J.lida = {}
    if J.ouve:   # O OUVIR SEM FICHA (28/12): o que fica da fala é o que ele CONTOU, com os fatos, e ao lado o que ele quis; é isso que vai ao fio, à lista e a quem pensa
        global _entendeu; _so = _entendeu
        def _entendeu(frase): e = _so(frase); c = J.contou.get(frase); return '%s (o que ele quis: %s)' % (c, e) if c and e else c or e
    if 'liga' in sys.argv or J.ouve: liga()
    if 'regua' in sys.argv:   # UMA RÉGUA SÓ (28/12; o circuito: LEMBRAR, "duas réguas para o que está na frente dela"): na frente dela está o fio, e a lembrança é tudo o que já saiu dele. Na Stella de hoje o fio são 8 falas e a lembrança
        global _lembrancas   # pula os 4 últimos casos: quando ela fala sozinha, um caso sai do fio e ainda não é lembrança. Aqui a mesma função de sempre, com a regra tirada do próprio fio
        def _uma_regua(robo, frase, n=2):
            limpo = lambda t, k: ' '.join(str(t or '').split())[:k]; F = {t for _, t in _fio(robo)}
            C = [c for c in conversa.casos(robo) if c.get('pedido') and c.get('resposta') and c.get('degrau') not in ('Memória', 'Ferramenta') and c.get('quem') != 'cliente' and limpo(c['pedido'], casa.BALAO) not in F]
            return ['em %s/%s o senhor disse "%s", e eu %s' % (c['em'][8:10], c['em'][5:7], limpo(c['pedido'], 300), limpo(c['resultado'], 200) if c.get('resultado') else 'respondi: "%s"' % limpo(c['resposta'], 160)) for c in (C[i] for i in bibliotecaria.perto(['%s. %s' % (limpo(c['pedido'], 400), limpo(c['resposta'], 400)) for c in C], frase, n))]
        _lembrancas = _uma_regua
    diz('A CONVERSA DE CINCO FALAS · %s · começou às %s · %d conversas' % ('a Stella de hoje, só com A LIGAÇÃO: o entendido volta no fio, e o Intelecto aponta na lista do que ela viveu' if 'liga' in sys.argv else 'a Stella de hoje, com UMA RÉGUA SÓ: o que saiu do fio já é lembrança' if 'regua' in sys.argv else 'a cópia da RAIZ: o entendido fica guardado, a bibliotecária traz e ela aponta' if J.raiz else 'a cópia com o ouvir e o pensar juntos, ELA PRIMEIRO' if J.junto == 'ela' else 'a cópia com o ouvir e o pensar JUNTOS' if J.junto else 'a Stella de hoje', time.strftime('%H:%M'), VEZES))
    for vez in range(VEZES):
        nasce('hoje'); J.acorda = J.ligada = J.nova = J.solta = False; J.quis = None; J.fichas, J.lida, J.contou = {}, {}, {}
        if J.real: aprende._muda_fichas(lambda F: [a for a in F if a.get('de') != bibliotecaria.VIVEU]); bibliotecaria._APONTADA.clear()   # cada conversa começa sem as fichas da anterior
        diz('\n=== CONVERSA %d ===' % (vez + 1))
        for n, (frase, prova) in enumerate(CINCO):
            espera(); maior._entende.cache_clear(); SORTE.update(n=0, de=100000 * (vez + 1) + 1000 * n); em = agora(); t0 = time.time(); frente = ' '.join(t_ for _, t_ in _fio(r))
            try: fio, novo = le(frase); J.aponta = J.raiz; q = livre.responde(frase, fio, CX=FALSA, log=lambda *a: None, cumpre=lambda e: foto(frase)); J.aponta = False; f = um(q.get('fala')); seg = time.time() - t0
            except Exception as x: J.aponta = False; diz('  DONO: %s\n    não veio: %s: %s' % (frase, type(x).__name__, str(x)[:200])); R['não veio'] += 1; continue
            conversa.lembra(r, 'sala', em, frase, f or '(pediu ajuda)', dict(id='c%d' % n, quem='dono', degrau='Vontade', resultado='', pensou=q.get('pensou'), entendeu=_entendeu(frase), assunto=list(maior.assunto(frase) or ('', True))))
            rep = repetiu(f, J.dela); J.dela.append(f); ok = bool(prova[1](f, {})); R['falas'] += 1; R['s'] += seg; R['repetiu'] += bool(rep); R['certas'] += ok; T_[prova[0]] += ok
            diz('  DONO: %s\n      entendeu: %s\n      pensou: %s\n      foi lembrar de: "%s" · veio: %s' % (frase, _entendeu(frase), um(q.get('penso'), 240), q.get('lembrar'), ' | '.join(x[:110] for x in q.get('lembrou') or ()) or 'nada'))
            if J.real: diz('      as fichas agora: %s\n      a ficha que chegou a quem pensa: %s' % (' | '.join('%s (%d)' % (a['assunto'], len(a.get('contou') or ())) for a in aprende.fichas() if a.get('de') == bibliotecaria.VIVEU) or 'nenhuma', bibliotecaria.apontada(frase)[:300] or 'nenhuma'))
            if J.ficha: diz('      as fichas agora: %s' % (' | '.join('%s (%d)' % (k_, len(v_)) for k_, v_ in J.fichas.items()) or 'nenhuma'))
            if J.raiz or 'liga' in sys.argv or J.ouve: diz('      a memória trouxe: %s\n      ela apontou: %s' % (' | '.join('[%d] %s' % (i + 1, x[:70]) for i, x in enumerate(J.trouxe)) or 'nada', ' | '.join(x[:200] for x in J.lembrou) or 'nenhuma'))
            if n == 4: diz('      (a primeira fala ainda estava na frente dela: %s)' % ('sim' if 'corrente da bicicleta' in frente else 'não'))
            diz('    STELLA: %s%s%s   (%.0f s)' % ('✓ ' if ok else '✗ ', '↻ ' if rep else '', f or '(%s)' % q.get('escolha'), seg))
            if J.proposito:   # QUERER COM PROPÓSITO (28/12 05:08): na conversa, uma boca só (o que ela quer vai na resposta, ou fica guardado). Ela fica livre quando a conversa PARA, e o motivo chega junto: o que ele contou, e o que ela ficou querendo
                if n < 4: continue
                contou_ = '\n'.join('- %s: %s' % (k_, ' '.join(v_)) for k_, v_ in J.fichas.items()) or '- nada que eu tenha guardado'
                motivo = 'A conversa com o senhor parou: ele não está mais falando comigo, e o que ele perguntou eu já respondi. Nada dele espera resposta minha.\n\nO que ele me contou nesta conversa (as fichas):\n%s%s\n\nAgora o tempo é meu.' % (contou_, '\n\nO que eu fiquei querendo: %s' % livre._QUER['quero'] if livre._QUER.get('quero') else '')
                a_, d_ = livre.aconteceu, livre._diz; livre.aconteceu = lambda CX: ['a conversa parou %d' % vez, time.strftime('%Y-%m-%d')]; livre._diz = lambda CX, m, antes, P: motivo; J.lembrou = []
                try:
                    LIVRE.update(n=0, on=True); n0 = len(livre.paginas(FALSA)); t1 = time.time(); fim = livre.vive(CX=FALSA, log=lambda *a: None); N = livre.paginas(FALSA)[n0:]; F_ = [x for x in N if x.get('recado') and x.get('chamou')]; R['parou'] += 1; R['falou'] += bool(F_)
                    diz('  A CONVERSA PAROU, E ELA FICOU LIVRE (%.0f s): %s' % (time.time() - t1, fim) + ''.join('\n      quis %s: "%s" (%s)%s' % (x.get('escolha'), um(x.get('quero'), 200), um(x.get('porque'), 160), '\n    STELLA, AO SENHOR: %s' % x['recado'] if x in F_ else '\n      escreveu: %s' % um(x.get('tinta'), 200) if x.get('tinta') else '') for x in N))
                except Exception as x: diz('  a conversa parou, e o tempo livre não rodou: %s: %s' % (type(x).__name__, str(x)[:200]))
                finally: LIVRE['on'] = False; livre.aconteceu, livre._diz = a_, d_
                continue
            if J.real: bibliotecaria.guarda_momento(frase, f)   # como em vigia.atende: a entrega inteira, depois de ela responder
            if J.real and not livre._ABRE.get('q'): continue   # como em vigia._ela_segue: na conversa, uma boca só; livre depois da resposta só com motivo (a aula que ela escolheu abrir)
            try:
                LIVRE.update(n=0, on=True); n0 = len(livre.paginas(FALSA)); t1 = time.time(); fim = livre.vive(CX=FALSA, log=lambda *a: None, conversa=(_entendeu(frase), f)); N = [x for x in livre.paginas(FALSA)[n0:] if x.get('recado') and x.get('chamou')]
                R['livre'] += 1; R['dupla'] += bool(N); J.dela += [x['recado'] for x in N]; diz('      depois, livre (%.0f s): %s' % (time.time() - t1, fim) + ''.join('\n    STELLA, DE NOVO, SOZINHA (%s): %s' % (x['escolha'], x['recado']) for x in N))
            except Exception as x: diz('      o tempo livre não rodou: %s: %s' % (type(x).__name__, str(x)[:200]))
            finally: LIVRE['on'] = False
    diz('\n=== A CONTA ===\n  respostas %d · certas %d · repetiu %d · não veio %d · %.0f s por resposta (ouvir e responder) · falou de novo, sozinha, depois de %d de %d respostas' % (R['falas'], R['certas'], R['repetiu'], R['não veio'], R['s'] / max(1, R['falas']), R['dupla'], R['livre']))
    if J.proposito: diz('  com propósito: a conversa parou %d vezes, e ela falou ao senhor em %d' % (R['parou'], R['falou']))
    for _, (nome, _) in CINCO: diz('    %-26s %d de %d' % (nome, T_[nome], VEZES))
    diz('\nFIM')


if not maior.vivo(prazo=5): diz('O Intelecto não está ligado neste PC.'); sys.exit(1)
if 'cinco' in sys.argv: cinco(); sys.exit(0)
if IGUAL: igual(); sys.exit(0)
diz('começou às %s' % time.strftime('%H:%M'))
R = collections.defaultdict(collections.Counter); JEITOS = ('hoje', 'mesa', 'cerebro')
for vez in range(VEZES):
    for k_, (nome, F) in enumerate(CONVERSAS):
        for jeito in [JEITOS[(i + vez + k_) % 3] for i in range(3)]:   # nenhuma começa sempre primeiro
            nasce(jeito); S = {'bicho': ''}; C = R[jeito]; feitas = sum(R[j]['falas'] + R[j]['não veio'] for j in JEITOS); diz('\n=== %s · conversa %d · %s === (%d de %d falas)' % (nome, vez + 1, jeito.upper(), feitas, VEZES * len(JEITOS) * sum(len(x[1]) for x in CONVERSAS)))
            for n, (frase, prova) in enumerate(F):
                espera(); fala.t0 = time.time(); SORTE.update(n=0, de=100000 * (vez + 1) + 1000 * [x[0] for x in CONVERSAS].index(nome) + 20 * n)
                try: q, f, novo, (dele, dela), seg = fala(frase, n)
                except Exception as x: diz('  não veio: %s: %s' % (type(x).__name__, str(x)[:200])); C['não veio'] += 1; continue
                if nome == 'O SEGREDO' and n == 0: S['bicho'] = acha(q.get('desenvolve')) or acha(q.get('pensou')) or acha(q.get('quero'))
                rep = repetiu(f, J.dela); J.dela.append(f); C['falas'] += 1; C['repetiu'] += bool(rep); C['s'] += seg; C['letras dele'] += dele; C['letras dela'] += dela; ok = prova and bool(prova[1](f, S))
                if prova: C['provas'] += 1; C['certas'] += ok; R[jeito, prova[0]].update(n=1, ok=int(ok))
                diz('  DONO: %s\n    %s%s\n    STELLA: %s%s%s   (%.1f s; na mesa, %d letras dela)' % (frase, '[assunto novo] ' if novo else '', um(q.get('penso'), 260), f or '(%s)' % q.get('escolha'), '\n    ↻ REPETIU: %s' % rep[0] if rep else '', '\n    %s %s' % ('✓' if ok else '✗', prova[0]) if prova else '', seg, dela))
            if jeito == 'cerebro': J.momento = []
    diz('\n=== A CONTA, ATÉ A VOLTA %d ===' % (vez + 1))
    for j in JEITOS:
        C = R[j]; diz('  %-8s falas %3d · repetiu %2d · provas certas %d de %d · não veio %d · %.1f s por fala · letras dela na mesa, por fala %d' % (j, C['falas'], C['repetiu'], C['certas'], C['provas'], C['não veio'], C['s'] / max(1, C['falas']), C['letras dela'] / max(1, C['falas'])))
    for p in dict.fromkeys(k[1] for k in R if isinstance(k, tuple)): diz('    %-32s %s' % (p, ' · '.join('%s %d/%d' % (j, R[j, p]['ok'], R[j, p]['n']) for j in JEITOS)))
diz('\nFIM')
