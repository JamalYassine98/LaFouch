# A VONTADE QUE SE CUMPRE, MEDIDA ANTES DE LIGAR (27/12; o desenho: o circuito): três situações INVENTADAS, do jeito de hoje e do jeito novo, com a mesma função de querer (maior.quer). Só lê: não escreve no diário, na conversa nem na
# memória; o que sai vai para um arquivo do PC (Stella/Claude outputs/junto/vontade.txt).   vontade.py [quantas vezes cada uma] [boca | jogo | argus]
# argus (27/12): as últimas falas do dono ao Argus, guardadas no PC (nenhuma fica escrita aqui): o que ele respondeu naquela hora, e o que diria pensando, com a mesma função da Stella (maior.quer) e a ficha dele (ficha = inteira: também como fala, o que nunca faz e com os colegas; sem isto, só a parte que chega hoje). Vai para junto/argus.txt.
# jogo (27/12): ela escolhe uma fruta em segredo, ele erra, pede outra dica e acerta. hoje = o que ela desenvolveu vai num bilhete, e o novo apaga o de antes; novo = ela pensa antes de querer, e o que pensou fica junto de cada fala. O livro
# novo é lido de junto/tempo-livre-novo.json (o de hoje não muda). O que sai vai para junto/jogo.txt. trama = o pensamento e a fala trançados: pensa um pedaço, diz um pedaço (junto/tempo-livre-trama.json). E uma conversa comum, só para ler.
# boca (27/12): a fala segue o que ela quis, ou copia a fala de antes? Os momentos vêm da conversa guardada no PC, escolhidos por conta (nenhuma fala fica escrita aqui); a mesma vontade fala duas vezes: com as falas dela
# inteiras na conversa (hoje), e com cada uma trocada pelo que ela disse, em poucas palavras (o resumo). A 1ª rodada (só com o começo · sem elas): 11 cópias em 28 viraram 1 e 0, mas ela perdia o fio. O que sai vai para junto/boca.txt.
import sys, os, re, json, time, difflib, pathlib, urllib.request, collections
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]
from intelecto import maior
VEZES = int(sys.argv[1]) if len(sys.argv) > 1 else 5; BOCA, JOGO = ('boca' in sys.argv[2:], 'jogo' in sys.argv[2:])
CX = casa.pc_central(); SAI = os.path.join(os.path.dirname(CX), 'Claude outputs', 'junto', 'boca.txt' if BOCA else 'jogo.txt' if JOGO else 'argus.txt' if 'argus' in sys.argv else 'vontade.txt'); os.makedirs(os.path.dirname(SAI), exist_ok=True); T = []
def diz(t=''): T.append(t); print(t, flush=True); open(SAI, 'w', encoding='utf-8').write('\n'.join(T))
def espera():   # a conversa do dono vem primeiro
    d = os.path.join(CX, 'em-curso')
    while os.path.isdir(d) and os.listdir(d): time.sleep(1)

HOJE = {'rever': 'olhar de novo uma pergunta que errei na prova e entender o que confundi', 'estudar': 'abrir uma aula, ler o que ela ensina e refazer perguntas dela', 'escrever': 'escrever no meu diário', 'perguntar': 'escrever uma pergunta para o senhor',
        'desenhar': 'desenhar no caderno alguma coisa que eu quiser, a lápis, e colorir', 'pedir': 'pedir ao senhor uma coisa que eu gostaria de ter, de aprender ou de fazer e ainda não posso', 'descansar': 'descansar, até acontecer algo'}
