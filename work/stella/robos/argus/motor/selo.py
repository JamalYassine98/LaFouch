"""O SELO: "pode ir", dado por uma conferência inteira ao que vai ao ar, e a mais nada. Mudou uma letra depois: não vale.

    a conferência acabou → ◇ com toda a força, sem defeito, e o envio igual do começo ao fim? → SELO DADO (grava); não: o de antes também sai
    → vai ao GitHub (leva): uma etiqueta no envio, com a impressão digital do que vai ao ar no nome (selo/app/821-3f2a…)
    quem publica no OFICIAL pede o selo antes, os robôs do GitHub e a montagem do Hosting (confere) → ◇ há um selo para isto? não: não vai ao ar
    no TESTE ninguém o pede: o laboratório é para testar

UM SELO PARA CADA COISA, e cada um diz uma só: o app e o site (a tela é a aprovada) · o código da Stella (está no lugar, e é igual ao circuito: setor_codigo/porta) · a nuvem (recusa o proibido:
setor_nuvem/seguranca). O do código, quem o pede é o PC (central/atualiza); o da nuvem, o robô que a publica. Quem dá é a regra (grava), seja quem for que fez o trabalho.

A impressão digital é do que há DENTRO, e não do número do envio: o mesmo app, noutro ramo, no pacote que passou pelo Teste ou numa versão de antes, tem o mesmo selo.

    python3 work/stella/robos/argus/motor/selo.py app [a pasta que vai ao ar; sem dizer: www]      ·      … selo.py site      ·      … selo.py nuvem

São as caixas SELO DADO e SEM SELO (argus) e O ENVIO PEDIR O SELO (porta) do circuito. Usa só a casa e o git: o robô do GitHub o abre sem o resto da Stella."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import hashlib, json, os, re, subprocess, time

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'selos')             # o último que esta máquina deu, de cada setor
CAT = os.environ.get('ARGUS_CATALOGO') or os.path.join(os.path.dirname(casa.raiz()), 'catalogo')   # o site mora ao lado do projeto (ou onde o PC disser)
REPO = {'app': (casa.raiz(), ['src', 'www', 'build.js']), 'site': (CAT, []), 'codigo': (casa.raiz(), ['work/stella']), 'nuvem': (casa.raiz(), ['functions', 'firestore.rules', 'firebase.json'])}                       # o repositório de cada setor, e o que não pode estar mexido fora do envio
CATALOGO = 'https://github.com/JamalYassine98/catalogo.git'                                        # o site no GitHub: o selo dele fica lá


def _git(setor, *a, entra=None): return subprocess.run(['git', '-C', REPO[setor][0], *a], input=entra, capture_output=True, text=True, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'})   # (sem o login desta máquina, ele diz que não deu: nunca fica à espera de uma senha)
def commit(setor='app'): return _git(setor, 'rev-parse', '--verify', '-q', 'HEAD').stdout.strip()
def sujo(setor='app'): return bool(_git(setor, 'status', '--porcelain', '--', *REPO[setor][1]).stdout.strip())
def _deste(setor): return os.path.join(D, setor + '.json')
def _versao(arq): return int(json.load(open(arq, encoding='utf-8'))['v'])


O_QUE = {'app': 'este app', 'site': 'este site', 'codigo': 'este código da Stella', 'nuvem': 'esta nuvem'}


# ── A IMPRESSÃO DIGITAL do que vai ao ar ─────────────────────────────────────────────────────────

def impressao(setor='app', pasta=None):
    """do app: o número da versão, e cada arquivo do www com o que há nele. Não contam o pacote www-N.zip, que é o próprio www, nem a loja de dentro, que é a cópia do site e tem o
    selo dela. Do site: o número da versão, que muda a cada envio do catalogo. Do código e da nuvem: o que o git guarda de cada arquivo, num envio (pasta = qual; sem dizer: o de agora)"""
    if setor in ('codigo', 'nuvem'):
        r = _git(setor, 'ls-tree', '-r', '--full-tree', pasta or 'HEAD', '--', *REPO[setor][1]); L = r.stdout.splitlines()
        if setor == 'codigo': sys.path.append(casa.robo('argus', 'setor_codigo')); import conferidora; dela = set(conferidora.do_codigo([l.split('\t')[1] for l in L])); L = [l for l in L if l.split('\t')[1] in dela]   # a lista é a da conferidora: o selo só cobre o que ela guarda
        if r.returncode or not L: raise ValueError('o git não mostrou os arquivos de %s' % (pasta or 'agora'))
        return hashlib.sha256('\n'.join(sorted(L)).encode()).hexdigest()[:20]
    pasta = pasta or (os.path.join(REPO['app'][0], 'www') if setor == 'app' else REPO['site'][0]); versao = _versao(os.path.join(pasta, 'version.json'))
    if setor == 'site': return str(versao)
    h = hashlib.sha256()
    for f in sorted(os.path.relpath(os.path.join(d, x), pasta).replace(os.sep, '/') for d, _, xs in os.walk(pasta) for x in xs):
        if f.startswith('loja/') or re.fullmatch(r'www-\d+\.zip', f): continue
        with open(os.path.join(pasta, f), 'rb') as a: h.update(('%s\0%s\n' % (f, hashlib.sha256(a.read()).hexdigest())).encode())
    return '%d-%s' % (versao, h.hexdigest()[:20])


def etiqueta(setor, qual): return 'selo/%s/%s' % (setor, qual)


def _onde(setor, nome, github='origin'):
    """a etiqueta está no GitHub? → o envio em que ela foi posta, ou ''. Não deu para perguntar: OSError, com o motivo"""
    r = _git(setor, 'ls-remote', github, 'refs/tags/' + nome, 'refs/tags/%s^{}' % nome)
    if r.returncode: raise OSError('o GitHub não respondeu (%s)' % ' '.join(r.stderr.split())[-200:])
    return r.stdout.strip().split('\n')[-1].split('\t')[0]                # (a última linha é o envio; a de antes, a própria etiqueta)


# ── SELO DADO, OU SEM SELO ──────────────────────────────────────────────────────────────────

def grava(setor, resultado):
    """SELO DADO → {setor, impressao, commit, data, tipo, telas, resumo}; ou SEM SELO (None), e aí o de antes também sai. Só o dá uma conferência inteira: com toda a força, sem
    defeito, com o Argus enxergando, e com todas as telas aprovadas batendo com este código"""
    os.makedirs(D, exist_ok=True); f = _deste(setor); c = commit(setor)
    passou = resultado.get('completa') is True and not resultado['falhas'] and resultado['autoprova_ok'] and (setor != 'app' or resultado.get('por_bater') == [])
    porque = '' if not passou else 'o trabalho ainda não é um envio (commit)' if not c else 'o envio mudou no meio da conferência' if resultado.get('commit') != c else 'há mudança fora do envio' if sujo(setor) else ''
    if porque: print('o selo não saiu: %s. Confira de novo' % porque)
    if not passou or porque:
        if os.path.exists(f): os.remove(f)
        return None
    s = {'setor': setor, 'impressao': impressao(setor), 'commit': c, 'data': time.strftime('%Y-%m-%d %H:%M'), 'resumo': resultado.get('resumo', ''),
         'tipo': 'inteligente' if resultado.get('inteligente') else 'completo', 'telas': resultado.get('telas', [])}
    with open(f, 'w', encoding='utf-8') as a: json.dump(s, a, ensure_ascii=False, indent=1)
    return s


def leva(setor):
    """O SELO VAI AO GITHUB, onde quem publica o procura: uma etiqueta no envio conferido, com a data e o resumo. Quem chama é a porta, no fim (anota) → (chegou?, o que dizer)"""
    s = json.load(open(_deste(setor), encoding='utf-8')); nome = etiqueta(setor, s['impressao']); r = REPO[setor][0]
    nova = _git(setor, 'mktag', entra='object %s\ntype commit\ntag %s\ntagger Argus <argus@lafouch> %d +0000\n\nSELO DADO · %s · %s · %s\n' % (s['commit'], nome, time.time(), s['tipo'], s['data'], s['resumo']))
    foi = _git(setor, 'push', '-q', 'origin', '%s:refs/tags/%s' % (nova.stdout.strip(), nome)) if not nova.returncode else nova
    try: la, motivo = _onde(setor, nome), ' '.join(foi.stderr.split())[-200:]
    except OSError as e: la, motivo = '', str(e)
    if la == s['commit'] or la and setor == 'app': return True, 'o selo está no GitHub (%s)' % nome
    if la: return False, 'já há um selo para o site %s, noutro envio: suba o número da versão (version.json) e confira de novo' % s['impressao']
    return False, 'O SELO NÃO CHEGOU AO GITHUB, e sem ele o oficial não recebe (%s). À mão: git -C %s push origin %s:refs/tags/%s' % (motivo, r, s['commit'], nome)


# ── O ENVIO PEDE O SELO ───────────────────────────────────────────────────────────────────

def confere(setor='app', pasta=None):
    """◇ HÁ UM SELO PARA O QUE VAI AO AR? → (pode ir?, por quê). O app leva a loja dentro (www/loja, a cópia do site): cada um pede o selo da conferência dele. Não deu para
    perguntar: não vai"""
    try:
        nome = etiqueta(setor, impressao(setor, pasta)); la = _onde(setor, nome)
        if not la: return False, 'SEM SELO, não vai ao ar: nenhuma conferência inteira do Argus passou com %s (%s)' % (O_QUE[setor], nome)
        if setor == 'site' and (la != commit('site') or sujo('site')): return False, 'SEM SELO, não vai ao ar: o catalogo mudou depois do selo (%s)' % nome
        loja = os.path.join(pasta or os.path.join(REPO['app'][0], 'www'), 'loja', 'manifest.json') if setor == 'app' else ''
        if loja and os.path.exists(loja):
            dela = etiqueta('site', _versao(loja))
            if not _onde('app', dela, CATALOGO): return False, 'SEM SELO, não vai ao ar: a loja que vai dentro do app (www/loja) é de um site que o Argus não selou (%s)' % dela
    except (OSError, ValueError, KeyError) as e: return False, 'não deu para conferir o selo, e na dúvida não vai ao ar: %s' % e
    return True, 'selo do Argus: pode ir (%s)' % nome


if __name__ == '__main__':
    vai, diz = confere(*(sys.argv[1:3] or ['app'])); print(('' if vai or not os.environ.get('GITHUB_ACTIONS') else '::error::') + diz); sys.exit(0 if vai else 1)      # (::error:: = o motivo na primeira página do robô)
