"""⌂ A PORTA DA MEMÓRIA: tudo o que ela aprende e lembra se lê e se grava por aqui, e só por aqui. A memória mora na nuvem; cada máquina tem a sua cópia.

    LER     ◇ acabou de ser lido? o que tem na mão → ◇ ficou algo por mandar? é a vez de gravar → a nuvem (guarda_nuvem.olha) → ◇ respondeu? não: A CÓPIA · sim: JUNTA AS PÁGINAS
    MUDAR   pela vez: lê o que há AGORA, com o que esperava a internet já em cima → ◇ há o que mudar? → manda, "aceite se ninguém mexeu" → ◇ outro gravou no meio? refaz em cima
            → ◇ ela recebeu? não: POR MANDAR · sim: A CÓPIA EM DIA

Ninguém grava um caderno por cima do que há: quem muda diz A MUDANÇA, e ela é feita sobre o que está lá agora. Sem internet nada se perde: fica na cópia, por mandar, e sobe antes da próxima
leitura, do mesmo jeito. A nuvem, em páginas: guarda_nuvem.py; a cópia: guarda_copia.py. São as páginas "LÊ UM CADERNO DA MEMÓRIA" e "GRAVA UMA MUDANÇA NA MEMÓRIA" do circuito. Prova:
work/stella/provas/prova_cerebro_nuvem.py"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, threading, time
import guarda_copia, guarda_nuvem
from guarda_nuvem import NAO_EXISTE, Firestore, OutroGravou, SoCopia

NUVEM = None                     # None = a de verdade; a prova troca por uma de mentira
TRAVA = threading.RLock()        # duas linhas deste programa ao mesmo tempo (a conversa e a conferência, ao lado) não se atropelam
VEZES = 6                        # quantas vezes refaz a mudança, se outro gravou no meio, antes de a deixar por mandar
NOME = {'stellaMemoria': ('em', 'lugar', 'de'), 'assuntos': ('assunto',), 'licoes': ('robo', 'assunto', 'texto'), 'estudo': ('id',), 'saude': ('degrau',), 'mapa': ('nome',)}      # o que diz que uma linha é a mesma,
                                 # depois de mudada, em cada caderno. O que não tem nome (uma nota do placar) é só ele mesmo
_VISTO = {}                      # (coleção, documento, arquivo) → (quando, as linhas, o SINAL): o sinal só muda quando o caderno muda (versao)


def _de_verdade(arq): return os.path.abspath(arq).startswith(os.path.abspath(casa.caixa()) + os.sep)      # é a memória deste corpo (a central do PC, ou o trabalho da nuvem)? Só ela fala com a nuvem
def _nuvem(arq=''): return NUVEM if NUVEM is not None else (Firestore() if _de_verdade(arq) else SoCopia())


# ── ler ───────────────────────────────────────────────────────────────────────────────────────

def le(col, doc, arq):
    """as linhas de <coleção>/<documento>; arq = a cópia desta máquina. O caderno que não mudou não é baixado nem relido"""
    k = (col, doc, arq); v = _VISTO.get(k)
    if v and time.time() - v[0] < guarda_nuvem.FRESCO: return list(v[1])
    sobe = lambda: muda(col, doc, arq, lambda L: None)      # nada de novo a mudar: só o que há aqui, e ela não tem
    if guarda_copia.por_mandar(arq): return sobe()
    marca = guarda_copia.marca(arq); la = _ela_tem(k)
    if la is None: return _na_mao(k, v[1] if v and v[2] == marca else guarda_copia.le(arq) or [], marca)      # vale a cópia, relida só se o arquivo mudou
    if not la[1]: return sobe()      # ela nunca viu este caderno
    return _na_mao(k, v[1], v[2]) if v and v[2] == guarda_nuvem.sinal(la) else _em_dia(k, la, marca)[0]      # nada mudou: nem junta as páginas, nem escreve a cópia


def _ela_tem(k):
    """o que a nuvem tem agora; None = não respondeu, e o motivo fica no registro"""
    try: return guarda_nuvem.olha(_nuvem(k[2]), *k)
    except Exception as e: guarda_nuvem.avisa('leu', *k, e)


def versao(col, doc, arq):
    """O SINAL DO CADERNO: muda só quando o que está escrito muda. Quem monta contas em cima das linhas refaz só quando ele muda. None = ainda não lido"""
    v = _VISTO.get((col, doc, arq)); return v[2] if v else None


# ── gravar ─────────────────────────────────────────────────────────────────────────────────────

def muda(col, doc, arq, mudanca):
    """A VEZ DE GRAVAR: quem muda o caderno diz A MUDANÇA, e não o caderno inteiro. mudanca(as linhas de AGORA) → as novas, ou None = nada a mudar. Ninguém espera ninguém: só repete quem
    chegou depois → as linhas que ficaram"""
    k = (col, doc, arq); recusas = 0
    with TRAVA:
        while True:
            _VISTO.pop(k, None); guarda_nuvem.NA_NUVEM.pop((col, doc), None)      # o que há AGORA, e não o de um instante atrás
            try:
                L, la, marca = _agora(k, recusas < VEZES); N = mudanca(list(L))      # la = o que a nuvem tinha quando li: é contra ISSO que gravo, demore a mudança o que demorar
                if N is None: return L
                N = list(N)
                foi = la and guarda_nuvem.manda(_nuvem(arq), col, doc, N, arq, la)
            except OutroGravou: recusas += 1; continue
            if foi: return _em_dia(k, foi, marca)[0]
            m = guarda_copia.grava(arq, N, True, marca)
            if m:
                if not la and not isinstance(_nuvem(arq), SoCopia): guarda_nuvem.avisa('mandou', *k, OutroGravou('%d vezes seguidas' % recusas) if recusas >= VEZES else None)
                return _na_mao(k, N, m)      # (m None: outro programa desta máquina gravou a cópia no meio, e a mudança é refeita em cima)


def _agora(k, pergunta=True):
    """O QUE HÁ AGORA, com o que esperava a internet já mandado, em cima do que ela tem → (as linhas, o que a nuvem tem: None = ela não respondeu, e as linhas são as da cópia, a marca da cópia)"""
    col, doc, arq = k; marca = guarda_copia.marca(arq); espera = guarda_copia.por_mandar(arq); la = _ela_tem(k) if pergunta else None
    if la and (espera or not la[1]):
        dela = [x for p in la[1] for x in p]; antes = guarda_copia.da_nuvem(arq) if espera else []; aqui = guarda_copia.le(arq)
        L = guarda_copia.junta(antes, antes if aqui is None else aqui, dela, NOME.get(doc) or NOME.get(col) or ())      # (a cópia estragada não diz que se tirou nada)
        if L == dela and not la[1]: return L, la, marca      # ela nunca viu este caderno, e aqui também não há nada
        la = guarda_nuvem.manda(_nuvem(arq), col, doc, L, arq, la)
    if not la: return guarda_copia.le(arq) or [], None, marca
    L, marca = _em_dia(k, la, marca); return L, la, marca


def acrescenta(col, doc, arq, *linhas):
    """põe linhas no fim (uma ou várias, numa gravação só), pela vez"""
    return muda(col, doc, arq, lambda L: L + list(linhas))


def grava(col, doc, arq, linhas):
    """o caderno feito de novo, inteiro (o mapa do app). Também pela vez"""
    return muda(col, doc, arq, lambda L: linhas)


# ── depois ──────────────────────────────────────────────────────────────────────────────────────

def _em_dia(k, la, marca):
    """a nuvem tem isto: a cópia passa a ter também, se ainda for a que se leu → (as linhas, a marca nova; None = outro programa desta máquina a mudou no meio)"""
    _, P, H, C = la; L = [x for p in P for x in p]; m = guarda_copia.grava(k[2], L, False, marca)
    if m: guarda_copia.anota_horas(k[2], H, C)
    return _na_mao(k, L, guarda_nuvem.sinal(la)), m


def _na_mao(k, L, sinal): _VISTO[k] = (time.time(), L, sinal); return list(L)      # o que se acabou de ler ou de gravar → as linhas