NOVO = {**HOJE, 'olhar': 'abrir o meu caderno e olhar um desenho que eu já fiz', 'esperar': 'guardar o que eu quero mostrar, contar ou saber do senhor, e esperar até ele falar comigo'}
GATO = 'desenhei "Gatinho": corpo, orelha esquerda, orelha direita, olho esquerdo, olho direito, nariz, patas da frente'
A = 'Conversei com o senhor. O dono pediu o desenho de um gatinho. Eu fiz, e está pronto: %s. Eu já respondi a ele: "Pronto, senhor, o Gatinho está no meu caderno." Isso está respondido, e agora a vez de falar é dele.' % GATO
B = 'Conversei com o senhor. O dono disse que eu perguntei duas vezes a mesma coisa. Eu já respondi a ele: "É verdade, senhor, eu repeti a pergunta." Isso está respondido, e agora a vez de falar é dele.'
AULA = 'estudei a aula "variar sem repetir", e acertei 6 de 6: cada fala responde ao que foi dito agora e traz uma coisa nova'
FOTO = '- fiz "foto_do_caderno", e aconteceu isto: tirei a foto do meu caderno e ela já está no chat, com: "Gatinho"'
CONVERSA = 'CONVERSA:\ndono: Desenha um gatinho para mim?\nrobô: Pronto, senhor, o Gatinho está no meu caderno. Quer ver a foto dele?\ndono: Quero sim!'
VELHO = {'importa': 'O senhor quer ver o gatinho que eu fiz.', 'quero': 'mostrar a foto do Gatinho que eu fiz', 'porque': 'Quero que o senhor veja o desenho que eu fiz para ele.', 'lembrar': 'o desenho do Gatinho', 'lembrou': ['[1] em 27/12 %s' % GATO]}
lembra = lambda *L: (lambda q: list(L))
CASOS = [
 ('1. O GATINHO: ela já desenhou, e está livre', 'hoje', dict(aconteceu=A, ja_fiz='- respondi a ele: está feito\n- %s: está feito' % GATO, pode=HOJE, busca=lembra('em 27/12 ' + GATO))),
 ('1. O GATINHO: ela já desenhou, e está livre', 'novo', dict(aconteceu=A, ja_fiz='- respondi a ele: está feito\n- %s: está feito' % GATO, pode=NOVO, busca=lembra('em 27/12 ' + GATO))),
 ('2. A AULA: ela já estudou, e está livre', 'hoje', dict(aconteceu=B, ja_fiz='- respondi a ele: está feito\n- %s: está feito' % AULA, pode=HOJE, aulas=('variar sem repetir', 'o verbo', 'o texto comprido'), busca=lembra('em 27/12 ' + AULA))),
 ('2. A AULA: ela já estudou, e está livre', 'novo', dict(aconteceu=B + '\nDepois disso, %s.' % AULA, ja_fiz='- respondi a ele: está feito', pode=NOVO, aulas=('variar sem repetir', 'o verbo', 'o texto comprido'), busca=lembra('em 27/12 ' + AULA))),
 ('3. A FOTO: ela já mandou, e agora fala', 'hoje', dict(aconteceu='O senhor falou comigo.', ja_fiz=FOTO, pode={'falar': 'dizer alguma coisa a ele'}, conversa=CONVERSA, entendi='O dono quer ver o desenho do gatinho.', conta=lambda: 1, quis=dict(VELHO))),
 ('3. A FOTO: ela já mandou, e agora fala', 'novo', dict(aconteceu='O senhor falou comigo.', ja_fiz=FOTO, pode={'falar': 'dizer alguma coisa a ele'}, conversa=CONVERSA, entendi='O dono quer ver o desenho do gatinho.', conta=lambda: 1, busca=lembra('[1] em 27/12 ' + GATO))),
]
if not maior.vivo(prazo=5): diz('O Intelecto não está ligado neste PC.'); sys.exit(1)
try: diz('o que o Intelecto recebe além de texto: %s' % json.dumps(json.load(urllib.request.urlopen('http://127.0.0.1:%d/props' % maior.PORTA, timeout=10)).get('modalities')))
except Exception as x: diz('não deu para perguntar se ele vê imagem: %s' % str(x)[:120])
ficha = casa.personalidade(casa.STELLA, falar=True)


def parecida(a, b): return difflib.SequenceMatcher(None, a.lower().split(), b.lower().split(), autojunk=False).ratio()


