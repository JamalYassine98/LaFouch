# A MEMÓRIA DA STELLA VOLTA AO PONTO DAS 09:37 DE 30/12/2026 (dono 30/12 12:13: "restaurar TUDO, até as 9:37, e isso inclui eliminar até esse ponto as memórias
# da Stella" · "rollback completo até as 9:37"). Uso, NO PC (onde o cérebro mora):  python3 work/esbocos/volta-0937/volta_memoria.py        → só MOSTRA o que faria
#                                                                                python3 work/esbocos/volta-0937/volta_memoria.py faz    → copia tudo e FAZ
# Pelo caminho dela: a memória mora na nuvem e muda "pela vez" (guarda.muda); o caderno e o registro da arrumação são arquivos da caixa do PC.
# Antes de mexer, CÓPIA INTEIRA de cada arquivo em central/backup-2026-12-30-antes-da-volta-0937/. Nada de fala nem de ficha é escrito aqui: só horas e nomes.
import sys, os, json, shutil, pathlib, collections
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
import guarda, aprende, conversa, estudo
FAZ = sys.argv[1:2] == ['faz']
LOCAL, UTC = '2026-12-30T09:40', '2026-12-30T12:40'   # depois da conversa das 09:37 (e da arrumação dela, 09:37:59) · as conversas guardam a hora em UTC (…Z); o resto, na hora daqui
CX = casa.pc_central(); COPIA = os.path.join(CX, 'backup-2026-12-30-antes-da-volta-0937')
NASCERAM = ('upgrades massivos para a stella', 'insistência da stella na lafouch fechada', 'surpresa que o senhor preparava para a stella', 'tranquilidade do dono', 'perguntas do dono')   # fichas que só existem por causa das conversas de depois
R = collections.OrderedDict()
def linhas(arq): return [json.loads(l) for l in open(arq, encoding='utf-8') if l.strip()] if os.path.isfile(arq) else []
def escreve(arq, L):
    t = arq + '.volta'; open(t, 'w', encoding='utf-8', newline='\n').writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in L); os.replace(t, arq)
depois = lambda x: str(x.get('em') or '')[:16] >= LOCAL

# 0 · a cópia inteira, antes de tudo
ARQS = [conversa._arq('stella'), aprende.pasta('assuntos.jsonl'), aprende.pasta('licoes.jsonl'), aprende.pasta('estudo.jsonl'), aprende.pasta('placar.jsonl'), os.path.join(CX, 'caderno.jsonl'), os.path.join(CX, 'o-que-vale.jsonl')]
if FAZ:
    os.makedirs(COPIA, exist_ok=True)
    for a in ARQS:
        if os.path.isfile(a) and not os.path.isfile(os.path.join(COPIA, os.path.basename(a))): shutil.copy2(a, os.path.join(COPIA, os.path.basename(a)))
    R['cópia'] = '%s (%d arquivos)' % (COPIA, len(os.listdir(COPIA)))

# 1 · o registro da arrumação diz como era cada ficha ANTES (lido antes de ser cortado)
V = linhas(os.path.join(CX, 'o-que-vale.jsonl'))
antes_de = {}   # a ficha → as linhas que ela tinha na última arrumação de ANTES do corte
for v in V:
    if not depois(v): antes_de[str(v.get('ficha')).strip().lower()] = [str(l) for l in v.get('linhas') or []]

# 2 · as conversas dela
def conversas(L):
    N = [x for x in L if str(x.get('em') or '')[:16] < UTC]; R['conversas (stella)'] = '%d → %d (saem %d falas)' % (len(L), len(N), len(L) - len(N)); return N if len(N) != len(L) else None
L = guarda.le('stellaMemoria', 'stella', conversa._arq('stella'))
if FAZ: guarda.muda('stellaMemoria', 'stella', conversa._arq('stella'), conversas)
else: conversas(list(L))

