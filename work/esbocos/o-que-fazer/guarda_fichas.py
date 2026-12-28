# AS FICHAS COLHIDAS SAEM DA MEMÓRIA E FICAM GUARDADAS NUMA PASTA DO PC (dono 28/12 04:26). Nada se apaga: a função que tira é a que já existe
# (aprende.tira_colhida: copia os dois cadernos ao lado e tira pela vez, no PC e na nuvem); aqui só se diz QUAIS (todas as da colheita) e se
# leva a cópia para <Stella>/fichas-guardadas/<dia>. O que o dono ensinou, o livro e o uso não saem.
#   guarda_fichas.py tira            → tira e guarda
#   guarda_fichas.py volta <pasta>   → põe de volta o que a pasta guarda e a memória não tem (o caminho de volta)
import sys, os, json, time, shutil, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria()]
import aprende

PASTA = os.path.join(os.path.dirname(casa.pc_central()), 'fichas-guardadas', time.strftime('%Y-%m-%d'))


def _le(arq): return [json.loads(l) for l in open(arq, encoding='utf-8') if l.strip()]


def tira():
    os.makedirs(PASTA, exist_ok=True)
    r = aprende.tira_colhida([a['assunto'] for a in aprende.fichas() if a.get('de') == 'colheita'])
    for c, nome in zip(r['copias'], ('assuntos.jsonl', 'licoes.jsonl')): shutil.copy2(c, os.path.join(PASTA, nome))   # a cópia do instante em que saíram
    r['guardado'] = {n: len(_le(os.path.join(PASTA, n))) for n in ('assuntos.jsonl', 'licoes.jsonl')}; r['pasta'] = PASTA
    return r


def volta(pasta):
    F, L = _le(os.path.join(pasta, 'assuntos.jsonl')), _le(os.path.join(pasta, 'licoes.jsonl')); n = {}
    def fichas_(A): tem = {aprende._chave(a['assunto']) for a in A}; N = [f for f in F if aprende._chave(f.get('assunto')) not in tem]; n['fichas'] = len(N); return A + N if N else None
    def licoes_(X):
        tem = {(l.get('robo'), aprende._chave(l.get('assunto')), l.get('texto')) for l in X}; N = [l for l in L if (l.get('robo'), aprende._chave(l.get('assunto')), l.get('texto')) not in tem]
        n['licoes'] = len(N); return X + N if N else None
    a = aprende._muda_fichas(fichas_); b = aprende._muda('licoes.jsonl', licoes_)
    return {'voltaram': n, 'fichas': len(a), 'licoes': len(b)}


if __name__ == '__main__':
    r = volta(sys.argv[2]) if sys.argv[1:2] == ['volta'] and len(sys.argv) > 2 else tira() if sys.argv[1:2] == ['tira'] else sys.exit('guarda_fichas.py tira | volta <pasta>')
    r['em'] = time.strftime('%Y-%m-%d %H:%M:%S'); t = json.dumps(r, ensure_ascii=False, indent=1); print(t)
    os.makedirs(PASTA, exist_ok=True); open(os.path.join(PASTA, 'o-que-foi-feito.txt'), 'a', encoding='utf-8').write(t + '\n')