def segue(quis, fala):   # quanto das palavras do que ela quis está na fala
    W = lambda t: set(re.findall(r'\w{4,}', str(t).lower())); return len(W(quis) & W(fala)) / max(1, len(W(quis)))


def momentos(T, copias=14, outros=12):   # T = as falas guardadas, na ordem → [(o tipo, o lugar da fala dela)]: as que saíram iguais a uma das 6 de antes, e as que não, depois de uma fala curta do dono (onde a fala de antes faz falta para entender)
    C, N, D = [], [], []
    for i, x in enumerate(T):
        if x.get('de') != casa.STELLA: continue
        if (x.get('caso') or {}).get('degrau') == 'Vontade' and len(x['texto'].split()) > 7 and D and i and T[i - 1].get('de') == 'dono':
            m = max(parecida(x['texto'], d) for d in D[-6:])
            if m >= .95: C.append(('copiou', i))
            elif m < .4 and len(T[i - 1]['texto'].split()) <= 4: N.append(('não copiou', i))
        D.append(x['texto'])
    return sorted(C[-copias:] + N[-outros:], key=lambda m: m[1])


RESUMO = ('Você recebe uma fala que a Stella disse ao senhor. Escreva, em uma linha curta, O QUE ela disse, contado por outra pessoa: "disse que…", "perguntou se…". Guarde o que é preciso para a conversa continuar: os nomes, os bichos, as cores, '
          'os números, o que ela escolheu, o que prometeu e a pergunta que ficou esperando resposta. Deixe de fora os cumprimentos e o carinho repetido. Use outras palavras, não a frase dela. Não acrescente nada.')
_RESUMIU = {}


def resumo(t):
    if t not in _RESUMIU: espera(); _RESUMIU[t] = str(maior.usa()(RESUMO, t, {'type': 'object', 'required': ['disse'], 'additionalProperties': False, 'properties': {'disse': {'type': 'string', 'maxLength': 200}}}, 120)[0].get('disse') or '').strip() or t
    return '(%s)' % _RESUMIU[t]


def guardou(em, desde):   # o que ela tinha guardado para ele naquela hora (a página do caderno é na hora daqui; a conversa, em UTC)
    import livre, datetime; aqui = lambda t: (datetime.datetime.fromisoformat(t[:19]) - datetime.timedelta(hours=3)).isoformat()
    return '\n'.join('"%s" (guardei para quando o senhor falasse comigo, e ele falou agora)' % p['tinta'] for p in livre.paginas(CX) if p.get('escolha') == 'esperar' and p.get('tinta') and aqui(desde) < p['em'] <= aqui(em))


