# PROVA · B4 — OS 10 CONHECIMENTOS (dono 08/12; work/esbocos/cerebro-final). Cada conhecimento é uma página com FONTE em cada linha, e a
# MEMÓRIA (a busca, a mesma porta das ferramentas) acha a página certa para uma pergunta de cada um. As páginas 02 e 08 vêm do código.
import os, sys, re, glob, subprocess
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path[:0] = [os.path.join(R, 'memoria'), os.path.join(R, 'cerebro')]
subprocess.run([sys.executable, os.path.join(R, 'memoria', 'conhecimentos', 'gera.py')], check=True, capture_output=True)
import indice
from fonte import ferramentas
ok_ = tot = 0
def ok(n, c, d=''):
    global ok_, tot
    tot += 1; ok_ += bool(c); print(('ok   ' if c else 'FALHA'), n, ('· %s' % d) if d and not c else '')
P = sorted(glob.glob(os.path.join(R, 'memoria', 'conhecimentos', '*.md')))
ok('são 10 páginas', len(P) == 10, [os.path.basename(p) for p in P])
sem = [(os.path.basename(p), l) for p in P for l in open(p, encoding='utf-8') if l.startswith('- ') and '(fonte:' not in l]
ok('cada linha de cada página diz a FONTE', not sem, sem[:3])
PERG = [('01-jeito', 'como o robô responde quando não sabe a causa e com pessoas gentileza'), ('02-caminhos', 'caminhos como chegar a cada tela a partir da barra de baixo'),
        ('03-botoes', 'o que cada botão faz mesma função mesmo botão'), ('04-telas', 'como cada tela deve ser aprovado mapa retratos tela vazia'),
        ('05-design', 'regras de design alinhamento espaços 8 16 24 margens'), ('06-loja', 'regras da loja mudar preço cupom só com a digital'),
        ('07-quem', 'quem conserta o quê APP SITE NUVEM papéis'), ('08-defeitos', 'defeitos conhecidos aviso não trava consertar nas fases'),
        ('09-vocab', 'vocabulário do dono esboço aprovado implementar publicar parar recarregar a bateria'), ('10-casos', 'casos resolvidos trava das mãos Feito parei')]
indice.monta(forca=True)
for pref, q in PERG:
    A = indice.busca(q, n=4)
    ok('a memória acha "%s" para: %s' % (pref, q[:50]), any(os.path.basename(x['arq']).startswith(pref) for x in A), [x['arq'] for x in A])
ok('a ferramenta "memoria" fala dos 10 conhecimentos (o robô sabe que pode consultar)', 'os 10 conhecimentos' in ferramentas.lista())
ok('o caderno e a ficha comum dos robôs também estão na memória', any('CADERNO' in x['arq'] for x in indice.busca('caderno da Stella onde estamos ordem grande', n=6)) and
   any('COMO-SAO-OS-ROBOS' in x['arq'] for x in indice.busca('a ficha comum o que vale para os seis robôs da Stella', n=6)))
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
