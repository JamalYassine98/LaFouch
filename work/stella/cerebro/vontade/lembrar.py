"""LEMBRAR: o que volta à mesa dela. O que ELE disse volta como ele disse. O que ELA disse volta CONTADO ("disse que gosto de chuva, e perguntei se ele gosta"), e nunca com as palavras prontas: o que
está pronto na mesa, ela copia (dono 31/12). Quer as palavras? É ela que escolhe reler.

    a_conversa: A CONVERSA ATÉ AQUI · ainda_quer: O QUE ELA AINDA QUER, por um caminho só, o caderno
    da_fala: O RESTO DO FIO DA CONVERSA. O fio leva só o último vaivém; o resto vem da memória, e a bibliotecária o procura como procura as fichas: pela fala dele e pelo assunto de antes
    busca: no tempo livre, pelo que ela disse que quer lembrar. "Nada": ninguém procura
    Os dois vão ao histórico, às aulas, ao que ela aprendeu com quem pensa mais fundo, ao diário e ao que o senhor achou. As aulas, o diário e o que ele achou são só dela"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import re
from . import diario

CABE = 300                      # da fala dela que ninguém contou (a de um motor, ou de antes de 01/01), só o começo volta
ESCOLHI, RESPONDI = ' Escolhi: ', ' Respondi: '      # as partes do que fica guardado com a fala (casos_da_conversa: pensou)
E_EU = '" e eu respondi: '      # onde, na linha do histórico, acaba o que é dele (o_que_foi_dito)
SO_MINHA = re.compile(r'(?:\[\d+\] )?(?:no histórico da conversa, em [^,]*, eu respondi: |o que eu respondi em \[)')      # a linha que é toda dela


def vazio(t): return str(t or '').strip(' ."').lower() in ('', 'nada')


# ── O QUE FICA DE UMA FALA DELA, e como volta ──────────────────────────────────────────────────────

def o_que_fica(penso='', escolhi='', disse=''):
    """▤ O PENSAMENTO FICA, com a fala: o que ela achou · o que escolheu, e ainda vale (o segredo da brincadeira, o nome que deu) · o que respondeu, contado"""
    return ''.join(x + diario.com_ponto(t) for x, t in (('', penso), (ESCOLHI, escolhi), (RESPONDI, disse)) if not vazio(t)).strip()


def separa(pensou):
    """→ (o que ela achou, o que escolheu, o que respondeu): o contrário de o_que_fica"""
    m = re.fullmatch(r'(.*?)(?:(?:^| )Escolhi: (.*?))?(?:(?:^| )Respondi: (.*))?', str(pensou or ''), re.S); return tuple(x or '' for x in m.groups())


def a_conversa(fio):
    """A CONVERSA ATÉ AQUI, como fica na cabeça de quem conversou → (o texto, a última fala dela inteira: só volta se ela quiser reler). fio = fio_da_conversa.fio: o que ela pensou vem antes do que disse"""
    L, disse, minha = [], '', ''
    for q, t in fio:
        if q.startswith('o que o robô pensou'): penso, escolhi, disse = separa(t); L += ['eu pensei: ' + penso] * bool(penso) + ['eu escolhi, e ele não sabe: ' + escolhi] * bool(escolhi)
        elif q == 'robô': L.append('eu respondi: ' + (disse or '"%s"' % _o_comeco(t))); disse, minha = '', t
        elif q.startswith('robô,'): L.append('ele apontou agora esta fala minha, e é a ela que ele responde: "%s"' % t)
        elif q.startswith('o que o robô'): L.append('eu fiz: ' + t)
        else: L.append('ele disse: "%s"' % t if q == 'dono' else 'um cliente disse: "%s"' % t if q == 'cliente' else '%s disse: "%s"' % (casa.o_a(q), t) if q.lower() in casa.oficios() else '%s: %s' % (q, t))
    return '\n'.join(L), minha


def _o_comeco(t): return t if len(t) <= CABE else (diario.inteira(t[:CABE]) or t[:CABE]) + ' (…)'


def da_fala(frase, robo, fio=(), CX=None, mede=lambda nome, faz: faz()):
    """O RESTO DO FIO → [uma frase por lembrança], antes de ela pensar: pela fala dele e, para a que só continua ("tem outro?"), pelo assunto de antes. O que já está no fio não vem outra vez: ali a fala dela
    está contada, e daqui voltaria com as palavras prontas"""
    import bibliotecaria, o_que_foi_dito; antes = bibliotecaria.o_assunto_de_antes(robo)
    ditas = ['"%s' % t[:60] if len(t) > 60 else '"%s"' % t for t in (' '.join(str(t).split()) for q, t in fio if not q.startswith('o que o robô')) if t]
    do_historico = lambda *que: [y for y in (sem_palavras_prontas(x) for x in o_que_foi_dito.acha(*que, robo=robo) if not any(t in x for t in ditas)) if y]
    return list(dict.fromkeys(mede('o histórico', lambda: do_historico('', frase) + (do_historico(antes)[-1:] if antes else [])))) + (_do_que_e_dela(frase, CX, mede) if robo == casa.STELLA else [])


def sem_palavras_prontas(x):
    """a resposta dela que ninguém contou (a de antes de 01/01) não vem: fica só o que é dele"""
    return so_o_que_nao_e_meu(x) if 'eu respondi: "' in x else x


def _do_que_e_dela(t, CX, mede=lambda nome, faz: faz()):
    """as aulas que estudou, o que aprendeu com quem pensa mais fundo, o diário, e o que o senhor achou: só da Stella"""
    import bibliotecaria; return mede('as aulas', lambda: bibliotecaria.estudou(t)) + mede('o que aprendeu', lambda: diario.aprendido(t, CX)) + mede('o diário', lambda: diario.lembra(t, CX)) + mede('o que ele achou', lambda: o_que_ele_achou(t))


def so_o_que_nao_e_meu(x):
    """a linha do histórico, só com o que é dele; '' = é toda dela. É também o que serve de fonte: uma invenção dela voltava como lembrança"""
    dele, eu, _ = x.partition(E_EU); return dele + '" (e eu respondi)' if eu else '' if SO_MINHA.match(x) else x


# ── O QUE ELA AINDA QUER ────────────────────────────────────────────────────────────────────────

def ainda_quer(P):
    """um caminho só: o que está aberto no caderno → [(a página, como ela o lê)]: o que pediu · o que ele deixou, e ninguém fez ainda · o que guardou para quando ele falasse com ela"""
    dia = lambda p: '%s/%s' % (p['em'][8:10], p['em'][5:7]); diz = lambda p: 'pedi ao senhor em %s, e ele %s' % (dia(p), {'sim': 'deixou; ainda não foi feito', 'ainda não': 'respondeu: ainda não'}.get(p.get('resposta'), 'ainda não respondeu'))
    return [(p, '"%s" (%s)' % (p['tinta'], diz(p))) for p in (diario.aberto(P), diario.deixou(P)) if p and not p.get('feito')] + [(g, '"%s" (guardei em %s, para quando o senhor falasse comigo)' % (g['tinta'], dia(g))) for g in diario.esperam(P)]


def para_entender(CX=None):
    """vai na ficha dela, à leitura da fala: o “sim” dele pode ser a resposta do que ela pediu"""
    L = [t for _, t in ainda_quer(diario.paginas(CX))]; return '\n\n### O que a Stella ainda quer, e está à espera dele\n- %s' % '\n- '.join(L) if L else ''


# ── VAI À MEMÓRIA ────────────────────────────────────────────────────────────────────────────

def busca(quis, ela=True, robo=casa.STELLA, CX=None):
    """NO TEMPO LIVRE → [uma frase por lembrança]"""
    import o_que_foi_dito
    t = str(quis.get('lembrar') or '').strip(' ."')
    return [] if vazio(t) else o_que_foi_dito.acha(t, robo=robo) + (_do_que_e_dela(t, CX) if ela else [])


def o_que_ele_achou(t, n=2, ultimos=80):
    """COMO TERMINOU: o que o senhor achou do que ela respondeu, com as palavras dele, quando o assunto é o que ela quer lembrar"""
    import bibliotecaria, conversa
    T = ['em %s/%s, sobre "%s", o senhor %s do que eu respondi%s' % (c['em'][8:10], c['em'][5:7], str((c.get('assunto') or [c['pedido']])[0])[:80], 'gostou' if c['veredito'] == 'bom' else 'não gostou', ': ele disse "%s"' % c['porque'] if c.get('porque') else '')
         for c in conversa.casos(casa.STELLA) if c.get('veredito') in ('bom', 'ruim') and c.get('em')][-ultimos:]
    return [T[i] for i in bibliotecaria.perto(T, t, n)]
