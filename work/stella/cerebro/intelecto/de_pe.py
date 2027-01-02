"""O INTELECTO FICA DE PÉ: um só, inteiro na placa de vídeo, com os olhos, enquanto o plantão vive. A conversa, as provas e os estudos usam todos este mesmo.

    ◇ está de pé? → ◇ do jeito de hoje (modelo.jeito)? senão, é desligado e ligado de novo, com ninguém a usá-lo
    → não está: ◇ está carregando? espera · senão, liga. Caiu: o plantão acorda na hora, e liga de novo (modelo.liga)
    → ligou: ELE SABE OS LIVROS. Relê, um por um, os que a conversa usava, e a primeira fala do dia não paga por isso

É a caixa O INTELECTO FICA DE PÉ da página "O PLANTÃO" do circuito, e a caixa 1 · O INTELECTO SABE OS LIVROS da página "A ARRUMAÇÃO". O que ele é, e como se fala com ele, está em modelo.py."""
import json, threading, time
import aviso, casa
from . import modelo

ELE = {'proc': None, 'desde': 0.0, 'disse': None, 'de_hoje': None, 'trocou': False}   # o programa que este plantão ligou · quando · a última novidade · foi ligado do jeito de hoje? (perguntado uma vez a cada um) · já foi trocado por isso (uma vez só)
LIVROS, QUANTOS = 'livros-abertos.json', 12      # na caixa do PC: os livros que a conversa usou, o mais novo primeiro


def mantem(log=print, em_uso=lambda: False, nao_liga=lambda: False):
    """a cada volta do plantão. em_uso() = alguém o usa, ou pode usar, agora · nao_liga() = pausado, ou um estudo com a placa → True: está de pé"""
    if nao_liga(): modelo.larga_a_segunda()
    if modelo.vivo(prazo=2):
        if not _e_antigo() or ELE['trocou'] or em_uso(): return _esta_de_pe(log)
        ELE.update(proc=None, trocou=True); _novidade('troca', 'o Intelecto está de pé de um jeito antigo: desligo, e ligo de novo', log); modelo.desliga()
    p = ELE['proc']
    if p and p.poll() is None:
        if time.time() - ELE['desde'] > modelo.CARREGA: _novidade('longe', 'o Intelecto: o servidor está de pé há mais de %d min, e o plantão não o alcança na porta %d' % (modelo.CARREGA // 60, modelo.PORTA), log)
        return False
    if p: _novidade('caiu', 'o Intelecto saiu (código %s)' % p.poll(), log)
    if nao_liga(): return False
    _novidade('liga', 'ligando o Intelecto · a placa antes: %s MiB' % modelo.placa(), log)
    ELE.update(proc=modelo.liga()[0], desde=time.time(), de_hoje=None); threading.Thread(target=_ligou, args=(ELE['proc'], log), daemon=True).start(); return False


def _e_antigo():
    if ELE['de_hoje'] is None: ELE['de_hoje'] = modelo.do_jeito_de_hoje()
    return not ELE['de_hoje']


def _esta_de_pe(log):
    _novidade('vivo %s' % ELE['de_hoje'], 'o Intelecto está ligado (porta %d)%s · a placa: %s MiB' % (modelo.PORTA, ', ainda de um jeito antigo (troco quando ninguém o usar)' if _e_antigo() else '', modelo.placa()), log)
    _anota_os_livros(); return True


def _novidade(qual, texto, log):
    """cada uma é dita uma vez só"""
    if ELE['disse'] != qual: ELE['disse'] = qual; log(texto)


# ── ELE SABE OS LIVROS ──────────────────────────────────────────────────────────────────────────

def _livros():
    try: return json.load(open(casa.pc_central(LIVROS), encoding='utf-8'))
    except (OSError, ValueError): return []


def _anota_os_livros():
    """a conversa abriu um livro que não está na lista? ela se escreve de novo, com os que já estavam atrás"""
    usados = [l for l, porta in reversed(list(modelo.ABERTOS.items())) if porta == modelo.PORTA]; L = _livros()
    if set(usados) - set(L): json.dump([*usados, *(l for l in L if l not in usados)][:QUANTOS], open(casa.pc_central(LIVROS), 'w', encoding='utf-8'), ensure_ascii=False)


def _ligou(p, log):
    """assim que ele carrega, o plantão é avisado, e os livros são relidos ao lado, um por um: uma fala que chegue no meio entra junto"""
    if not modelo.espera(p): return
    aviso.acorda(); L, t = _livros(), time.time()
    try: [modelo.abre(l) for l in L]
    except Exception as e: log('os livros do Intelecto (segue: cada um é lido quando a conversa o abrir): %s' % str(e)[:120]); return
    if L: log('o Intelecto já leu os %d livros da conversa, em %.0f s' % (len(L), time.time() - t))
