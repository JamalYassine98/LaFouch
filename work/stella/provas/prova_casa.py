"""PROVA DA CASA DA STELLA (escrita ANTES do código; dono 05/12 08:30–09:15: "se a gente estruturar MUITO bem é impossível
que saia errado" · "copiar exatamente como está; é só o caminho" · pastas vazias apagadas).
A casa (work/stella/casa.py) é a agenda de endereços: o único lugar que sabe onde mora cada coisa, no projeto e no PC.
O que é CERTO:
  1. A casa responde todos os endereços (raiz, stella, central, memória, provas, ferramentas, robôs e a voz/gesto de cada um,
     esbocos, kit, obsoletos; e no PC: D:\\Stella com central, aprendizado da voz e as vozes/gestos de cada robô).
  2. Todo endereço do projeto que a casa dá EXISTE de verdade.
  3. A casa acha a raiz SUBINDO até encontrar work/stella/casa.py — nunca contando pastas (mudar de lugar não a quebra).
  4. Nenhum arquivo de código fora da casa tem caminho por extenso do lugar velho (work/argus/…) nem conta pastas até a raiz.
  5. SÓ O CAMINHO MUDOU: cada arquivo que mudou de lugar tem as mesmas linhas do original, menos as linhas de caminho.
  6. Nenhum arquivo se perdeu: a contagem de arquivos de antes é a mesma de depois (o que saiu de um lugar chegou no outro).
  7. Não sobra pasta vazia em work/ (as que esvaziaram foram apagadas).
  8. As provas do Argus que passavam ANTES passam DEPOIS, no lugar novo (a lista de antes fica em work/stella/casa_antes.json).
O que NUNCA pode acontecer:
  9. Apagar pasta que tinha arquivo.
 10. Mexer no histórico (docs/MEMORIA-PROJETO.md, docs/FALTA-APROVAR-15-11.md) nem em work/obsoletos e nas pastas sNNN.
Uso: python3 prova_casa.py → "PROVA OK n/n" ou a lista do que falhou."""
import os, re, sys, json, glob, subprocess
sys.dont_write_bytecode = True
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = casa.raiz()
casos, falhas = 0, []
def caso(nome, ok):
    global casos; casos += 1
    if not ok: falhas.append(nome)
def git(*a): return subprocess.run(['git', '-C', RAIZ] + list(a), capture_output=True, text=True).stdout

ANTES = json.load(open(casa.stella('casa_antes.json'), encoding='utf-8')) if os.path.exists(casa.stella('casa_antes.json')) else None
FORA = re.compile(r'^(docs/MEMORIA-PROJETO\.md|docs/FALTA-APROVAR-15-11\.md|work/obsoletos/|work/s\d)')
CODIGO = re.compile(r'\.(py|pyw|js|mjs|sh|yml|yaml|bat|ps1)$')

# 1–3 · a casa
try:
    C = casa
except Exception as e:
    C = None; caso('existe work/stella/casa.py (%s)' % type(e).__name__, False)
if C:
    nomes = ('raiz', 'stella', 'central', 'memoria', 'provas', 'esbocos', 'kit', 'obsoletos')
    caso('1 responde os endereços do projeto', all(callable(getattr(C, n, None)) for n in nomes))
    caso('1 responde ferramentas e robôs', all(callable(getattr(C, n, None)) for n in ('ferramenta', 'robo', 'robo_voz', 'robo_gesto', 'robos')))
    caso('1 responde os endereços do PC', all(callable(getattr(C, n, None)) for n in ('pc_raiz', 'pc_central', 'pc_aprendizado_voz', 'pc_robo')))
    try:
        ends = [getattr(C, n)() for n in nomes] + [C.ferramenta('voz'), C.ferramenta('gesto')] + [C.robo(r) for r in C.robos()]
        caso('2 todo endereço existe', all(os.path.isdir(x) for x in ends) and os.path.samefile(C.raiz(), RAIZ))
        caso('2 os seis robôs', sorted(C.robos()) == sorted(['argus', 'semp', 'titan', 'elia', 'lulinet', 'laulinet']))
    except Exception as e: caso('2 endereços (%s: %s)' % (type(e).__name__, e), False)
    src = open(C.__file__, encoding='utf-8').read()
    caso('3 a casa acha a raiz subindo, sem contar pastas', 'dirname(os.path.dirname' not in src and 'parents[' not in src)

