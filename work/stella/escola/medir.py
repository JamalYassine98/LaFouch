import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A ESCOLA DO INTELECTO · a medida no gabarito (dono 12/12: medir antes de a colheita entrar na memória de verdade). O gabarito é a COLHEITA
# (work/stella/escola/intelecto/colheita — na escola desde 13/12: cada situação com os seus jeitos de dizer). 20% dos jeitos de cada situação ficam GUARDADOS
# (o intelecto nunca os vê); os outros 80% entram numa memória de MENTIRA (uma pasta à parte: nada vai à nuvem) pela entrada única
# (aprende.colhe); cada jeito guardado é perguntado ao robô da situação e conta: CERTO (a resposta veio da situação dele) · ERRADO (de outra)
# · NÃO RESPONDEU (a memória não soube: vai ao motor). Uso: python3 work/stella/escola/medir.py [pasta do juntado]
# (Mora na ESCOLA desde 13/12, parte 5 da arrumação: o que ensina e mede fica num lugar só; antes em cerebro/intelecto/.)
import os, json, glob, zlib, tempfile, collections
sys.path[:0] = [casa.memoria(), casa.escola(), casa.cerebro()]
import aprende, guarda


GUARDA = 20   # % dos jeitos de cada situação que ficam GUARDADOS para a prova (o intelecto nunca os vê)


def da_memoria(lingua=None):
    """A MEMÓRIA COMO A ESCOLA A LÊ, um lugar só (dono 18/12: "a colheita é só nossa folha para alimentar em grande quantidade a memória, os
    testes deviam ser da própria memória" — o catálogo já era feito dela desde 17/12: treina.da_memoria, que lê por aqui): cada ficha da
    memória → uma linha no formato das situações da escola {ficha (a chave da memória), oficio, para, lingua, categoria, grupo, situacao,
    assunto (em palavras), dito (o nome em palavras), jeitos, respostas (as que valem), da_escola (é gaveta da escola: aprende.na_escola)}.
    lingua = só as fichas desta língua e as sem língua (as que o dono ensinou); None = todas."""
    sys.path.insert(0, casa.memoria()); import aprende
    R = {}
    for l in aprende._le('licoes.jsonl'):
        if l.get('resposta') and l.get('assunto') and l.get('estado') in ('aprovada', 'provada', 'colhida'): R.setdefault(aprende._chave(l['assunto']), []).append(l['resposta'])
    S = []
    for f in aprende.fichas():
        if lingua and f.get('lingua') not in (None, lingua): continue
        dito = str(f.get('situacao') or f['assunto']).replace('-', ' ')
        S.append({'ficha': f['assunto'], 'oficio': f.get('oficio') or casa.TODOS, 'para': f.get('para') or '', 'lingua': f.get('lingua'), 'categoria': f.get('categoria'), 'grupo': f.get('grupo'),
                  'situacao': f.get('situacao'), 'assunto': f.get('em_palavras') or dito, 'dito': dito, 'jeitos': [n for n in f.get('nomes') or [] if n.strip()],
                  'respostas': R.get(aprende._chave(f['assunto']), []), 'da_escola': aprende.na_escola(f)})
    return S


def situacoes(oficios=None):
    """AS SITUAÇÕES DA ESCOLA, DA MEMÓRIA — a fonte de todas as aulas e provas (dono 18/12: "a colheita é só nossa folha para alimentar em
    grande quantidade a memória, os testes deviam ser da própria memória"; até 18/12 cada gerador lia os ARQUIVOS da colheita com um laço
    seu): as fichas da memória que são gaveta da escola (da_memoria), no formato de sempre. oficios = só as destes ofícios."""
    return [x for x in da_memoria() if x['da_escola'] and (not oficios or x['oficio'] in oficios)]


def separa(guarda_pct=GUARDA, lingua=None):
    """A SEPARAÇÃO DA PROVA, num lugar só (a medida e o treino usam esta; até 13/12 cada um tinha a sua cópia): cada situação da MEMÓRIA que é
    gaveta da escola (da_memoria; até 18/12: os arquivos da colheita) → (registro, os jeitos do treino, os guardados que o intelecto NUNCA
    viu). lingua=None = todas. Volta também quantos guardados já vistos saíram."""
    S = []
    for x in situacoes():
        if not x['respostas'] or (lingua and x['lingua'] != lingua): continue
        J = x['jeitos']
        fora = [j for j in J if zlib.crc32(j.encode()) % 100 < guarda_pct]
        if len(fora) == len(J): fora = fora[1:]
        S.append((x, [j for j in J if j not in fora], fora))
    # A PROVA JUSTA (dono 12/12, "Sim"): só conta a frase guardada que o intelecto NUNCA viu no treino — a mesma frase (as mesmas palavras, intelecto.chave)
    # em outra situação do treino era acerto de graça (no gabarito antes de juntar as repetidas: 19,7% das guardadas)
    from intelecto import chave
    vistas = {(x.get('lingua'), chave(j)) for x, J, _ in S for j in J}
    tirou = sum(len(f) for _, _, f in S)
    S = [(x, J, [j for j in f if (x.get('lingua'), chave(j)) not in vistas]) for x, J, f in S]
    return S, tirou - sum(len(f) for _, _, f in S)


def mede(guarda_pct=GUARDA, log=print):
    S, tirou = separa(guarda_pct)
    log('a prova justa: %d frases guardadas já vistas no treino não contam' % tirou)
    aprende.PASTA = tempfile.mkdtemp(prefix='intelecto_medir_'); guarda._VISTO.clear()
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
    n = sum(conta.values()) or 1
    log('O INTELECTO NO GABARITO: %d jeitos guardados · CERTO %.1f%% · ERRADO %.1f%% · NÃO RESPONDEU %.1f%%' % (n, 100 * conta['certo'] / n, 100 * conta['errado'] / n, 100 * conta['nao_respondeu'] / n))
    for (cat, lg), c in sorted(por.items(), key=lambda kv: -sum(kv[1].values()))[:14]:
        t = sum(c.values()); log('  %-28s %s  %5d  certo %4.0f%%  errado %4.0f%%  não %4.0f%%' % (cat, lg, t, 100 * c['certo'] / t, 100 * c['errado'] / t, 100 * c['nao_respondeu'] / t))
    log('ERRADOS (amostra): ' + ' | '.join('"%s" → %s (era %s)' % (j, a, b) for j, b, a in erros[:8]))
    return conta


def le(frases, robo='argus', log=print):
    """A CONFERÊNCIA RÁPIDA DA LEITURA (17/12, a busca pelo endereço): cada frase, dita pelo dono ao robô, lida pelo intelecto na memória DE
    VERDADE (só lê: nada é guardado) → a ficha que ele leu (ou nenhuma) e o caminho que fez (intelecto.ultima). Uso: medir.py le "frase" "frase"…"""
    import time, intelecto
    for f in frases:
        t = time.time(); x = aprende.lida(f, robo)
        log('"%s" → %s · %.1f s\n     %s' % (f, x['assunto'] if x else 'NENHUMA (segue a reserva: as palavras, a escada)', time.time() - t, intelecto.ultima()))


if __name__ == '__main__':
    if sys.argv[1:2] == ['le']: le(sys.argv[2:])
    else: mede()
