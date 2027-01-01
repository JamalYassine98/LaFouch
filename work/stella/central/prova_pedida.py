"""A PROVA PEDIDA NA CONVERSA: "essa nota ainda vale?". A cabeça pede à escola a prova de uma aula, com perguntas novas, e lê a nota. É um estudo como os outros (estuda): a placa, um
de cada vez, o boletim no fim. A linha de comando é a do estuda.py: notas · prova <matéria> <NN> · nota <id>. É a página "estuda_prova" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re, time
import estuda


def _base(*m): return casa.escola('intelecto', 'base', *m)


def aula_de(materia, nn):
    """a aula NN da matéria → o arquivo dela. Não há: diz as que há"""
    A = sorted(glob.glob(_base(str(materia), '%s-*.json' % str(nn).zfill(2))))
    if not A: raise ValueError('não há a aula %s de "%s". As matérias e as aulas: %s' % (nn, materia, ' · '.join('%s (%s)' % (os.path.basename(d), ', '.join(sorted(os.path.basename(x)[:2] for x in glob.glob(os.path.join(d, '*.json'))))) for d in sorted(glob.glob(_base('*'))) if os.path.isdir(d))))
    return A[0]


def notas():
    """a última nota de cada aula → [{materia, aula, nome, nota, em}]; a que ainda não teve prova vem com nota None"""
    import provas_feitas; from materias import nome_da_aula
    N = {}; R = []
    for m, arq, v, cam in provas_feitas.da_mais_nova(): N.setdefault((m, nome_da_aula(arq)), (v, time.strftime('%d/%m %H:%M', time.localtime(os.path.getmtime(cam)))))
    for x in sorted(glob.glob(_base('*', '*.json'))):
        m, a = os.path.basename(os.path.dirname(x)), os.path.basename(x); v, em = N.get((m, nome_da_aula(x)), (None, None))
        R.append({'materia': m, 'aula': a[:2], 'nome': a[3:-5], 'nota': v, 'em': em})
    return R


def prova(materia, nn, n=100, quem='a cabeça (conversa)', CX=None):
    """pede a prova da aula NN, com n perguntas que ela não viu → o id do pedido; a nota: nota(id)"""
    a = os.path.basename(aula_de(materia, nn))[:2]
    return estuda.pede(CX or casa.pc_central(), {'commit': estuda.main_de_agora(), 'materia': 'intelecto', 'script': 'work/stella/escola/treina.py', 'args': ['aula', str(materia), a, 'super', str(int(n))],
                                                'nome': 'a prova de %s, aula %s' % (materia, a), 'faz': 'prova', 'quem': quem, 'porque': 'o dono pediu refazer a prova (a nota do boletim ainda vale?)'},
                       'prova-%s-%s-%s' % (materia, a, time.strftime('%m%d-%H%M%S')))


def nota(pid, CX=None, espera=100):
    """◇ FICOU PRONTA? espera até `espera` s → {estado, motivo?}; e, pronta: a nota, as perguntas, a de ANTES, os 3 tipos em que mais errou, e até 3 dúvidas que declarou"""
    CX = CX or casa.pc_central(); m = re.fullmatch(r'prova-(.+)-(\d\d)-\d{4}-\d{6}', str(pid))
    if not m: raise ValueError('"%s" não é o id de uma prova pedida (estuda.py prova …)' % pid)
    fim = time.time() + espera; info = {}
    while True:
        try: info = json.load(open(estuda.resultado(CX, pid, '.json'), encoding='utf-8'))
        except (OSError, ValueError): info = {'estado': 'na caixa', 'motivo': 'o plantão ainda não pegou o pedido'}
        if info.get('estado') in estuda.ESTADOS_FIM or time.time() >= fim: break
        time.sleep(5)
    r = {k: info.get(k) for k in ('estado', 'motivo') if info.get(k)}
    return _a_nota(r, m[1], m[2], info.get('comeco'), estuda.resultado(CX, pid, '.log')) if info.get('estado') == 'pronto' else r


def _a_nota(r, materia, nn, comeco, registro):
    """CONTA A NOTA. O resultado mais novo é de antes desta prova: ela não gravou a nota, e é isso que se diz"""
    import provas_feitas; from materias import nome_da_aula
    aula = nome_da_aula(os.path.basename(aula_de(materia, nn)))
    P = [(v, cam) for mt, a, v, cam in provas_feitas.da_mais_nova() if (mt, nome_da_aula(a)) == (materia, aula)]
    try: desde = time.mktime(time.strptime(str(comeco), '%Y-%m-%d %H:%M:%S'))
    except ValueError: desde = 0
    if not P or os.path.getmtime(P[0][1]) < desde: return dict(r, motivo='a prova terminou mas não achei o resultado dela (veja %s)' % registro)
    res = json.load(open(P[0][1], encoding='utf-8'))
    pior = sorted(((int(x.split('/')[0]) / max(1, int(x.split('/')[1])), k, x) for k, x in (res.get('por_molde_%') or {}).items()))[:3]
    return dict(r, materia=materia, aula=nn, nota=res.get('tudo_certo_%'), perguntas=res.get('perguntas'), antes=P[1][0] if len(P) > 1 else None,
                onde_mais_errou=['%s: %s certas' % (k, x) for f, k, x in pior if f < 1], duvidas=[d for d in (res.get('duvidas') or [])[:3]])
