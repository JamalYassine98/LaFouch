# A ESCOLA PROVA UMA AULA DA FALA QUE ESPERA NA FOLHA (29/12 12:35; desde as 13:00 cada pergunta 3 vezes, vale 2 de 3): as MESMAS perguntas com o livro de HOJE e com o NOVO, pela prova que a escola já tem (escola/entrada.prova_aula) — só esta aula, sem ligar o estudo da folha.
# Só PROVA e conta: não guarda a aula, não muda livro nenhum, nenhuma ferramenta roda.
import sys, os, json, pathlib
try: import numpy  # noqa: F401
except ImportError:   # o python do sistema não tem o que a Stella usa: roda com o MESMO python do plantão dela
    import glob
    for c in glob.glob('/proc/[0-9]*/cmdline'):
        try: A = open(c, 'rb').read().split(b'\0')
        except OSError: continue
        if len(A) > 1 and any(x.endswith(b'plantao.py') for x in A[1:3]) and b'python' in A[0] and A[0].decode() != sys.executable: os.execv(A[0].decode(), [A[0].decode(), os.path.abspath(__file__), *sys.argv[1:]])
    raise
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]
import entrada
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'prova-da-aula-nova.txt'); open(SAIDA, 'w', encoding='utf-8').close()
def diz(*a):
    t = ' '.join(map(str, a)); print(t[:300], flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(t[:1400] + '\n')
if __name__ == '__main__':
    materia, nome, titulo = (sys.argv[1:4] + ['fala-em-linhas', 'entregar-em-linhas', 'Entregar em linhas'][len(sys.argv) - 1:])[:3]   # sem nada: o primeiro livro curto da fala
    novo = {'materia': materia, 'nome': nome, 'titulo': titulo, 'arquivo': casa.escola('intelecto', 'folha', '2026-12-29a', materia, nome + '.json')}
    try: p = entrada.prova_aula(novo, log=diz)
    except Exception: import traceback; diz('ERRO: ' + traceback.format_exc()[-1800:]); raise SystemExit(1)
    diz('\n===== O RESULTADO DA ESCOLA: ' + json.dumps(p, ensure_ascii=False, indent=1))
