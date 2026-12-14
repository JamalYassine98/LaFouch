import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A ESCOLA DO LEITOR · a medida no gabarito (dono 12/12: medir antes de a colheita entrar na memória de verdade). O gabarito é a COLHEITA
# (work/esbocos/stella-estudo/colheita/juntado: cada situação com os seus jeitos de dizer). 20% dos jeitos de cada situação ficam GUARDADOS
# (o leitor nunca os vê); os outros 80% entram numa memória de MENTIRA (uma pasta à parte: nada vai à nuvem) pela entrada única
# (aprende.colhe); cada jeito guardado é perguntado ao robô da situação e conta: CERTO (a resposta veio da situação dele) · ERRADO (de outra)
# · NÃO RESPONDEU (a memória não soube: vai ao motor). Uso: python3 work/stella/escola/medir.py [pasta do juntado]
# (Mora na ESCOLA desde 13/12, parte 5 da arrumação: o que ensina e mede fica num lugar só; antes em cerebro/leitor/.)
import os, json, glob, zlib, tempfile, collections
sys.path[:0] = [casa.memoria(), casa.escola(), casa.cerebro()]
import aprende, guarda


COLHEITA = os.path.join(casa.raiz(), 'work/esbocos/stella-estudo/colheita/juntado')   # o material da escola do leitor (o conteúdo não muda)
GUARDA = 20   # % dos jeitos de cada situação que ficam GUARDADOS para a prova (o leitor nunca os vê)


def separa(pasta=COLHEITA, guarda_pct=GUARDA, lingua=None):
    """A SEPARAÇÃO DA PROVA, num lugar só (a medida e o treino usam esta; até 13/12 cada um tinha a sua cópia): cada situação da colheita →
    (registro, os jeitos do treino, os guardados que o leitor NUNCA viu). lingua=None = todas. Volta também quantos guardados já vistos saíram."""
    S = []
    for p in sorted(glob.glob(os.path.join(pasta, '*', '*.jsonl'))):
        if os.path.basename(os.path.dirname(p)) == 'estudo': continue
        for l in open(p, encoding='utf-8'):
            x = json.loads(l)
            if x.get('ao_dono') or x.get('categoria') == 'sem-etiqueta' or not x.get('respostas'): continue
            if lingua and x.get('lingua') != lingua: continue
            J = x.get('jeitos') or []
            fora = [j for j in J if zlib.crc32(j.encode()) % 100 < guarda_pct]
            if len(fora) == len(J): fora = fora[1:]
            S.append((x, [j for j in J if j not in fora], fora))
    # A PROVA JUSTA (dono 12/12, "Sim"): só conta a frase guardada que o leitor NUNCA viu no treino — a mesma frase (as mesmas palavras, leitor.chave)
    # em outra situação do treino era acerto de graça (no gabarito antes de juntar as repetidas: 19,7% das guardadas)
    from leitor import chave
    vistas = {(x.get('lingua'), chave(j)) for x, J, _ in S for j in J}
    tirou = sum(len(f) for _, _, f in S)
    S = [(x, J, [j for j in f if (x.get('lingua'), chave(j)) not in vistas]) for x, J, f in S]
    return S, tirou - sum(len(f) for _, _, f in S)


