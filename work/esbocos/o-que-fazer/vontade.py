# A VONTADE QUE SE CUMPRE, MEDIDA ANTES DE LIGAR (27/12; o desenho: o circuito): três situações INVENTADAS, do jeito de hoje e do jeito novo, com a mesma função de querer (maior.quer). Só lê: não escreve no diário, na conversa nem na
# memória; o que sai vai para um arquivo do PC (Stella/Claude outputs/junto/vontade.txt).   vontade.py [quantas vezes cada uma]
import sys, os, json, time, pathlib, urllib.request, collections
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]
from intelecto import maior
VEZES = int(sys.argv[1]) if len(sys.argv) > 1 else 5
CX = casa.pc_central(); SAI = os.path.join(os.path.dirname(CX), 'Claude outputs', 'junto', 'vontade.txt'); os.makedirs(os.path.dirname(SAI), exist_ok=True); T = []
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
for nome, jeito, k in CASOS:
    diz('\n=== %s · %s ===' % (nome, jeito.upper())); C = collections.Counter()
    for _ in range(VEZES):
        espera(); t = time.time()
        try: q = maior.quer(ficha, **k)
        except Exception as x: diz('  não veio: %s' % str(x)[:160]); continue
        C[q.get('escolha')] += 1; diz('  %s%s | quer: %s%s | %.1f s' % (q.get('escolha'), ' (%s)' % q['aula'] if q.get('aula') not in (None, 'nenhuma') else '', q.get('quero'), ' | FALA: %s' % q['fala'] if q.get('fala') else '', time.time() - t))
    diz('  → %s' % ', '.join('%s %d' % x for x in C.most_common()))
diz('\nFIM')
