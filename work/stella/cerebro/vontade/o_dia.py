"""O DIA DELA: o que ela viveu hoje, e o que está vivendo agora, mesmo enquanto conversa. Nada é guardado de novo: são os registros que já existem (as provas, o estudo), lidos na hora de lembrar. O que
o senhor pediu e ela fez não vem aqui: já está na conversa."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, time

PROVAS = 25                     # quantas provas de hoje cabem na lembrança dela, as mais novas
FAZENDO = {'aula': 'estou na aula', 'prova': 'estou fazendo a prova da aula', 'correcao': 'estou corrigindo a aula', 'treino': 'estou treinando', 'recuperacao': 'estou refazendo perguntas da aula', 'contas': 'estou fazendo contas na aula', 'ouvir': 'estou ouvindo a aula'}


def agora(CX=None):
    """→ o que ela faz neste momento, pelo que o PC anota para o quarto dela (escola/aula_ao_vivo), dito por ela; ou ''"""
    p = os.path.join(CX or casa.pc_central(), 'escola-agora.json')
    try: x = json.load(open(p, encoding='utf-8')); parado = time.time() - os.path.getmtime(p) > 900
    except (OSError, ValueError): return ''
    if parado or x.get('fase') in (None, 'fim') or x.get('faz') not in FAZENDO: return ''
    quanto = ': já respondi %s de %s perguntas, e acertei %s' % (x.get('feitas'), x['total'], x.get('certas')) if x.get('total') and x.get('feitas') else ''
    return 'agora, enquanto conversamos, %s "%s" (%s)%s' % (FAZENDO[x['faz']], x.get('nome') or x.get('aula'), x.get('cad') or x.get('materia'), quanto)


def vivi(CX=None):
    """→ [uma frase dela por coisa], da mais velha à mais nova, e por último o que está vivendo agora"""
    CX = CX or casa.pc_central(); hoje = time.strftime('%Y-%m-%d'); L = []
    try:
        import estudo_da_folha; e = estudo_da_folha.estado(CX)
        if e.get('estado') == 'estudando' and str(e.get('em')).startswith(hoje): L.append((str(e['em'])[11:16], 'comecei a estudar a folha, e ainda estou estudando'))
    except Exception: pass
    try: L.extend(_provas_de(hoje))
    except Exception: pass
    a = agora(CX); return ['hoje às %s, %s' % x for x in sorted(L)] + ([a] if a else [])


def _provas_de(dia):
    """de cada aula, a última prova do dia"""
    import provas_feitas; from materias import nome_da_aula; ja = set()
    for m, arq, nota, onde in provas_feitas.da_mais_nova(provas_feitas.ENSAIO):
        t = time.localtime(os.path.getmtime(onde)); n = nome_da_aula(arq)
        if time.strftime('%Y-%m-%d', t) != dia or len(ja) >= PROVAS: break
        if provas_feitas.vale(arq) and (m, n) not in ja: ja.add((m, n)); yield time.strftime('%H:%M', t), 'terminei a prova da aula "%s", e acertei %d%%' % (n.replace('-', ' '), round(nota))
