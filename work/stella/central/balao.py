"""O BALÃO CONTA AO VIVO: o que o app mostra enquanto se pensa.

    quem vai responder → o passo ("Usando calculadora") → a resposta, sendo escrita → as falas já prontas, uma a uma

Quem conta é quem está pensando: a leitura, o motor que escreve, a ferramenta que demora (base/quem_ouve.py). O balão nasce
sem dono e nunca vazio: o rosto só aparece quando se sabe quem responde. A escrita vai por fora da conversa, para não a prender, e em ordem:
a mais nova é a que vale."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, re, threading, time
import pedido_do_app

INTERVALO = 0.5   # segundos entre uma escrita e outra da resposta sendo escrita (a nuvem conta cada uma)


class Balao:
    def __init__(self, doc, com, levada=lambda: False, log=print):
        self.doc, self.log = doc, log
        self.com = com              # com quem ele estava falando: é de quem é o balão, se a leitura não disser outro
        self.levada = levada        # outra fala levou esta? daí em diante ela não escreve mais
        self.de = None              # quem vai responder, o primeiro na frente
        self.fala, self.foi = '', ''        # o que se escreveu até aqui, e o que o app já tem
        self.conversaram = []       # o que um robô disse ao outro, à vista, antes desta resposta (fonte/o_colega)
        self.ultima, self.marcado = 0.0, False
        self.vez_do_nome, self.vez_da_fala = threading.Lock(), threading.Lock()

    def ouve(self, o_que, valor):
        """o que se conta: 'para' = a quem ele fala (sai já na 2ª linha da leitura: não chamou ninguém, segue quem estava falando) · 'passo' =
        o que uma ferramenta que demora está fazendo · o resto = a resposta, enquanto o motor a escreve (vazio: o que se escreveu não vai sair)"""
        if o_que == 'passo': self.passo(valor)
        elif o_que.startswith('disse:'): self.conversaram.append({'de': o_que[6:], 'texto': valor}); self.prontas(dict(self.conversaram[0], mais=self.conversaram[1:]))
        elif o_que == 'para': self.quem([p.lower() for p in valor] or [self.com] * (self.com not in casa.SO_DO_DONO))   # (com a Elia, o nome só vale no fim da leitura)
        else: self.escrevendo(valor)

    def quem(self, nomes):
        """QUEM VAI RESPONDER: um balão para cada um. Vai na hora em que se sabe, e de novo se mudar"""
        nomes = list(nomes)
        if not nomes or nomes == self.de: return
        self.de = nomes
        def vai():
            with self.vez_do_nome:
                if self.de is nomes: self._mostra('quem', ','.join(nomes))
        threading.Thread(target=vai, daemon=True).start()

    def passo(self, texto):
        self._mostra('andamento', texto)

    def escrevendo(self, texto):
        """A RESPOSTA, ENQUANTO É ESCRITA: no máximo duas escritas por segundo, e a última sempre chega. A da Elia, só até onde começa um
        versículo: o que é da Bíblia passa antes pela trava"""
        if self.levada() or (not texto and not self.fala): return
        if texto and (self.de or [self.com])[0] in casa.SO_DO_DONO:
            texto = re.split(r'[“"«:]|\d', texto)[0]
            if not texto.strip(): return
        self.fala = texto or ' '    # (um espaço: o app limpa o balão)
        falta = INTERVALO - (time.time() - self.ultima) if texto else 0
        if falta <= 0: self._escreve_a_fala()
        elif not self.marcado: self.marcado = True; threading.Timer(falta, self._escreve_a_fala).start()

    def _escreve_a_fala(self):
        self.marcado, self.ultima = False, time.time()
        def vai():
            with self.vez_da_fala:
                if self.fala != self.foi: self.foi = self.fala; self._mostra('escrevendo', self.foi)
        threading.Thread(target=vai, daemon=True).start()

    def prontas(self, resposta):
        """AS FALAS JÁ PRONTAS, no formato da resposta do fim: quem respondeu não espera os outros para aparecer"""
        self._mostra('ja', json.dumps(resposta, ensure_ascii=False))

    def _mostra(self, o_que, valor):
        try: pedido_do_app.mostra(self.doc, o_que, valor)
        except Exception as e: self.log('o balão (%s, segue): %s' % (o_que, str(e)[:120]))
