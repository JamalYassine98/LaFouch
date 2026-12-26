import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella'))   # a casa da Stella
# A PROVA DO NOVO ANTES DE ENTRAR (dono 26/12 00:37: "o que fazer" na 1ª leitura, em todos os robôs): roda os programas da escola e a conferência da conversa com o código e as aulas de
# novo/ no lugar dos de hoje, só dentro deste processo — a conversa de verdade e a memória não mudam. Sai daqui quando o novo entrar.
#   prova.py [hoje] le robo=elia "frase" "==" "rm-3-21| frase"…     a conversa (medir.le: só lê) · com "hoje" na frente: o código e as aulas de hoje, para comparar
#   prova.py [hoje] aula <materia> [paralela|super N semente S]     a prova de uma aula (treina.aula); com a semente, as mesmas perguntas para o de hoje e o novo, e, na leitura, com a ficha de quem
#                                                                   responde na mesa e as catorze fichas que a conversa põe (o formulário da escola só ia até seis)
#   prova.py ferramentas [so uma,outra]                              a prova das ferramentas (entrada.prova_ferramentas), sem tocar na que está em vigor
import os, json, glob, importlib.abc, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__)); NOVO = os.path.join(AQUI, 'novo'); RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..', '..'))
args = sys.argv[1:]; HOJE = args[:1] == ['hoje']; args = args[1:] if HOJE else args
TROCA = {}   # o nome do módulo → (o arquivo novo, o lugar dele de verdade)
for p in glob.glob(os.path.join(NOVO, '**', '*.py'), recursive=True) if not HOJE else ():
    onde = os.path.relpath(p, NOVO).replace('\\', '/'); n = os.path.basename(p)[:-3]
    n = ('intelecto' if n == '__init__' else 'intelecto.' + n) if '/cerebro/intelecto/' in onde else 'fonte.' + n if '/cerebro/fonte/' in onde else n
    TROCA[n] = p, os.path.join(RAIZ, *onde.split('/'))


class Carrega(importlib.abc.SourceLoader):
    def __init__(s, nome): s.nome = nome
    def get_filename(s, nome=None): return TROCA[s.nome][1]
    def get_data(s, p): return open(TROCA[s.nome][0], 'rb').read()


class Acha(importlib.abc.MetaPathFinder):
    def find_spec(s, nome, path=None, target=None):
        if nome not in TROCA: return None
        return importlib.util.spec_from_file_location(nome, TROCA[nome][1], loader=Carrega(nome), submodule_search_locations=[os.path.dirname(TROCA[nome][1])] if nome == 'intelecto' else None)


sys.meta_path.insert(0, Acha()); _glob, _open = glob.glob, open
def _o_novo(p, *a, **k):   # os dados novos (o vocabulário das línguas, o que o povo diz) valem no lugar dos de hoje
    try: q = os.path.join(NOVO, os.path.relpath(os.path.abspath(p), RAIZ)) if isinstance(p, str) else ''
    except ValueError: q = ''   # noutro disco
    return _open(q if q and not q.endswith('.py') and os.path.isfile(q) else p, *a, **k)
def _aulas_novas(p, **k):   # a aula nova de uma matéria vale no lugar da mais nova de hoje
    L = _glob(p, **k); q = str(p).replace('\\', '/')
    if 'intelecto/base/' in q and q.endswith('/*.json') and '*' not in q.split('intelecto/base/')[1].split('/')[0]:
        return _glob(os.path.join(NOVO, 'work', 'stella', 'escola', 'intelecto', 'base', q.split('/')[-2], '*.json')) or L
    return L
if not HOJE: glob.glob = _aulas_novas; import builtins; builtins.open = _o_novo
import casa; sys.path[:0] = [casa.escola(), casa.memoria(), casa.cerebro()]
from fonte import ferramentas; ferramentas.PROVADAS = 'ferramentas-provadas-do-novo.json'
print('o código e as aulas de %s' % ('HOJE' if HOJE else 'novo/: ' + ', '.join(sorted(TROCA))), flush=True)
import time; from intelecto import maior; _pede = maior._pede
def _da_vez(*a, **k):
    """a conversa do dono vem primeiro: enquanto ele fala com um robô (uma resposta em curso, ou uma fala há menos de um minuto), a prova espera — três leituras juntas não cabem no Intelecto"""
    c = casa.pc_central(); n = 0
    while (os.path.isdir(os.path.join(c, 'em-curso')) and os.listdir(os.path.join(c, 'em-curso'))) or any(time.time() - os.path.getmtime(p) < 60 for p in _glob(os.path.join(c, 'memoria', '*.jsonl'))):
        if not n: print('… ele está conversando: espero', flush=True)
        n = 1; time.sleep(3)
    return _pede(*a, **k)
maior._pede = _da_vez
if args[:1] == ['le']:   # "robo=argus" no meio da lista muda de robô (e começa outra conversa)
    import medir, aula_ao_vivo; robo, L = 'argus', []
    for x in args[1:] + ['robo=']:
        if not x.startswith('robo='): L.append(x); continue
        if L:
            with aula_ao_vivo.a_vez(log=lambda t: None): print('\n######## %s' % robo.upper(), flush=True); medir.le(L, robo=robo)
        robo, L = x[5:], []
elif args[:1] == ['aula']:
    import treina, supergerar, bibliotecaria
    if 'semente' in args:
        s = int(args[args.index('semente') + 1]); os.environ['STELLA_SEM_CONFERENTE'] = '1'   # só a leitura, como na conversa
        def com(g, ficha):
            def f(n, provas=(), semente=1, **k):
                Q = g(n, provas, semente=s, **k)
                return [dict(q, frase='QUEM RESPONDE:\n%s\n\n%s' % (bibliotecaria.quem_responde(q['robo']), q['frase'].replace('CONVERSA:\ncliente: ', 'CONVERSA:\ndono: '))) for q in Q] if ficha else Q
            return f
        supergerar.gerar_situacao, supergerar.gerar_montar = com(supergerar.gerar_situacao, True), com(supergerar.gerar_montar, False)
        if HOJE and args[1] == 'situacao':
            c = treina._como_corrige; treina._como_corrige = lambda *a: (lambda r: (dict(r[0], properties=dict(r[0]['properties'], mais_proxima={'type': 'string', 'enum': [str(i) for i in range(1, 15)]})), *r[1:]))(c(*a))
    r = treina.aula(args[1], paralela='paralela' in args, super_n=int(args[args.index('super') + 1]) if 'super' in args else 0, log=lambda t: print(str(t).split('SITUAÇÕES CANDIDATAS')[0][-160:] + ' … ' + str(t)[-420:] if len(str(t)) > 700 else t, flush=True))
    print(json.dumps({k: v for k, v in r.items() if k != 'linhas'}, ensure_ascii=False))
elif args[:1] == ['ferramentas']:
    import entrada, supergerar
    if 'so' in args: g = supergerar.gerar_ferramentas; so = args[args.index('so') + 1].split(','); supergerar.gerar_ferramentas = lambda *a, **k: g(so=so)
    print(json.dumps(entrada.prova_ferramentas(), ensure_ascii=False))
