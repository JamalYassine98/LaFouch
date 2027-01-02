"""✎ OS CASOS: o que o dono pediu, o que lhe responderam, o que foi feito e o que ele achou. O caso mora na conversa (a fala de quem respondeu o leva); aqui se guarda, se lê e se julga.

    a resposta saiu → guarda            o dono reagiu → veredito (quem diz é o Intelecto, que leu a fala dele ao lado da resposta: intelecto.julgou)
        é da voz     → da_voz: a escola da voz reaprende com o ouvido dele
        bom          → o que se fez fica aprendido: num pedido igual, quem pensa já sabe como (a_licao) · se foi uma ficha que respondeu, a frase vira jeito de dizê-la; a resposta de um motor vira resposta pronta
        ruim         → aquele jeito não volta; a resposta que a memória aprendeu sozinha sai de uso; e “você entendeu errado” ensina que a frase não é daquela ficha
        bom ou ruim  → a escada sabe que motor acertou, e a ficha guarda (ou esquece) o que a resolveu
        misto        → não ensina nada: falta resolver"""
import json, os, re, time
import casa, aviso, cadernos, fichas, intelecto, licoes
from intelecto import palavras

NINGUEM = 'ninguém'                 # o cérebro estava fora, e ninguém respondeu: dito no caso, nunca deduzido
SEM_MOTOR = ('Memória', NINGUEM, 'Escada', 'Ferramenta', 'Vontade')        # quem respondeu sem motor: não ensina motor, nem vira resposta pronta


LEU = 3000                          # quanto do que uma consulta trouxe fica com o caso: uma pesquisa inteira


# ── guardar e ler ───────────────────────────────────────────────────────────────────────────────

def guarda(robo, pedido, tela, resposta, acao=None, resultado=None, em=None, estranhos=None, degrau=None, juntou=None, lugar='reuniao', consultas=None, gaveta=None, herdou=False, tipo=None, hesitou=None, licao=None, pensou=None, quis=None, *, quem):
    """o pedido e o que aconteceu, na conversa, numa gravação só → o id do caso.
    resultado = o que a mão contou · estranhos = o que a conferência não achou na fonte (vai ao estudo) · degrau = quem respondeu · juntou = os pedaços de uma resposta juntada · tipo = o que o motor disse que era ·
    consultas = as que a resposta usou (ela muda com o dia): o nome, ou (o nome, o que trouxe), e aí fica também o que se LEU, com a fonte e onde parou · gaveta = a ficha que o Intelecto leu; herdou = ela veio da fala de antes · hesitou = as fichas da dúvida dele · licao = a que respondeu (a reclamação
    desfaz essa) · pensou = o que ele pensou antes de falar · quis = o que ele queria · quem = por onde a fala chegou ('dono' ou 'cliente'): diz quem a recebeu, nunca o texto dela"""
    agora = time.time(); c = {'id': '%s-%d' % (robo, int(agora * 1000)), 'tela': tela, 'acao': acao, 'resultado': (resultado or '')[:200], 'veredito': None}
    if estranhos: c['estudar'] = list(estranhos)[:6]
    if degrau: c['degrau'] = str(degrau)[:40]
    if juntou: c['juntou'] = [str(x)[:200] for x in juntou][:6]
    if tipo: c['tipo'] = str(tipo)[:20]
    if consultas:
        C = [x if isinstance(x, (tuple, list)) else (x, '') for x in consultas][:6]; c['consultas'] = [str(n)[:40] for n, _ in C]; leu = [[str(n)[:40], str(t)[:LEU]] for n, t in C if t]
        if leu: c['leu'] = leu
    if gaveta and herdou: c['herdou'] = True
    if hesitou: c['hesitou'] = [str(x)[:120] for x in hesitou][:2]
    c['quem'] = str(quem)[:20]
    if pensou: c['pensou'] = str(pensou)[:700]
    if quis: c['quis'] = str(quis)[:300]
    if licao: c['licao'] = licoes.nome(licao)
    c.update(_o_que_leu(pedido))
    if gaveta: c['gaveta'] = str(gaveta)[:120]
    em = em or time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(agora)) + '.%03d' % (int(agora * 1000) % 1000)        # em milésimos, como o id: dois casos nunca são o mesmo
    cadernos.a_conversa().lembra(robo, lugar, em, pedido or '', resposta or '', caso=c); return c['id']


