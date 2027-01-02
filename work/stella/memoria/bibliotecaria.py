import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
"""A BIBLIOTECÁRIA: acha e leva. Quem lê, escolhe e diz o que fazer é o Intelecto.
    ligado (o leitor e o índice, na memória do plantão) → proximas: as fichas mais perto da frase · perto: num punhado de textos · estudou: as aulas que servem
    quem_responde: a ficha de quem vai responder, com as ferramentas dele
Sem o leitor nesta máquina (a nuvem), quem acha a ficha são as palavras (atendimento.achados).
    python3 bibliotecaria.py estantes   as estantes como estão          python3 bibliotecaria.py arruma   dá estante ao que nasceu do uso"""
import functools, importlib.util, json, os, time
import fio_da_conversa, indice_do_sentido, leitor, personalidade, conversa
from intelecto.porta import lingua


# ---------- ela ligada
_VIVO = {}   # 'marca' (o que há no cérebro) · 'intelecto' ({'m': o leitor, 'gavetas': {língua: o índice}, 'regua', 'aulas'}) · 'erro' · 'ultima' · 'lembrancas' (o que já foi lido: {texto: o sentido})


def _marca(pasta):
    """o que diz se ela mudou: (o leitor, o índice) — e se o torch está instalado"""
    try: A = sorted((f, os.path.getmtime(os.path.join(pasta, f))) for f in os.listdir(pasta) if f.endswith(('.safetensors', '.npz', '.json', '.pt')))
    except OSError: A = []
    do_indice = lambda f: f.endswith('.npz') or f == 'regua.json'
    return tuple(x for x in A if not do_indice(x[0])), tuple(x for x in A if do_indice(x[0])), importlib.util.find_spec('sentence_transformers') is not None


def _abre(f):
    """um índice inteiro na memória, e o arquivo fechado: quem o refaz precisa trocá-lo"""
    import numpy as np
    with np.load(f) as z: return {k: z[k].astype(np.float32) if z[k].dtype.kind == 'f' else z[k] for k in z.files}


def ligado():
    """liga uma vez; mudou só o índice, só ele é relido → {'m', 'gavetas', 'regua', 'aulas'}, ou None (sem ela nesta máquina, sem a régua medida, sem o torch)"""
    pasta = leitor.pasta(); mk = _marca(pasta)
    if _VIVO.get('marca') == mk: return _VIVO.get('intelecto')
    m = (_VIVO.get('intelecto') or {}).get('m') if (_VIVO.get('marca') or ())[:1] == mk[:1] else None   # o mesmo leitor fica na memória
    lido = _VIVO.get('lembrancas') if m else None      # e o que ele já leu também: a ficha nova não faz ler as outras de novo
    _VIVO.clear(); _VIVO['marca'] = mk; _VIVO.update({'lembrancas': lido} if lido else {}); regua, aulas = os.path.join(pasta, 'regua.json'), os.path.join(pasta, 'paginas.npz')
    if not (mk[2] and os.path.isfile(regua)): return None
    try:
        regua = json.load(open(regua, encoding='utf-8'))
        if m is None: _, m = leitor.carrega(pasta, 'cpu')
        _VIVO['intelecto'] = {'m': m, 'gavetas': {lg: _abre(os.path.join(pasta, 'gavetas-%s.npz' % lg)) for lg in regua}, 'regua': regua, 'aulas': _abre(aulas) if os.path.isfile(aulas) else None}
    except Exception as e: _VIVO['erro'] = '%s: %s' % (type(e).__name__, e); return None
    return _VIVO['intelecto']


# ---------- ela traz
def proximas(frase, robo, quem, n=14, da_conversa=True):
    """as n fichas de quem vai responder, e para quem fala, mais perto da frase pelo sentido, na língua em que ele fala → os nomes, a mais perto primeiro; None = sem ela nesta máquina.
    da_conversa = False: a escola, que põe uma frase sozinha"""
    if not ligado(): conta('sem a bibliotecária' + (' (%s)' % _VIVO['erro'] if _VIVO.get('erro') else '') + ' · '); return None
    antes = o_assunto_de_antes(robo) if da_conversa else None
    N, seg = _proximas(frase or '', robo, quem, n, _VIVO.get('marca'), antes, lingua(frase, fio_da_conversa.fio(robo) if da_conversa else ()) or 'pt')
    conta('a bibliotecária trouxe %d em %.2f s%s · ' % (len(N), seg, ' (pela frase e pelo assunto "%s")' % antes[:50] if antes else ''))
    return list(N)


def o_assunto_de_antes(robo):
    """o que o Intelecto leu na fala anterior, pelo histórico: "Tenta de novo", depois de uma foto, traz as fichas de repetir E a da foto"""
    try:
        U = max(((x.get('em') or '', (x.get('caso') or {}).get('assunto')) for r in fio_da_conversa.cadernos(robo) for x in conversa.todas(r)[-2:] if (x.get('caso') or {}).get('assunto')), default=None)
        return U[1][0] if U else None
    except Exception: return None


