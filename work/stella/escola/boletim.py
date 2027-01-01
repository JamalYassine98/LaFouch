"""✎ O BOLETIM: a última nota de cada matéria, e as das aulas dela. Não é um caderno novo: é a leitura das provas que ela fez (provas_feitas) e das matérias que
a escola tem hoje (materias).

    python3 boletim.py → mostra o boletim de agora"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, time
import materias, provas_feitas


def da_aula(f):
    """de uma aula da escola, o que se mostra dela: o título, o que ela pergunta e as opções"""
    return provas_feitas.uma_vez('aula', f, lambda f: {k: v for k, v in json.load(open(f, encoding='utf-8')).items() if k in ('aula', 'pedido', 'formulario')}, os.path.getmtime)


def de_hoje():
    """→ [{n: a matéria, v: a nota da última prova, d: o dia, aulas: [{n, v, d}]}], na ordem do cartão de cada uma. Sem prova ainda: só o nome"""
    ultima, B, dia = {}, [], lambda e: time.strftime('%d/%m', time.localtime(e))
    for m, aula, nota, f in provas_feitas.da_mais_nova(): ultima.setdefault((m, materias.nome_da_aula(aula)), (nota, provas_feitas.hora(f)))
    for d in materias.todas():
        m = os.path.basename(d); c, T = materias.cartao(m), {}
        if c['sem_prova']: continue
        for f in sorted(glob.glob(os.path.join(d, '*.json'))):
            try: T[materias.nome_da_aula(f)] = str(da_aula(f).get('aula') or '')
            except (OSError, ValueError): T[materias.nome_da_aula(f)] = ''
        titulo = lambda k: (lambda v: v[:1].upper() + v[1:])(T[k] if T[k] and list(T.values()).count(T[k]) == 1 else k.replace('-', ' '))[:60]   # dois títulos iguais: o nome do arquivo diz qual é
        A = [{'n': t, 'v': int(v + .5), 'd': dia(e)} for (v, e), t in sorted(((ultima[m, k], titulo(k)) for k in T if (m, k) in ultima), key=lambda x: -x[0][1])]
        B.append((c['lugar'], c['nome'], {'v': A[0]['v'], 'd': A[0]['d'], 'aulas': A[:20]} if A else {}))
    return [dict({'n': n}, **x) for _, n, x in sorted(B, key=lambda b: b[:2])]


if __name__ == '__main__': print(de_hoje())