# 4 · nenhum fio velho no código
vivos = [f for f in git('ls-files').split('\n') if f and not FORA.match(f)]
velho = [f for f in vivos if CODIGO.search(f) and f != 'work/stella/provas/prova_casa.py' and os.path.exists(os.path.join(RAIZ, f))
         and any(re.search(r"work/argus(?![\w-])|['\"]work['\"]\s*,\s*['\"]argus['\"]", l) and '[endereço de antes da casa]' not in l   # o histórico declarado na linha vale
                 for l in open(os.path.join(RAIZ, f), encoding='utf-8', errors='replace').read().split('\n'))]
caso('4 nenhum caminho velho work/argus no código (%d)' % len(velho), not velho)
# 4b · o PC (dono 05/12 13:29): nenhum D:\Argus escrito à mão — o endereço do PC vem só da casa (pc_*); e a casa funciona sozinha,
#      fora do projeto (o escudinho instalado no Windows a leva junto)
PC_VELHO = re.compile(r"D:(\\\\|\\|/)+Argus(?![\w-])|/mnt/d/Argus(?![\w-])", re.I)
pcv = [f for f in vivos if f.startswith(('work/', 'tools/')) and f.endswith(('.py', '.pyw', '.bat', '.sh')) and f != 'work/stella/provas/prova_casa.py'
       and os.path.exists(os.path.join(RAIZ, f))
       and any(PC_VELHO.search(l) and '[endereço de antes da casa]' not in l for l in open(os.path.join(RAIZ, f), encoding='utf-8', errors='replace').read().split('\n'))]
caso('4 nenhum D:\\Argus escrito à mão no código (%d%s)' % (len(pcv), (': ' + ', '.join(pcv[:3])) if pcv else ''), not pcv)
import tempfile, shutil as _sh, subprocess as _sp
# 4c · nenhum nome usado e nunca definido (caso real de 05/12: a mudança da casa engoliu "BASE = …" num comentário em limpeza.py e
#      a limpeza parou de rodar no PC — "name 'BASE' is not defined"). O pyflakes lê sem rodar; vale para todo o código da Stella.
_cod = [f for f in vivos if f.startswith(('work/stella/', 'work/kit/', 'tools/')) and f.endswith(('.py', '.pyw')) and os.path.exists(os.path.join(RAIZ, f))]
_pf = _sp.run([sys.executable, '-m', 'pyflakes'] + [os.path.join(RAIZ, f) for f in _cod], capture_output=True, text=True)
if 'No module named pyflakes' in _pf.stderr: caso('4 nome nunca definido: falta o pyflakes (pip install pyflakes)', False)
else:
    _und = [l.replace(RAIZ + os.sep, '') for l in _pf.stdout.splitlines() if 'undefined name' in l]
    caso('4 nenhum nome usado sem estar definido (%d%s)' % (len(_und), (': ' + '; '.join(_und[:3])) if _und else ''), not _und)
_t = tempfile.mkdtemp(); _sh.copy(os.path.join(RAIZ, 'work', 'stella', 'casa.py'), _t)
_r = _sp.run([sys.executable, os.path.join(_t, 'casa.py'), 'pc_central'], capture_output=True, text=True, env=dict(os.environ, STELLA_PC='D:\\Stella'))
caso('4 a casa sozinha (fora do projeto) responde o PC', _r.returncode == 0 and _r.stdout.strip().startswith('D:\\Stella') and 'central' in _r.stdout); _sh.rmtree(_t)
conta = [f for f in vivos if f.startswith(('work/', 'tools/')) and f.endswith(('.py', '.pyw')) and not f.endswith('stella/casa.py') and os.path.exists(os.path.join(RAIZ, f))
         and re.search(r'\b(R|R0|_R|RAIZ|ROOT|raiz)\s*=\s*os\.path\.dirname\(os\.path\.dirname\(', open(os.path.join(RAIZ, f), encoding='utf-8', errors='replace').read())]
caso('4 ninguém conta pastas até a raiz (%d)' % len(conta), not conta)
PEDACOS = re.compile(r"""['"]work['"]\s*,\s*['"]stella['"]|abspath\(__file__\)\)+\s*,\s*['"](argus|stella|kit|esbocos|semp|titan|obsoletos|work)['"]""")
pedacos = [f for f in vivos if f.endswith(('.py', '.pyw')) and f not in ('work/stella/casa.py', 'work/stella/provas/prova_casa.py')
           and os.path.exists(os.path.join(RAIZ, f)) and PEDACOS.search(open(os.path.join(RAIZ, f), encoding='utf-8', errors='replace').read())]
caso('4 ninguém monta caminho da casa em pedaços: usa a casa (%d: %s)' % (len(pedacos), ', '.join(pedacos)), not pedacos)

# 5 e 6 · só o caminho mudou; nada se perdeu
if not ANTES:
    caso('5/6/8 existe work/stella/casa_antes.json (o retrato de antes)', False)