def _o_que_leu(pedido):
    """o assunto que o Intelecto leu nesta fala, e se ela o continua: é com ele que se faz o fio da conversa · e o que ele entendeu: se a resposta só chega depois, ou o PC religa, não se lê outra vez (leitura.volta)"""
    try: a, leu = intelecto.assunto(pedido), intelecto.o_que_fica(pedido); return dict({'assunto': [str(a[0])[:80], bool(a[1])]} if a else {}, **({'leu': leu} if leu else {}))
    except Exception: return {}


def leu_depois(robo, em, pedido):
    """A LEITURA INTEIRA CHEGOU, e a resposta já está guardada: o caso dela (pela hora) ganha o assunto e o que o Intelecto disse"""
    L = _o_que_leu(pedido); return bool(L) and cadernos.a_conversa().no_caso(robo, lambda x: x.get('em') == em, **L)


def todos(robo=None):
    """os casos de um robô, ou os de todos os que ensinam (a conversa que é só do dono fica fora), na ordem: cada um com o pedido, a resposta e o veredito"""
    return sorted((c for r in ([robo] if robo else casa.ensinam()) for c in cadernos.a_conversa().casos(r)), key=lambda c: c.get('em') or '')


EXEMPLOS = 3


def exemplos(robo, pergunta):
    """os casos parecidos que o dono julgou, para o motor: os bons a seguir, os ruins a não repetir"""
    q = palavras(pergunta)
    if not q: return ''
    def nota(c): return len(q & palavras(c.get('pedido')))
    C = sorted((c for c in todos(robo) if c.get('veredito') in ('bom', 'ruim')), key=nota, reverse=True)[:EXEMPLOS]
    return '\n'.join('- %s: o dono pediu "%s" na tela %s → %s%s' % ('DEU CERTO' if c['veredito'] == 'bom' else 'DEU ERRADO (não repita)', c['pedido'][:120], c.get('tela') or '?',
                     (c.get('resultado') or c.get('resposta'))[:140], ('; o dono disse: "%s"' % c.get('porque', '')[:100]) if c['veredito'] == 'ruim' else '') for c in C if nota(c) > 0)


# ── o dono reagiu ───────────────────────────────────────────────────────────────────────────────

BOM = ('exatamente', 'excelente', 'perfeito', 'muito bem', 'isso mesmo', 'isso aí', 'certo', 'ótimo', 'otimo', 'parabéns', 'gostei', 'maravilha')
RUIM = ('não fez', 'nao fez', 'não é isso', 'nao e isso', 'errado', 'errou', 'mentira', 'inventou', 'me ignora', 'ignorando', 'não apertou',
        'nao apertou', 'não tocou', 'nao tocou', 'não funcionou', 'nao funcionou', 'burro', 'pior', 'bugado', 'bugou',
        'não entendeu', 'nao entendeu', 'não entendi o que', 'burrinho')


def julga(texto):
    """a fala do dono julga a última resposta? → 'bom' · 'ruim' · 'misto' ("obrigado, mas ainda não resolveu") · None"""
    return _o_que_diz(texto, intelecto.julgou(texto))


def _o_que_diz(texto, leu):
    """quem diz é o Intelecto, que leu a fala com a resposta ao lado: um “sim” responde, e não elogia. Ele não leu (a nuvem): a reserva, as palavras, e a ruim ganha da boa"""
    if leu is not None: return leu.get('veredito')
    t = ' %s ' % (texto or '').lower()
    if any(r in t for r in RUIM): return 'ruim'
    return 'bom' if any(re.search(r'\b%s\b' % re.escape(b), t) for b in BOM) else None


