# PROVA · (d) O ROTEADOR QUE APRENDE + A AUDITORIA POR AMOSTRA (08/12): o par concordou → vale; a amostra vai ao Claude e anota o placar;
# o tipo em que o par erra junto passa a subir sempre (com créditos); sem créditos, vale o par. Tudo de mentira.
import os, sys, time, tempfile, json
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/cerebro'); import cotas, escada, guarda
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
class NuvemMentira:
    def __init__(s): s.d = {}
    def le(s, col, doc): return s.d.get((col, doc), guarda.NAO_EXISTE)
    def grava(s, col, doc, linhas): s.d[(col, doc)] = list(linhas); return True
guarda.NUVEM = NuvemMentira(); escada._ARQ_ROT = tempfile.mkdtemp(); guarda._VISTO.clear()
_T2 = tempfile.mkdtemp(); escada._saude_arq = lambda: os.path.join(_T2, 'saude.jsonl')   # a saúde dos degraus numa pasta de mentira
C = cotas.CadernoMemoria(); cotas.usar(C); cotas.poe_plano('max', 1, 10)
CH = []; PAR = {'resposta': 'Faltam 8 telas, senhor.', 'certeza': 0.9, 'tipo': 'conta'}; CL = {'resposta': 'Faltam 9 telas, senhor.', 'certeza': 0.95, 'tipo': 'conta'}
def falso(d, texto, imagens, prazo=None, _de_novo=False, **k):
    CH.append(d['nome'])
    if d['tipo'] == 'anthropic': return json.dumps(CL), (100, 10)
    return json.dumps(PAR), None
escada._pergunta_degrau = falso
os.environ['GROQ_API_KEY'] = os.environ['ANTHROPIC_API_KEY'] = 'mentira'
num = lambda a, b: a.get('resposta', '').split()[1] == b.get('resposta', '').split()[1]
escada.SORTE = lambda: 0.99   # fora da amostra
r = escada.soma('x', compara=num)
caso('o par concordou (e o tipo ainda sem placar): vale, sem o Claude', r['degrau'] == 'Groq+PC' and 'Haiku' not in CH, (r['caminho'], CH))
escada.SORTE = lambda: 0.0; CH.clear()
r = escada.soma('x', compara=num); time.sleep(0.3)
caso('na AMOSTRA: o dono recebe a do par na hora e o Claude confere em segundo plano', r['degrau'] == 'Groq+PC' and 'Haiku' in CH, CH)
p = escada.placar('conta')
caso('o placar anota: o par errou junto (8 × 9) no tipo "conta"', p and p[0] == 1 and p[1] == 0.0, p)
for _ in range(10): escada._audita('x', PAR, '', None, None, num, ('Haiku',))
caso('10+ conferências com o par errando junto: o tipo "conta" fica ARRISCADO', escada.arriscado('conta') and not escada.arriscado('pessoas'))
escada.SORTE = lambda: 0.99; CH.clear()
r = escada.soma('x', compara=num)
caso('agora o tipo arriscado SOBE: o Claude confere mesmo com o par concordando', r['degrau'] == 'Haiku' and r['resposta']['resposta'].startswith('Faltam 9') and any('arriscado' in c for c in r['caminho']), r['caminho'])
cotas.poe_plano('sem', 1, 10); CH.clear()
r = escada.soma('x', compara=num)
caso('sem créditos do mês: vale o par (não fica mudo, não gasta a reserva)', r['degrau'] == 'Groq+PC' and 'Haiku' not in CH, r['caminho'])
print('\n'.join(casos)); print('prova_roteador: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