# 3 · as lições aprendidas depois (a colheita das 10:14) e a ficha delas
LI = aprende._le('licoes.jsonl'); novas = [x for x in LI if depois(x)]; assuntos_novos = {str(x.get('assunto')) for x in novas}
so_de_depois = {a for a in assuntos_novos if not any(str(x.get('assunto')) == a and not depois(x) for x in LI)}   # o assunto que não tinha lição nenhuma antes: a ficha dele nasceu depois
def licoes(L):
    N = [x for x in L if not depois(x)]; R['lições'] = '%d → %d (saem %d, de %d assunto(s); nascidos depois: %d)' % (len(L), len(N), len(L) - len(N), len(assuntos_novos), len(so_de_depois)); return N if len(N) != len(L) else None
if FAZ: aprende._muda('licoes.jsonl', licoes)
else: licoes(list(LI))

# 4 · as fichas
def fichas(L):
    N, saem, voltam, ficam = [], [], [], []
    for x in L:
        a = str(x.get('assunto')).strip(); k = a.lower()
        if not depois(x): N.append(x); continue
        if x.get('de') == 'viveu' and k in NASCERAM: saem.append(a); continue
        if x.get('de') != 'viveu' and a in so_de_depois: saem.append(a); continue
        if x.get('de') == 'viveu' and k == 'o dono':
            C = list(x.get('contou') or []); i = next((n for n, c in enumerate(C) if 'upgrades massivos' in str(c)), None)
            if i is None: ficam.append(a + ' (não achei a linha dos upgrades: NÃO mexi)'); N.append(x); continue
            N.append(dict(x, contou=C[:i])); voltam.append('%s: %d → %d linhas' % (a, len(C), i)); continue
        if x.get('de') == 'viveu' and k in antes_de:
            N.append(dict(x, contou=antes_de[k])); voltam.append('%s: %d → %d linhas' % (a, len(x.get('contou') or []), len(antes_de[k]))); continue
        ficam.append(a + ' (mexida depois, e não sei como era: NÃO mexi)'); N.append(x)
    R['fichas'] = '%d → %d · saem: %s · voltam ao que eram: %s · ficam como estão: %s' % (len(L), len(N), saem or 'nenhuma', voltam or 'nenhuma', ficam or 'nenhuma'); return N
if FAZ: aprende._muda('assuntos.jsonl', fichas)
else: fichas(list(aprende._le('assuntos.jsonl')))

# 5 · a fila do estudo: as aulas da folha que a limpeza das 10:19 recusou voltam a esperar (a cópia de antes está ao lado)
B = os.path.join(aprende.pasta(), 'backup-estudo-2026-12-30-101906.jsonl'); era = {x.get('id'): x for x in linhas(B)}
def fila(F):
    n = 0
    for x in F:
        v = era.get(x.get('id'))
        if v and v.get('estado') == 'folha' and x.get('estado') == 'recusada': x['estado'] = 'folha'; x.pop('onde_parou', None); [x.__setitem__(k, v[k]) for k in ('onde_parou',) if k in v]; n += 1
    R['fila do estudo'] = '%d aulas da folha voltam a esperar (a cópia das 10:19 tinha %d linhas)' % (n, len(era)); return F if n else None
if era:
    if FAZ: estudo.muda(fila)
    else: fila([dict(x) for x in estudo.le()])
else: R['fila do estudo'] = 'não achei a cópia das 10:19: NÃO mexi'

# 6 · o caderno dela e o registro da arrumação (arquivos da caixa do PC)
for nome in ('caderno.jsonl', 'o-que-vale.jsonl'):
    a = os.path.join(CX, nome); L = linhas(a); N = [x for x in L if not depois(x)]; R[nome] = '%d → %d (saem %d)' % (len(L), len(N), len(L) - len(N))
    if FAZ and len(N) != len(L): escreve(a, N)

print(('FEITO' if FAZ else 'SÓ MOSTRANDO (nada foi mudado)') + ' — a memória da Stella no ponto das 09:37 de 30/12')
for k, v in R.items(): print('- %s: %s' % (k, v))