def veredito(robo, texto, cita=None):
    """O DONO REAGIU: a fala dele julga o último caso deste robô, uma vez só, e ensina. cita = a hora da fala que ele arrastou para responder: julga-se aquela → o veredito, ou None"""
    leu = intelecto.julgou(texto)
    if leu and leu.get('da_voz'): return da_voz(robo, _o_julgado(robo, cita), leu['da_voz'], texto)
    v = _o_que_diz(texto, leu); c = _o_julgado(robo, cita) if v else None
    if not c or c.get('veredito') is not None: return None
    cadernos.a_conversa().julgou(robo, c['id'], v, (texto or '')[:200])
    if v == 'bom': _o_elogio_ensina(robo, c, leu)
    if v == 'ruim': _a_reclamacao_desfaz(robo, c, leu)
    if v in ('bom', 'ruim'): _a_escada_aprende(c, v); _o_que_a_resolveu(c, v)
    return v


def _o_julgado(robo, cita):
    """o último caso; ou, se ele arrastou uma fala, o último até a hora dela"""
    C = [c for c in todos(robo) if not cita or (c.get('em') or '') <= cita]; return C[-1] if C else None


def _e_um_jeito(c): return c.get('gaveta') and not c.get('herdou') and c.get('pedido')         # a ficha foi lida nesta fala: a que veio da conversa de antes não é um jeito de dizê-la


def _o_elogio_ensina(robo, c, leu):
    """a frase vira mais um jeito de dizer aquela ficha; e a resposta que um motor pensou vira resposta pronta, só com o elogio que o Intelecto leu ("tudo certo?" tem "certo", e não elogia)"""
    if _e_um_jeito(c): fichas.ensina(fichas.sem_nome(robo, c['pedido']), c['gaveta'], de='dono')
    if (leu or {}).get('veredito') == 'bom' and c.get('pedido') and c.get('degrau') not in (None,) + SEM_MOTOR: licoes.aprende_do_elogio(robo, c['pedido'])


def _a_reclamacao_desfaz(robo, c, leu):
    """a resposta da memória que ela aprendeu sozinha sai de uso; e a frase não é daquela ficha, só quando ele disse que não foi entendido ("você inventou" é a resposta errada, e não a ficha)"""
    if c.get('degrau') == 'Memória': licoes.desaprende(robo, c)
    if _e_um_jeito(c) and (leu or {}).get('erro') == 'entendeu': fichas.ensina(fichas.sem_nome(robo, c['pedido']), nao=[c['gaveta']], de='dono')


def _a_escada_aprende(c, v):
    """o motor que pensou acertou, ou errou, neste tipo de pergunta. Sem o caderno dela, o resto do veredito vale"""
    if c.get('degrau') in (None,) + SEM_MOTOR: return
    try: import escada; escada.anota_dono(c['degrau'], c.get('tipo'), v == 'bom')
    except Exception: pass


IGUAL = .75                         # um pedido é igual a outro: três de cada quatro palavras, nos dois sentidos ("vai na tela de X e tira uma foto"), e a mesma ação


def a_licao(robo, frase):
    """O QUE O DONO JÁ APROVOU PARA UM PEDIDO IGUAL: o que foi feito quando ele disse “bom”, ou a receita do cartão → uma ficha {'assunto', 'resolve'}, ou None. Vale o último julgado: um “errado” depois de um “bom”, e
    aquele jeito não volta. Igual é o que ele disse e a ação que o Intelecto leu: "tenta outra vez" de uma foto não ensina a tentar outra vez uma pesquisa"""
    acao = intelecto.leu(frase).get('acao'); a_mesma = lambda c: intelecto.mesma_coisa(frase, c.get('pedido'), IGUAL) and intelecto.mesma_coisa(acao, (c.get('leu') or {}).get('acao'))
    c = next((c for c in reversed(todos(robo)) if c.get('veredito') in ('bom', 'ruim') and a_mesma(c)), {}); R = como_se_resolve(c) if c.get('veredito') == 'bom' else {}
    if R: return {'assunto': c['pedido'][:120], 'resolve': dict(R, de='dono')}
    return next((f for f in fichas.todas() if (f.get('resolve') or {}).get('de') == 'dono' and f['resolve'].get('passos') and fichas.do_robo(f, robo) and any(intelecto.mesma_coisa(frase, n, IGUAL) for n in f.get('nomes') or ())), None)


