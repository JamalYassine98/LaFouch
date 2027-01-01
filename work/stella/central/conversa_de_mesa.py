"""A CONVERSA DE MESA: o dono fala com todos na mesma conversa, e responde quem ele chamou.

    ◇ arrastou a fala de alguém? → só ele responde
    a leitura diz a quem ele fala (caminho_da_fala.o_intelecto_le): quem ele chamou, ou quem estava falando
    → ◇ chegou outra fala para ele? → as duas viram uma só
    → ele responde → os outros que ele chamou, ao mesmo tempo

É a página "A CONVERSA DE MESA" do circuito. Uma Mesa nasce com cada fala e vive até a resposta sair."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import concurrent.futures, threading
import aviso, intelecto, vigia, atendimento, fichas, o_que_resolve
import caminho_da_fala as caminho

ABERTAS = []                 # as falas que estão sendo atendidas agora
_TRAVA = threading.Lock()


def alguem_conversa():
    """há uma fala sendo atendida? (o plantão não recomeça no meio de uma: plantao.quem_trabalha)"""
    return bool(ABERTAS)


class Mesa:
    def __init__(self, texto, lugar, id_, log=print):
        self.textos, self.lugar, self.id, self.log = [texto], lugar, id_, log
        self.quem = None             # os nomes que podem responder; None = só quem estava falando
        self.claudinho = None        # como entregar a fala ao Claudinho, se ele está na mesa do laboratório
        self.de = None               # quem responde a esta fala. None = a leitura ainda não disse, ou a resposta já saiu
        self.levada_por = None       # a fala seguinte que levou esta
        self.balao = None
        self.juntos = {}             # os outros que já estão montando a fala deles
        self.saiu = threading.Event()        # a resposta do primeiro fechou
        with _TRAVA: ABERTAS.append(self)

    def senta(self, quem, arrastou=False):
        """QUEM ESTÁ NA MESA, e pode responder: todos com quem ele conversa. Arrastou a fala de alguém: só ele. O Claudinho entra como os
        outros, quando a mesa do laboratório está aberta e é o dono quem fala."""
        if arrastou: return
        self.quem = casa.mesa(quem)
        if quem == 'dono' and vigia.claudinho_na_mesa(): self.quem += (casa.SESSAO.lower(),); self.claudinho = vigia.ao_claudinho

    def junta(self, F):
        """CHEGOU OUTRA FALA PARA ELE enquanto a de antes ainda pensava? AS DUAS VIRAM UMA SÓ: a de antes para onde está, e ele lê as duas
        juntas (→ o texto). Não chegou: os outros que ele chamou começam já, ao lado do primeiro (→ None)."""
        if self.balao: self.balao.quem([F.q] + [q for q in F.tambem if q != F.q])
        with _TRAVA:
            self.de = F.q
            antes = next((m for m in ABERTAS if m is not self and not m.levada_por and m.de == F.q and m.lugar == self.lugar), None)
            if antes: antes.levada_por = self.id; self.textos = antes.textos + self.textos
        if not antes: self._os_outros_comecam(F); return None
        self.log('mensagens seguidas para %s: %d juntas numa conversa só' % (F.q, len(self.textos)))
        return '\n'.join(t for t in self.textos if t.strip())[:1500]

    def levou(self, fecha=False):
        """outra fala levou esta? · fecha = a resposta dela vai sair agora: daqui em diante nenhuma a leva mais"""
        with _TRAVA:
            if fecha and not self.levada_por: self.de = None
            return bool(self.levada_por)

    def _os_outros_comecam(self, F):
        """(nas falas juntas, não: o texto mudou, e a leitura dele ainda vai ser feita — ali respondem um depois do outro)"""
        if not F.tambem: return
        P = concurrent.futures.ThreadPoolExecutor(len(F.tambem))
        for q in F.tambem: self.juntos[q] = P.submit(tambem, F, q, lambda: self.saiu.wait() and not self.levada_por)
        P.shutdown(wait=False)

    def fala_de(self, F, q):
        """a fala de outro a quem ele falou junto, ou None: fica calado"""
        return self.juntos[q].result() if q in self.juntos else tambem(F, q)

    def levanta(self):
        """esta fala terminou. Era a última: o plantão acorda (o código novo que esperava a conversa acabar entra agora)"""
        self.saiu.set()
        with _TRAVA:
            if self in ABERTAS: ABERTAS.remove(self)
            vazia = not ABERTAS
        if vazia: aviso.acorda()


def tambem(F, q, vale=lambda: True):
    """OS OUTROS, AO MESMO TEMPO: outro a quem ele falou junto responde à mesma fala, pelas mesmas caixas: PENSA, e fala se quis falar; não
    pensou, vale a resposta já escrita. Só fala: o que é para fazer é de quem respondeu primeiro, e daqui nada sobe à cabeça.
    vale() = a do primeiro fechou, e saiu? (uma fala seguida pode ter levado esta: o que não saiu não se guarda)
    → o que ele disse, ou None: fica calado"""
    F = F.com_outro(q); no_registro = lambda t: caminho.no_registro(q, t)
    try:
        F.ela = caminho.pensa(F, sozinho=True)
        if F.ela:
            if F.ela['escolha'] != 'falar' or not vale(): return None
            F.r = caminho.da_vontade(F.ela); F.r['texto'] = intelecto.junta(F.r['texto'], dele=F.texto)
        else:
            escrita = atendimento.pronta(q, F.texto, quem=F.quem)
            if not vale(): return None
            if not (escrita and escrita.get('resposta')): F.log('%s na conversa de mesa: a memória dele não tem as palavras desta fala — fica calado (%s)' % (q, no_registro(caminho.ultima()))); return None
            F.r = caminho.da_memoria(escrita); ficha = F.r['gaveta'] is not None and fichas.acha(fichas.todas(), F.r['gaveta'])
            if ficha and o_que_resolve.decide(ficha, F.texto)[0] == 'sessao': return None      # é trabalho: só de quem responde primeiro
        F.soube, F.disse = True, F.r['texto']
        caminho.o_que_foi_dito_vai_ao_historico(F)
        F.log('cérebro respondeu (%s) a %s: quem respondeu: %s · entrou na conversa de mesa' % (F.r['degrau'], no_registro('"%s"' % str(F.texto)[:60]), q.upper()))
        return F.disse
    except Exception as e: F.log('%s na conversa de mesa (fica calado): %s' % (q, str(e)[:160])); return None