else:
    de = ANTES['commit']; ate = ANTES.get('mudanca'); ren = {}   # a mudança tem começo e fim: o trabalho depois dela é livre
    for l in git('diff', '--name-status', '-M30%', de, *([ate] if ate else [])).split('\n'):
        p = l.split('\t')
        if p and p[0].startswith('R') and len(p) == 3: ren[p[1]] = p[2]
    marca = re.compile(r'casa|raiz|stella|esbocos|robos|central|plantao|ferramenta|work/|os\.path|Path\(|sys\.path|import|D:\\\\|/mnt/d/', re.I)
    ruins = []
    for a, b in ren.items():
        if b == 'work/stella/provas/prova_casa.py': continue   # o conferidor não confere a si mesmo (como na regra 4)
        if not CODIGO.search(b) and not b.endswith(('.md', '.json')): continue
        velho_txt = git('show', '%s:%s' % (de, a)).split('\n'); novo_txt = (git('show', '%s:%s' % (ate, b)) if ate else open(os.path.join(RAIZ, b), encoding='utf-8', errors='replace').read()).split('\n')
        import difflib
        for d in difflib.unified_diff(velho_txt, novo_txt, lineterm='', n=0):
            if d[:1] in '+-' and not d.startswith(('+++', '---')) and d[1:].strip() and not marca.search(d): ruins.append('%s: %s' % (b, d[:80]))
    caso('5 só o caminho mudou (%d linhas de outro tipo)' % len(ruins), not ruins)
    if ruins: print('\n'.join(ruins[:15]))
    caso('6 nenhum arquivo perdido (antes %d, depois %d)' % (ANTES['arquivos'], len(vivos)), len(vivos) >= ANTES['arquivos'])

# 7 · nenhuma pasta vazia em work/
vazias = [d for d, sub, arqs in os.walk(os.path.join(RAIZ, 'work')) if not sub and not arqs and '__pycache__' not in d]
caso('7 nenhuma pasta vazia em work/ (%d)' % len(vazias), not vazias)

# 8 · as provas do Argus que passavam antes passam depois
if ANTES and C:
    pr = C.robo('argus'); quebradas = []
    for nome in ANTES.get('provas_ok', []):
        p = os.path.join(pr, 'provas', nome)
        r = subprocess.run([sys.executable, p], capture_output=True, text=True, timeout=900, cwd=RAIZ) if os.path.exists(p) else None
        if not r or r.returncode != 0: quebradas.append(nome)
    caso('8 provas do Argus de antes passam depois (%d quebradas: %s)' % (len(quebradas), ', '.join(quebradas)), not quebradas)

# 9 · o que é de ANTES da casa continua montando: a cópia de um commit velho leva o Argus no endereço que AQUELE commit tem
#     (05/12 12:2x: o esboço montado sobre a v653 não montava — o build.js dela procura work/argus/motor/js)
if ANTES:
    sys.path.insert(0, C.robo('argus', 'motor')); import esboco as ESB
    caso('9 commit de antes da casa: a cópia leva o Argus no endereço velho', ESB.js_do_argus('97d0906daf1f92f8c479fc00e7ab6d0f16ad646e') == ['work/argus/motor/js'])
    caso('9 commit de depois da casa: no endereço novo', ESB.js_do_argus(ANTES.get('mudanca') or 'HEAD')[:1] == ['work/stella/robos/argus/motor/js'])
    caso('9b a cópia leva a casa quando o commit a tem (o build.js do teste pergunta a ela)', 'work/stella/casa.py' in ESB.js_do_argus('HEAD') and 'work/stella/casa.py' not in ESB.js_do_argus('97d0906daf1f92f8c479fc00e7ab6d0f16ad646e'))

# 10 · o histórico não foi tocado: na memória e na lista viva só se ACRESCENTA (nenhuma linha removida); obsoletos intactos
if ANTES:
    rem = sum(int(l.split('\t')[1] or 0) for l in git('diff', '--numstat', ANTES['commit'], 'HEAD', '--', 'docs/MEMORIA-PROJETO.md', 'docs/FALTA-APROVAR-15-11.md').split('\n') if l)
    obs = git('diff', '--name-only', ANTES['commit'], 'HEAD', '--', 'work/obsoletos').strip()
    caso('10 histórico só cresce e obsoletos intactos', rem == 0 and not obs)
print('PROVA OK %d/%d' % (casos, casos) if not falhas else 'FALHOU %d de %d:\n - ' % (len(falhas), casos) + '\n - '.join(falhas))
sys.exit(1 if falhas else 0)
