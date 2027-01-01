"""ENTRA NA MEMÓRIA: o que passou na escola sai da folha para o lugar que é dele; e o que foi colhido vira ficha. Aqui não se prova nada: quem prova, antes, é a escola
(escola/provas_da_folha); e quem diz ONDE cada coisa fica é a bibliotecária (saber_novo).

    da_folha(a linha) → ◇ é uma aula? vai à matéria dela (a_aula) · uma conversa? (as_conversas) · uma dúvida respondida? ensina o Intelecto (a_duvida) · uma regra? (a_regra)
    o colhido: a colheita que está no projeto (a_colheita) · o que o programa cumpre (na_hora) → as fichas, com as respostas prontas; o que a memória não decide sozinha vai à folha

A memória é a que estiver valendo: a de verdade, ou a de ensaio da escola. É a página "folha_sai" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, time, zlib
import folha


# ── DA FOLHA ────────────────────────────────────────────────────────────────────────────

def da_folha(item, estado='provada'):
    """→ {'estado': 'feito' | 'recusada' (a memória já diz isso) | 'pulou' (volta ao professor) | 'dono' (ele decide), 'licao', 'onde_parou'}. estado = 'provada' pela escola, ou
    'pendente': a área não tem prova, e o dono olha"""
    novo = item['novo']; tipo = novo.get('tipo')
    if tipo == 'aula': return a_aula(novo)
    if tipo == 'frase': r = as_conversas([item]); return {'estado': 'feito', 'onde_parou': 'na memória: %d jeitos, %d respostas colhidas (só como resposta pronta)' % (len(novo['colhido'].get('jeitos') or []), r['licoes'])}
    if tipo == 'gaveta': return a_duvida(item)
    return a_regra(item, estado)


def a_aula(novo):
    """a aula vai à pasta da matéria; e as conversas que ela traz vão à folha: cada uma tem a prova dela"""
    import depois_da_prova
    onde = depois_da_prova.guarda_a_aula(novo); n = folha.poe_frases([dict(x, prioridade=1) for x in json.load(open(novo['arquivo'], encoding='utf-8')).get('conversa') or []], de=novo.get('de') or 'stella')
    return {'estado': 'feito', 'onde_parou': 'na escola: %s%s' % (onde, ' · %d situações de conversa na folha' % n if n else '')}


def a_duvida(item):
    """a aula ao Intelecto: a frase É da certa, e NÃO É das outras. Com a resposta que o senhor elogiou, ela vira também resposta pronta"""
    import fichas, licoes
    novo = item['novo']
    if novo.get('resposta'): l = licoes.ensina_resposta(item['area'], novo['jeito'], novo['resposta'], de=novo['de'], assunto=novo['certa'], prova=novo.get('prova')); return {'estado': 'feito', 'onde_parou': 'na memória: responde "%s" em "%s"' % (l['resposta'][:80], l['assunto'])}
    n = fichas.ensina(novo['jeito'], novo.get('certa'), list(novo.get('nao') or []), de=novo['de'])
    return {'estado': 'feito', 'onde_parou': '%s — %d aula(s) ao intelecto' % ('é "%s"' % novo['certa'] if novo.get('certa') else 'nenhuma delas', n)}


def a_regra(item, estado):
    """a regra, no lugar que a bibliotecária dá: entra · troca a velha, e leva o texto dela (dá para desfazer) · fica de fora · volta ao professor · é do dono"""
    import cadernos, licoes, saber_novo
    novo = item['novo']; r = {}
    def guarda_(L):
        faz, velha, texto, porque = saber_novo.regra(L, item['area'], novo['texto'], novo.get('guarda')); r.clear()
        if faz not in ('entra', 'troca'): r.update(estado={'fica': 'recusada', 'dono': 'dono'}.get(faz, 'pulou'), onde_parou=porque); return None
        fonte, mais = novo.get('fonte', ''), {}
        if faz == 'troca':
            mais['aprimora'] = velha['texto']; fonte = fonte + ' | ' + velha.get('fonte', '')
            if estado == 'provada': L[:] = [l for l in L if l is not velha]
        nova = licoes.ensina(item['area'], texto, de=novo['de'], assunto=item.get('assunto', ''), fonte=fonte, L=L, toca=list(novo.get('toca') or []), item=item['id'], estado=estado, **mais)
        r.update(estado='feito', licao=nova['texto'], onde_parou=('pendente: a área sem prova' if estado == 'pendente' else 'provada pela escola') + ' · ' + porque); return L
    cadernos.muda('licoes.jsonl', guarda_); return r


def as_conversas(itens):
    """as situações de conversa, todas numa gravação só, cada uma no lugar que a bibliotecária dá → o que se contou (colhido)"""
    import saber_novo
    return colhido([saber_novo.frase(dict({k: v for k, v in it.items() if k != 'novo'}, colhido=it['novo']['colhido'], de_onde='estudo', em=_agora()), it['novo'].get('guarda')) for it in itens])


# ── O COLHIDO ───────────────────────────────────────────────────────────────────────────

def _agora(): return time.strftime('%Y-%m-%dT%H:%M:%S')


def colhido(novos):
    """as situações colhidas → as fichas e as respostas prontas (atendimento.colhe). O que a memória não decide sozinha fica à parte, na folha (folha.poe_colhidas): o jeito que serve a várias situações, a
    situação sem categoria, e a marcada para o dono olhar → {'fichas', 'licoes', 'duvidas', 'estudo': quantas foram à folha}"""
    import atendimento, saber_novo
    entram, fora = [], []
    for x in novos: (fora if x.get('ao_dono') or x.get('categoria') == saber_novo.SEM_ETIQUETA else entram).append(x)
    r = atendimento.colhe(entram); r['estudo'] = folha.poe_colhidas(r['duvidas'], fora); return r


def a_colheita(pasta):
    """A COLHEITA DO PROJETO, <pasta>/<ofício>/<categoria>.jsonl: só as do atendimento, e as de perigo. Com o dono, os robôs não usam ficha de situação → o que se contou (colhido)"""
    import atendimento, estantes
    N = []
    for p in sorted(glob.glob(os.path.join(pasta, '*', '*.jsonl'))):
        if os.path.basename(os.path.dirname(p)) == 'estudo': continue      # (os vereditos da escola: não são conversa)
        for l in open(p, encoding='utf-8'):
            x = json.loads(l)
            if x.get('oficio') not in folha.AREAS or not x.get('respostas'): continue
            if x.get('para') == 'dono' and x.get('grupo') != estantes.PERIGO: continue
            N.append({'id': 'colheita-%d' % (zlib.crc32(('%s|%s|%s' % (x['oficio'], x.get('lingua'), x.get('situacao'))).encode()) % 10 ** 9),
                      'area': x['oficio'], 'pergunta': x.get('assunto') or x.get('situacao'), 'assunto': x.get('assunto') or '', 'situacao': x.get('situacao'),
                      **{c: x.get(c) for c in atendimento.DA_COLHEITA}, 'em_palavras': (x.get('assunto') or '').strip()[:120] or None,
                      'colhido': {'jeitos': x.get('jeitos') or [], 'respostas': x['respostas']}, 'de': 'colheita', 'de_onde': x.get('de_onde'),
                      'julgado': False, 'ao_dono': x.get('ao_dono'), 'em': _agora()})
    return colhido(N)


def na_hora(linhas):
    """AS SITUAÇÕES QUE O PROGRAMA CUMPRE (as da Bíblia: fonte/as_ferramentas.FAZ) entram sem esperar na folha: sem elas, o Intelecto não tem o que reconhecer. Quem as confere é a conferência
    da conversa (escola/medir.py le) → o que se contou (colhido)"""
    import saber_novo
    return colhido([saber_novo.frase({**{c: x.get(c) for c in ('situacao', 'lingua', 'para', 'categoria', 'grupo', 'resolve')}, 'id': 'na-hora-%d' % (zlib.crc32((x['oficio'] + x['lingua'] + x['situacao']).encode()) % 10 ** 9), 'area': x['oficio'],
                    'pergunta': x['assunto'], 'assunto': x['assunto'], 'em_palavras': x['assunto'][:120], 'colhido': {'jeitos': x['jeitos'], 'respostas': x['respostas']}, 'de': 'colheita', 'de_onde': 'o que a fonte faz', 'em': _agora()}) for x in linhas])
