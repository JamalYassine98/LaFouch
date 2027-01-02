"""A NUVEM RECUSA O PROIBIDO: as regras e as funções dela, provadas sem tocar na de verdade.

    aqui:       os testes das funções (functions/teste-*.js), com o Node daqui; o que pede um pacote que não há aqui fica para o GitHub
    no GitHub:  o robô argus-nuvem.yml, no emulador do Firebase: as regras da loja × o retrato da nuvem, com os estragos de propósito · o que é só do Teste (a sala, a presença,
                o livro das cotas, o gravador) · a casa da Stella · o login, perguntado de fora · e os testes das funções outra vez, com os pacotes
    → TUDO o que elas acham chega ao selo (resumo). Cada prova deixa o que viu num arquivo, no mesmo molde (PROVAS); a que não voltar é "não conferida", e trava como um defeito

A NUVEM MORA NO MAIN: quando o envio que se confere é do laboratório, que só tem o app, o que se prova é a do main (github.traz_o_main); a que ficou naquele ramo ninguém publica.

    python3 seguranca.py            aqui + GitHub, e dá o selo da nuvem (motor/selo): sem ele, a da loja não se publica
    python3 seguranca.py --aqui     só os testes das funções, aqui

É a caixa A NUVEM RECUSA O PROIBIDO da página "O CONFERIDOR DO APP, POR DENTRO" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, subprocess
import github

FUNCOES = os.path.join(casa.raiz(), 'functions')
# o arquivo que cada prova do emulador deixa → o que ela prova. O molde: {"casos": [[onde, quem, o quê, devia poder?, saiu como devia?, o que veio]], "estragos": [[qual, foi visto?, como]]}
PROVAS = {'regras.json': 'as regras da loja', 'teste_vivo.json': 'o que é só do Teste', 'casa_vivo.json': 'a casa da Stella', 'login.json': 'o login'}


def funcoes_aqui():
    """os testes das funções, com o Node daqui → [(teste, ok | FALHA | não conferido: falta um pacote aqui, e o GitHub confere, detalhe)]; do laboratório, nenhum"""
    out = []
    for f in sorted(glob.glob(os.path.join(FUNCOES, 'teste-*.js'))) if github.traz_o_main() else ():
        n = os.path.basename(f)
        try: r = subprocess.run(['node', n], cwd=FUNCOES, capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired: out.append((n, 'FALHA', 'passou de 2 min')); continue
        t = r.stdout + r.stderr
        if 'Cannot find module' in t: out.append((n, 'não conferido', 'falta o pacote %s aqui — o GitHub confere' % (t.split("Cannot find module '")[1].split("'")[0]))); continue
        fal = [l.strip() for l in t.splitlines() if 'FALHA' in l]; out.append((n, 'FALHA' if r.returncode or fal else 'ok', '; '.join(fal)[:200]))
    return out


def no_github(destino='/tmp/argus_nuvem'):
    """o robô roda com a nuvem deste envio, ou com a do main → {run, concl: como ele terminou, provas: {o arquivo: o que ela viu, ou None: não voltou}, funcoes: [(teste, código)]}"""
    rid = github.dispara('argus-nuvem.yml', github.sobe_versao()[0] if github.traz_o_main() else 'main'); gh = {'run': rid, 'concl': github.espera(rid, 30), 'provas': dict.fromkeys(PROVAS), 'funcoes': []}
    for p in glob.glob(os.path.join(destino, '**', '*.*'), recursive=True) if github.baixa(rid, 'argus-nuvem', destino) else ():
        n = os.path.basename(p)
        if n in PROVAS: gh['provas'][n] = _le(p)
        elif n == 'funcoes.txt': gh['funcoes'] = [tuple(l.split()) for l in open(p, encoding='utf-8') if l.strip()]
    return gh


def _le(p):
    """o que a prova deixou; pela metade, ou sem caso nenhum, é como se não tivesse voltado"""
    try: v = json.load(open(p, encoding='utf-8')); return v if v.get('casos') else None
    except ValueError: return None


def resumo(aqui, gh=None):
    """O QUE CHEGA AO SELO → (os defeitos, os avisos). gh = o que voltou do GitHub; None = a rápida, que só olha aqui. Fecha por padrão: o que não voltou conta como defeito"""
    diz = lambda estado: ['funções · %s · %s' % (n, d) for n, e, d in aqui if e == estado]
    if gh is None: return diz('FALHA'), diz('não conferido')
    F, gf = [], dict(gh['funcoes'])
    for arq, o_que in PROVAS.items():
        v = gh['provas'][arq]
        if v is None: F.append('%s: não conferido — a prova não voltou do GitHub (robô %s: %s)' % (o_que, gh['run'], gh['concl'])); continue
        F += ['%s: %s · %s · %s — devia %s%s' % (o_que, x[0], x[1], x[2], 'PODER' if x[3] else 'ser RECUSADO', ' · ' + x[5] if x[5] else '') for x in v['casos'] if not x[4]]
        F += ['%s: o conferidor ficou cego para o estrago "%s" · %s' % (o_que, n, d) for n, viu, d in v.get('estragos', ()) if not viu]
    if not gf: F.append('funções: não conferido — os testes não voltaram do GitHub (robô %s: %s)' % (gh['run'], gh['concl']))
    for n, c in gf.items():                                     # o GitHub tem os pacotes: lá a palavra é final
        if c != '0': F.append('funções · %s · falhou no GitHub' % n)
    for n, e, d in aqui if gf else ():
        if n not in gf: F.append('funções · %s · não rodou no GitHub' % n)
        elif e == 'FALHA' and gf[n] == '0': F.append('funções · %s · passou no GitHub mas falhou aqui: %s' % (n, d))
    if gh['concl'] != 'success' and not F: F.append('nuvem: o robô %s terminou em "%s", e nenhuma prova diz por quê — não conferido' % (gh['run'], gh['concl']))
    return F, []


if __name__ == '__main__':
    envio = subprocess.run(['git', '-C', casa.raiz(), 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip(); aqui = funcoes_aqui(); gh = None if '--aqui' in sys.argv else no_github(); F, AV = resumo(aqui, gh)
    for n, e, d in aqui: print(e.ljust(14), n, ('· ' + d) if d else '')
    for arq, v in (gh['provas'] if gh else {}).items():
        if v: print('%s: %d/%d como devia%s' % (PROVAS[arq], sum(1 for x in v['casos'] if x[4]), len(v['casos']), ' · estragos vistos %d/%d' % (sum(1 for x in v['estragos'] if x[1]), len(v['estragos'])) if v.get('estragos') else ''))
    for l in F: print('FALHA ', l)
    for l in AV: print('aviso ', l)
    if gh:
        import selo
        s = selo.grava('nuvem', {'completa': True, 'falhas': len(F), 'autoprova_ok': all(x[1] for v in gh['provas'].values() if v for x in v.get('estragos', ())), 'commit': envio, 'resumo': 'as regras e as funções, no emulador'})
        print('SELO DADO · ' + selo.leva('nuvem')[1] if s else 'SEM SELO')
    sys.exit(1 if F else 0)
