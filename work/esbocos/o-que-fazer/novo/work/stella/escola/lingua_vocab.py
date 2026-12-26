"""AS PALAVRAS QUE O INTELECTO LEVA AO CÉREBRO (cerebro/intelecto/lingua.json, que o porta.py lê), feitas do material da escola:
  pesos      A LÍNGUA DE CADA PALAVRA (dono 16/12 07:18: o detector serve também ao Intelecto maior): o quanto ela é mais do português (a mais) ou do espanhol (a menos),
             contado nos jeitos e nas respostas da MEMÓRIA. A frase escrita na ficha da outra língua sai da conta, e a conta se refaz sem ela (até 26/12, uma palavra só era
             marca se quase não aparecesse do outro lado, e essas frases apagavam as mais comuns: "quero", "muy", "cuando");
  palavras   O DICIONÁRIO DE GÍRIAS E ABREVIAÇÕES (dono 17/12 18:53–18:55, aprovado: "é só fazer um dicionario de girias e abreviações"): UM lugar
             só — escola/intelecto/palavras.jsonl, uma linha por escrita do cliente {escrita, tipo (abreviação · gíria · escrita), pt, es} —, nas
             duas línguas. Antes eram duas listas escritas no programa (porta._ABREV, só português; ABREV_PT/ES aqui).
  OS MOLDES — A BIBLIOTECA DE PALAVRAS, PARTE 1 (dono 17/12 19:32–19:41: "Não faz SENTIDO as fichas se repetirem… Hoy quiero comer algo rico /
             Hoy quiero tomar algo refrescante" · "uma biblioteca de palavras… com os conhecimentos necessários para formular uma frase
             correta" · "Perfeito pode fazer"; esboço: work/esbocos/intelecto-maior-no-cerebro/ESTUDO-MEMORIA-ESTUDA-SABE.md): a parte IGUAL
             das frases da colheita, uma vez só, com o que cabe na lacuna e a que situação cada coisa leva (moldes(), abaixo). Ainda não vai
             ao cérebro: a parte que liga o catálogo a eles vem depois, com o dono (as palavras por família também).
Uso: python3 work/stella/escola/lingua_vocab.py           (rodar de novo quando o dicionário ou a colheita mudar)
     python3 work/stella/escola/lingua_vocab.py moldes [es|pt] ["o começo ou o molde, com _ na lacuna"]   (ver os moldes; só lê)"""
import sys, json, os, re, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import medir, intelecto   # as situações vêm da MEMÓRIA (medir.situacoes; até 18/12: os arquivos da colheita)
AQUI = os.path.dirname(os.path.abspath(__file__)); DICIONARIO = os.path.join(AQUI, 'intelecto', 'palavras.jsonl')
SAIDA = os.path.join(AQUI, '..', 'cerebro', 'intelecto', 'lingua.json')


def dicionario():
    """{a escrita do cliente (sem acento, minúscula): {'pt': a palavra inteira, 'es': …}} — só as línguas em que a escrita existe"""
    D = {}
    for l in open(DICIONARIO, encoding='utf-8'):
        if l.strip(): x = json.loads(l); D[x['escrita']] = {k: x[k] for k in ('pt', 'es') if x.get(k)}
    return D


def pesos(voltas=3, vezes=8):
    """{palavra: o peso dela} — o logaritmo de quantas vezes mais ela aparece numa língua do que na outra, de -6 a 6. Só as que apareceram `vezes` vezes e pesam ao menos 1"""
    F = [(1 if r['lingua'] == 'pt' else -1, intelecto.as_palavras(t)) for r in medir.situacoes() if r.get('lingua') in ('pt', 'es') for t in (r.get('jeitos') or []) + (r.get('respostas') or [])]; P = {}
    for _ in range(voltas + 1):
        c = {1: collections.Counter(), -1: collections.Counter()}
        for lado, W in F:
            if lado * sum(P.get(w, 0) for w in W) >= -1.5: c[lado].update(W)
        T = {k: sum(x.values()) for k, x in c.items()}
        P = {w: round(max(-6, min(6, math.log((c[1][w] + .5) / T[1]) - math.log((c[-1][w] + .5) / T[-1]))), 1) for w in c[1].keys() | c[-1].keys() if c[1][w] + c[-1][w] >= vezes}
    return {w: p for w, p in sorted(P.items()) if abs(p) >= 1}


