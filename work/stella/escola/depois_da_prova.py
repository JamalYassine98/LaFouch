"""DEPOIS DA PROVA: cada linha da folha vai para o lugar dela.

    ◇ passou? sai da folha (tira), já na memória ou na escola · não passou: fica, com o que ela errou, e o professor a lê de novo (volta), até VOLTAS vezes
    · não deu para provar, ou para guardar: fica como está, e diz por quê (espera)
    a aula que passou vai para a pasta da matéria, no projeto (guarda_a_aula), e o PC a recebe de volta pelo GitHub

Quem põe na memória é entra_na_memoria.da_folha. É a página "GUARDA O QUE PASSOU NA PROVA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, shutil, subprocess, tempfile, time
import materias, folha

VOLTAS = 3                      # reprovada estas vezes, ler de novo não a melhora: a regra, e o que o senhor mandou entrar, esperam por ele; o resto sai


# ── A LINHA DA FOLHA ────────────────────────────────────────────────────────────────────────────

def na_folha(faz):
    """faz = {o id: o que se faz com a linha}, tudo numa gravação só. A que saiu da folha enquanto a prova rodava não é tocada"""
    def muda(F):
        for x in F:
            if x.get('estado') == 'folha' and x.get('id') in faz: faz[x['id']](x); x['quando'] = time.time()
        return F
    folha.muda(muda)


def tira(onde, estado='feito'):
    """a linha sai da folha: entrou ('feito'), ou não entra ('recusada'); ou é o senhor quem decide ('dono'), e o que ela traz fica com ela, para ele ver"""
    def faz(x):
        x['estado'], x['onde_parou'] = estado, onde
        if estado != 'dono': x.pop('novo', None)
    return faz


def volta(onde, errou=None):
    """a linha fica, sem a marca de lida, com o que ela errou: o professor a lê de novo"""
    def faz(x):
        x['onde_parou'] = onde; x['novo'] = dict({k: v for k, v in x['novo'].items() if k != 'lido'}, voltou=x['novo'].get('voltou', 0) + 1, **({'errou': errou} if errou else {}))
        if x['novo']['voltou'] >= VOLTAS: x['estado'] = 'dono' if x['novo'].get('tipo') == 'regra' or x['novo'].get('de') == 'dono' else 'recusada'
    return faz


def espera(onde, **mais):
    """fica como está, lida, para o próximo estudo. mais = o que muda no que ela traz"""
    def faz(x): x['onde_parou'] = onde; x['novo'] = dict(x['novo'], **mais)
    return faz


# ── A AULA VAI PARA A ESCOLA ────────────────────────────────────────────────────────────────────

def _git(onde, *a):
    r = subprocess.run(['git', '-C', onde, *a], capture_output=True, text=True)
    if r.returncode: raise RuntimeError('git %s: %s' % (a[0], (r.stderr or r.stdout).strip()[:200]))
    return r.stdout.strip()


def guarda_a_aula(novo):
    """a aula entra na pasta da matéria, no projeto, pelo único jeito de enviar (tools/envia.py), numa cópia à parte só com o que ele precisa: a pasta do PC não é tocada.
    O número é o seguinte da matéria; a que já está lá com o mesmo nome fica com o dela, e igual não se envia de novo → o nome dela na escola"""
    nova = open(novo['arquivo'], encoding='utf-8').read(); copia = tempfile.mkdtemp(prefix='escola_aula_'); git = lambda *a: _git(copia, *a)
    try:
        git('clone', '-q', '--depth', '20', '--branch', 'main', '--filter=blob:none', '--sparse', _git(casa.raiz(), 'remote', 'get-url', 'origin'), copia)
        rel = os.path.relpath(casa.escola('intelecto', 'base', novo['materia']), casa.raiz()).replace(os.sep, '/')
        git('sparse-checkout', 'set', 'tools', rel); git('config', 'user.name', 'Argus PC'); git('config', 'user.email', 'argus-pc@lafouch')
        pasta = os.path.join(copia, *rel.split('/')); nasce = not os.path.isdir(pasta); os.makedirs(pasta, exist_ok=True)      # a matéria nova nasce com a primeira aula, e com o cartão que veio com ela
        escreve = lambda nome, t: open(os.path.join(pasta, nome), 'w', encoding='utf-8', newline='\n').write(t)
        if nasce: escreve('MATERIA.txt', materias.texto(novo['materia'], novo['arquivo']))
        tem = sorted(x for x in os.listdir(pasta) if x.endswith('.json')); ja = next((x for x in tem if x[3:-5] == novo['nome']), None); nome = ja or '%02d-%s.json' % (int(tem[-1][:2]) + 1 if tem else 1, novo['nome'])
        if ja and open(os.path.join(pasta, nome), encoding='utf-8').read() == nova: return nome[:-5]
        escreve(nome, nova)
        r = subprocess.run([sys.executable, 'tools/envia.py', 'A ESCOLA: a aula "%s" passou na prova e entrou em %s (%s)' % (novo['titulo'], novo['materia'], 'o professor ajustou o livro, e ela acertou mais' if novo.get('copia') else 'material da Stella, aprovado pelo dono'), rel + '/' + nome, *([rel + '/MATERIA.txt'] if nasce else [])], cwd=copia, capture_output=True, text=True)
        if r.returncode: raise RuntimeError((r.stderr or r.stdout).strip()[:300])
        return nome[:-5]
    finally: shutil.rmtree(copia, ignore_errors=True)
