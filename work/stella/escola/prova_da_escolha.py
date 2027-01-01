"""A ESCOLHA DE FICHA: alguém respondeu a uma dúvida ("esta frase é desta situação, e não daquelas"). Ela só ensina se funciona.

    põe a frase na ficha certa, só nesta conta → o Intelecto a lê, com a mesa que a conversa montaria → ◇ escolheu a certa?
    → e lê uma frase das outras fichas da dúvida (sem elas, das mais perto) → ◇ escolheu a certa onde era delas? a frase nova a fez roubar
    → entram as que passaram. A que NÃO É DE NENHUMA não muda a conversa, só o treino do leitor da bibliotecária: quem a prova é ele (treino_exame)

A mesa, a leitura e a conta são as da conversa (prova_da_conversa). É a caixa "A ESCOLHA DE FICHA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import fichas as as_fichas, prova_da_conversa
from intelecto import chave


def prova(linhas, para=lambda: False, log=print):
    """→ o mesmo que a prova da conversa (prova_da_conversa.faz), ou None: mandaram parar"""
    so_treino = [x for x in linhas if not x['novo'].get('certa')]; resto = [x for x in linhas if x['novo'].get('certa')]; velhas = as_fichas.mapa()['chave']; certas, novas, fora = {}, [], {}
    R = prova_da_conversa.ja_responde() if resto else {}
    for x in resto:
        v = x['novo']; j = as_fichas.jeito(v['jeito']); k = chave(v['certa']); f = velhas.get(k) or nasce(x)
        if not f or not j: fora[x['id']] = [{'caso': v['jeito'], 'disse': 'a ficha "%s" já não existe' % v['certa'] if j else 'não serve de jeito de dizer'}]; continue
        f = certas.setdefault(k, dict(f, nomes=list(f.get('nomes') or []))); f['nomes'] += [j] * (j not in f['nomes'])      # duas frases da mesma ficha entram juntas: é assim que ela vai ficar
        novas.append(prova_da_conversa.nova(x, f, [v['resposta']] * bool(v.get('resposta')) + list(R.get(f['assunto']) or []), [j], set(v.get('nao') or []) or None))
    r = prova_da_conversa.faz(novas, velhas, prova_da_conversa.a_bibliotecaria(), para, log) if novas else {'entram': [], 'voltam': {}, 'esperam': {}, 'perguntas': 0, 'certas': 0, 'de': 0}
    if r is None: return None
    return dict(r, entram=so_treino + r['entram'], voltam=dict(r['voltam'], **fora))


def nasce(x):
    """a ficha que nasce com a resposta que o senhor elogiou; a dúvida respondida nunca cria ficha"""
    v = x['novo']; return {'assunto': v['certa'], 'oficio': x['area'], 'nomes': []} if v.get('resposta') else None
