import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A ESCOLA LENDO A MEMÓRIA DE VERDADE, CONFERIDA (18/12; só lê, não grava nada): 1) o que a memória dá à escola; 2) a DIFERENÇA entre os
# arquivos da colheita e a memória (o que está num e não no outro); 3) cada gerador de prova roda com a memória? (5 perguntas de cada, uma
# mostrada); 4) a separação da prova do menor e o vocabulário das línguas. Pedido "estuda" (matéria intelecto).
sys.path[:0] = [casa.escola(), casa.cerebro(), casa.memoria()]
import os, json, glob, collections, medir, supergerar, lingua_vocab, aprende
S = medir.situacoes(); print('1) a memória dá à escola %d situações · por língua e para quem: %s' % (len(S), dict(collections.Counter((x['lingua'], x['para']) for x in S))))
print('   sem resposta valendo: %d · sem jeito: %d · sem o assunto em palavras: %d' % (sum(not x['respostas'] for x in S), sum(not x['jeitos'] for x in S), sum(x['assunto'] == x['dito'] for x in S)))
A = {}
for f in glob.glob(casa.escola('intelecto', 'colheita', '*', '*.jsonl')):
    if os.path.basename(os.path.dirname(f)) == 'estudo': continue
    for l in open(f, encoding='utf-8'):
        x = json.loads(l); A[aprende._chave(aprende._nome_colhido({'situacao': x['situacao'], 'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para')}))] = x
M = {aprende._chave(x['ficha']): x for x in S}; so_arq = [A[k] for k in A if k not in M]; so_mem = [M[k] for k in M if k not in A]
print('2) os arquivos da colheita: %d situações · a memória: %d · só nos arquivos: %d · só na memória: %d' % (len(A), len(M), len(so_arq), len(so_mem)))
print('   só nos arquivos, por motivo: %s' % dict(collections.Counter('para o dono olhar' if x.get('ao_dono') else 'sem etiqueta' if x.get('categoria') == 'sem-etiqueta' else 'sem respostas' if not x.get('respostas') else 'outro' for x in so_arq)))
for x in [x for x in so_arq if not x.get('ao_dono') and x.get('categoria') != 'sem-etiqueta' and x.get('respostas')][:8]: print('      só no arquivo: %s · %s · %s · %s' % (x['oficio'], x.get('lingua'), x.get('para'), x['situacao']))
for x in so_mem[:8]: print('      só na memória: %s' % x['ficha'])
print('   jeitos: nos arquivos %d · na memória %d' % (sum(len(x.get('jeitos') or []) for x in A.values()), sum(len(x['jeitos']) for x in S)))
print('3) os geradores com a memória:')
for nome, fn in (('situação (como a conversa)', lambda: supergerar.gerar_situacao(5, semente=7)), ('limites', lambda: supergerar.gerar_limites(5)), ('língua real', lambda: supergerar.gerar_real(5)),
                 ('língua certa', lambda: supergerar.gerar_lingua(5)), ('montar a fala', lambda: supergerar.gerar_montar(5))):
    try: r = fn(); print('   %s: %d perguntas · %s' % (nome, len(r), json.dumps(r[0], ensure_ascii=False)[:420] if r else ''))
    except Exception as e: print('   %s: ERRO %s: %s' % (nome, type(e).__name__, str(e)[:200]))
for lg in ('pt', 'es'):
    try: T, t = medir.separa(lingua=lg); print('4) a prova do menor (%s): %d situações · %d jeitos de treino · %d guardados (saíram %d já vistos)' % (lg, len(T), sum(len(j) for _, j, _f in T), sum(len(f) for _, _, f in T), t))
    except Exception as e: print('4) separa %s: ERRO %s: %s' % (lg, type(e).__name__, str(e)[:200]))
try: v = lingua_vocab.monta(); print('   o vocabulário das línguas: %s' % {k: len(x) for k, x in v.items()})
except Exception as e: print('   vocabulário: ERRO %s: %s' % (type(e).__name__, str(e)[:200]))
