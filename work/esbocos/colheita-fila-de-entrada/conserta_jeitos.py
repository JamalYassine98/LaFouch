import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# O CONSERTO DOS JEITOS CORTADOS (dono 18/12 20:1x: "Sim"): até 18/12 a entrada da colheita cortava o jeito de dizer em 60 letras e deixava a
# vírgula do nome do robô solta ("ey , mira…"). Os ARQUIVOS da colheita ainda têm as frases inteiras: para cada jeito de cada situação, se a
# ficha da memória tem a forma ANTIGA dele (a de antes: cortada, com a vírgula) e ela é diferente da forma de hoje (aprende._jeito), TROCA
# pela de hoje. Só mexe no jeito que veio da colheita e que mudou; o resto da ficha fica como está. Roda UMA vez, no PC (pedido "estuda"),
# DEPOIS da cópia de assuntos.jsonl (regra 8); rodar de novo não muda nada.
#   python3 conserta_jeitos.py            só conta (não grava)
#   python3 conserta_jeitos.py conserta   troca e grava (a nuvem e a cópia do PC, pela guarda)
sys.path[:0] = [casa.memoria(), casa.cerebro()]; import os, re, json, glob, aprende
antigo = lambda t: re.sub(r'\s+', ' ', re.sub(r'\{robo\}', ' ', t or '')).strip(' ,.').strip().lower()[:60]   # como a entrada guardava até 18/12
conta = lambda A: (sum(len(f.get('nomes') or []) for f in A), sum(len(n) == 60 for f in A for n in f.get('nomes') or []), sum(' ,' in n for f in A for n in f.get('nomes') or []))


def conserta(A):
    """as fichas A com os jeitos da colheita na forma de hoje → (A, o que foi feito). Não grava."""
    porchave = {aprende._chave(f['assunto']): f for f in A}; R = {'mudou': 0, 'trocas': 0, 'sem_ficha': 0, 'mostra': []}
    for arq in sorted(glob.glob(casa.escola('intelecto', 'colheita', '*', '*.jsonl'))):
        if os.path.basename(os.path.dirname(arq)) == 'estudo': continue
        for l in open(arq, encoding='utf-8'):
            x = json.loads(l); f = porchave.get(aprende._chave(aprende._nome_colhido({'situacao': x['situacao'], 'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para')})))
            if not f: R['sem_ficha'] += 1; continue
            N = list(f.get('nomes') or []); T = {}
            for t in x.get('jeitos') or []:
                v, n = antigo(t), aprende._jeito(t)
                for velho in {v, v.strip()}:
                    if velho in N and velho != n: T[velho] = n
            if not T: continue
            f['nomes'] = sorted(n for n in N if n not in T); aprende._poe_jeitos(f, [n for n in T.values() if n])
            R['mudou'] += 1; R['trocas'] += len(T)
            if len(R['mostra']) < 6: R['mostra'].append((f['assunto'][:50],) + next(iter(T.items())))
    return A, R


A = aprende.fichas(); print('ANTES: %d fichas · %d jeitos · com 60 letras exatas: %d · com a vírgula solta: %d' % ((len(A),) + conta(A)))
if sys.argv[1:] == ['conserta']:
    feito = {}
    def vez(F): B, R = conserta(F); feito.update(R); return B if R['trocas'] else None   # pela vez (guarda.muda): em cima das fichas DE AGORA
    B = aprende._muda('assuntos.jsonl', vez); R = feito
else: B, R = conserta(A)
print('situações dos arquivos sem ficha na memória (não entraram): %d' % R['sem_ficha'])
print('fichas mexidas: %d · jeitos trocados: %d' % (R['mudou'], R['trocas']))
for a, v, n in R['mostra']: print('   %s\n      era: "%s"\n      fica: "%s"' % (a, v, n))
print('DEPOIS: %d fichas · %d jeitos · com 60 letras exatas: %d · com a vírgula solta: %d' % ((len(B),) + conta(B)))
if sys.argv[1:] == ['conserta']:
    C = aprende.fichas(); print('GRAVADO pela vez. Relido da memória: %d fichas · %d jeitos · com 60 letras exatas: %d · com a vírgula solta: %d' % ((len(C),) + conta(C)))
else: print('nada gravado')
