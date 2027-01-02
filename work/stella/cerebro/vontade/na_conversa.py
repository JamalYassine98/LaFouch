"""PENSAR E QUERER, na conversa: o senhor falou, e quem responde ENTENDE, ESCOLHE E FALA, num pedido só. É igual para todos os robôs, cada um com a ficha e as ferramentas dele; o diário, o dia e as aulas
são só da Stella.

    QUEM ELA É, e com quem fala · O QUE ELA LEMBRA · A CONVERSA ATÉ AQUI · O QUE ELE DISSE AGORA → intelecto.conversa → uma destas:
        FALAR: a fala já veio · ENTREGAR EM LINHAS: a lista se escreve com o livro dela · RELER: a fala dela de antes vem, palavra por palavra, e escolhe de novo · UMA FERRAMENTA: entrega o pedido
        inteiro a ela, e o que veio volta: escolhe de novo, já sabendo · AVISAR NA HORA: guarda a hora · PEDIR AJUDA: sobe a quem pensa mais fundo, com o que pede
    o que disse antes da ferramenta fica, e o de depois completa · o que respondeu fica guardado com a fala, e volta só para ela, contado (lembrar)

Uma coisa feita por fala: depois dela, só falar, ou olhar. Quem conta ao senhor é ela; o aviso do programa fica de reserva. É a página "PENSAR E QUERER" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import time
import personalidade
from intelecto import modelo
from intelecto.querer import AJUDA, EM_LINHAS, FALAR
from . import com_o_senhor, diario, estudar, lembrar, o_dia

TAM = 3000                      # quanto do que uma ferramenta trouxe cabe na página dela
AVISAR, RELER = 'avisar na hora', 'reler a minha fala'


class Vez:
    """a vez de quem responde a uma fala: o que sabe, o que já usou e o que já fez"""

    def __init__(self, frase, fio, robo, aula, cumpre, ajuda, usei, CX, log, de='dono'):
        import informacao; from fonte import ferramentas
        self.frase, self.fio, self.r, self.aula, self.cumpre, self.ajuda, self.usei, self.CX, self.log, self.F = frase, fio, robo, aula, cumpre, ajuda, usei, CX, log, ferramentas
        self.ela = robo == casa.STELLA
        self.de = de                                                                # quem fala com ele: o dono, ou um colega (fonte/o_colega)
        self.ate_aqui, self.minha = lembrar.a_conversa(fio)                          # o que já se disse, contado · a última fala dela, inteira: só vem se ela escolher reler
        self.tempos = []                                                            # quanto demorou cada busca: vai ao registro
        with modelo.a_conversa_busca(): self.vai_a_memoria(informacao, ferramentas)
        log('a busca na memória (s): ' + ' · '.join(self.tempos))

    def mede(self, nome, faz):
        t = time.time(); r = faz(); self.tempos.append('%s %.2f' % (nome, time.time() - t)); return r

    def vai_a_memoria(self, informacao, ferramentas):
        """TUDO O QUE ELA TEM À MÃO ao responder, antes de o Intelecto começar"""
        frase, fio, robo, aula, ajuda, usei, CX, mede = self.frase, self.fio, self.r, self.aula, self.ajuda, self.usei, self.CX, self.mede
        if not informacao.juntou(frase) and robo not in casa.SO_DO_DONO: mede('as fichas', lambda: informacao.antes_de_ler(frase, fio))      # as fichas que podem ser as desta fala, e a pessoa de que ela fala
        self.lembra = [x for x in (informacao.apontada(frase),) if x] + lembrar.da_fala(frase, robo, fio, CX, mede) + (mede('o dia', lambda: o_dia.vivi(CX)) if self.ela else [])      # o resto do fio chega antes de ela responder
        self.ainda = mede('o que ainda quer', lambda: lembrar.ainda_quer(diario.paginas(CX))) if self.ela else []
        self.aulas = mede('as aulas novas', self.as_novas)
        self.pode_usar = ferramentas.de_quem(robo, aula)
        self.usou, self.fez, self.releu = [(usei, ajuda[:TAM])] if ajuda else [], {}, ''      # [(a ferramenta, o que trouxe)] · {a que fez alguma coisa: o que aconteceu} · a fala dela de antes, se a quis reler
        self.antes = []                                                             # o que já disse nesta mesma resposta
        self.vai_abrir = None                                                       # a aula que ela escolheu abrir quando a conversa acabar
        self.eu, self.com_quem = mede('quem ela é', self.quem_ela_e)
        self.sei_fazer = mede('o que pode', self.o_que_pode)                                          # a lista inteira, e a mesma até o fim: vai com o livro, já lida

    def as_novas(self):
        """as aulas novas que ela pode abrir depois desta conversa (a folha já está rodando? quem estuda é ela, e não há o que abrir)"""
        try: import estudo_da_folha; return {} if self.ajuda or not self.ela or estudo_da_folha.estado(self.CX).get('estado') == 'estudando' else estudar.novas()
        except Exception as x: self.log('as aulas novas (segue sem elas): %s' % str(x)[:120]); return {}

    def quem_ela_e(self):
        """→ (quem ela é, e os colegas: não muda de uma fala para a outra · com quem ela fala, e de quem ele fala agora)"""
        import ficha_da_pessoa; colegas = '\n'.join('- %s: %s' % (casa.o_a(c), o) for c, o in personalidade.colegas(self.r).items())
        return '%s\n\nOS MEUS COLEGAS (os outros da casa e o que cada um faz):\n%s' % (personalidade.para_falar(self.r), colegas), ficha_da_pessoa.leva(self.r, self.frase)

    # ── ENTENDE, ESCOLHE E FALA ───────────────────────────────────────────────────────────────────

    def o_que_pode(self):
        """a lista: falar, entregar em linhas, reler, as ferramentas que ainda não usou (feita uma coisa, só as que olham), avisar na hora, e pedir ajuda"""
        F, usadas = self.F, dict(self.usou); ainda = lambda n: n not in usadas and not (self.fez and n not in F.DO_CADERNO and not F.so_consulta(n, self.r, self.aula))
        pode = {FALAR: 'dizer a ele, e fazer com as palavras tudo o que se faz falando (começar uma brincadeira, inventar, contar, perguntar, discordar): acontece nesta mesma fala',
                EM_LINHAS: 'ele pediu uma coisa que se lê linha por linha: uma lista, uma receita, um passo a passo, uma tabela'}
        if self.minha and not self.releu: pode[RELER] = 'ver, palavra por palavra, o que eu disse por último: ele pediu para repetir, mudar, continuar ou explicar um pedaço daquilo'
        if not self.ajuda: pode.update({n: F.linha(n, self.r, self.aula) for n in self.pode_usar if ainda(n)})
        if self.ela and not self.ajuda and not self.fez: pode[AVISAR] = 'ele pediu que eu avise, lembre ou chame numa HORA: eu guardo a hora agora, e quando ela chegar eu escrevo a ele'
        if not self.ajuda and not self.fez: pode[AJUDA] = 'subir ao motor, quem pensa mais fundo: quando eu não sei, não alcanço, ou ME FALTA UMA FERRAMENTA. Ele me ensina, faz o que eu não sei fazer, e faz para mim uma ferramenta nova, que entra nesta lista quando o senhor aprova'
        if self.aulas and 'estudar' in pode: pode['estudar'] += estudar.diz(self.aulas)
        return pode

    def o_que_ja_fez(self):
        def diz(n): return 'fiz "%s", e aconteceu isto' % n if n in self.fez else 'pedi ajuda, e quem pensa mais fundo me respondeu (as palavras são dele, e o que está feito foi ele quem fez)' if n == AJUDA else 'usei "%s", e ela trouxe' % n
        return '\n'.join(['- %s: %s' % (diz(n), v) for n, v in self.usou] + ['- reli a minha fala de antes, palavra por palavra: "%s"' % self.releu] * bool(self.releu) + ['- avisei a ele o que ia fazer: o aviso já está na tela dele'] * bool(self.antes))      # contado, como toda fala dela: com as palavras na mesa, a segunda parte começava pelo mesmo aviso

    def a_mesa(self, pode):
        """A PÁGINA DESTA FALA, sem o que já foi com o livro. O que ele disse vai por último (querer.conversa)"""
        import intelecto as I
        de = '' if self.de == 'dono' else '%s me perguntou uma coisa, e o senhor está ouvindo. Respondo a quem me perguntou.' % casa.o_a(self.de).capitalize()
        return '\n\n'.join(t + x for t, x in (('', self.com_quem), ('AGORA É: ', I.querer.agora_e()), ('O QUE EU LEMBRO:\n', '\n'.join('- ' + x for x in self.lembra)), ('O QUE EU AINDA QUERO:\n', '\n'.join('[%s] %s' % (chr(97 + i), t) for i, (_, t) in enumerate(self.ainda))),
                                              ('A CONVERSA ATÉ AQUI:\n', self.ate_aqui), ('O QUE ME AJUDA A ESCOLHER:\n', I.aprendi(self.frase, pode)), ('O QUE JÁ FIZ DESDE QUE ELE FALOU:\n', self.o_que_ja_fez()), ('', de)) if x)

    def entrega(self, e):
        """◇ esta leva um pedido escrito por ela? As que olham, e quem pensa mais fundo; as da Bíblia leem a fala dele, e as que fazem também"""
        return e == AJUDA or self.r not in casa.SO_DO_DONO and self.F.so_consulta(e, self.r, self.aula)

    def pensa_e_escolhe(self):
        """→ o que ela quis, com a escolha em 'escolha' e, se falou, a fala. Ela fez uma coisa e não conseguiu contar? vai o aviso do programa"""
        import intelecto as I
        pode = self.o_que_pode(); mesa = self.a_mesa(pode); entendi = I.entendeu(self.frase) or ('' if self.de == 'dono' else self.frase)
        try:
            q = I.conversa(self.eu, self.sei_fazer, pode, mesa, self.frase, entendi, ainda=len(self.ainda), aulas=tuple(self.aulas), entrega=self.entrega, avisa=self.F.avisa, antes='\n\n'.join(self.antes))
            if not entendi: I.ouvir.respondeu(self.frase, q)
            if q['escolha'] == EM_LINHAS: q.update(I.em_linhas(self.eu, mesa, self.frase, q['quero'], '\n\n'.join(self.antes)), escolha=FALAR)
        except Exception as x:
            if not self.fez: raise
            self.log('ela fez, e não conseguiu contar (vai o aviso): %s' % str(x)[:160]); q = {'escolha': FALAR}
        q['pensou'] = lembrar.o_que_fica('', q.get('escolhi'), q.get('disse') if q['escolha'] == FALAR else '')
        self.conta_o_que_quis(q); return q

    def conta_o_que_quis(self, q):
        self.log('a vontade dela: entendeu "%s" → %s%s · o que lembrava: %s' % (q.get('quero'), q['escolha'], ''.join(' · %s: "%s"' % (diz, q[k]) for k, diz in (('com', 'pede'), ('escolhi', 'escolheu'), ('disse', 'contou')) if not lembrar.vazio(q.get(k))),
                 ' · '.join(' '.join(x.split())[:90] for x in self.lembra) or 'nada'))

    # ── O QUE ELA ESCOLHEU ──────────────────────────────────────────────────────────────────────

    def fala(self, q):
        """FALAR: o que disse antes fica, e o de agora completa. Fez alguma coisa? a foto vai na frente, e sem palavras dela vale o aviso do programa"""
        from intelecto import juncao
        fala = '\n\n'.join(self.antes + [x for x in (juncao.sem_o_dito(str(q.get('fala') or '').strip(), self.antes),) if x])
        if self.fez: fala = ' '.join(x for x in (next((f['foto'] for f in self.fez.values() if f.get('foto')), ''), fala or next(iter(self.fez.values()))['texto']) if x)
        if fala: self.cumpriu(q)
        return dict(q, usou=self.usou, fala=fala, escolha=FALAR if fala or self.fez else AJUDA)

    def cumpriu(self, q):
        """O QUE ELA QUERIA, E ACONTECEU NESTA RESPOSTA, deixa de estar em aberto: o que guardou para ele, e disse; o que pediu, ele deixou, e agora ela manda fazer. E a aula que disse que ia abrir
        fica escolhida. Só na conversa de verdade: a escola, e quem só acompanha outro na mesa, não mexem no caderno"""
        if not (self.cumpre or self.ajuda): return
        if self.vai_abrir: estudar.ABRE['q'] = self.vai_abrir
        p = next((p for k, (p, _) in enumerate(self.ainda) if q.get('da_vontade') == chr(97 + k)), None)
        if p and p['escolha'] == 'esperar' and q['escolha'] == FALAR: diario.marca(self.CX, p, resposta=diario.SEGUIU)
        if p and p['escolha'] == 'pedir' and q['escolha'] == AJUDA: diario.marca(self.CX, p, feito=diario.quando())

    def antes_de_fazer(self, e, q):
        """o que ela disse antes de usar a ferramenta fica no balão; e, se a ferramenta não avisa, quem diz o que ela está fazendo é o balão"""
        fala = str(q.get('fala') or '').strip()
        if fala: self.log('o que ela disse antes de "%s": "%s"' % (e, fala))
        if fala and fala not in self.antes: self.antes.append(fala)
        if not self.F.avisa(e): self.F.no_balao(e)

    def abre_a_aula(self, e, q):
        """ESTUDAR uma aula nova, e disse QUAL: abre-a assim que acabar de falar com ele"""
        f = {'veio': 'escolhi a aula "%s": abro e faço a prova dela logo que eu acabar de responder ao senhor' % q['aula'], 'texto': 'Vou abrir a aula "%s" agora, senhor, e fazer a prova dela.' % q['aula']}
        self.vai_abrir = dict(q); self.fez[e] = f; self.usou.append((e, f['veio']))

    def marca_a_hora(self, e, q):
        """“ME AVISA ÀS 14:26”: a hora fica guardada no caderno, com o que ela vai escrever a ele, e o aviso fica armado. Não deu para saber a hora: isso volta a ela, que pergunta"""
        import intelecto.querer as Q, quem_ouve
        quem_ouve.conta('passo', 'guardando a hora…'); r = Q.aviso('O QUE ELE DISSE AGORA:\n"%s"%s' % (self.frase, '\n\nA CONVERSA ATÉ AQUI:\n' + self.ate_aqui if self.ate_aqui else '')); h, recado = com_o_senhor.a_hora(r), ' '.join(str(r.get('recado') or '').split())
        if not h or lembrar.vazio(recado): self.usou.append((e, 'não guardei: não entendi a que horas é para avisar')); return
        quando = com_o_senhor.em_palavras(h); com_o_senhor.guarda_a_hora(self.CX, h, recado, q, self.log)
        self.fez[e] = {'veio': 'guardei: %s eu escrevo isto a ele: "%s"' % (quando, recado), 'texto': 'Guardei, senhor: %s eu aviso.' % quando}; self.usou.append((e, self.fez[e]['veio']))

    def faz(self, e, q):
        """UMA FERRAMENTA QUE FAZ: quem a cumpre é quem atende (cumpre). O que não se faz aqui, ele segue → a resposta; ou None: ela escolhe de novo"""
        try: f = self.cumpre(e) if self.cumpre else {}
        except Exception as x: f = None; self.log('o que ela escolheu fazer não deu: %s' % str(x)[:160])
        if f and f.get('veio'): self.fez[e] = f; self.usou.append((e, f['veio'][:TAM])); return None
        if f is None: self.usou.append((e, 'não consegui fazer isto agora')); return None
        return dict(q, usou=self.usou, seguiu=f)

    def consulta(self, e, q):
        """UMA FERRAMENTA QUE OLHA: o que ela entrega à ferramenta é o pedido inteiro, e não a fala dele (as da Bíblia leem a fala dele). O que veio volta a ela. A fonte da Elia já tem a resposta
        escrita, e inteira? sai como está: escrita de novo, mudava o que diz"""
        com = self.frase if self.r in casa.SO_DO_DONO else ' '.join(str(q.get('com') or '').split()) or self.frase; v = self.F.usa(e, self.r, com, self.aula, quem='dono').o_que
        if hasattr(v, 'falas'):
            from fonte.elia import a_fala; import intelecto
            certa = v.falas[0] if v.certa and v.falas else ''; so = certa and (a_fala.sozinha(certa, self.frase, self.fio) or a_fala.noutra_lingua(certa, lambda t: intelecto.passa(t, 'es')))
            if so: self.log('a fonte já tinha a resposta escrita: saiu como está'); return dict(q, usou=self.usou + [(e, so[:TAM])], escolha=FALAR, fala='\n\n'.join(self.antes + [so]), da_fonte=True)
            v = '\n'.join(x for x in ('O QUE FAZER: ' + str(v.situacao) if v.situacao else '', 'ESTÁ ESCRITO (as marcas VERSICULO{…} vão como estão):\n' + '\n'.join('- ' + str(x) for x in v.falas) if v.falas else '', 'O QUE SE SABE:\n' + '\n'.join('- %s: %s' % (n, ' · '.join(map(str, P))) for n, P in v.saber) if v.saber else '') if x)
        self.usou.append((e, str(v or 'nada')[:TAM])); self.log('o que "%s" lhe trouxe, com "%s": %s' % (e, com[:120], ' '.join(self.usou[-1][1].split())[:300])); return None


def responde(frase, fio, CX=None, log=print, para=lambda: False, cumpre=None, ajuda='', robo=casa.STELLA, aula=None, usei=AJUDA, de='dono'):
    """→ {escolha: falar, pedir ajuda, ou a ferramenta que quem atende segue; fala, pensou, quero: o que ele quis dizer, usou: [(a ferramenta, o que trouxe)], seguiu; com: o que ela pede a quem pensa mais
    fundo}; ou None: outra fala dele levou esta (para). Levanta se o Intelecto não está ligado: vale o caminho de reserva.

    cumpre(a ferramenta) → a roda, e diz o que aconteceu (sem ele, nada se faz e nada se escreve: é uma prova, ou ele só acompanha outro) ·
    robo = quem responde · aula = a da Elia, aberta na tela dele · ajuda = o que lhe explicaram, ou o que a cabeça trouxe (usei): já sabe, e agora só conta · de = quem fala com ele: o dono, ou um colega"""
    V = Vez(frase, fio, robo, aula, cumpre, ajuda, usei, CX or casa.pc_central(), log, de)
    while not para():       # acaba sempre: cada ferramenta sai da lista depois de usada
        q = V.pensa_e_escolhe(); e = q['escolha']
        if e == FALAR: return V.fala(q)
        if e == RELER: V.releu = V.minha; continue
        if e == AJUDA: V.cumpriu(q); return dict(q, usou=V.usou)
        if e == AVISAR and cumpre: V.marca_a_hora(e, q); continue
        V.antes_de_fazer(e, q)
        if e == 'estudar' and q.get('aula') in V.aulas: V.abre_a_aula(e, q); continue
        r = V.consulta(e, q) if V.F.so_consulta(e, robo, aula) else V.faz(e, q)
        if r: return r


def aprendeu(frase, explicou, fio, CX=None, log=print, ferramenta=None):
    """QUEM PENSA MAIS FUNDO ENSINA, E ELA CONTA, com as palavras dela → a fala; ou None: não conseguiu, e vai a explicação. ferramenta = o que ela usou, quando não foi pedir ajuda"""
    try: q = responde(frase, fio, CX=CX, log=log, ajuda=explicou, usei=ferramenta or AJUDA); return q and q['escolha'] == FALAR and q.get('fala') or None
    except Exception as e: log('ela não conseguiu contar o que aprendeu (vai a explicação): %s' % str(e)[:160]); return None
