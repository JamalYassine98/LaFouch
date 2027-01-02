"""O CAMINHO DE UMA FALA: o atendimento único, igual para todos (a Stella, o Argus e a Elia).

É a página "O CAMINHO DE UMA FALA" do circuito, e se lê como ela: cada caixa do desenho é uma função daqui, com o nome dela e na
mesma ordem, e cada pergunta é um `if` de `atende`.

    1 a fala chega → 2 com quem ele fala → ◇ mandou aprender? → 3 quem responde entende, escolhe e fala, num pedido só → ◇ pensou?
        sim → 4 escolhe: falar · fazer · pedir ajuda
        não → a reserva → ◇ tinha escrito? não → um motor
    → 5 a resposta sai → 6 o que foi dito vai ao histórico → ◇ ela soube? não → a folha
    → 7 AS ANOTAÇÕES, ao lado, sem ele esperar: o Intelecto lê a fala por inteiro → ◇ elogiou ou reclamou? → a informação vai à ficha → o caso ganha o assunto
    → 8 depois, a Stella segue → a arrumação

Quem chama é o caminho da mensagem (caminho_da_mensagem.o_atendimento), com a fala que chegou do app. No PC e na nuvem é o mesmo."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import copy, io, re, threading, time
import conversa, fichas, folha, intelecto, vontade, escada, ciclo, pedido_a_cabeca, reserva_da_fala, personalidade, quem_ouve, guarda_nuvem, cadernos, casos_da_conversa, ordens_do_dono, atendimento, fio_da_conversa, informacao, arrumacao; from intelecto import leitura, modelo
from fonte.elia import a_trava; from fonte import ferramentas

ARGUS = casa.ROBOS[0]                    # as mãos e os olhos são dele: um corpo só, qualquer que seja o robô que responde
CLAUDINHO = casa.SESSAO.lower()
FALA_PRONTA = ('Vontade', 'Memória')     # os degraus em que quem respondeu já tem o que dizer: nada sobe
NAO_CHEGOU = 'Senhor, a mesa do Claudinho não recebeu a sua fala. Ele não a ouviu.'


class Fala:
    """UMA FALA, do começo ao fim. A porta preenche o que sabe dela; cada passo do caminho escreve o que descobriu."""

    def __init__(self, texto, em, CX, log=print, *, quem, com=ARGUS, lugar='sala', foto=None, cita=None, aula=None, mesa=None, na_escada=False, motor=None):
        # o que a porta sabe
        self.texto, self.em, self.CX, self.log, self.lugar = texto, em, CX, log, lugar
        self.quem = quem              # 'dono' só com o carimbo que a nuvem dá pelo login dele; qualquer outro é 'cliente'. É obrigatório dizer: ninguém vira dono por esquecimento
        self.do_dono = quem == 'dono'
        self.com = com                # com quem ele estava falando
        self.foto = foto              # a foto, ou o vídeo, que veio junto (a memória não a vê: com ela, nunca a resposta já escrita)
        self.viu = False              # o Intelecto a olhou, e o que ela mostra faz parte da fala (olha_a_foto)
        self.cita = cita              # a hora da fala que ele arrastou para responder
        self.aula = aula              # a aula da Elia aberta na tela dele
        self.mesa = mesa              # a conversa de mesa (conversa_de_mesa.Mesa): quem pode responder, e as falas seguidas. Sem ela, só quem estava falando
        self.na_escada = na_escada    # só na nuvem, onde não há Intelecto: o que não está escrito quem pensa é a escada
        self.motor = motor            # a prova troca o motor da escada por um de mentira
        # o que o caminho descobre
        self.leu = None               # a quem ele fala (o Intelecto diz); None = não leu
        self.q, self.tambem = com, []  # quem responde, e os outros a quem ele falou
        self.julgada = None           # a hora da última resposta de quem estava falando (ou da que ele arrastou): é dela que um elogio, ou uma reclamação, fala
        self.ela, self.caminho = None, []   # o que quem responde quis (vontade.responde; None = não pensou), e por onde a fala andou (o registro)
        self.gestos = []              # o que o corpo fez nesta fala, em ordem: é daí que sai a receita, se ele disser “bom”
        self.r = {}                   # a resposta de quem pensou: o texto, de onde veio (degrau), o caminho, e o mais que trouxer
        self.soube = False            # a resposta veio com palavras? (o que não veio é o que a folha estuda)
        self.disse = ''               # o que foi dito a ele
        self.so_o_claudinho = self.levada = self.espera_motor = self.guardada = False
        self.nao_chegou = ''          # a parte da fala que era para o Claudinho, e a mesa dele não recebeu: dito a ele, com a resposta
        self.t0, self.tempos = time.time(), []

    def com_outro(self, q):
        """a mesma fala, com outro da mesa respondendo: o que cada um descobre é só dele"""
        F = copy.copy(self); F.q, F.ela, F.caminho, F.gestos, F.r, F.disse, F.soube, F.guardada = q, None, [], [], {}, '', False, False; return F

    def aula_de(self, q):
        return self.aula if q in casa.SO_DO_DONO else None

    def foi_levada(self, fecha=False):
        """outra fala dele, para a mesma pessoa, levou esta? · fecha = a resposta vai sair agora: daqui em diante nenhuma a leva mais"""
        self.levada = bool(self.mesa and self.mesa.levou(fecha))
        return self.levada

    def marca(self, passo):
        """O CRONÔMETRO: quanto passou desde a chegada, e quanto disso foi a memória indo à nuvem"""
        s, idas = guarda_nuvem.medida()
        self.tempos.append('%s %.1f' % (passo, time.time() - self.t0) + (' (na nuvem %.1f em %d idas)' % (s, idas) if idas else ''))


def atende(F):
    """O CAMINHO INTEIRO, na ordem do desenho → a mesma fala, com quem respondeu (F.q), a resposta (F.r) e o que foi dito (F.disse)"""
    try:
        a_fala_chega(F)
        if not o_intelecto_le(F): return F               # era só para o Claudinho: ninguém daqui responde
        if mandou_aprender(F): return F                  # “aprende: …”: já ensinou, e já respondeu
        quem_responde(F)
        F.ela = pensa(F)
        if F.foi_levada(): return F
        F.r = escolhe(F) if F.ela else a_reserva(F)      # PENSOU?
        F.marca('pensou'); limpa_o_balao(F)
        if not F.r and not F.foi_levada(): F.r = um_motor(F)      # TINHA ESCRITO?
        if F.foi_levada(fecha=True): return F            # outra fala levou esta enquanto ele pensava: a resposta dela não sai
        a_resposta_sai(F)
        o_que_foi_dito_vai_ao_historico(F)
        o_que_ela_nao_soube_vai_a_folha(F)               # ELA SOUBE? quem responde é a própria folha
        return F
    finally:
        if not F.levada:
            if not F.guardada: so_a_fala_vai_ao_historico(F)
            depois_da_resposta(F)
        F.marca('guardou'); F.log('tempos (s, somados desde a chegada): ' + ' · '.join(F.tempos))


# ── 1 · A FALA CHEGA ────────────────────────────────────────────────────────────────────────────────────────────────

def a_fala_chega(F):
    """1 · A FALA CHEGA: o login diz quem fala. A memória é a da caixa de quem atende, e a fala que ele arrastou vem junto."""
    guarda_nuvem.medida(True); cadernos.na_caixa(F.CX)
    if F.cita and F.do_dono: fio_da_conversa.arrastou(F.texto, F.cita)
    if F.do_dono: tudo_de_uma_vez([lambda r=r: conversa.todas(r) for r in fio_da_conversa.cadernos(casa.STELLA)] + [fichas.todas, folha.le])


def tudo_de_uma_vez(cadernos_da_fala):
    """PERGUNTA À NUVEM DE UMA VEZ SÓ o que mudou em cada caderno que esta fala vai abrir: um depois do outro, ele esperava por cada ida. Logo a seguir, quem os abre já os tem na mão (guarda_nuvem.FRESCO)"""
    T = [threading.Thread(target=x, daemon=True) for x in cadernos_da_fala]
    for t in T: t.start()
    for t in T: t.join(5)


def ja_procura(F):
    """A BIBLIOTECÁRIA JÁ PROCURA as fichas desta fala, no processador, enquanto o Intelecto vê, na placa, com quem ele fala. Quem responde ainda pode ser outro: as fichas são as mesmas → a linha que procura, ou None"""
    if not F.do_dono or F.foto or F.com in casa.SO_DO_DONO: return None
    def vai():
        try:
            with modelo.a_conversa_busca(): informacao.antes_de_ler(F.texto, fio_da_conversa.fio(F.com, citou=F.texto))
        except Exception as e: F.log('a busca das fichas (segue: quem responde procura): %s' % str(e)[:160])
    t = threading.Thread(target=vai, daemon=True); t.start(); return t


# ── 2 · O INTELECTO LÊ ──────────────────────────────────────────────────────────────────────────────────────────────

def o_intelecto_le(F):
    """2 · COM QUEM ELE FALA. O que ele quis dizer, quem responde entende por si (pensa); só a Elia, e quem compra, são lidos por inteiro já aqui. O balão ganha o nome na hora. → False: era só para o Claudinho. A fala não chegou à mesa dele? Quem estava falando diz isso, na hora:
    ninguém fica esperando uma resposta que não vem"""
    if F.foto and not olha_a_foto(F): return True
    procura = ja_procura(F)
    try: F.leu = leitura.pela_mesa(F.texto, F.com, F.mesa and F.mesa.quem or (F.com,), quem=F.quem, aula=F.aula)[0]
    except Exception as e: F.log('a leitura da mesa (segue com quem estava falando): %s' % str(e)[:160])
    F.marca('com quem ele fala')
    if procura: procura.join(5)
    if F.leu and CLAUDINHO in F.leu and F.mesa and F.mesa.claudinho:   # é (também) para o Claudinho: vai à mesa dele, e quem responde daqui é o resto
        try: F.mesa.claudinho(F.texto); F.log('a leitura: a fala é para o Claudinho — foi à mesa')
        except Exception as e: F.nao_chegou = NAO_CHEGOU; F.log('a fala ao Claudinho não foi (%s)' % str(e)[:160])
        F.leu = tuple(x for x in F.leu if x != CLAUDINHO)
        if not F.leu: F.so_o_claudinho, F.disse = not F.nao_chegou, F.nao_chegou; return False
    quem_ouve.conta('para', F.leu or (F.com,))
    return True


def olha_a_foto(F):
    """VEIO UMA FOTO, OU UM VÍDEO: quem a vê entende as duas juntas. O Intelecto a olha com a página de quem estava falando (intelecto.olha), e o que ela mostra passa a fazer parte da fala: assim se lê, se pensa, se responde e se guarda.
    O vídeo ela vê do começo ao fim, em quadros, e ao mesmo tempo o ouvido da casa escuta o que se diz nele. → False: não deu para ver, e quem a vê é a cabeça"""
    video = intelecto.e_video(F.foto); o_que = 'um vídeo' if video else 'uma foto'; ouviu = []
    def escuta():
        try:
            from voz import motor_quente; ouviu.append(motor_quente.ouve(F.CX, F.foto, sys.stdout) or 'ninguém fala nele')
        except Exception as e: F.log('o som do vídeo (segue com a imagem): %s' % str(e)[:160])
    ouvido = threading.Thread(target=escuta, daemon=True) if video and F.do_dono else None
    if ouvido: ouvido.start()
    try: r = intelecto.olha(F.foto, F.texto, F.com) if F.do_dono else {}
    except Exception as e: F.log('a foto (segue: a cabeça a vê): %s' % str(e)[:160]); r = {}
    F.viu = bool(r.get('vejo'))
    if ouvido: ouvido.join(90)
    if F.viu: F.texto += '\n(ele mandou %s, e é isto que se vê: %s.%s%s)' % (o_que, r['vejo'].rstrip(' .'), '' if r['nao_deu'].strip(' .').lower() == 'nada' else ' Não deu para ver: %s.' % r['nao_deu'].rstrip('.'), ' É isto que se ouve: %s.' % ouviu[0].rstrip(' .') if ouviu else '')
    F.marca('o Intelecto olhou %s' % o_que); return F.viu


# ── ◇ MANDOU APRENDER? ──────────────────────────────────────────────────────────────────────────────────────────────

def mandou_aprender(F):
    """MANDOU APRENDER (“aprende: …”)? Cumpre-se já, e é a resposta. E guarda-se a hora da última resposta de quem ESTAVA falando (ou da que ele arrastou): se esta fala a elogia, ou reclama dela, quem diz é a
    leitura inteira, depois (o_que_ele_achou). Só do dono; com quem é só dele (a Elia) nada se julga. → True: era “aprende: …”, e está cumprida"""
    if not F.do_dono or {F.com, *(F.leu or ())} <= set(casa.SO_DO_DONO): return False
    dela = F.com in casa.SO_DO_DONO
    try:
        if not dela: F.julgada = F.cita or (casos_da_conversa.todos(F.com) or [{}])[-1].get('em')
        F.disse = ordens_do_dono.cumpre(F.leu[0] if dela else F.com, F.texto) or ''
    except Exception as e: F.log('aprendizado: %s' % str(e)[:160])
    F.marca('ordens de aprender')
    return bool(F.disse)


# ── QUEM RESPONDE (a página A CONVERSA DE MESA) ─────────────────────────────────────────────────────────────────────

def quem_responde(F):
    """quem ele chamou, ou quem estava falando; e os outros a quem ele falou respondem junto. Outra fala dele para a mesma pessoa ainda
    pensava? As duas viram uma só, e são lidas juntas."""
    if F.leu: F.q, F.tambem = F.leu[0], list(F.leu[1:])
    juntas = F.mesa.junta(F) if F.mesa else None
    if not juntas: return
    F.texto = juntas
    if F.cita and F.do_dono: fio_da_conversa.arrastou(F.texto, F.cita)
    if F.foto and not F.viu: return
    try: leitura.pela_mesa(F.texto, F.q, (F.q,), quem=F.quem, aula=F.aula)   # só ele à mesa: quem responde já está dito
    except Exception as e: F.log('a leitura das falas juntas (segue): %s' % str(e)[:160])


# ── 3 · QUEM RESPONDE, PENSA ────────────────────────────────────────────────────────────────────────────────────────

def pensa(F, sozinho=False):
    """3 · QUEM RESPONDE, PENSA: a Stella, o Argus e a Elia do mesmo jeito (vontade.responde), cada um com a sua ficha, as suas ferramentas e o
    que lembra: entende, escolhe e fala num pedido só. sozinho = é outro da mesa respondendo junto: só fala, não faz (tambem).
    → o que ele quis, ou None (NÃO PENSOU): não é o dono, veio uma foto que ele não pôde ver, o Intelecto não respondeu, ou o versículo da Elia não passou pela
    trava. Num perigo ele também pensa: a leitura diz que há perigo, e o livro mestre diz o que se faz (dono 31/12)."""
    if not F.do_dono or F.foto and not F.viu: return None
    aula = F.aula_de(F.q)
    try:
        if F.q in casa.SO_DO_DONO:
            leitura.lida(F.texto, F.q, quem=F.quem, aula=aula)   # a Elia precisa do que se anota da aula; chamada no meio da conversa de outro, lê com as coisas dela
            if not intelecto.entendeu(F.texto): return None
        ela = vontade.responde(F.texto, fio_da_conversa.fio(F.q, F.texto), log=F.log, robo=F.q, aula=aula,
                             para=(lambda: False) if sozinho else F.foi_levada, cumpre=None if sozinho else lambda ferramenta: faz(F, o_que_ja_aprendeu(F), F.caminho, ferramenta))
        if ela and F.q in casa.SO_DO_DONO and ela.get('escolha') == 'falar' and not ela.get('da_fonte'):   # (a que a fonte já tinha escrita sai como está)
            certa = a_trava.trava(ela.get('fala'), F.texto, a=aula, segue=True)
            if not certa: F.log('a fala de %s não passou pela trava do versículo (segue pela reserva)' % F.q); return None
            ela = dict(ela, fala=certa)
        return ela and dict(ela, entendeu=intelecto.entendeu(F.texto))
    except Exception as e: F.log('a vontade de %s não veio (segue pela reserva): %s' % (F.q, str(e)[:200])); return None


def o_que_ja_aprendeu(F):
    """PARA FAZER, a leitura inteira vem já: o que se aprendeu para este pedido (a_licao) depende da ação que ela diz → a ficha, ou None"""
    leitura.anota(F.texto); return casos_da_conversa.a_licao(F.q, F.texto)


# ── 4 · ESCOLHE: falar, fazer, ou pedir ajuda ───────────────────────────────────────────────────────────────────────

def escolhe(F):
    """4 · ESCOLHE: falar, fazer, ou pedir ajuda. O que se faz aqui já foi feito enquanto ele pensava (faz), e quem conta é ele, falando."""
    F.caminho.insert(0, 'a vontade de quem responde: %s%s · o intelecto: %s' % (''.join('%s → ' % n for n, _ in F.ela['usou']), F.ela['escolha'], ultima()))
    if F.ela['escolha'] == 'falar': return dict(da_vontade(F.ela), caminho=F.caminho)
    leitura.anota(F.texto)                               # o que sobe leva o assunto, e se ele mandou fazer: a leitura inteira vem já
    if F.ela.get('seguiu'): return F.ela['seguiu']       # SÓ A CABEÇA FAZ: o pedido sobe com o nome da ferramenta
    return pede_ajuda(F)


def faz(F, ficha, caminho, ferramenta):
    """FAZER: a ferramenta roda, ou as mãos tocam no app, e o que aconteceu volta a quem fez. A que SÓ A CABEÇA FAZ volta como pedido a ela
    (chama). ficha = o que já se aprendeu para este pedido (a_licao). Os gestos do corpo ficam com a fala: o “bom” dele os tira daí."""
    with quem_ouve.junta('gesto') as gestos: r = reserva_da_fala._segue_a_memoria(F.texto, ferramenta, caminho, ficha, quem=ARGUS.upper(), sessao=pedido_a_cabeca.sessao_de(F.q))
    F.gestos += [g for g in gestos if g.get('faz') != 'olha']; return r


def pede_ajuda(F):
    """PEDIR AJUDA: sobe à cabeça de quem responde, o Claude do PC. A resposta chega depois (conversas_em_espera.a_cabeca_terminou)"""
    return {'texto': '', 'degrau': 'Cabeça', 'chama': {'sessao': pedido_a_cabeca.sessao_de(F.q)},
            'caminho': ['a memória não tem as palavras desta fala: sobe à cabeça (a conversa do Claude no PC)']}


# ── NÃO PENSOU? A RESERVA · NADA ESCRITO? UM MOTOR ──────────────────────────────────────────────────────────────────

def a_reserva(F):
    """NÃO PENSOU? A RESERVA: a resposta já escrita. A ferramenta que a leitura apontou é só uma primeira impressão, e aqui ninguém a escolheu: o que
    mexe, cria ou começa alguma coisa não se faz; sobe a quem pensa, que compara o pedido com a ferramenta. PARAR se faz na hora: nunca estraga nada.
    → None: nada escrito"""
    if F.do_dono: leitura.anota(F.texto)                 # quem ia entender sozinho não respondeu: agora é a leitura que diz
    if F.foto: return None
    escrita, duvida, aula, para = None, None, F.aula_de(F.q), F.do_dono and intelecto.decidiu(F.texto)
    if para and ferramentas.ensino(para).get('acao') == 'para':
        try: parou = faz(F, None, [], para)
        except Exception as e: parou = None; F.log('parar não deu (segue): %s' % str(e)[:160])
        if parou: return dict(parou, caminho=parou['caminho'] + ['o intelecto: %s' % ultima()])
    try: escrita, duvida = atendimento.pronta(F.q, F.texto, quem=F.quem, aula=aula), leitura.hesitou(F.q)
    except Exception as e: F.log('memória (segue para o cérebro): %s' % str(e)[:160])
    if escrita and escrita.get('falta'): F.log('a memória tem a resposta de "%s", mas a loja ainda não sabe: %s — sobe' % ((escrita.get('licao') or {}).get('assunto'), ', '.join(escrita['falta'])[:200]))
    if not (escrita and escrita.get('resposta')): return None
    return dict(da_memoria(escrita), hesitou=duvida, caminho=['a memória respondeu (resposta pronta), sem pensar · o intelecto: %s' % ultima()])


def um_motor(F):
    """NADA ESCRITO? UM MOTOR, só para o dono. No PC é a cabeça, como quem pede ajuda; na nuvem, onde ela é paga (regra 23), a ESCADA: a pergunta
    difícil vai direto ao Claude, a conversa ao Groq. O motor recebe a frase com as abreviações por inteiro ("kd vc" → "cade voce"), o mesmo
    fio de todos (fio_da_conversa.fio) e a foto."""
    if not F.do_dono: return {'texto': None, 'degrau': None, 'caminho': ['sem o carimbo de dono: só a memória responde (nem a escada nem a cabeça)']}
    if not F.na_escada: return pede_ajuda(F)
    try:
        pessoa = ('dono', 'cliente'); dito = intelecto.por_extenso(F.texto)
        fio = [{'de': 'dono' if q in pessoa else 'claude', 'sessao': None if q in pessoa else (F.q if q == 'robô' else q).upper(), 'texto': t} for q, t in fio_da_conversa.fio(F.q, F.texto)]
        fio.append({'de': 'dono', 'texto': dito, 'em': F.em}); caminho, peso = escada.decide(dito)
        F.log('a escada decidiu (depois da memória; o intelecto: %s): %s (peso %s) — "%s"' % (ultima(), caminho, peso, dito[:60]))
        if F.motor: return F.motor(dito, fio) or {}
        return reserva_da_fala.conversa(dito, None, [], fio, lugar='chat', imagens=as_imagens(F.foto), caminho_=caminho, maos_de=ARGUS.upper()) or {}
    except Exception as e: return {'texto': None, 'degrau': None, 'caminho': ['%s: %s' % (type(e).__name__, e)]}


def as_imagens(arq):
    """o que vai a um motor que enxerga: a foto; do vídeo, quatro quadros dele"""
    if not intelecto.e_video(arq): return [foto_menor(arq)] if arq else []
    Q = list(intelecto.quadros(arq).values()); return Q[::max(1, len(Q) // 4)][:4]


def foto_menor(arq, lado=1024):
    """a foto que ele mandou, em até 1024 px (o Groq que enxerga recusou foto grande no plano grátis: 05/12)"""
    foto = open(arq, 'rb').read()
    try:
        from PIL import Image
        im = Image.open(io.BytesIO(foto)).convert('RGB')
        if max(im.size) <= lado: return foto
        im.thumbnail((lado, lado)); menor = io.BytesIO(); im.save(menor, 'JPEG', quality=82); return menor.getvalue()
    except Exception: return foto


# ── a resposta, conforme de onde ela veio ───────────────────────────────────────────────────────────────────────────

def da_vontade(ela):
    """a resposta de quem pensou e quis falar"""
    fez = ' · '.join(re.sub(r'ARQUIVO\{[^}]*\}\s*', '', v) for n, v in ela['usou'] if n in ferramentas.FAZEM) or None   # o que ele FEZ (não o que só leu), como a ferramenta contou
    return {'texto': ela['fala'], 'degrau': 'Vontade', 'consultas': ela['usou'], 'resultado': fez}


def da_memoria(escrita):
    """a resposta que já estava escrita; a ficha que respondeu vai junto (o elogio ensina a ela), a não ser que tenham sido juntados pedaços de várias"""
    ficha = None if escrita.get('juntou') else (escrita.get('licao') or {}).get('assunto')
    return {'texto': escrita['resposta'], 'degrau': 'Memória', 'juntou': escrita.get('juntou'), 'gaveta': ficha, 'licao': escrita.get('licao'), 'consultas': escrita.get('consultas') or []}


def ultima():
    """o que o Intelecto leu nesta fala, para o registro"""
    try: return intelecto.ultima()
    except Exception as e: return 'sem o intelecto (%s)' % type(e).__name__


def limpa_o_balao(F):
    """o que ele começou a escrever não é o que sai (prometia, ou sobe): o balão o tira"""
    if (F.r or {}).get('degrau') not in FALA_PRONTA: quem_ouve.conta('Memória', '')


# ── 5 · A RESPOSTA SAI ──────────────────────────────────────────────────────────────────────────────────────────────

def a_resposta_sai(F):
    """5 · A RESPOSTA SAI, venha de onde vier: falou, fez ou pediu ajuda. Pediu ajuda sem dizer nada: a resposta é a da cabeça, e chega depois.
    Ninguém pôde pensar: ele diz o que a ficha dele diz sem motor, e a pergunta espera um (só a do dono)."""
    F.marca('a resposta'); r = F.r = dict(F.r); F.soube = bool(r.get('texto'))
    if not F.do_dono: r.pop('chama', None); r.pop('recado', None)      # o poder vem só do carimbo de dono
    F.log('cérebro %s a %s: quem respondeu: %s · %s' % ('respondeu (%s)' % r.get('degrau') if F.soube else 'sem resposta', no_registro(F.q, '"%s"' % str(F.texto)[:60]), F.q.upper(),
          ' | '.join(no_registro(F.q, x)[:420] for x in (r.get('caminho') or ['(a escada não disse o caminho)']))[:1600]))
    if F.soube and r.get('degrau') != 'Memória':                            # A JUNÇÃO (a da memória já vem juntada)
        certo = intelecto.junta(r['texto'], dele=F.texto)
        if certo != r['texto']: r.pop('lingua', None)                   # a fala mudou: a língua que o motor disse não é a dela
        r['texto'] = certo
    if r.get('texto'): F.disse = r['texto']
    elif not r.get('chama'): F.disse = personalidade.sem_motor(F.q); F.espera_motor = F.do_dono
    if F.nao_chegou: F.disse = '\n\n'.join(x for x in (F.disse, F.nao_chegou) if x)


def no_registro(q, t):
    """o que vai ao registro (ponte.log) de uma conversa: com quem é só do dono (a Elia), o caminho e os tempos, e não as palavras dele nem as dela, nem o assunto"""
    return re.sub(r'^".*"$|(?<=\()".*?"(?=\))|"[^"]*"|“[^”]*”|(?<=o assunto: ).*?(?= \((?:continua|novo)\))', '"…"', str(t), flags=re.S) if q in casa.SO_DO_DONO else str(t)   # (com aspas dentro da fala, também: sai a fala inteira)


# ── 6 · O HISTÓRICO E A FOLHA ──────────────────────────────────────────────────────────────────────────

def o_que_foi_dito_vai_ao_historico(F):
    """6 · O QUE FOI DITO VAI AO HISTÓRICO de quem respondeu: a fala, a resposta e o que foi feito, na mesma linha, inteiras; e com ela o que o Intelecto entendeu, o que quem respondeu pensou e queria (também se pediu ajuda: a resposta ainda vem) e os gestos"""
    r, ela = F.r, F.ela or {}
    try:
        casos_da_conversa.guarda(F.q, F.texto, None, F.disse, F.gestos or None, r.get('resultado'), em=F.em, lugar=F.lugar, quem=F.quem, degrau=r.get('degrau') if F.soube else casos_da_conversa.NINGUEM, pensou=ela.get('pensou'), quis=ela.get('quero'),
                     **{k: r.get(k) for k in ('estranhos', 'juntou', 'consultas', 'gaveta', 'herdou', 'tipo', 'hesitou', 'licao')})
        F.guardada = True
    except Exception as e: F.log('aprendizado: %s' % str(e)[:160])


def so_a_fala_vai_ao_historico(F):
    """o caminho acabou antes (era para o Claudinho, ou “aprende: …”), ou o que foi feito não se guardou: a fala não se perde"""
    try: conversa.lembra(F.q, F.lugar, F.em, F.texto, F.disse)
    except Exception as e: F.log('memória: %s' % str(e)[:160])


def o_que_ela_nao_soube_vai_a_folha(F):
    """O QUE ELA NÃO SOUBE VAI À FOLHA: quem atendeu anota, ao lado, sem atrasar a conversa. ELA SOUBE? quem olha é a folha (estudo.lista)"""
    def anota(pasta):
        try:
            novos = ciclo.conversa_guardada(pasta).get('novos')
            if novos: F.log('fila do estudo: %d item(ns) novo(s) desta conversa' % novos)
        except Exception as e: F.log('fila do estudo (segue): %s' % str(e)[:160])
    if F.guardada: threading.Thread(target=anota, args=(cadernos.PASTA,), daemon=True).start()


# ── 7 · AS ANOTAÇÕES, DEPOIS DA RESPOSTA ────────────────────────────────────────────────────────────────────────────

def depois_da_resposta(F):
    """A RESPOSTA JÁ FOI, e o resto corre ao lado: as anotações e, se foi a Stella quem respondeu ao dono, ela segue (8). Pediu ajuda: nada disse ainda, e só segue livre quando a explicação chegar"""
    conversou = (F.ela['entendeu'], F.disse) if F.ela and F.disse else None
    def segue():
        if F.do_dono and F.guardada: as_anotacoes(F)
        if F.do_dono and F.q == casa.STELLA: ela_segue(F.CX, F.log, conversou)
    threading.Thread(target=segue, daemon=True).start()


def as_anotacoes(F):
    """7 · AS ANOTAÇÕES: o Intelecto lê a fala por inteiro (o assunto, o que ele achou, a informação que ela traz, de quem é), e cada coisa vai ao lugar dela."""
    t = time.time(); fio = None
    try: fio = leitura.anota(F.texto)
    except Exception as e: F.log('a leitura inteira (segue): %s' % str(e)[:160])
    o_que_ele_achou(F); a_informacao_vai_a_ficha(F, fio)
    try: casos_da_conversa.leu_depois(F.q, F.em, F.texto)
    except Exception as e: F.log('o assunto no caso (segue): %s' % str(e)[:160])
    F.log('as anotações, depois da resposta, em %.1f s: %s' % (time.time() - t, no_registro(F.q, ultima())[:700]))


def o_que_ele_achou(F):
    """ELOGIOU OU RECLAMOU? Vale para a resposta de antes (F.julgada), e não para a que acabou de sair. O elogio ensina; o que a reclamação desfaz já não volta na próxima"""
    if not F.julgada: return
    try: casos_da_conversa.veredito(F.com, F.texto, cita=F.julgada)
    except Exception as e: F.log('aprendizado: %s' % str(e)[:160])


def a_informacao_vai_a_ficha(F, fio=None):
    """A INFORMAÇÃO VAI À FICHA: a do assunto, se foi a Stella; a da pessoa, sempre (informacao.guarda). fio = o de quando ele falou: a resposta de agora já está no histórico, e não é a ela que ele respondia"""
    try: informacao.guarda(F.texto, F.q, None if fio is None else informacao.o_que_ele_ouviu(F.texto, fio))
    except Exception as e: F.log('a informação à ficha (segue): %s' % str(e)[:160])


# ── 8 · DEPOIS, A STELLA SEGUE ──────────────────────────────────────────────────────────────────────────────────────

def ela_segue(CX, log, conversou=None):
    """ELA VÊ SE ELE ATENDEU o que ela pediu ou perguntou (vontade.ouviu). NA CONVERSA, UMA BOCA SÓ: ela só segue livre (vontade.vive) quando há
    motivo, a aula que ela mesma escolheu abrir nesta conversa. conversou = (o que ela entendeu, o que respondeu); None = não foi a vontade
    dela que respondeu. Depois, A ARRUMAÇÃO: a ficha que ganhou linha é relida, sem ocupar a placa da conversa."""
    try:
        r = vontade.vive(CX, log, conversa=conversou) if conversou and vontade.vai_abrir() else vontade.ouviu(CX, log)
        if r: log(r)
    except Exception as e: log('o que ela faz depois da conversa (segue): %s' % str(e)[:160])
    try:
        for nome in arrumacao.mexidas(): arrumacao.o_que_vale(nome, log)
    except Exception as e: log('a segunda cadeira (segue): %s' % str(e)[:160])
