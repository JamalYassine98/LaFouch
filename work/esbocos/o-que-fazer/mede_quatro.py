# 4 PASTAS EM FILA × AS 4 JUNTAS (dono 02/01 11:22). Só mede: pastas inventadas, o livro de juntar que está no ar, e os dois servidores que já estão de pé. Nada se grava na memória. Sai em central/resultados/mede-quatro.log
import sys, os, time, threading, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]
from intelecto import livros, modelo as M
SAI = open(os.path.join(casa.pc_central(), 'resultados', 'mede-quatro.log'), 'w', encoding='utf-8')
def diz(*a): t = ' '.join(str(x) for x in a); print(t, flush=True); SAI.write(t + '\n'); SAI.flush()
P = [('tapioca', '1. Tapioca com queijo: 4 colheres de goma e 1 fatia de queijo\n2. o senhor quer uma receita de tapioca', 'goma de tapioca', '3. a goma se guarda na geladeira'),
     ('barco', '1. o senhor trocou o motor do barco\n2. o senhor perguntou de barcos', 'vela do barco', '3. a vela do barco é branca'),
     ('aquário', '1. o aquário tem trinta litros\n2. o senhor gostou da resposta', 'peixe', '3. o peixe do aquário é laranja'),
     ('violão', '1. o violão é de doze cordas\n2. o senhor quer ajuda', 'cordas do violão', '3. as cordas foram trocadas em maio')]
PAG = ['PASTA 1 "%s":\n%s\nPASTA 2 "%s":\n%s' % p for p in P]

if __name__ == '__main__':
    livro, forma = livros.aula('duas-fichas'); MINHA = M.PORTA + 5
    def mede(porta, onde):
        le = M.usa(porta, prazo=300)
        def uma(i, R): f, s, n, k = le(livro, PAG[i], forma, 260); R[i] = (s, n, {x: v for x, v in f.items() if x[0] != '_'})
        def juntas(n):
            R = {}; T = [threading.Thread(target=uma, args=(i, R)) for i in range(n)]; t = time.time(); [x.start() for x in T]; [x.join() for x in T]; return time.time() - t, R
        juntas(4)      # aquece: abre o livro nas quatro vagas; não conta
        quatro, B = juntas(4); A = {}; t = time.time(); [uma(i, A) for i in range(4)]; fila = time.time() - t
        diz('%s: em fila %.1f s · 4 juntas %.1f s (%.1f vezes mais rápido) · escreveu %d pedaços · respostas iguais: %d de 4' % (onde, fila, quatro, fila / quatro, sum(x[1] for x in A.values()), sum(A[i][2] == B[i][2] for i in A)))
    try: mede(M.PORTA, 'CONVERSA (placa)')
    except Exception as e: diz('a placa caiu:', repr(e)[:200])
    p, _ = M.liga(MINHA, M.FORA)      # uma cadeira só da medida, igual à da arrumação: a dela pode ser ligada de novo no meio
    try:
        if not M.espera(p, MINHA): diz('a cadeira da medida não ligou')
        else: mede(MINHA, 'ARRUMAÇÃO (RAM e processador)')
    except Exception as e: diz('a cadeira da medida caiu:', repr(e)[:200])
    finally: M.desliga(MINHA)
    diz('fim')
