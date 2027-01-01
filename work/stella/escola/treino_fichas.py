"""AS AULAS DO TREINO, feitas das fichas da memória: a frase · o que ela quer dizer · o que parece, mas não é.

    as fichas da escola (le: as do estudo, e as que só caem na prova) + o que o dono ensinou na conversa (da_conversa) + as fichas irmãs e as que enganam (o gabarito do professor)
    → cada frase vira uma aula (monta)

Os outros materiais da escola: treino_materiais. É a página "treino_material" do circuito."""
import glob, json, random
import casa, medir
from leitor import frase as cl; from indice_do_sentido import contexto      # como o leitor lê uma frase, e o que explica uma ficha: os mesmos da conversa

CORTADO = 60      # letras: o nome de uma ficha é cortado aqui, e o cortado não ensina


def _nome(x): return '%s|%s|%s' % (x['situacao'], x['oficio'], x['lingua'])


def le(lingua='pt'):
    """→ as do estudo {ficha: (ela, as frases)} · o gabarito {ficha: {certas, erradas, nao_e}} · a prova [(ficha, de quem é, a frase que ele nunca viu)]"""
    S, _ = medir.separa(lingua=lingua); tr = {_nome(x): (x, J) for x, J, _ in S}
    sim, nao = da_conversa(S)
    for g, J in sim.items(): tr[g][1].extend(J)
    G = {}
    for p in sorted(glob.glob(casa.escola('intelecto', 'gabarito-das-gavetas-*.jsonl'))):      # as irmãs e as que enganam, lidas uma a uma pelo professor
        for l in open(p, encoding='utf-8'):
            g = json.loads(l); G[g['situacao']] = g
    for g, N in nao.items(): G.setdefault(g, {'situacao': g, 'certas': [], 'erradas': []})['nao_e'] = N
    return tr, G, [(_nome(x), x['oficio'], j) for x, _, f in S for j in f]


def da_conversa(S):
    """O QUE O DONO ENSINOU NA CONVERSA → {ficha: as frases que ele aprovou, e que não estão no estudo nem na prova}, {ficha: as que ele disse que não são dela}"""
    try:
        import intelecto, fichas
        F = {intelecto.chave(f['assunto']): f for f in fichas.todas() if fichas.na_escola(f)}
    except Exception: return {}, {}      # sem a memória, o estudo segue só com as fichas
    sim, nao = {}, {}
    for x, J, fora in S:
        f = F.get(intelecto.chave(fichas.nome_da_situacao({'situacao': x['situacao'], 'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para')})))
        if not f: continue
        if f.get('nao_e'): nao[_nome(x)] = list(f['nao_e'])
        tem = {intelecto.chave(j.replace('{robo}', '')) for j in list(J) + list(fora)}
        novos = [n for n in f.get('nomes') or [] if len(n) < CORTADO and intelecto.chave(n) not in tem]
        if novos: sim[_nome(x)] = novos
    return sim, nao


def tocadas(lingua):
    """as fichas que a conversa ensinou"""
    S, _ = medir.separa(lingua=lingua); sim, nao = da_conversa(S); return set(sim) | set(nao)


def monta(tr, G, n=None, semente=7, so=None):
    """UMA AULA POR FRASE: o que ela quer dizer é outra frase da ficha, ou de uma irmã, ou a explicação da ficha; o que parece mas não é vem de uma ficha que engana (sem ela, de uma qualquer).
    so = só as aulas destas fichas · n = só as primeiras"""
    rnd = random.Random(semente); nomes = list(tr); A = []
    for g, (x, J) in tr.items():
        if so is not None and g not in so: continue
        certas = [c for c in (G.get(g) or {}).get('certas', []) if c in tr]
        erradas = [e for e in (G.get(g) or {}).get('erradas', []) if e in tr and tr[e][1]]
        for j in J:
            quer = rnd.choice([contexto(x)] + [cl(k) for k in J if k != j] + [cl(k) for c in certas for k in tr[c][1][:3]])
            engana = rnd.choice(erradas) if erradas else rnd.choice(nomes)
            A.append((cl(j), quer, cl(rnd.choice(tr[engana][1] or [engana]))))
        for fr in (G.get(g) or {}).get('nao_e', []):      # a frase que o dono disse que não é daqui
            if len(J) > 1: a, b = rnd.sample(J, 2); A.append((cl(a), cl(b), cl(fr)))
            elif J: A.append((cl(J[0]), contexto(x), cl(fr)))
    rnd.shuffle(A)
    return A[:n] if n else A
