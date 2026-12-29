# A MEDIDA DA CÓPIA (29/12 09:27: a receita do café parou no passo 1, no mesmo desenho da resposta de antes): a MESMA fala, pela vontade de verdade dela (livre.responde), 3 vezes COM a conversa de antes e 3 vezes SEM ela.
# Só MEDE: nada é guardado (nenhuma ferramenta roda, nada vai à memória). Diz, de cada resposta: quantas linhas, quantos passos numerados, e a fala.
import sys, os, re, time, pathlib
try: import numpy  # noqa: F401
except ImportError:   # o python do sistema não tem o que a Stella usa: roda com o MESMO python do plantão dela
    import glob
    for c in glob.glob('/proc/[0-9]*/cmdline'):
        try: A = open(c, 'rb').read().split(b'\0')
        except OSError: continue
        if len(A) > 1 and any(x.endswith(b'plantao.py') for x in A[1:3]) and b'python' in A[0] and A[0].decode() != sys.executable: os.execv(A[0].decode(), [A[0].decode(), os.path.abspath(__file__)])
    raise
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]
import intelecto; from intelecto import maior
import bibliotecaria, livre
from fonte import ferramentas
maior.lembra = lambda *a, **k: None; bibliotecaria.junta = lambda *a, **k: None; ferramentas.viva = lambda *a, **k: 'nada'
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'mede-copia.txt'); open(SAIDA, 'w', encoding='utf-8').close()
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
FRASE = 'Stella, me ensina a fazer um chá de hortelã, em formato de receita.'
if __name__ == '__main__':
    fio = bibliotecaria.fio(casa.STELLA, citou=FRASE); foi, apo = bibliotecaria.foi_dito, bibliotecaria.apontada
    diz('a conversa de antes tem %d falas' % len(fio))
    for nome, F, limpa in (('COM a conversa de antes', fio, False), ('SEM a conversa de antes', (), True)):
        bibliotecaria.foi_dito = (lambda *a, **k: []) if limpa else foi; bibliotecaria.apontada = (lambda *a, **k: '') if limpa else apo
        diz('\n=== %s' % nome)
        for i in range(3):
            t = time.time()
            try: q = livre.responde(FRASE, F, log=lambda *a: None) or {}
            except Exception as e: diz('  ERRO: %s' % str(e)[:200]); continue
            f = str(q.get('fala') or ''); diz('  %d) escolha %s · %d letras · %d linhas · %d passos numerados · %d pares · promete: %s · %.0f s\n     %r' % (i + 1, q.get('escolha'), len(f), f.count('\n') + 1, len(re.findall(r'(?m)^\s*\d+[.)]\s', f)) or len(re.findall(r'\b\d+\.\s', f)), len(q.get('trama') or []), q.get('promete'), time.time() - t, f))
    bibliotecaria.foi_dito, bibliotecaria.apontada = foi, apo