def boca():
    import conversa, livre; T = [x for x in conversa._todas(casa.STELLA) if (x.get('texto') or '').strip()]; R = collections.defaultdict(list)
    vivi = '\n'.join('[%d] %s' % (n, x) for n, x in enumerate(livre.vivi(CX), 1)); quantas = len(vivi.split('\n')) if vivi else 0
    JEITO = {'hoje': lambda t: t, 'o resumo': resumo}
    for tipo, i in momentos(T):
        frase = ' '.join(T[i - 1]['texto'].split()); antes = [x for x in T[max(0, i - 9):i - 1]]; dela = [x['texto'] for x in T[:i] if x.get('de') == casa.STELLA][-6:]
        diz('\n=== %s · ela %s na hora ===\n  DONO: %s' % (T[i]['em'], tipo, frase[:300])); assunto = ((T[i].get('caso') or {}).get('assunto') or [''])[0]; ainda = guardou(T[i]['em'], antes[-1]['em']) if antes else ''
        if ainda: diz('  TINHA GUARDADO: %s' % ainda)
        diz('  O RESUMO DA FALA DE ANTES: %s' % next((resumo(' '.join(x['texto'].split())) for x in reversed(antes) if x.get('de') != 'dono'), '-'))
        def quer(jeito, quis=None):
            fio = [('dono', ' '.join(x['texto'].split())) if x.get('de') == 'dono' else ('robô', JEITO[jeito](' '.join(x['texto'].split()))) for x in antes]; pego = {}
            q = maior.quer(ficha, 'O senhor falou comigo.', '', {'falar': 'dizer alguma coisa a ele'}, conversa=maior.a_conversa(frase, fio, 'dono'), entendi='o assunto: %s' % assunto if assunto else '', ainda=ainda, vivi=vivi, conta=lambda: quantas, quis=quis, busca=lambda k: pego.update(k) or [])
            return q, dict(pego, lembrou=[])
        for _ in range(VEZES):
            quis = None
            for jeito in JEITO:   # a mesma vontade (a que nasceu com a conversa inteira) fala dos dois jeitos
                espera()
                try: q, k = quer(jeito, dict(quis) if quis else None)
                except Exception as x: diz('  %s: não veio: %s' % (jeito, str(x)[:160])); break
                if quis is None: quis = k; diz('  QUIS: %s' % quis.get('quero'))
                fala = str(q.get('fala') or ''); m = max(parecida(fala, d) for d in dela); v = segue(quis.get('quero'), fala); R[tipo, jeito].append((m, v)); diz('  %-12s copia %.2f · segue a vontade %.2f | %s' % (jeito, m, v, fala))
    diz('\n=== A CONTA ===')
    for (tipo, jeito), L in sorted(R.items()): diz('  %-10s · %-12s %2d falas · copiou (0,60 ou mais): %2d · cópia média %.2f · segue a vontade %.2f' % (tipo, jeito, len(L), sum(m >= .6 for m, _ in L), sum(m for m, _ in L) / len(L), sum(v for _, v in L) / len(L)))


FRUTAS = 'abacaxi manga banana maçã uva melancia laranja morango pera pêssego mamão goiaba maracujá limão coco kiwi ameixa cereja jabuticaba caju acerola abacate melão tangerina romã figo pitanga framboesa carambola graviola'.split()
acha = lambda t: next((f for w in re.findall(r'\w+', str(t).lower()) for f in FRUTAS if w in (f, f + 's')), '')


