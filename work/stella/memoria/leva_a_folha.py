"""LEVA À FOLHA o material que está no projeto, a pedido, no PC (estudo.py para-a-folha · na-memoria). Antes, a memória é copiada ao lado.

    uma pasta do projeto → as conversas colhidas (*.jsonl) e as aulas (<matéria>/<nome>.json, na ordem em que se ensina) → a folha → e, se o dono mandou, o estudo começa
    um arquivo com as situações que o programa cumpre → a memória, na hora"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re, shutil, time, zlib
import entra_na_memoria, folha


def copia(porque):
    """a cópia da memória, em dia com a nuvem, só nesta máquina → a pasta"""
    import fichas, cadernos
    mora = os.path.dirname(folha.arquivo()); onde = os.path.join(mora, 'copias', time.strftime('%Y-%m-%d-%H%M-') + porque); folha.le(); fichas.todas(); cadernos.le('licoes.jsonl')
    if not os.path.isdir(onde):
        os.makedirs(onde)
        for f in ('assuntos.jsonl', 'licoes.jsonl', 'estudo.jsonl'): shutil.copy2(os.path.join(mora, f), onde)
    return onde


def _linhas(p): return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]


def leva(pasta, ja=False):
    """pasta = a partir da raiz do projeto (ou os arquivos dela: *.jsonl). ja = o dono mandou estudar: o mesmo que o botão INICIAR → {'copia', 'frases': quantas, 'aulas': [(matéria, nome, entrou?)],
    'estudo', 'folha': quantas esperam}"""
    de = casa.raiz() + '/' + pasta; r = {'copia': copia('antes-da-folha'), 'frases': 0, 'aulas': []}
    for p in sorted(glob.glob(de) if '*' in de or de.endswith('.jsonl') else glob.glob(de + '/*.jsonl')): r['frases'] += folha.poe_frases(_linhas(p))
    for p in sorted(glob.glob(de + '/*/*.json'), key=lambda p: (json.load(open(p, encoding='utf-8')).get('_ordem', 99), p)): r['aulas'].append(_uma_aula(p))
    if ja: import estudo_da_folha; r['estudo'] = estudo_da_folha.estado(casa.pc_central(), 'estudando', 'dono').get('estado')
    r['folha'] = len(folha.esperam()); return r


def _uma_aula(p):
    """a aula vai para a pasta do PC onde o professor a lê, e espera na folha → (a matéria, o nome, entrou?)"""
    m, nome = os.path.basename(os.path.dirname(p)), os.path.basename(p)[:-5]; arq = casa.pc_central('aulas', 'material', '%s-%s.json' % (m, nome))
    os.makedirs(os.path.dirname(arq), exist_ok=True); shutil.copy2(p, arq)
    arq = re.sub(r'^([A-Za-z]):', lambda d: '/mnt/' + d[1].lower(), arq).replace('\\', '/')      # quem lê é o professor, no Ubuntu do PC
    return m, nome, folha.poe_aula('claude-%s-%s-%08x' % (m, nome, zlib.crc32(open(p, 'rb').read())), json.load(open(p, encoding='utf-8'))['aula'], {'materia': m, 'nome': nome, 'arquivo': arq}, de='stella')


def na_hora(arquivo):
    """as situações que o programa cumpre, deste arquivo do projeto, entram na memória já → o que se contou, e a cópia de antes"""
    c = copia('antes-de-entrar'); return dict(entra_na_memoria.na_hora(_linhas(casa.raiz() + '/' + arquivo)), copia=c)
