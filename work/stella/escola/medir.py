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
from bibliotecaria import da_memoria   # A MEMÓRIA LIDA FICHA A FICHA é da bibliotecária da Stella (19/12; morava aqui): a escola lê por ela


GUARDA = 20   # % dos jeitos de cada situação que ficam GUARDADOS para a prova (o intelecto nunca os vê)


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
            r = aprende.pronta(robo, j.replace('{robo}', robo), conta=False, quem='dono')
            k = 'nao_respondeu' if not r or not r.get('resposta') else 'certo' if r['licao'].get('assunto') == nome else 'errado'
            conta[k] += 1; por[(x.get('categoria'), x.get('lingua'))][k] += 1
            if k == 'errado' and len(erros) < 15: erros.append((j, nome, r['licao'].get('assunto')))
    n = sum(conta.values()) or 1
    log('O INTELECTO NO GABARITO: %d jeitos guardados · CERTO %.1f%% · ERRADO %.1f%% · NÃO RESPONDEU %.1f%%' % (n, 100 * conta['certo'] / n, 100 * conta['errado'] / n, 100 * conta['nao_respondeu'] / n))
    for (cat, lg), c in sorted(por.items(), key=lambda kv: -sum(kv[1].values()))[:14]:
        t = sum(c.values()); log('  %-28s %s  %5d  certo %4.0f%%  errado %4.0f%%  não %4.0f%%' % (cat, lg, t, 100 * c['certo'] / t, 100 * c['errado'] / t, 100 * c['nao_respondeu'] / t))
    log('ERRADOS (amostra): ' + ' | '.join('"%s" → %s (era %s)' % (j, a, b) for j, b, a in erros[:8]))
    return conta


def le(frases, robo='argus', aula='', log=print):
    """A CONFERÊNCIA RÁPIDA DA CONVERSA (17/12, a busca pelo endereço; 25/12: também a fala, e não só a leitura; 26/12: e o que ele disse para fazer): as frases, ditas pelo dono ao robô uma
    depois da outra, passam pela memória DE VERDADE → quem responde, o que se faz, a ficha que o Intelecto leu, o caminho dele (intelecto.ultima) e a fala que sairia.
    SÓ LÊ: a ferramenta que FAZ não roda aqui (só se diz qual é), a conversa é a desta lista (nada vai ao caderno dele nem vem de lá) e nenhum uso se conta. aula = a da Elia aberta na tela ('rm-3-27').
    A RECEITA que só lê roda, e a fala é a que sairia com o que ela trouxe (26/12). "==" começa outra conversa; "robô: a fala" = a última do robô foi esta, dita por quem pensa, e não a daqui; "rm-3-27| a frase" abre essa aula só para ela.
    Uso: medir.py le [robo=elia] [aula=rm-3-27] "frase" "frase"…"""
    import re, time, intelecto, conversa; from fonte import biblia, ferramentas
    C = []; conversa._arq, conversa._todas = (lambda r: __file__ if r == robo else ''), (lambda r: C if r == robo else [])
    for i, f in enumerate(frases):
        if f == '==': C.clear(); log('\n— outra conversa —'); continue
        if f.startswith('robô: '):
            if C and C[-1]['de'] == robo: C.pop()
            C.append({'em': '%06d' % i, 'lugar': 'sala', 'de': robo, 'texto': f[6:], 'caso': {'quem': 'dono', 'degrau': 'ninguém'}}); log('     (o robô tinha dito: %s)' % f[6:]); continue
        m = re.match(r'([a-z0-9]+-\d+-\d+)\|\s*(.*)', f); id_, f = m.groups() if m else (aula, f)
        a = biblia.aula(id_, '', [x['texto'] for x in C if x['de'] == robo]) if id_ else None
        t = time.time(); Q, _ = aprende.pela_mesa(f, robo, casa.mesa('dono'), quem='dono', aula=a); x = aprende.lida(f, Q[0], quem='dono', aula=a); d = intelecto.ultima()
        por, nome = aprende.resolve_de(x, f); r = aprende.pronta(Q[0], f, conta=False, quem='dono', aula=a if Q[0] in casa.SO_DO_DONO else None); fala = (r or {}).get('resposta') or ''
        if not fala and x and ferramentas.so_le((x.get('resolve') or {}).get('passos')):
            sys.path.insert(0, casa.robo('argus', 'motor')); import pede_stella; K = []; fala = (pede_stella._segue_a_memoria(f, x, None, K, quem='ARGUS') or {}).get('texto') or ''; d += ' | ' + ' | '.join(K); por = por if fala else 'sobe'
        fez = '' if por != 'ferramenta' or fala or ferramentas.so_consulta(nome, Q[0], a) else ('A SESSÃO FAZ, com %s' if ferramentas.da_sessao(nome) else 'FAZ JÁ: %s') % nome
        log('\n"%s"%s → %s · %s · %s · %.1f s\n     %s\n     %s' % (f, ' [%s]' % id_ if id_ else '', ' e '.join(Q).upper(), nome or por or 'sem marca', x['assunto'] if x else 'nenhuma ficha', time.time() - t, d, fez or fala or 'SOBE à cabeça (%s)' % intelecto.ultima()[-160:]))
        C += [{'em': '%06d' % i, 'lugar': 'sala', 'de': q, 'texto': tx, 'caso': {'quem': 'dono', 'degrau': 'Memória' if fala else 'ninguém'}} for q, tx in (('dono', f), (robo, fala or 'Já volto com a resposta, senhor.'))]


if __name__ == '__main__':
    if sys.argv[1:2] == ['le']: le([x for x in sys.argv[2:] if not x.startswith(('robo=', 'aula='))], **dict(x.split('=', 1) for x in sys.argv[2:] if x.startswith(('robo=', 'aula='))))
    else: mede()