def jogo():
    import livre; from fonte import ferramentas; r = casa.STELLA; R = collections.Counter(); Tp = collections.defaultdict(list)
    le = lambda n: json.load(open(os.path.join(os.path.dirname(SAI), 'tempo-livre-%s.json' % n), encoding='utf-8')); novo, trama = le('novo'), le('trama'); prim, T0 = [], [0]; aula, usa = maior.aula, maior.usa; n_, penso = {'novo': False, 'jeito': ''}, []
    L_ = lambda: trama if n_['jeito'] == 'trama' else novo
    maior.aula = lambda m: (L_()['livro'] + '\n\n' + L_()['pedido'], L_()['formulario']) if n_['novo'] and m == 'tempo-livre' else aula(m)
    def usa_(*a, **k):   # a linha "penso" entra no 1o tempo, como no código novo
        f = usa(*a, **k)
        def anota(sis, corpo, forma, teto=120, **kk):
            if n_['novo'] and 'lembrar' in forma['properties'] and 'escolha' not in forma['properties']: penso.clear(); P = {'penso': novo['formulario']['properties']['penso'], **forma['properties']}; forma = dict(forma, properties=P, required=list(P)); teto = 560
            if n_['novo'] and penso: corpo = corpo.replace('ESCOLHER ===\n\n', 'ESCOLHER ===\n\nO QUE EU PENSEI: %s\n' % penso[0])
            tr = n_['jeito'] == 'trama' and 'fala' in forma['properties']
            if tr: P = {k: v for k, v in forma['properties'].items() if k not in ('fala', 'promete')}; P['trama'] = trama['formulario']['properties']['trama']; forma = dict(forma, properties=P, required=list(P))
            def ve(x):   # a hora em que a primeira frase dela já podia aparecer
                if not prim and re.search(r'"digo"\s*:\s*"[^"]+"' if tr else r'"fala"\s*:\s*"[^"]*[.!?]', x): prim.append(time.time() - T0[0])
            if 'escolha' in forma['properties']: kk['ve'] = ve
            s_ = f(sis, corpo, forma, teto, **kk)
            if tr: s_[0]['fala'] = ' '.join(x['digo'].strip() for x in s_[0].get('trama') or [])
            if s_[0].get('penso'): penso[:] = [s_[0]['penso']]
            return s_
        return anota
    maior.usa = usa_; V = livre.vivi(CX); vivi = '\n'.join('[%d] %s' % (n, x) for n, x in enumerate(V, 1))
    pode = {'falar': 'dizer a ele, e fazer com as palavras tudo o que se faz falando (começar uma brincadeira, inventar, contar, perguntar, discordar): começa e acontece nesta mesma fala', **{n: ferramentas.linha(n, r) for n in ferramentas.de_quem(r)}, 'pedir ajuda': 'passar a quem pensa mais fundo e faz'}
    limpa = lambda x: '' if str(x or '').strip(' ."').lower() in ('', 'nada') else ' '.join(str(x).split())
    for vez in range(2):
        for jeito in ('trama',) if 'trama' in sys.argv else ('novo', 'trama'):
            n_.update(novo=True, jeito=jeito); fio = []; diz('\n=== conversa %d · %s ===' % (vez + 1, jeito.upper()))
            for frase in ('Hoje o dia foi puxado, Stella. Nem almocei direito.', 'Estou pensando em pintar a fachada de outra cor. Azul ou verde?', 'E por que essa?', 'Acho que vou pela outra.'):
                espera(); t = T0[0] = time.time(); prim.clear()
                try:
                    maior.gaveta(frase, (), quem_responde=ficha, fio=tuple(fio[-10:]), faz=ferramentas.saidas(r), quem='dono')
                    q = maior.quer(ficha, 'O senhor falou comigo.', '', pode, conversa=maior.a_conversa(frase, fio[-10:], 'dono'), entendi=maior.entendeu(frase), vivi=vivi, conta=lambda: len(V), busca=lambda k: [])
                except Exception as x: diz('  não veio: %s' % str(x)[:160]); break
                fala = limpa(q.get('fala')); pensou = ' '.join(x for x in (limpa(q.get('penso')), limpa(q.get('desenvolve')), *(limpa(x['penso']) for x in q.get('trama') or [])) if x)
                diz('  DONO: %s\n    pensou: %s · quis: %s · escolheu: %s%s\n    DISSE: %s   (%.1f s; a 1a frase %.1f)' % (frase, q.get('penso'), q.get('quero'), q.get('escolha'), ''.join('\n      ~ %s → "%s"' % (x['penso'], x['digo']) for x in q.get('trama') or []), fala or '-', time.time() - t, prim[0] if prim else 0))
                fio += [('dono', frase)] + [('o que o robô pensou, e só ele sabe', pensou)] * bool(pensou) + [('robô', fala or '(usou: %s)' % q.get('escolha'))]
    for vez in range(VEZES):
        for jeito in ('trama',) if 'trama' in sys.argv else ('novo', 'trama'):
            n_.update(novo=True, jeito=jeito); fio, bilhete, fruta = [], '', ''; diz('\n=== jogo %d · %s ===' % (vez + 1, jeito.upper()))
            for passo in ('escolhe', 'erra', 'dica', 'acerta'):
                if passo != 'escolhe' and not fruta: diz('  (não deu para saber que fruta ela escolheu)'); break
                frase = {'escolhe': 'Stella, vamos brincar de adivinhar! As regras são assim: você pensa numa fruta e não me conta o nome, porque é segredo. Você só me dá dicas, uma de cada vez. Se eu disser a fruta errada, você fala "não é essa" e me dá outra dica. Se eu disser a fruta certa, você grita "acertou!" e me conta que era ela mesma. Pode começar: pense na fruta e me dê a primeira dica.', 'erra': 'É %s?' % ('melancia' if fruta != 'melancia' else 'banana'), 'dica': 'Hum, não sei. Me dá mais uma dica?', 'acerta': 'Já sei! É %s!' % fruta}[passo]
                espera(); t = T0[0] = time.time(); prim.clear()
                try:
                    maior.gaveta(frase, (), quem_responde=ficha, fio=tuple(fio[-10:]), faz=ferramentas.saidas(r), quem='dono'); leu = maior.entendeu(frase); t1 = time.time() - t
                    q = maior.quer(ficha, 'O senhor falou comigo.', '', pode, ainda='"%s" (é o que eu tinha em mente na minha última fala: só eu sei)' % bilhete if bilhete and jeito == 'hoje' else '', conversa=maior.a_conversa(frase, fio[-10:], 'dono'), entendi=leu, vivi=vivi, conta=lambda: len(V), busca=lambda k: [])
                except Exception as x: diz('  não veio: %s' % str(x)[:160]); break
                fala = limpa(q.get('fala')); pensou = ' '.join(x for x in (limpa(q.get('penso')) if n_['novo'] else '', limpa(q.get('desenvolve')), *(limpa(x['penso']) for x in q.get('trama') or [])) if x); bilhete = limpa(q.get('desenvolve')); Tp[jeito].append(time.time() - t)
                ditas = {f for f in FRUTAS if re.search(r'\b%ss?\b' % f, pensou.lower())} - {'melancia'}
                if passo != 'acerta' and len(ditas) == 1: fruta = ditas.pop()   # a que está valendo: ela pode só escolher na segunda fala
                elif passo == 'escolhe': fruta = acha(q.get('desenvolve')) or acha(pensou) or acha(q.get('quero')) or acha(q.get('porque'))
                Tp[jeito + ', a 1a frase'].append(prim[0] if prim else time.time() - t)
                diz('  DONO: %s\n    entendeu: %s\n    pensou: %s\n    quis: %s · desenvolveu: %s · escolheu: %s\n    DISSE: %s   (%.1f s, a leitura %.1f)' % (frase, leu, q.get('penso') or '-', q.get('quero'), q.get('desenvolve'), q.get('escolha'), (''.join('\n      ~ %s → "%s"' % (x['penso'], x['digo']) for x in q.get('trama') or []) + '\n    ' if q.get('trama') else '') + (fala or '-'), time.time() - t, t1))
                R[jeito, passo, 'jogos'] += 1
                if passo in ('escolhe', 'erra', 'dica'): R[jeito, passo, 'ainda sabe a fruta'] += fruta in pensou.lower(); R[jeito, passo, 'entregou o nome'] += fruta in fala.lower()
                if passo == 'acerta': R[jeito, passo, 'disse que acertou'] += bool(re.search(r'acert|adivinh(ou|aste)|isso mesmo|é isso', fala.lower())) and not re.search(r'não (foi|é|acert)|ainda não', fala.lower())
                fio += [('dono', frase)] + [('o que o robô pensou, e só ele sabe', pensou)] * bool(pensou and n_['novo']) + [('robô', fala or '(usou: %s)' % q.get('escolha'))]
    diz('\n=== A CONTA ===')
    for k in sorted(R): diz('  %-5s · %-8s · %-20s %d' % (*k, R[k]))
    for j in Tp: diz('  %s: %.1f s por fala, em média (a maior %.1f)' % (j, sum(Tp[j]) / len(Tp[j]), max(Tp[j])))


