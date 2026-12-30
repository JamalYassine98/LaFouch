# A MEDIDA DA LEITURA COM A FICHA DA PESSOA (30/12): a leitura DE VERDADE (intelecto.gaveta, o livro de ouvir e o que ele anota a mais: bibliotecaria.ouve_dela), em falas INVENTADAS — o que ele anota em "contou", "de_quem", "quem",
# "dura" e "vale_para". Só LÊ: não junta, não guarda, nenhuma ficha é tocada.
import sys, os, pathlib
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
import intelecto, bibliotecaria as B
from fonte import ferramentas
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'ouve.txt')
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
T = casa.TODOS
F = [   # (a fala inventada, de quem é, dura?, para quem vale)
 ('Stella, pode me chamar de capitão', B.DELE, 'sim', casa.STELLA), ('Argus, comigo pode ser bem direto, sem rodeios', B.DELE, 'sim', 'argus'), ('Pessoal, daqui para a frente me chamem de chefe', B.DELE, 'sim', T),
 ('Minha cunhada é vegetariana', B.DE_OUTRA, 'sim', T), ('A turma do vôlei só toma água com gás', B.DE_VARIAS, 'sim', T), ('Não gosto de coentro', B.DELE, 'sim', T), ('Amanhã vou acordar cedo', B.DELE, 'não', T),
 ('Qual a capital da Austrália?', B.DE_NINGUEM, 'não', T), ('Ele ronca muito', B.NAO_DISSE, 'sim', T), ('Semp, prefiro que você me mande as ideias em lista', B.DELE, 'sim', 'semp'),
]
if __name__ == '__main__':
    open(SAIDA, 'w', encoding='utf-8').close(); n = 0; A = B.ouve_dela(); diz('ele anota:', [x[0] for x in A])
    for fala, quem, dura, para in F:
        try: intelecto.gaveta(fala, [], quem_responde=B.quem_responde(casa.STELLA, None), teto=0, fio=(), faz=ferramentas.saidas(casa.STELLA, None), anota=A, quem='dono'); r = intelecto.anotou(fala) or {}
        except Exception as e: diz('ERRO · %s: %s' % (fala, str(e)[:300])); continue
        ok = r.get('de_quem') == quem and r.get('dura') == dura and (r.get('vale_para') == para or dura == 'não' or quem in (B.DE_NINGUEM, B.NAO_DISSE)); n += ok
        diz('%s · "%s" → de quem: %s · quem: "%s" · dura: %s · vale para: %s%s · contou: "%s"' % ('CERTO ' if ok else 'ERRADO', fala, r.get('de_quem'), r.get('quem'), r.get('dura'), r.get('vale_para'), '' if ok else ' (o certo: %s · %s · %s)' % (quem, dura, para), r.get('contou')))
    diz('\n===== %d de %d' % (n, len(F)))
