"""O INTELECTO FICA DE PÉ: um só, inteiro na placa de vídeo, enquanto o plantão vive. A conversa, as provas e os estudos usam todos este mesmo.

    ◇ está de pé? → ◇ como a conversa precisa (na placa, e sem repartir o contexto)? senão, é desligado e ligado de novo, com ninguém a usá-lo
    → não está: ◇ está carregando? espera · senão, liga. Caiu: o plantão acorda na hora, e liga de novo (modelo.liga)

É a caixa O INTELECTO FICA DE PÉ da página "O PLANTÃO" do circuito. O que ele é, e como se fala com ele, está em modelo.py."""
import time
from . import modelo

CARREGA = 240                   # segundos: passou disso, ele está de pé e fora do alcance
ELE = {'proc': None, 'desde': 0.0, 'disse': None, 'torto': None, 'tentou': ''}   # o programa que este plantão ligou · quando · a última novidade · foi ligado de um jeito que a conversa não pode ter? · por que já foi religado (uma vez só)


def mantem(log=print, em_uso=lambda: False, nao_liga=lambda: False):
    """a cada volta do plantão. em_uso() = alguém o usa, ou pode usar, agora · nao_liga() = pausado, ou um estudo com a placa → True: está de pé"""
    if modelo.vivo(prazo=2): return _esta_de_pe(log, em_uso)
    p = ELE['proc']
    if p and p.poll() is None:
        if time.time() - ELE['desde'] > CARREGA: _novidade('longe', 'o Intelecto: o servidor está de pé há mais de %d min, e o plantão não o alcança na porta %d' % (CARREGA // 60, modelo.PORTA), log)
        return False
    if p: _novidade('caiu', 'o Intelecto saiu (código %s): ligo de novo' % p.poll(), log)
    if nao_liga(): return False
    ELE['proc'], _ = modelo.liga(); ELE['desde'] = time.time(); modelo.DE_PE['camadas'] = modelo.INTEIRO
    _novidade('liga', 'ligando o Intelecto · a placa antes: %s MiB' % modelo.placa(), log); return False


def _esta_de_pe(log, em_uso):
    if modelo.DE_PE['camadas'] is None: modelo.DE_PE['camadas'] = modelo.camadas()          # como o que está de pé foi ligado (perguntado uma vez)
    if ELE['torto'] is None: ELE['torto'] = modelo.de_outro_jeito()
    fora = modelo.DE_PE['camadas'] not in (None, modelo.INTEIRO); porque = 'fora da placa' if fora else 'de um jeito que reparte o contexto da conversa' if ELE['torto'] else ''
    if porque and porque != ELE['tentou'] and not em_uso(): ELE['tentou'] = porque; _novidade('troca', 'o Intelecto está de pé %s: desligo e ligo de novo' % porque, log); _desliga(); return False
    _novidade('vivo ' + porque, 'o Intelecto está ligado (porta %d)%s · a placa: %s MiB' % (modelo.PORTA, ', ainda %s (religo quando ninguém o usar)' % porque if porque else '', modelo.placa()), log); return True


def _desliga():
    modelo.desliga(); ELE.update(proc=None, torto=None); modelo.DE_PE['camadas'] = None


def _novidade(qual, texto, log):
    """cada uma é dita uma vez só"""
    if ELE['disse'] != qual: ELE['disse'] = qual; log(texto)