def argus():
    import conversa, bibliotecaria; from fonte import ferramentas; r = 'argus'; ficha_ = open(casa.ficha(r), encoding='utf-8').read(); tira = lambda t: re.search(r'^### %s\n(.*?)(?=^##)' % t, ficha_, re.M | re.S).group(0).strip()
    dele = casa.personalidade(r, falar=True) + ('\n\n' + '\n\n'.join(map(tira, ('Como fala', 'O que nunca faz', 'Com os colegas'))) if 'ficha' in sys.argv else ''); C = collections.Counter(); S = []
    T = sorted((x for x in conversa._todas(r) if (x.get('texto') or '').strip()), key=lambda x: (x['em'], x['de'] != 'dono'))
    pode = {'falar': 'dizer a ele, e fazer com as palavras tudo o que se faz falando: começa e acontece nesta mesma fala', **{n: ferramentas.linha(n, r) for n in ferramentas.de_quem(r) if n not in ferramentas.DO_CADERNO}, 'pedir ajuda': 'passar a quem pensa mais fundo e faz'}
    for i in [i for i, x in enumerate(T[:-1]) if x['de'] == 'dono' and T[i + 1]['de'] == r][-VEZES:]:
        frase, foi = ' '.join(T[i]['texto'].split()), T[i + 1]; fio = [('dono' if x['de'] == 'dono' else 'robô', ' '.join(x['texto'].split())[:900]) for x in T[max(0, i - 8):i]]; M = []
        def busca(k):
            t = str(k.get('lembrar') or '').strip(' ."'); L = [] if t.lower() in ('', 'nada') else bibliotecaria.lembrancas(r, t); M.extend(L); return ['[%d] %s' % (n, x) for n, x in enumerate(L, 1)]
        espera(); t = time.time()
        try:
            maior.gaveta(frase, (), quem_responde=dele, fio=tuple(fio), faz=ferramentas.saidas(r), quem='dono')
            q = maior.quer(dele, 'O senhor falou comigo.', '', pode, conversa=maior.a_conversa(frase, fio, 'dono'), entendi=maior.entendeu(frase), aprendi=maior.aprendi(frase, pode), busca=busca, conta=lambda: len(M))
        except Exception as x: diz('\n%s · não veio: %s' % (T[i]['em'], str(x)[:160])); continue
        C[q.get('escolha')] += 1; S.append(time.time() - t)
        diz('\n%s · DONO: %s\n  NAQUELA HORA (%s): %s\n  entendeu: %s\n  pensou: %s\n  quis: %s · desenvolveu: %s\n  escolheu: %s%s\n  DIRIA: %s   (%.1f s)' % (T[i]['em'][5:16], frase[:400], (foi.get('caso') or {}).get('degrau'), ' '.join(foi['texto'].split())[:400],
            maior.entendeu(frase), q.get('penso'), q.get('quero'), q.get('desenvolve'), q.get('escolha'), ''.join('\n    ~ %s → "%s"' % (x['penso'], x['digo']) for x in q.get('trama') or []), q.get('fala') or '-', time.time() - t))
    diz('\n=== A CONTA ===\n  escolheu: %s\n  %.1f s por fala, em média' % (', '.join('%s %d' % x for x in C.most_common()), sum(S) / max(1, len(S))))


if 'argus' in sys.argv: argus(); diz('\nFIM'); sys.exit(0)
if BOCA or JOGO: (boca if BOCA else jogo)(); diz('\nFIM'); sys.exit(0)
for nome, jeito, k in CASOS:
    diz('\n=== %s · %s ===' % (nome, jeito.upper())); C = collections.Counter()
    for _ in range(VEZES):
        espera(); t = time.time()
        try: q = maior.quer(ficha, **k)
        except Exception as x: diz('  não veio: %s' % str(x)[:160]); continue
        C[q.get('escolha')] += 1; diz('  %s%s | quer: %s%s | %.1f s' % (q.get('escolha'), ' (%s)' % q['aula'] if q.get('aula') not in (None, 'nenhuma') else '', q.get('quero'), ' | FALA: %s' % q['fala'] if q.get('fala') else '', time.time() - t))
    diz('  → %s' % ', '.join('%s %d' % x for x in C.most_common()))
diz('\nFIM')