def mede(pasta=COLHEITA, guarda_pct=GUARDA, log=print):
    S, tirou = separa(pasta, guarda_pct)
    log('a prova justa: %d frases guardadas já vistas no treino não contam' % tirou)
    aprende.PASTA = tempfile.mkdtemp(prefix='leitor_medir_'); guarda._VISTO.clear()
    aprende.colhe([{'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para'), 'situacao': x.get('situacao'), 'categoria': x.get('categoria'),
                    'grupo': x.get('grupo'), 'colhido': {'jeitos': J, 'respostas': x['respostas']}} for x, J, _ in S])
    for f in os.listdir(aprende.PASTA):
        if f.endswith('.por-mandar'): os.remove(os.path.join(aprende.PASTA, f))   # a memória de mentira não tem nuvem: a cópia é tudo
    guarda._VISTO.clear()
    conta = collections.Counter(); por = collections.defaultdict(collections.Counter); erros = []
    for x, _, fora in S:
        nome = aprende._nome_colhido({'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para'), 'situacao': x.get('situacao')})
        robo = 'argus' if x['oficio'] == casa.TODOS else x['oficio']
        for j in fora:
            r = aprende.pronta(robo, j.replace('{robo}', robo), conta=False)
            k = 'nao_respondeu' if not r or not r.get('resposta') else 'certo' if r['licao'].get('assunto') == nome else 'errado'
            conta[k] += 1; por[(x.get('categoria'), x.get('lingua'))][k] += 1
            if k == 'errado' and len(erros) < 15: erros.append((j, nome, r['licao'].get('assunto')))
    # A MATÉRIA 1 (as formas e os sentidos): o PERFIL de cada situação aprendido dos 80%; a régua da DÚVIDA (a margem sobre a segunda e a
    # nota mínima) escolhida numa parte dos 80% (a validação: 1 jeito em 8), nunca nos 20% guardados — o alvo: errar no máximo 5%
    import leitor
    treino, valida = {}, []
    for x, J, _ in S:
        nome = aprende._nome_colhido({'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para'), 'situacao': x.get('situacao')})
        tr = [j for j in J if zlib.crc32(('v' + j).encode()) % 8]; treino[nome] = (x, tr or J)
        valida += [(x, nome, j) for j in J if j not in tr]
    P = leitor.Perfis({n: J for n, (x, J) in treino.items()}, {n: x.get('lingua') for n, (x, J) in treino.items()})
    vis = {}
    def entre(x, j):
        robo = 'argus' if x['oficio'] == casa.TODOS else x['oficio']; lg = leitor.lingua(j.replace('{robo}', '')) or 'pt'
        k = (robo, lg)
        if k not in vis: vis[k] = {n for n, (y, _) in treino.items() if y['oficio'] in (robo, casa.TODOS) and y.get('lingua') == lg}
        return vis[k], lg
    def julga(lote, margem, minimo, notas):
        c = collections.Counter()
        for (x, nome, j), R in zip(lote, notas):
            if not R or R[0][0] < minimo or (len(R) > 1 and R[0][0] < margem * R[1][0]): c['nao_respondeu'] += 1
            else: c['certo' if R[0][1] == nome else 'errado'] += 1
        return c
    NV = [P.notas(j.replace('{robo}', ''), *reversed(entre(x, j)))[:2] for x, nome, j in valida]
    melhor = None
    for mg in (1.0, 1.1, 1.25, 1.5, 2.0, 3.0):
        for mn in (0, 2, 4, 6, 8, 10):
            c = julga(valida, mg, mn, NV); t = sum(c.values()) or 1
            if c['errado'] / t <= 0.05 and (not melhor or c['certo'] > melhor[0]['certo']): melhor = (c, mg, mn)
    mg, mn = (melhor[1], melhor[2]) if melhor else (3.0, 10)
    log('a régua da dúvida (escolhida na validação, %d jeitos): margem %.2f · nota mínima %d' % (len(valida), mg, mn))
    lote = [(x, aprende._nome_colhido({'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para'), 'situacao': x.get('situacao')}), j) for x, _, fora in S for j in fora]
    NT = [P.notas(j.replace('{robo}', ''), *reversed(entre(x, j)))[:2] for x, nome, j in lote]
    cp = julga(lote, mg, mn, NT); tp = sum(cp.values()) or 1
    log('MATÉRIA 1 (formas e sentidos, o perfil): CERTO %.1f%% · ERRADO %.1f%% · DÚVIDA %.1f%%' % (100 * cp['certo'] / tp, 100 * cp['errado'] / tp, 100 * cp['nao_respondeu'] / tp))
    cpc = julga(lote, 1.0, 0, NT); log('  sem a régua da dúvida (sempre responde a melhor): CERTO %.1f%% · ERRADO %.1f%%' % (100 * cpc['certo'] / tp, 100 * cpc['errado'] / tp))
    n = sum(conta.values()) or 1
    log('O LEITOR NO GABARITO: %d jeitos guardados · CERTO %.1f%% · ERRADO %.1f%% · NÃO RESPONDEU %.1f%%' % (n, 100 * conta['certo'] / n, 100 * conta['errado'] / n, 100 * conta['nao_respondeu'] / n))
    for (cat, lg), c in sorted(por.items(), key=lambda kv: -sum(kv[1].values()))[:14]:
        t = sum(c.values()); log('  %-28s %s  %5d  certo %4.0f%%  errado %4.0f%%  não %4.0f%%' % (cat, lg, t, 100 * c['certo'] / t, 100 * c['errado'] / t, 100 * c['nao_respondeu'] / t))
    log('ERRADOS (amostra): ' + ' | '.join('"%s" → %s (era %s)' % (j, a, b) for j, b, a in erros[:8]))
    return conta


if __name__ == '__main__':
    mede(sys.argv[1] if len(sys.argv) > 1 else COLHEITA)
