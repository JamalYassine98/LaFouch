import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A MEDIDA DO ESBOÇO "a aula com exercício junto" (dono 25/12 00:55): que exercício faz a nota subir? Só mede: nada entra na escola nem na memória (as provas daqui levam
# "(refeita)" no nome: o boletim e o caderno as deixam de fora). Em cada aula: 15 perguntas viram EXERCÍCIO e a PROVA é com outras, que ela não viu no exercício.
#   mede.py exercicio   ela faz o exercício com o texto da aula: sai o que ela errou e em que se apoiou (a "pista"), para o professor ler
#   mede.py prova       a mesma prova: sem nada · com o texto (hoje) · texto + os erros corrigidos pelo programa ("o certo é este") · texto + a EXPLICAÇÃO do professor
#                       (explica.json: escrita só com os erros do exercício) · e com o PASSO que ela pulava pedido no formulário, quando a aula tem um
import contextlib, glob, json, os
sys.path[:0] = [casa.escola(), casa.cerebro(), casa.memoria()]; import treina, aula_ao_vivo
AQUI = os.path.dirname(os.path.abspath(__file__))
AULAS = ('portugues/a-crase', 'portugues/os-porques', 'portugues/ha-ou-a', 'portugues/onde-vai-o-pronome', 'espanhol/buen-ou-bueno', 'espanhol/o-verbo-com-usted-vos-e-ustedes', 'tecnologia/o-que-tentar-primeiro',
         'pensar/qual-passo-vem-primeiro', 'duas-linguas/a-preposicao-que-muda', 'atendimento/o-presente', 'frase-elaborada/a-palavra-repetida', 'contas/qual-sai-mais-barato')
uma = lambda t: ' / '.join(l.strip() for l in t.split('\n') if l.strip())


def corrigido(q):
    dis = lambda d: ' · '.join(str(d.get(k) if d.get(k) not in (None, '') else 'nada') for k in q['gabarito'])
    return '"%s" → você respondeu %s. ERRADO: o certo é %s.' % (uma(q['frase']), dis(q['resposta'] if isinstance(q['resposta'], dict) else {}), dis(q['gabarito']))


def le(nome):
    a = json.load(open(sorted(glob.glob(casa.escola('intelecto', 'folha', '*', nome + '.json')))[-1], encoding='utf-8')); P = a['prova']; E = P[::3][:15]
    return a, E, list(a['paralela']) + [q for q in P if q not in E][::2][:15]


def roda(nome, a, prova, jeito):
    return treina.aula(nome.split('/')[0], log=lambda t: None, dada={'aula': a, 'arquivo': nome.split('/')[1] + ' (refeita).json', 'prova': prova, 'para': None, 'conta': {'nome': 'Experiência: ' + a['aula'] + ' · ' + jeito}})['linhas']


def com_passo(a, p):   # o passo que ela pulava vira um campo do formulário, antes da resposta
    F = a['formulario']; ultimo = [k for k in F['properties'] if k != 'duvida'][-1]; novo = {}
    for k, v in F['properties'].items(): novo.update({p['campo']: {'type': 'string', 'enum': p['opcoes']}} if k == ultimo else {}); novo[k] = v
    L = a['pedido'].split('\n'); i = next(n for n, l in enumerate(L) if l.startswith('Em "%s"' % ultimo)); L.insert(i, p['pedido'])
    return dict(a, pedido='\n'.join(L), formulario=dict(F, properties=novo, required=list(novo)))


def exercicio():
    for nome in AULAS:
        a, E, _ = le(nome); L = roda(nome, a, E, 'exercício'); ruim = [q for q in L if not all(q['certo'].values())]
        print(json.dumps({'aula': nome, 'certas': len(L) - len(ruim), 'de': len(L), 'errou': [{'frase': uma(q['frase']), 'disse': q['resposta'], 'certo': q['gabarito']} for q in ruim]}, ensure_ascii=False), flush=True)


def prova():
    X = json.load(open(os.path.join(AQUI, 'explica.json'), encoding='utf-8')); T = []
    for nome, x in X.items():
        a, E, Q = le(nome); erros = [corrigido(q) for q in roda(nome, a, E, 'exercício') if not all(q['certo'].values())]; com = lambda R: [{'resposta_do_professor': t} for t in R]; exp = dict(a, respondido=com(x['explica']))
        J = {'sem nada': dict(a, livro='', respondido=[]), 'texto (hoje)': a, 'texto + erros corrigidos': dict(a, respondido=com(erros)), 'texto + explicação': exp, **({'texto + explicação + passo': com_passo(exp, x['passo'])} if x.get('passo') else {})}
        T.append(dict(aula=nome, prova=len(Q), exercicio='%d de %d' % (len(E) - len(erros), len(E)), **{j: sum(all(q['certo'].values()) for q in roda(nome, y, Q, j)) for j, y in J.items()})); print(json.dumps(T[-1], ensure_ascii=False), flush=True)
    for j in ('sem nada', 'texto (hoje)', 'texto + erros corrigidos', 'texto + explicação', 'texto + explicação + passo'):
        V = [x for x in T if j in x]; t = sum(x['prova'] for x in V)
        if t: print('%s: %d de %d = %.1f%% (%d aulas)' % (j, sum(x[j] for x in V), t, 100 * sum(x[j] for x in V) / t, len(V)), flush=True)


if __name__ == '__main__':
    with aula_ao_vivo.a_vez(None, print):   # a vez é uma só do começo ao fim: a folha espera uns minutos
        aula_ao_vivo.a_vez = lambda *a, **k: contextlib.nullcontext(True); {'exercicio': exercicio, 'prova': prova}[sys.argv[1]]()
