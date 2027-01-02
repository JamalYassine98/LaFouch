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
    livro, forma = livros.aula('duas-fichas')
    for porta, onde in ((M.SEGUNDA, 'ARRUMAÇÃO (RAM e processador)'), (M.PORTA, 'CONVERSA (placa)')):
        if not M.vivo(porta): diz(onde, 'não está de pé'); continue
        le = M.usa(porta, prazo=300)
        def uma(i, R): f, s, n, k = le(livro, PAG[i], forma, 260); R[i] = (s, n, {x: v for x, v in f.items() if x[0] != '_'})
        def juntas(n):
            R = {}; T = [threading.Thread(target=uma, args=(i, R)) for i in range(n)]; t = time.time(); [x.start() for x in T]; [x.join() for x in T]; return time.time() - t, R
        juntas(4)      # aquece: abre o livro nas quatro vagas; não conta
        for volta in (1, 2):
            A = {}; t = time.time(); [uma(i, A) for i in range(4)]; fila = time.time() - t
            dois, _ = juntas(2); quatro, B = juntas(4); esc = sum(x[1] for x in A.values())
            diz('%s · volta %d: em fila %.1f s · 4 juntas %.1f s (%.1f vezes mais rápido) · 2 juntas %.1f s · escreveu %d pedaços · respostas iguais: %d de 4' % (onde, volta, fila, quatro, fila / quatro, dois, esc, sum(A[i][2] == B[i][2] for i in A)))
    diz('fim')
