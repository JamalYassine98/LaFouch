"""AS MATÉRIAS DA ESCOLA: cada uma é uma pasta, com as aulas dela e um cartão (MATERIA.txt).

    o cartão, uma linha para cada coisa: o nome · o lugar no boletim · "sem prova" (não tem certo nem errado, e fica fora do boletim)
    · "caderno:" em que caderno da biblioteca ela fica (sem isto, num com o nome dela) · "faz:" a cena do quarto enquanto ela a estuda

Matéria nova entra sozinha: a pasta nasceu, ela aparece. As que ela lê moram em escola/intelecto/base; as que ela escuta, em escola/voz/base."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re


def todas():
    """a pasta de cada uma, em ordem"""
    return sorted(d for onde in casa.MATERIAS for d in glob.glob(casa.escola(onde, 'base', '*')) if os.path.isdir(d))


def pasta(materia): return next((d for d in (casa.escola(onde, 'base', str(materia)) for onde in casa.MATERIAS) if os.path.isdir(d)), casa.escola('intelecto', 'base', str(materia)))


def texto(materia, arquivo=''):
    """o cartão, como está escrito. A matéria que ainda não nasceu: o que a aula dela traz ("_materia"), ou o que traz outra aula dela que espera na folha"""
    try: return open(os.path.join(pasta(materia), 'MATERIA.txt'), encoding='utf-8').read()
    except OSError: pass
    for f in [arquivo] * bool(arquivo) + sorted(glob.glob(casa.escola('intelecto', 'folha', '*', str(materia), '*.json'))):
        try: escrito = json.load(open(f, encoding='utf-8')).get('_materia')
        except (OSError, ValueError): continue
        if escrito: return escrito
    return str(materia).replace('-', ' ').capitalize() + '\n'


def cartao(materia, arquivo=''):
    """→ {nome, lugar, sem_prova, caderno, faz}"""
    L = [l.strip() for l in texto(materia, arquivo).split('\n') if l.strip()] or [str(materia)]; diz = lambda o_que: next((l.split(':', 1)[1].strip() for l in L if l.startswith(o_que + ':')), '')
    return {'nome': L[0][:40], 'lugar': int(L[1]) if L[1:] and L[1].isdigit() else 999, 'sem_prova': 'sem prova' in L[2:], 'caderno': (diz('caderno') or L[0])[:40], 'faz': diz('faz')}


def nome_da_aula(arquivo):
    """o nome de uma aula, sem o número e sem a marca da rodada: a prova da folha grava "o-que-foi-mandado.json", e na escola a mesma aula é "10-o-que-foi-mandado.json" """
    return re.sub(r'^\d+-', '', re.sub(r'( \(antes\))?\.json$', '', os.path.basename(str(arquivo or ''))))