@functools.lru_cache(maxsize=256)
def _proximas(frase, robo, quem, n, marca, assunto=None, lg='pt'):
    """duas perto da frase para cada uma perto do assunto da conversa: o assunto que a memória já conhece não toma a mesa inteira"""
    import numpy as np
    L = _VIVO['intelecto']; V = L['gavetas'].get(lg); t = time.time()
    if V is None: return (), 0.0
    F = [[i for i in np.argsort(-s)[:n] if s[i] > -9] for s in (indice_do_sentido.notas(V, e, robo, quem) for e in leitor.le(L['m'], [frase] + ([assunto] if assunto else [])))]
    ordem = F[0] if len(F) < 2 else [i for k in range(n) for i in F[0][2 * k:2 * k + 2] + F[1][k:k + 1]]
    return tuple(str(V['nomes'][i]) for i in list(dict.fromkeys(ordem))[:n]), time.time() - t


def _ja_lidos(T):
    """o sentido de cada texto: o que ela já leu não se lê outra vez, nem a fala dele, que várias buscas fazem ao mesmo tempo"""
    V = _VIVO.setdefault('lembrancas', {}); novos = [t for t in dict.fromkeys(T) if t not in V]
    V.update(zip(novos, leitor.le(_VIVO['intelecto']['m'], novos) if novos else ())); return [V[t] for t in T]


def perto(T, frase, n, corte=.5):
    """procura pelo sentido num punhado de textos (as conversas, o diário) → os lugares dos n mais perto da frase, o mais perto primeiro; o que diz quase o mesmo que um já escolhido não vem de novo"""
    import numpy as np
    L = ligado()
    if not (L and T and frase): return []
    M = np.stack(_ja_lidos(T)); s = M @ _ja_lidos([frase])[0]; E = []
    for i in np.argsort(-s):
        if len(E) >= n or s[i] <= corte: break
        if all(float(M[i] @ M[j]) < .93 for j in E): E.append(int(i))
    return E


ESTUDADA = 0.5   # abaixo disto é cumprimento, carinho ou conversa: não há aula


def estudou(frase, entendi='', n=2):
    """as páginas das aulas que servem ao que foi dito → [uma frase por página], a mais perto primeiro. A nota: a melhor linha da página, a página inteira e a palavra rara que as duas têm; pela fala e pelo que se entendeu, em média"""
    import collections, numpy as np
    from intelecto.porta import palavras
    A = (ligado() or {}).get('aulas')
    if not A: return []
    if 'palavras' not in A: A['palavras'] = [palavras('%s %s' % x) for x in zip(A['aula'], A['texto'])]; A['conta'] = collections.Counter(w for x in A['palavras'] for w in x)
    T = [t for t in (frase, entendi) if t]; s = np.zeros(len(A['texto']))
    for t, v in zip(T, _ja_lidos(T)):
        linha = np.full(len(s), -1.); np.maximum.at(linha, A['de'], A['linha'] @ v); w = palavras(t)
        s += (.6 * linha + .4 * (A['sentido'] @ v) + .1 * np.array([max((min(1, 3 / A['conta'][k]) for k in w & x), default=0) for x in A['palavras']])) / len(T)
    return ['na aula "%s" eu estudei: %s' % (A['aula'][i], ' '.join(str(A['texto'][i]).split())) for i in np.argsort(-s)[:n] if s[i] > ESTUDADA]


def quem_responde(robo, aula=None):
    """a parte de FALAR da ficha do robô, completa, e as ferramentas dele (a lista vem da Fonte); com uma aula aberta, o cuidado dela, que é só para ler → o texto, ou '' (o robô ainda não tem essa parte)"""
    t = personalidade.para_falar(robo) if robo else ''
    if not t: return ''
    from fonte import ferramentas
    return '%s\n%s%s\n\n### Quais ferramentas pode usar (cada linha: "o nome" = o que ela faz)\n%s' % (
        robo.upper(), t, '\n\n### O cuidado de hoje (só para você ler: nunca diga)\n' + aula['cuidado'] if aula and aula.get('cuidado') else '', ferramentas.lista('\n', robo, aula))


def conta(t): _VIVO['ultima'] = t                # o que ela fez com a última frase (vai ao registro da conversa)
def ultima(): return _VIVO.get('ultima') or ''


if __name__ == '__main__':
    import estantes
    if sys.argv[1:2] == ['arruma']: print('ganharam estante: %d' % estantes.arruma())
    else: print(json.dumps(estantes.mostra(), ensure_ascii=False, indent=1))
