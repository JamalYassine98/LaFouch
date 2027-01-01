"""A AULA DE VOZ E DE OUVIDO: todo dia ela ouve gente nova (ouvir_gente); a entonação (a_entonacao), só quando há material novo ou ela parou no meio. Quem a chama é o ciclo, pelo pedido "estuda" de
sempre, com a placa, a pausa e a Central de sempre.

    python3 estuda_voz.py [--marca <a do ciclo>] [entonacao] [ouvir]        (sem nome: as duas)"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, time
from voz import a_entonacao, ouvir_gente
from voz.prova_de_ouvido import LINGUAS, guarda, le


def tem_novo():
    """o que há para estudar hoje. A entonação só quando o material mudou, ou parou no meio; gente nova para ouvir há todo dia"""
    return (['entonacao'] if le('feita.json', {}).get('material') != material() else []) + ['ouvir']


def material():
    """a marca do que há para estudar: o gabarito, os professores de fora e os livros. Só tamanhos: vale igual no Ubuntu e no Windows"""
    t = lambda p: os.path.getsize(p) if os.path.exists(p) else 0
    return '-'.join(str(t(p)) for p in (casa.escola('voz', 'gabarito_entonacao.json'), casa.pc_escola('professores-eleven', 'indice.json'), casa.pc_escola('melodia_lugar_es.jsonl'), casa.pc_escola('melodia_lugar_pt.jsonl')))


if __name__ == '__main__':
    a = sys.argv[1:]; marca = a[a.index('--marca') + 1] if '--marca' in a else None; faz = [x for x in a if x in ('entonacao', 'ouvir')] or ['entonacao', 'ouvir']; feita = le('feita.json', {})
    if 'ouvir' in faz: ouvir_gente.aula()
    if 'entonacao' in faz: m = material(); [a_entonacao.aula(lg) for lg in LINGUAS]; feita['material'] = m
    guarda('feita.json', dict(feita, **({'marca': marca} if marca else {}), em=time.strftime('%Y-%m-%d %H:%M:%S')))
