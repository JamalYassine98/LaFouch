import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A MEDIDA DO ESBOÇO "a aula com exercício junto" (dono 25/12 00:55): o exercício corrigido ajuda na prova? Só mede: nada entra na escola nem na memória (as provas daqui
# levam "(refeita)" no nome: o boletim e o caderno as deixam de fora). Em cada aula: 15 perguntas viram EXERCÍCIO (ela responde e a correção fica escrita) e a PROVA é
# com outras, que ela não viu no exercício. A mesma prova de cinco jeitos: sem nada · com o texto da aula (como é hoje) · texto + os erros corrigidos · texto + os 15
# exercícios corrigidos · só os 15 exercícios corrigidos, sem o texto.   Quem corrige aqui é o programa: diz o certo, sem o porquê.
import glob, json, os
sys.path[:0] = [casa.escola(), casa.cerebro(), casa.memoria()]; import treina
AULAS = ('portugues/a-crase', 'portugues/os-porques', 'portugues/ha-ou-a', 'portugues/onde-vai-o-pronome', 'espanhol/buen-ou-bueno', 'espanhol/o-verbo-com-usted-vos-e-ustedes', 'tecnologia/o-que-tentar-primeiro',
         'pensar/qual-passo-vem-primeiro', 'duas-linguas/a-preposicao-que-muda', 'atendimento/o-presente', 'frase-elaborada/a-palavra-repetida', 'contas/qual-sai-mais-barato')


def corrigido(q):
    dis = lambda d: ' · '.join(str(d.get(k) if d.get(k) not in (None, '') else 'nada') for k in q['gabarito']); certo = all(q['certo'].values())
    return '"%s" → %s' % (' / '.join(l.strip() for l in q['frase'].split('\n') if l.strip()), 'você respondeu %s. Certo.' % dis(q['gabarito']) if certo else 'você respondeu %s. ERRADO: o certo é %s.' % (dis(q['resposta'] if isinstance(q['resposta'], dict) else {}), dis(q['gabarito'])))


def roda(nome, a, prova, jeito):
    m = nome.split('/')[0]; r = treina.aula(m, log=lambda t: None, dada={'aula': a, 'arquivo': nome.split('/')[1] + ' (refeita).json', 'prova': prova, 'para': None, 'conta': {'nome': 'Experiência: ' + a['aula'] + ' · ' + jeito}})
    return r['linhas']


T = []
for nome in sys.argv[1:] or AULAS:
    a = json.load(open(sorted(glob.glob(casa.escola('intelecto', 'folha', '*', nome + '.json')))[-1], encoding='utf-8')); P = a['prova']
    E = P[::3][:15]; resto = [q for q in P if q not in E]; prova = list(a['paralela']) + resto[::2][:15]
    ex = roda(nome, a, E, 'exercício'); L = [corrigido(q) for q in ex]; erros = [t for t, q in zip(L, ex) if not all(q['certo'].values())]; com = lambda R: [{'resposta_do_professor': t} for t in R]
    J = {'sem nada': dict(a, livro='', respondido=[]), 'o texto (hoje)': a, 'texto + erros corrigidos': dict(a, respondido=com(erros)), 'texto + exercícios corrigidos': dict(a, respondido=com(L)), 'só os exercícios corrigidos': dict(a, livro='', respondido=com(L))}
    n = {j: sum(all(q['certo'].values()) for q in roda(nome, x, prova, j)) for j, x in J.items()}
    T.append(dict(aula=nome, prova=len(prova), exercicio='%d de %d' % (len(E) - len(erros), len(E)), **n)); print(json.dumps(T[-1], ensure_ascii=False), flush=True)
t = sum(x['prova'] for x in T); print('NO TOTAL (%d aulas, %d perguntas): ' % (len(T), t) + ' · '.join('%s %.1f%%' % (j, 100 * sum(x[j] for x in T) / t) for j in ('sem nada', 'o texto (hoje)', 'texto + erros corrigidos', 'texto + exercícios corrigidos', 'só os exercícios corrigidos')), flush=True)
