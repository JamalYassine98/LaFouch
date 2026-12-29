# A MEDIDA DA LIMPEZA (29/12 11:04, dono: "isso foi um acerto imenso… Precisamos testar mais para ver se não foi sorte"): as MESMAS falas, pela vontade de verdade dela (livre.responde),
# com a MESMA conversa de antes, 3 vezes com o livro DE ANTES da limpeza (work/obsoletos) e 3 vezes com o livro LIMPO (o que está valendo). Só MEDE: nada é guardado, nenhum livro é mudado.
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
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'mede-limpeza.txt'); open(SAIDA, 'w', encoding='utf-8').close()
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
import json, glob
FRASES = ('Stella, acordei cansado hoje e nem tomei café ainda. E a sua manhã, como foi?', 'Stella, agora há pouco você me chamou de "você". Como é o certo?', 'Stella, como eu troco o pneu de uma bicicleta? Passo a passo.')
ANTES = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(casa.__file__))), 'obsoletos', 'livro-tempo-livre-02-antes-da-limpeza-29-12.json'), encoding='utf-8'))
limpo = maior.aula
def de_antes(materia):
    livro, forma = limpo(materia)
    return (ANTES['livro'] + '\n\n' + ANTES['pedido'], forma) if materia == 'tempo-livre' else (livro, forma)
if __name__ == '__main__':
    diz('o livro de antes: %d letras · o limpo: %d' % (len(ANTES['livro']), len(limpo('tempo-livre')[0])))
    for FRASE in FRASES:
        fio = bibliotecaria.fio(casa.STELLA, citou=FRASE); diz('\n##### %s   (a conversa de antes: %d falas, a mesma nos dois)' % (FRASE, len(fio)))
        for nome, abre in (('O LIVRO DE ANTES', de_antes), ('O LIVRO LIMPO', limpo)):
            maior.aula = abre; diz('\n=== %s' % nome)
            for i in range(3):
                t = time.time()
                try: q = livre.responde(FRASE, fio, log=lambda *a: None) or {}
                except Exception as e: diz('  ERRO: %s' % str(e)[:200]); continue
                f = str(q.get('fala') or ''); diz('  %d) escolha %s · %d letras · %d linhas · LaFouch: %s · %.0f s\n     quero: %r\n     desenvolve: %r\n     fala: %r' % (i + 1, q.get('escolha'), len(f), f.count('\n') + 1, 'sim' if re.search('lafouch|loja', f, re.I) else 'não', time.time() - t, str(q.get('quero') or '')[:160], str(q.get('desenvolve') or '')[:200], f))
    maior.aula = limpo
