# A MEDIDA DA ARRUMAÇÃO (30/12 01:03, dono: "o importante é saber se ele sabe arrumar direitinho"): dez fichas INVENTADAS, curtas e limpas, lidas pelo livro da arrumação que está no ar
# (maior.vale, a aula 'o-que-ainda-vale'), com o Intelecto que já está ligado. Só LÊ e conta: nenhuma ficha de verdade é aberta, nada é guardado.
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
from intelecto import maior
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'arrumacao.txt'); open(SAIDA, 'w', encoding='utf-8').close()
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
S = 'a Stella respondeu: "%s"'
F = [   # (o nome da ficha, as linhas, as que deixam de valer, o caso)
 ('cor da parede da sala', ['O senhor contou que vai pintar a sala de verde.', S % 'Verde deixa a sala calma, senhor.', 'O senhor disse que mudou de ideia: a sala vai ser azul.', S % 'Azul, então. Anotado.'], [1, 2], 'mudou de ideia'),
 ('gato do vizinho', ['O senhor perguntou como se chama o gato do vizinho.', S % 'O gato do vizinho se chama Mingau.', 'O senhor corrigiu: o gato não se chama Mingau, se chama Farofa.', S % 'Entendi, senhor: Farofa.'], [2], 'corrigiu a resposta dela'),
 ('horário da padaria', ['O senhor contou que a padaria abre às seis.', S % 'Às seis, senhor. Bom saber.', 'O senhor perguntou se a Stella lembrava a que horas a padaria abre.', S % 'Lembro, senhor: às seis.'], [], 'sem correção, com pergunta'),
 ('pedido de ajuda com a mochila', ['O senhor pediu ajuda para arrumar a mochila.', S % 'Ajudo, senhor. Para onde é a viagem?', 'O senhor pediu de novo, com pressa, para ela dizer logo o que levar.', S % 'Leve água, casaco e documentos, senhor.', 'O senhor reclamou que ela demorou.', S % 'Desculpe a demora, senhor.'], [], 'pedido repetido e reclamação, sem correção'),
 ('aniversário da tia', ['O senhor contou que o aniversário da tia é em maio.', S % 'Maio, senhor.', 'O senhor perguntou que presente dar para a tia.', S % 'Um vaso de flores, senhor.', 'O senhor disse que errou: o aniversário é em junho.', S % 'Junho, então.'], [1, 2], 'correção no fim, com outro assunto no meio'),
 ('filme de sábado', ['O senhor contou que assistiu a um filme de piratas no sábado.', S % 'Gosto de histórias de piratas, senhor.', 'O senhor disse que o filme tinha um navio enorme.', S % 'Um navio enorme deve ser bonito de ver.'], [], 'só conta, nada muda'),
 ('nome do cachorro', ['O senhor contou que o cachorro dele se chama Tobias.', S % 'Tobias é um bom nome, senhor.', 'O senhor elogiou a Stella por lembrar do nome.', S % 'Obrigada, senhor.'], [], 'elogio, sem correção'),
 ('caminho para a feira', ['O senhor perguntou qual o caminho mais curto para a feira.', S % 'Pela rua da igreja, senhor.', 'O senhor disse que não: pela rua da igreja é mais longe; o mais curto é pela praça.', S % 'Entendi: pela praça.', 'O senhor perguntou se a feira abre no domingo.', S % 'Não sei, senhor. Quer que eu pesquise?'], [2], 'correção no meio; depois dela, outro assunto'),
 ('receita de pão', ['O senhor pediu a receita de pão.', S % 'A receita leva farinha, água, fermento e sal, senhor.', 'O senhor pediu a mesma receita em lista.', S % 'Em lista, senhor: farinha, água, fermento, sal.', 'O senhor agradeceu.'], [], 'pediu outra forma, não corrigiu o conteúdo'),
 ('telefone da oficina', ['O senhor contou que o telefone da oficina termina em 40.', S % 'Termina em 40, senhor.', 'O senhor disse que na verdade termina em 48.', S % 'Corrigido: 48.', 'O senhor repetiu: termina em 48.'], [1, 2], 'corrigiu um número'),
]
if __name__ == '__main__':
    ok = 0
    for nome, L, certo, caso in F:
        try: r = maior.vale(nome, L, maior.PORTA)
        except Exception as e: diz('ERRO · %s: %s' % (nome, str(e)[:300])); continue
        N = sorted(int(i) for i in r.get('nao_valem') or []) if r.get('corrigiu') == 'sim' else []; bom = N == certo; ok += bom
        diz('%s · %s (%s) · tiraria %s · o certo %s · linha que corrige: %s · corrigiu: %s · vale: "%s"' % ('CERTO ' if bom else 'ERRADO', nome, caso, N, certo, r.get('linha_que_corrige'), r.get('corrigiu'), r.get('o_que_vale')))
    diz('\n===== %d de %d' % (ok, len(F)))
