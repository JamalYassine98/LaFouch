"""AS PROVAS DA FOLHA: o que o professor leu e aceitou passa por aqui antes de ser dela.

    separa a leva por tipo → ◇ tem aula? a prova da aula (prova_da_aula; com o professor na sala, ele ajusta uma cópia do livro quando ela erra) · ◇ tem conversa? a da conversa
    (prova_da_conversa) · ◇ tem dúvida respondida? a da escolha de ficha (prova_da_escolha), as duas de LEVA em LEVA · ◇ tem regra? a da regra (prova_da_regra)
    → de cada linha: entra (entra_na_memoria.da_folha) e sai da folha, ou volta com o que ela errou (depois_da_prova)

As aulas primeiro, que são poucas; as regras por último. Mandaram parar: para ali, e o que já entrou fica. Uma prova que cai não leva as outras: a linha dela espera, e diz por quê.
O que se aprende na conversa faz a prova ao chegar (na_porta). É a página "ESCOLHE A PROVA DE CADA UMA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import collections, json
import ajusta_o_livro, prova_da_aula, prova_da_regra, entra_na_memoria, folha
from depois_da_prova import espera, na_folha, tira, volta

LEVA = 40                       # quantas conversas são provadas, e entram, de cada vez: parar no meio não perde o que já passou
TIPOS = ('aula', 'frase', 'gaveta', 'regra')


def separa(so=None):
    """as linhas que o professor aceitou → (as aulas, as conversas, as dúvidas respondidas, as regras). so = só as destes ids"""
    F = [x for x in folha.esperam(lidas=True) if so is None or x['id'] in so]; return tuple([x for x in F if x['novo'].get('tipo') == t] for t in TIPOS)


def _caiu(e): return 'a prova caiu, e a linha espera o próximo estudo (%s: %s)' % (type(e).__name__, str(e)[:160])


def faz_as_provas(log=print, so_ver=False, para=None, so=None, ajusta=None):
    """ajusta = o professor, que ajusta uma cópia do livro em que ela errou (ajusta_o_livro.faz); só quem está no estudo da folha o chama
    → {'aulas': [a nota de cada uma], 'frases', 'duvidas': a conta das conversas e a das dúvidas, 'linhas', 'entram', 'voltam', 'ficam', 'tocados', 'perguntas': a das regras}; None numa das
    três primeiras = mandaram parar ali. so_ver = só as regras fazem a prova, e nada entra na memória"""
    import prova_da_conversa, prova_da_escolha
    aulas, conversas, duvidas, regras = separa(so); conta = {}
    if aulas and not so_ver:
        conta['aulas'] = as_aulas(aulas, para, log, ajusta)
        if None in conta['aulas']: return conta
    for nome, linhas, prova, entra, sai in (('frases', conversas, prova_da_conversa.prova, entra_na_memoria.as_conversas, _a_conversa_que_nao_passou), ('duvidas', duvidas, prova_da_escolha.prova, as_duvidas, _a_duvida_que_nao_passou)):
        if not linhas or so_ver: continue
        conta[nome] = de_leva_em_leva(linhas, prova, entra, sai, para, log)
        if conta[nome] is None: return conta
    return dict(as_regras(regras, log, so_ver) if regras else {'linhas': 0}, **conta)


# ── AS AULAS ───────────────────────────────────────────────────────────────────────────────

def as_aulas(aulas, para, log, ajusta=None):
    """uma por uma → [a nota (prova_da_aula.prova), com o título e onde ela ficou, ou None: mandaram parar]"""
    R = []
    for it in aulas:
        try: p = prova_da_aula.prova(it['novo'], para, log, ajusta)
        except Exception as e: p = {'passou': False, 'certas': 0, 'antes': 0, 'total': 0, 'piorou': 0, 'copias': [], 'errou': [], 'caiu': _caiu(e)}
        R.append(p)
        if p is None: break
        p['titulo'] = it['novo'].get('titulo') or it['pergunta']; p['ajuste'] = bool(it['novo'].get('ajusta')); fica = espera(p['caiu']) if p.get('caiu') else _a_aula_fica(it, p, com_o_professor=bool(ajusta))
        p.pop('copia', None); na_folha({it['id']: fica}); log('a aula "%s": %s' % (p['titulo'], json.dumps(p, ensure_ascii=False)))      # (a cópia inteira já está guardada)
    return R


def _a_aula_fica(it, p, com_o_professor):
    """o que se faz com a linha da aula, pela prova dela (p). A cópia que a fez acertar mais, sem perder nada, é guardada: é dela que se parte dali em diante"""
    copia = {'arquivo': ajusta_o_livro.guarda(it['novo'], p['copia']), 'copia': True, 'ajusta': False} if p.get('copia') else {}; nota = '%d de %d (antes %d)' % (p['certas'], p['total'], p['antes'])
    if p['passou']:
        try: p['onde'] = entra_na_memoria.a_aula(dict(it['novo'], **copia))['onde_parou']; return tira(p['onde'])
        except Exception as e: p['preso'] = True; p['onde'] = 'passou na prova, mas não consegui pôr na escola (%s): tento de novo no próximo estudo' % str(e)[:160]; return espera(p['onde'], **copia)
    if p['ajuste'] and p['total'] and not p['errou']: p['onde'] = 'ela já acerta tudo com o livro de hoje: não há o que ajustar'; return tira(p['onde'])
    if p['total'] and (p.get('sem_professor') or not com_o_professor): p['onde'] = 'a escola: %s; %s' % (nota, 'o professor não respondeu, e a linha espera' if p.get('sem_professor') else 'espera o professor ajustar uma cópia do livro'); return espera(p['onde'], errou=p['errou'], **copia)
    porque = '; '.join(c['causa'] for c in p['copias'] if c.get('causa') and not c.get('ficou'))[:300]; tentou = '%d cópia%s ajustada%s pelo professor' % (len(p['copias']), *['s' * (len(p['copias']) > 1)] * 2) if p['copias'] else ''
    p['onde'] = 'a escola: %s%s%s' % (nota, '; %s, e não bastou' % tentou if tentou else '', ' (%s)' % porque if porque else '') if p['total'] else p['errou'][0]['disse']
    if p['ajuste']: return tira(p['onde'] + ': fica o livro de hoje', 'recusada')
    def ao_senhor(x): espera(p['onde'], errou=p['errou'], **copia)(x); x['estado'] = 'dono'
    return ao_senhor


# ── AS CONVERSAS E AS DÚVIDAS RESPONDIDAS ───────────────────────────────────────────────────────

def de_leva_em_leva(linhas, prova, entra, sai, para, log):
    """de LEVA em LEVA: as que passaram entram juntas na memória (entra), e as outras saem ou voltam (sai) → a conta de todas, ou None: mandaram parar no meio (o que já entrou fica)"""
    import aula_ao_vivo; from intelecto import modelo
    T = collections.Counter(linhas=len(linhas), entram=0, voltam=0, esperam=0, certas=0, de=0, perguntas=0, fichas=0, licoes=0)
    with modelo.ligado(log):
        for i in range(0, len(linhas), LEVA):
            L = linhas[i:i + LEVA]
            with aula_ao_vivo.a_vez(para, log) as minha:
                try: p = prova(L, para or (lambda: False), log) if minha else None
                except Exception as e: p = {'entram': [], 'voltam': {}, 'esperam': {x['id']: _caiu(e) for x in L}}; log(_caiu(e))
            if p is None: return None
            r = entra(p['entram']) if p['entram'] else {}; de = {x['id']: x for x in L}
            na_folha({**{x['id']: tira('na memória: passou na prova') for x in p['entram']}, **{id_: sai(de[id_], E) for id_, E in p['voltam'].items()}, **{id_: espera(porque) for id_, porque in p['esperam'].items()}})
            T.update({k: len(p[k]) for k in ('entram', 'voltam', 'esperam')}); T.update({k: p.get(k) or 0 for k in ('certas', 'de', 'perguntas')}); T.update({k: r.get(k) or 0 for k in ('fichas', 'licoes')})
            log('até aqui: %d de %d provadas · %d na memória' % (min(i + LEVA, len(linhas)), len(linhas), T['entram']))
    return dict(T)


def as_duvidas(linhas):
    for x in linhas: entra_na_memoria.da_folha(x)
    return {'fichas': len({x['novo'].get('certa') for x in linhas})}


def _a_conversa_que_nao_passou(x, errou): return volta('a escola: não reconheceu — %s' % errou[0]['disse'][:120], errou)


def _a_duvida_que_nao_passou(x, errou):
    """ler de novo não a muda: com a frase dentro, ela ainda escolhe outra. O que o senhor respondeu volta a ele, com o porquê"""
    porque = 'a escola: com a frase na ficha, ela ainda não acerta — "%s": %s' % (errou[0]['caso'][:80], errou[0]['disse'][:160]); return tira(porque, 'dono' if x['novo'].get('de') == 'dono' else 'recusada')


# ── AS REGRAS ───────────────────────────────────────────────────────────────────────────────

def as_regras(regras, log, so_ver=False):
    """todas juntas → {'linhas', 'entram', 'voltam', 'ficam', 'tocados', 'perguntas'}: quantas"""
    try: r = prova_da_regra.prova(regras, log)
    except Exception as e:
        log(_caiu(e))
        if not so_ver: na_folha({x['id']: espera(_caiu(e)) for x in regras})
        return {'linhas': len(regras), 'entram': 0, 'voltam': 0, 'ficam': len(regras), 'tocados': 0, 'perguntas': 0, 'caiu': _caiu(e)}
    conta = {'linhas': len(regras), **{k: len(r[k]) for k in ('entram', 'voltam', 'ficam')}, 'tocados': r['tocados'], 'perguntas': r['perguntas']}
    if so_ver: return conta
    fica = {i: _a_regra_fica(*e) for i, e in r['ficam'].items()}
    for it in r['entram']: e = entra_na_memoria.da_folha(it, estado=prova_da_regra.estado(it)); fica[it['id']] = _a_regra_fica(e['estado'], e.get('onde_parou'))
    for id_, errou in r['voltam'].items(): fica[id_] = volta('a escola: piorou em %s' % ', '.join(x['caso'] for x in errou), errou)
    na_folha(fica); return conta


def _a_regra_fica(estado, porque): return volta(porque) if estado == 'pulou' else tira(porque, estado)      # (pulou: a bibliotecária precisa da leitura do professor)


# ── O QUE SE APRENDE NA CONVERSA ────────────────────────────────────────────────────────────────

def na_porta(id_, log=print):
    """FAZ A PROVA AO CHEGAR, sem esperar a folha encher: o que a cabeça ensinou numa fala, e a resposta que o senhor elogiou. Só o Intelecto que já está ligado, e só as perguntas desta linha; sem ele
    aqui, ou se não passou, ela espera na folha com as outras → a linha como ficou ('feito': já está na memória)"""
    from intelecto import modelo
    if modelo.vivo(): faz_as_provas(log, so={id_})
    return next((x for x in folha.le() if x.get('id') == id_), {})