def monta(): return {'pesos': pesos(), 'palavras': dicionario()}


def moldes(comeco=(5, 3), lacuna=3):
    """A PARTE IGUAL DAS FRASES, UMA VEZ → {'jeitos': n, 'cobertos': n, 'moldes': {(língua, o molde): {o que cabe: as situações}}}. Dois moldes:
    o COMEÇO igual ("voy a _": as 2 ou 3 primeiras palavras, em comeco[0]+ jeitos de comeco[1]+ situações; cabe o resto da frase) e a
    LACUNA de uma palavra ("gracias por la _": a mesma frase com `lacuna`+ palavras diferentes num lugar; cabe a palavra). O {robo} sai."""
    J = []
    for r in medir.situacoes():
        for j in r.get('jeitos') or []:
            w = tuple(re.findall(r'[^\W\d_]+', j.replace('{robo}', ' ').lower()))
            if len(w) >= 3: J.append((r.get('lingua'), r.get('situacao'), w))
    M = collections.defaultdict(lambda: collections.defaultdict(set))
    for lg, s, w in J:
        for n in (2, 3):
            if len(w) > n: M[(lg, ' '.join(w[:n]) + ' _')][' '.join(w[n:])].add(s)
        for i in range(len(w)): M[(lg, ' '.join(w[:i] + ('_',) + w[i + 1:]))][w[i]].add(s)
    vale = lambda k, v: (len(v) >= comeco[0] and len(set().union(*v.values())) >= comeco[1]) if k[1].endswith(' _') and len(k[1].split()) <= 4 else len(v) >= lacuna
    M = {k: {c: sorted(s) for c, s in v.items()} for k, v in M.items() if vale(k, v)}
    tem = lambda lg, w: any((lg, ' '.join(w[:n]) + ' _') in M for n in (2, 3) if len(w) > n) or any((lg, ' '.join(w[:i] + ('_',) + w[i + 1:])) in M for i in range(len(w)))
    return {'jeitos': len(J), 'cobertos': sum(tem(lg, w) for lg, _s, w in J), 'moldes': M}


if __name__ == '__main__':
    import sys
    if sys.argv[1:2] == ['moldes']:
        B = moldes(); lg = (sys.argv[2:3] or [''])[0]; qual = ' '.join(sys.argv[3:]).lower().strip()
        print('frases de 3+ palavras: %d · encaixam num molde: %d (%.0f%%) · moldes: %d' % (B['jeitos'], B['cobertos'], 100.0 * B['cobertos'] / B['jeitos'], len(B['moldes'])))
        V = [(l, m, v) for (l, m), v in sorted(B['moldes'].items(), key=lambda kv: -len(kv[1])) if (not lg or l == lg) and (not qual or m == qual)]
        for l, m, v in V[:1 if qual else 15]:   # um molde pedido: tudo o que cabe nele; sem pedir: os 15 maiores, com 4 exemplos
            print('%s · %s ← %d: %s' % (l, m, len(v), ' | '.join('%s → %s' % (c, ', '.join(s)) for c, s in sorted(v.items())[:len(v) if qual else 4])))
        sys.exit()
    d = monta(); json.dump(d, open(SAIDA, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print('pt %d · es %d · dicionário %d → %s' % (sum(p > 0 for p in d['pesos'].values()), sum(p < 0 for p in d['pesos'].values()), len(d['palavras']), os.path.normpath(SAIDA)))
