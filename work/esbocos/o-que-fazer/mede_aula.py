# A MEDIDA DA AULA NA MESA (29/12 10:15, dono: "TODA VEZ que o livro que ela usa é perfeito, ela acerta" · "do jeito que a escola funciona agora, ela não melhora nada no intelecto"):
# a MESMA fala, pela vontade de verdade dela (livre.responde), com a MESMA conversa de antes, 3 vezes com o livro de HOJE e 3 vezes com as aulas de falar da escola (frase-elaborada 02, 03, 04) na mesa.
# Só MEDE: nada é guardado (nenhuma ferramenta roda, nada vai à memória, nenhum livro é mudado).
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
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'mede-aula.txt'); open(SAIDA, 'w', encoding='utf-8').close()
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
import json, glob
FRASES = ('Stella, acordei cansado hoje e nem tomei café ainda. E a sua manhã, como foi?', 'Stella, agora há pouco você me chamou de "você". Como é o certo?')
AULAS = [json.load(open(p, encoding='utf-8'))['livro'] for p in sorted(glob.glob(casa.escola('intelecto', 'base', 'frase-elaborada', '*.json')))[1:4]]
de_hoje = maior.aula
def com_a_escola(materia):
    livro, forma = de_hoje(materia)
    if materia != 'tempo-livre': return livro, forma
    a = json.load(open(sorted(glob.glob(casa.escola('intelecto', 'base', materia, '*.json')))[-1], encoding='utf-8'))
    return a['livro'] + '\n\n=== O QUE VOCÊ ESTUDOU NA ESCOLA SOBRE FALAR (vale para toda fala sua, com o dono também) ===\n\n' + '\n\n'.join(AULAS) + '\n\n' + a['pedido'], forma
if __name__ == '__main__':
    diz('as aulas na mesa: %d, %d letras' % (len(AULAS), sum(map(len, AULAS))))
    for FRASE in FRASES:
        fio = bibliotecaria.fio(casa.STELLA, citou=FRASE); diz('\n##### %s   (a conversa de antes: %d falas, a mesma nos dois)' % (FRASE, len(fio)))
        for nome, abre in (('O LIVRO DE HOJE', de_hoje), ('COM AS AULAS DA ESCOLA NA MESA', com_a_escola)):
            maior.aula = abre; diz('\n=== %s' % nome)
            for i in range(3):
                t = time.time()
                try: q = livre.responde(FRASE, fio, log=lambda *a: None) or {}
                except Exception as e: diz('  ERRO: %s' % str(e)[:200]); continue
                f = str(q.get('fala') or ''); diz('  %d) escolha %s · %d letras · LaFouch: %s · café: %s · %.0f s\n     quero: %r\n     desenvolve: %r\n     fala: %r' % (i + 1, q.get('escolha'), len(f), 'sim' if re.search('lafouch|loja', f, re.I) else 'não', 'sim' if re.search('caf[eé]', f, re.I) else 'não', time.time() - t, str(q.get('quero') or '')[:160], str(q.get('desenvolve') or '')[:220], f))
    maior.aula = de_hoje