def como_se_resolve(c):
    """o que foi feito neste caso, como uma ficha o guarda: os passos, se houve gesto; senão, a última consulta, a que trouxe a resposta → {}: foi só conversa"""
    P, L = como_fez(c), c.get('consultas') or []
    return dict({'ferramenta': 'maos', 'passos': P} if P else {'ferramenta': L[-1]}, em=(c.get('em') or '')[:10], caso=c['id']) if P or L else {}


def _o_que_a_resolveu(c, v):
    """O JEITO QUE RESOLVEU vai à ficha que respondeu. Errou com o que a ficha tinha guardado assim: ela o esquece"""
    R = como_se_resolve(c)
    if not c.get('gaveta') or not R: return
    def na_ficha(A):
        f = fichas.acha(A, c['gaveta']); r = (f or {}).get('resolve') or {}
        if f and v == 'bom': f['resolve'] = R; return A
        if f and v == 'ruim' and r.get('caso') and (r.get('ferramenta') in (c.get('consultas') or []) or r.get('passos')): f.pop('resolve'); return A
    if v == 'bom' or ((fichas.acha(fichas.todas(), c['gaveta']) or {}).get('resolve') or {}).get('caso'): fichas.muda(na_ficha)


def como_fez(c):
    """o que ele fez neste caso, em ordem: as consultas que leu, e os gestos do corpo. O alvo que estava na frase do dono vira "<frase>" (da próxima vez, é o que ele disser); o que não
    estava fica o nome → [os passos], ou []: só leu"""
    a = c.get('acao'); G = [g for g in (a if isinstance(a, list) else [a]) if isinstance(g, dict) and g.get('faz')]
    if not G: return []
    def n(t): return ' '.join(casa.sem_acento(str(t or '').lower()).split())
    frase = n(c.get('pedido')); P = [{'ferramenta': x} for x in (c.get('consultas') or []) if x != 'maos']
    for g in G:
        g = {k: v for k, v in g.items() if k in ('faz', 'tela', 'texto')}
        for k in ('tela', 'texto'):
            if g.get(k) and n(g[k]) and n(g[k]) in frase: g[k] = '<frase>'
        P.append(g)
    return P


def da_voz(robo, c, v, texto):
    """ELE JULGOU A VOZ, e não o que foi dito: cada frase daquela resposta que está no banco de falas vira um pedido à escola da voz, com o que ele achou (cerebro/intelecto/voz/o_que_o_dono_julgou.py).
    Sem a caixa (a nuvem) ou sem o banco: nada → None, sempre: o caso fica sem veredito"""
    if not c or v not in ('bom', 'ruim') or not cadernos.PASTA: return None
    CX = os.path.dirname(cadernos.PASTA); resp = c.get('resposta') or ''
    try: B = json.load(open(os.path.join(CX, 'voz', 'banco-falas.json'), encoding='utf-8'))
    except (OSError, ValueError): return None
    os.makedirs(os.path.join(CX, 'pedidos'), exist_ok=True)
    for et, e in B.items():
        w = os.path.join(CX, 'resultados', str(e.get('pedido') or ''), 'fala.wav')
        if e.get('robo') == robo and e.get('frase') and e['frase'] in resp and os.path.isfile(w):
            i = 'voz-ensina-%s-%d' % (et[:12], int(time.time() * 1000))
            json.dump({'id': i, 'setor': 'voz', 'ensina': {'arquivo': w, 'texto': e['frase'], 'lingua': e.get('lingua') or 'pt', 'fala': v,
                       'motivo': (texto or '')[:200], 'robo': robo}}, open(os.path.join(CX, 'pedidos', i + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
            aviso.acorda()
    return None
