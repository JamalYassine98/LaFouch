# A NOTA DO LIVRO DA FALA (29/12 12:15): roda a prova da fala (escola/treina.aula, matéria tempo-livre) com o livro de HOJE — as 10 perguntas e as 10 paralelas — e escreve cada resposta e a nota.
# Só MEDE: nenhuma ferramenta roda, nada é guardado na memória, nenhum livro é mudado.
import sys, os, json, pathlib
try: import numpy  # noqa: F401
except ImportError:   # o python do sistema não tem o que a Stella usa: roda com o MESMO python do plantão dela
    import glob
    for c in glob.glob('/proc/[0-9]*/cmdline'):
        try: A = open(c, 'rb').read().split(b'\0')
        except OSError: continue
        if len(A) > 1 and any(x.endswith(b'plantao.py') for x in A[1:3]) and b'python' in A[0] and A[0].decode() != sys.executable: os.execv(A[0].decode(), [A[0].decode(), os.path.abspath(__file__)])
    raise
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]
import treina
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'prova-da-fala.txt'); open(SAIDA, 'w', encoding='utf-8').close()
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
if __name__ == '__main__':
    for qual in (False, True):
        diz('\n===== %s' % ('A PARALELA' if qual else 'A PROVA'))
        try: r = treina.aula('tempo-livre', log=lambda *a: None, paralela=qual)
        except Exception as e: import traceback; diz('ERRO: ' + traceback.format_exc()[-1500:]); continue
        if not r: diz('não rodou (a vez é de outro, ou mandaram parar)'); continue
        for l in r['linhas']: diz('%s · %s · gabarito %s · %.0f s\n     escolha: %s · quero: %r\n     fala: %r' % ('CERTO ' if all(l['certo'].values()) else 'ERRADO', l['frase'].split('\n')[-1][:90], json.dumps(l['gabarito'], ensure_ascii=False), l['s'], l['resposta'].get('escolha'), str(l['resposta'].get('quero') or '')[:120], ' ‖ '.join(l['resposta'].get('falas') or [])[:900]))
        diz('NOTA: %s de %s' % (sum(all(l['certo'].values()) for l in r['linhas']), len(r['linhas'])))
