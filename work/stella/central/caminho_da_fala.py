"""O CAMINHO DE UMA FALA: o atendimento único, igual para todos (a Stella, o Argus e a Elia).

É a página "O CAMINHO DE UMA FALA" do circuito, e se lê como ela: cada caixa do desenho é uma função daqui, com o nome dela e na
mesma ordem, e cada pergunta é um `if` de `atende`.

    1 a fala chega → 2 o Intelecto lê → ◇ elogiou ou reclamou? → 3 quem responde, pensa → ◇ pensou?
        sim → 4 escolhe: falar · fazer · pedir ajuda
        não → a reserva → ◇ tinha escrito? não → um motor
    → 5 a resposta sai → 6 a informação vai à ficha → 7 o que foi dito vai ao histórico → ◇ ela soube? não → a folha
    → 8 depois, a Stella segue → a arrumação

Quem chama é a ponte (ponte_stella._conversa), com a fala que chegou do app. No PC e na nuvem é o mesmo caminho."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import copy, io, re, threading, time
import guarda, aprende, conversa, bibliotecaria, intelecto, livre, escada, ciclo, trabalho, pede_stella
from fonte import ferramentas, biblia

ARGUS = casa.ROBOS[0]                    # as mãos e os olhos são dele: um corpo só, qualquer que seja o robô que responde
CLAUDINHO = casa.SESSAO.lower()
FALA_PRONTA = ('Vontade', 'Memória')     # os degraus em que quem respondeu já tem o que dizer: nada sobe


class Fala:
    """UMA FALA, do começo ao fim. A porta preenche o que sabe dela; cada passo do caminho escreve o que descobriu."""

    def __init__(self, texto, em, CX, log=print, *, quem, com=ARGUS, lugar='sala', foto=None, cita=None, aula=None,
                 mesa=None, claudinho=None, junta=None, levou=None, na_escada=False, motor=None):
        # o que a porta sabe
        self.texto, self.em, self.CX, self.log, self.lugar = texto, em, CX, log, lugar
        self.quem = quem              # 'dono' só com o carimbo que a nuvem dá pelo login dele; qualquer outro é 'cliente'. É obrigatório dizer: ninguém vira dono por esquecimento
        self.do_dono = quem == 'dono'
        self.com = com                # com quem ele estava falando
        self.foto = foto              # a foto que veio junto (a memória não a vê: com foto, nunca a resposta já escrita)
        self.cita = cita              # a hora da fala que ele arrastou para responder
        self.aula = aula              # a aula da Elia aberta na tela dele
        self.mesa = mesa or (com,)    # quem está na conversa (casa.mesa); sem mesa — ele arrastou a fala de alguém —, só quem estava falando
        self.claudinho = claudinho    # como entregar uma fala ao Claudinho, quando ele está na mesa do laboratório
        self.junta = junta            # as falas seguidas: junta esta à de antes que ainda pensava (→ o texto das duas, ou None)
        self.levou = levou            # as falas seguidas: outra levou esta? (o texto dela já vai dentro da outra)
        self.na_escada = na_escada    # só na nuvem, onde não há Intelecto: o que não está escrito quem pensa é a escada
        self.motor = motor            # a prova troca o motor da escada por um de mentira
        # o que o caminho descobre
        self.leu = None               # a quem ele fala (o Intelecto diz); None = não leu
        self.q, self.tambem = com, []  # quem responde, e os outros a quem ele falou
        self.elogio = None            # (o que ele disse, a hora da fala elogiada): ensina depois da resposta
        self.ela, self.caminho = None, []   # o que quem responde quis (livre.responde; None = não pensou), e por onde a fala andou (o registro)
        self.r = {}                   # a resposta de quem pensou: o texto, de onde veio (degrau), o caminho, e o mais que trouxer
        self.soube = False            # a resposta veio com palavras? (o que não veio é o que a folha estuda)
        self.disse = ''               # o que foi dito a ele
        self.so_o_claudinho = self.levada = self.espera_motor = self.guardada = False
        self.t0, self.tempos = time.time(), []

    def com_outro(self, q):
        """a mesma fala, com outro da mesa respondendo: o que cada um descobre é só dele"""
        F = copy.copy(self); F.q, F.ela, F.caminho, F.r, F.disse, F.soube, F.guardada = q, None, [], {}, '', False, False; return F

    def aula_de(self, q):
        return self.aula if q in casa.SO_DO_DONO else None

    def foi_levada(self, fecha=False):
        """outra fala dele, para a mesma pessoa, levou esta? · fecha = a resposta vai sair agora: daqui em diante nenhuma a leva mais"""
        self.levada = bool(self.levou and self.levou(fecha))
        return self.levada

    def marca(self, passo):
        """O CRONÔMETRO: quanto passou desde a chegada, e quanto disso foi a memória indo à nuvem"""
        s, idas = guarda.medida()
        self.tempos.append('%s %.1f' % (passo, time.time() - self.t0) + (' (na nuvem %.1f em %d idas)' % (s, idas) if idas else ''))


def atende(F):
    """O CAMINHO INTEIRO, na ordem do desenho → a mesma fala, com quem respondeu (F.q), a resposta (F.r) e o que foi dito (F.disse)"""
    try:
        a_fala_chega(F)
        if not o_intelecto_le(F): return F               # era só para o Claudinho: ninguém daqui responde
        if elogiou_ou_reclamou(F): return F              # “aprende: …”: já ensinou, e já respondeu
        quem_responde(F)
        F.ela = pensa(F)
        if F.foi_levada(): return F
        F.r = escolhe(F) if F.ela else a_reserva(F)      # PENSOU?
        F.marca('pensou'); limpa_o_balao(F)
        if not F.r and not F.foi_levada(): F.r = um_motor(F)      # TINHA ESCRITO?
        if F.foi_levada(fecha=True): return F            # outra fala levou esta enquanto ele pensava: a resposta dela não sai
        a_resposta_sai(F)
        a_informacao_vai_a_ficha(F)
        o_que_foi_dito_vai_ao_historico(F)
        o_que_ela_nao_soube_vai_a_folha(F)               # ELA SOUBE? quem responde é a própria folha
        return F
    finally:
        o_elogio_ensina(F)
        if not F.levada:
            if not F.guardada: so_a_fala_vai_ao_historico(F)
            a_stella_segue(F)
        F.marca('guardou'); F.log('tempos (s, somados desde a chegada): ' + ' · '.join(F.tempos))


# ── 1 · A FALA CHEGA ────────────────────────────────────────────────────────────────────────────────────────────────

def a_fala_chega(F):
    """1 · A FALA CHEGA: o login diz quem fala. A memória é a da caixa de quem atende, e a fala que ele arrastou vem junto."""
    guarda.medida(True); aprende.na_caixa(F.CX)
    if F.cita and F.do_dono: bibliotecaria.arrastou(F.texto, F.cita)


# ── 2 · O INTELECTO LÊ ──────────────────────────────────────────────────────────────────────────────────────────────

def o_intelecto_le(F):
    """2 · O INTELECTO LÊ, uma vez só: com quem ele fala e o que quis dizer. O balão ganha o nome na hora. → False: era só para o Claudinho"""
    if F.foto: return True
    try: F.leu = aprende.pela_mesa(F.texto, F.com, F.mesa, quem=F.quem, aula=F.aula)[0]
    except Exception as e: F.log('a leitura da mesa (segue com quem estava falando): %s' % str(e)[:160])
    F.marca('o Intelecto leu')
    if F.leu and CLAUDINHO in F.leu and F.claudinho:   # é (também) para o Claudinho: vai à mesa dele, e quem responde daqui é o resto
        foi = False
        try: F.claudinho(F.texto); foi = True; F.log('a leitura: a fala é para o Claudinho — foi à mesa')
        except Exception as e: F.log('a fala ao Claudinho não foi (%s)' % str(e)[:160])
        F.leu = tuple(x for x in F.leu if x != CLAUDINHO)
        if not F.leu: F.so_o_claudinho = foi; return False
    no_balao('para', F.leu or (F.com,))
    return True


def no_balao(o_que, valor):
    """o que o balão do app mostra enquanto se pensa: quem ouve é a ponte (escada.escrevendo)"""
    ouve = escada.ouvinte()
    if ouve: ouve(o_que, valor)


# ── ◇ O SENHOR ELOGIOU OU RECLAMOU? ─────────────────────────────────────────────────────────────────────────────────

def elogiou_ou_reclamou(F):
    """O SENHOR ELOGIOU OU RECLAMOU? Vale para a última resposta de quem ESTAVA falando (ou para a que ele arrastou). Julgar e ensinar são só
    do dono, e com quem é só dele (a Elia) nada se julga. A reclamação vale já, antes da resposta: o que ela desfaz não pode voltar nesta; o
    elogio não muda esta resposta, e ensina depois dela (o_elogio_ensina). → True: era “aprende: …”, e está cumprida"""
    if not F.do_dono or {F.com, *(F.leu or ())} <= set(casa.SO_DO_DONO): return False
    dela = F.com in casa.SO_DO_DONO
    try:
        if not dela and aprende.julga(F.texto, F.com) == 'bom': F.elogio = (F.texto, F.cita or (aprende.casos(F.com) or [{}])[-1].get('em'))
        elif not dela: aprende.veredito(F.com, F.texto, cita=F.cita)
        F.disse = aprende.comando(F.leu[0] if dela else F.com, F.texto) or ''
    except Exception as e: F.log('aprendizado: %s' % str(e)[:160])
    F.marca('elogio, reclamação e ordens de aprender')
    return bool(F.disse)


def o_elogio_ensina(F):
    """O ELOGIO ENSINA, com a resposta já dada: gravar os cadernos leva segundos, e um “obrigado” não espera por isso"""
    def ensina(disse, hora):
        try: aprende.veredito(F.com, disse, cita=hora)
        except Exception as e: F.log('aprendizado: %s' % str(e)[:160])
    if F.elogio and F.elogio[1]: threading.Thread(target=ensina, args=F.elogio, daemon=True).start()


# ── QUEM RESPONDE (a página A CONVERSA DE MESA) ─────────────────────────────────────────────────────────────────────

def quem_responde(F):
    """quem ele chamou, ou quem estava falando; e os outros a quem ele falou respondem junto. Outra fala dele para a mesma pessoa ainda
    pensava? As duas viram uma só, e são lidas juntas."""
    if F.leu: F.q, F.tambem = F.leu[0], list(F.leu[1:])
    juntas = F.junta(F.q, F.tambem) if F.junta else None
    if not juntas: return
    F.texto = juntas
    if F.cita and F.do_dono: bibliotecaria.arrastou(F.texto, F.cita)
    if F.foto: return
    try: aprende.pela_mesa(F.texto, F.q, (F.q,), quem=F.quem, aula=F.aula)   # só ele à mesa: quem responde já está dito
    except Exception as e: F.log('a leitura das falas juntas (segue): %s' % str(e)[:160])


# ── 3 · QUEM RESPONDE, PENSA ────────────────────────────────────────────────────────────────────────────────────────

def pensa(F, sozinho=False):
    """3 · QUEM RESPONDE, PENSA: a Stella, o Argus e a Elia do mesmo jeito (livre.responde), cada um com a sua ficha, as suas ferramentas e o
    que lembra. sozinho = é outro da mesa respondendo junto: só fala, não faz (tambem).
    → o que ele quis, ou None (NÃO PENSOU): não é o dono, veio foto, o Intelecto não leu esta fala, ela é de PERIGO (aí vale o que já está
    escrito, com quem chamar), ou o versículo da Elia não passou pela trava."""
    if not F.do_dono or F.foto: return None
    aula = F.aula_de(F.q)
    try:
        if not intelecto.entendeu(F.texto): return None
        ficha = aprende.lida(F.texto, F.q, quem=F.quem, aula=aula)
        if ficha and ficha.get('grupo') == bibliotecaria.PERIGO: return None
        ela = livre.responde(F.texto, bibliotecaria.fio(F.q, F.texto), a_receita(ficha), log=F.log, robo=F.q, aula=aula,
                             para=(lambda: False) if sozinho else F.foi_levada, cumpre=None if sozinho else lambda ferramenta: faz(F, ficha, F.caminho, ferramenta))
        if ela and F.q in casa.SO_DO_DONO and ela.get('escolha') == 'falar' and not ela.get('da_fonte'):   # (a que a fonte já tinha escrita sai como está)
            certa = biblia.trava(ela.get('fala'), F.texto, a=aula, segue=True)
            if not certa: F.log('a fala de %s não passou pela trava do versículo (segue pela reserva)' % F.q); return None
            ela = dict(ela, fala=certa)
        return ela and dict(ela, entendeu=intelecto.entendeu(F.texto))
    except Exception as e: F.log('a vontade de %s não veio (segue pela reserva): %s' % (F.q, str(e)[:200])); return None


def a_receita(ficha):
    """a ferramenta que a aula desta situação ensinou: a que ela ganhou tem o nome dela (ferramentas.ganha_de); a que são passos, "maos"; '' = nenhuma"""
    r = (ficha or {}).get('resolve') or {}
    return ferramentas.ganha_de(ficha) or (r.get('ferramenta') if r.get('passos') else '')


# ── 4 · ESCOLHE: falar, fazer, ou pedir ajuda ───────────────────────────────────────────────────────────────────────

def escolhe(F):
    """4 · ESCOLHE: falar, fazer, ou pedir ajuda. O que se faz aqui já foi feito enquanto ele pensava (faz), e quem conta é ele, falando."""
    F.caminho.insert(0, 'a vontade de quem responde: %s%s · o intelecto: %s' % (''.join('%s → ' % n for n, _ in F.ela['usou']), F.ela['escolha'], ultima()))
    if F.ela['escolha'] == 'falar': return dict(da_vontade(F.ela), caminho=F.caminho)
    if F.ela.get('seguiu'): return F.ela['seguiu']       # SÓ A CABEÇA FAZ: o pedido sobe com o nome da ferramenta
    return pede_ajuda(F)


def faz(F, ficha, caminho, ferramenta=None):
    """FAZER: a ferramenta roda, ou as mãos tocam no app, e o que aconteceu volta a quem fez. A que SÓ A CABEÇA FAZ volta como pedido a ela
    (chama). ferramenta = a que ele escolheu; sem ela, a que o Intelecto disse ao ler (a reserva)."""
    return pede_stella._segue_a_memoria(F.texto, ficha, None, caminho, quem=ARGUS.upper(), sessao=trabalho.cabeca(F.q), dito=ferramenta)


def pede_ajuda(F):
    """PEDIR AJUDA: sobe à cabeça de quem responde, o Claude do PC. A resposta chega depois (ponte_stella.fecha_pendentes)"""
    return {'texto': '', 'degrau': 'Cabeça', 'chama': {'sessao': trabalho.cabeca(F.q)},
            'caminho': ['a memória não tem as palavras desta fala: sobe à cabeça (a conversa do Claude no PC)']}


# ── NÃO PENSOU? A RESERVA · NADA ESCRITO? UM MOTOR ──────────────────────────────────────────────────────────────────

def a_reserva(F):
    """NÃO PENSOU? A RESERVA: primeiro se faz o que o Intelecto disse para fazer (só para o dono); depois sai a resposta já escrita.
    → None: nada escrito"""
    if F.foto: return None
    seguiu, escrita, duvida, aula = None, None, None, F.aula_de(F.q)
    if F.do_dono:
        try: seguiu = faz(F, aprende.lida(F.texto, F.q, quem=F.quem, aula=aula), [])
        except Exception as e: F.log('o que o Intelecto disse para fazer (segue): %s' % str(e)[:160])
    if seguiu: seguiu = dict(seguiu, caminho=list(seguiu.get('caminho') or []) + ['o intelecto: %s' % ultima()])
    if seguiu and seguiu.get('degrau') == 'Ferramenta': return seguiu   # o que ela fez é a resposta: a memória não fala por cima
    try: escrita, duvida = aprende.pronta(F.q, F.texto, quem=F.quem, aula=aula), aprende.hesitou(F.q)
    except Exception as e: F.log('memória (segue para o cérebro): %s' % str(e)[:160])
    if escrita and escrita.get('falta'): F.log('a memória tem a resposta de "%s", mas a loja ainda não sabe: %s — sobe' % ((escrita.get('licao') or {}).get('assunto'), ', '.join(escrita['falta'])[:200]))
    if not (escrita and escrita.get('resposta')): return seguiu         # vai à cabeça: a memória não tinha o "recebido"
    return dict(da_memoria(escrita), hesitou=duvida, caminho=['a memória respondeu (resposta pronta), sem pensar · o intelecto: %s' % ultima()],
                **({'chama': seguiu['chama']} if seguiu and seguiu.get('chama') else {}))


def um_motor(F):
    """NADA ESCRITO? UM MOTOR, só para o dono. No PC é a cabeça, como quem pede ajuda; na nuvem, onde ela é paga (regra 23), a ESCADA: a pergunta
    difícil vai direto ao Claude, a conversa ao Groq. O motor recebe a frase com as abreviações por inteiro ("kd vc" → "cade voce"), o mesmo
    fio de todos (bibliotecaria.fio) e a foto."""
    if not F.do_dono: return {'texto': None, 'degrau': None, 'caminho': ['sem o carimbo de dono: só a memória responde (nem a escada nem a cabeça)']}
    if not F.na_escada: return pede_ajuda(F)
    try:
        pessoa = ('dono', 'cliente'); dito = intelecto.por_extenso(F.texto)
        fio = [{'de': 'dono' if q in pessoa else 'claude', 'sessao': None if q in pessoa else (F.q if q == 'robô' else q).upper(), 'texto': t} for q, t in bibliotecaria.fio(F.q, F.texto)]
        fio.append({'de': 'dono', 'texto': dito, 'em': F.em}); caminho, peso = escada.decide(dito)
        F.log('a escada decidiu (depois da memória; o intelecto: %s): %s (peso %s) — "%s"' % (ultima(), caminho, peso, dito[:60]))
        if F.motor: return F.motor(dito, fio) or {}
        return pede_stella.conversa(dito, None, [], fio, lugar='chat', imagens=[foto_menor(F.foto)] if F.foto else [], caminho_=caminho, maos_de=ARGUS.upper()) or {}
    except Exception as e: return {'texto': None, 'degrau': None, 'caminho': ['%s: %s' % (type(e).__name__, e)]}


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
    return {'texto': ela['fala'], 'degrau': 'Vontade', 'consultas': [n for n, _ in ela['usou']], 'resultado': fez, 'pensou': ela.get('pensou')}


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
    if (F.r or {}).get('degrau') not in FALA_PRONTA: no_balao('Memória', '')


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
    elif not r.get('chama'): F.disse = casa.sem_motor(F.q); F.espera_motor = F.do_dono


def no_registro(q, t):
    """o que vai ao registro (ponte.log) de uma conversa: com quem é só do dono (a Elia), o caminho e os tempos, e não as palavras dele nem as dela, nem o assunto"""
    return re.sub(r'^".*"$|(?<=\()".*?"(?=\))|"[^"]*"|“[^”]*”|(?<=o assunto: ).*?(?= \((?:continua|novo)\))', '"…"', str(t), flags=re.S) if q in casa.SO_DO_DONO else str(t)   # (com aspas dentro da fala, também: sai a fala inteira)


# ── 6 · 7 · A FICHA, O HISTÓRICO E A FOLHA ──────────────────────────────────────────────────────────────────────────

def a_informacao_vai_a_ficha(F):
    """6 · A INFORMAÇÃO VAI À FICHA, quando foi pela vontade que se respondeu: a do assunto, se foi a Stella; a da pessoa, sempre (bibliotecaria.guarda_momento)"""
    if not (F.ela and F.disse): return
    try: bibliotecaria.guarda_momento(F.texto, F.q)
    except Exception as e: F.log('a informação à ficha (segue): %s' % str(e)[:160])


def o_que_foi_dito_vai_ao_historico(F):
    """7 · O QUE FOI DITO VAI AO HISTÓRICO de quem respondeu: a fala, a resposta e o que foi feito, na mesma linha, inteiras"""
    r = F.r
    try:
        aprende.caso(F.q, F.texto, None, F.disse, None, r.get('resultado'), em=F.em, lugar=F.lugar, quem=F.quem, degrau=r.get('degrau') if F.soube else aprende.NINGUEM,
                     **{k: r.get(k) for k in ('estranhos', 'juntou', 'consultas', 'gaveta', 'herdou', 'tipo', 'hesitou', 'licao', 'pensou')})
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
    if F.guardada: threading.Thread(target=anota, args=(aprende.PASTA,), daemon=True).start()


# ── 8 · DEPOIS, A STELLA SEGUE ──────────────────────────────────────────────────────────────────────────────────────

def a_stella_segue(F):
    """8 · DEPOIS, A STELLA SEGUE, só quando foi ela quem respondeu ao dono. Pediu ajuda: nada disse ainda, e só segue livre quando a explicação chegar"""
    if F.do_dono and F.q == casa.STELLA:
        threading.Thread(target=ela_segue, args=(F.CX, F.log, (F.ela['entendeu'], F.disse) if F.ela and F.disse else None), daemon=True).start()


def ela_segue(CX, log, conversou=None):
    """ELA VÊ SE ELE ATENDEU o que ela pediu ou perguntou (livre.ouviu). NA CONVERSA, UMA BOCA SÓ: ela só segue livre (livre.vive) quando há
    motivo, a aula que ela mesma escolheu abrir nesta conversa. conversou = (o que ela entendeu, o que respondeu); None = não foi a vontade
    dela que respondeu. Depois, A ARRUMAÇÃO: a ficha que ganhou linha é relida, sem ocupar a placa da conversa."""
    try:
        r = livre.vive(CX, log, conversa=conversou) if conversou and livre._ABRE.get('q') else livre.ouviu(CX, log)
        if r: log(r)
    except Exception as e: log('o que ela faz depois da conversa (segue): %s' % str(e)[:160])
    try:
        for nome in bibliotecaria.mexidas(): bibliotecaria.o_que_vale(nome, log)
    except Exception as e: log('a segunda cadeira (segue): %s' % str(e)[:160])


# ── OS OUTROS, AO MESMO TEMPO (a página A CONVERSA DE MESA) ─────────────────────────────────────────────────────────

def tambem(F, q, vale=lambda: True):
    """OS OUTROS, AO MESMO TEMPO: outro a quem ele falou junto responde à mesma fala, pelas mesmas caixas: PENSA, e fala se quis falar; não
    pensou, vale a resposta já escrita. Só fala: o que é para fazer é de quem respondeu primeiro, e daqui nada sobe à cabeça.
    vale() = a do primeiro fechou, e saiu? (uma fala seguida pode ter levado esta: o que não saiu não se guarda)
    → o que ele disse, ou None: fica calado"""
    F = F.com_outro(q)
    try:
        F.ela = pensa(F, sozinho=True)
        if F.ela:
            if F.ela['escolha'] != 'falar' or not vale(): return None
            F.r = da_vontade(F.ela); F.r['texto'] = intelecto.junta(F.r['texto'], dele=F.texto)
        else:
            escrita = aprende.pronta(q, F.texto, quem=F.quem)
            if not vale(): return None
            if not (escrita and escrita.get('resposta')): F.log('%s na conversa de mesa: a memória dele não tem as palavras desta fala — fica calado (%s)' % (q, no_registro(q, ultima()))); return None
            F.r = da_memoria(escrita); ficha = F.r['gaveta'] is not None and aprende._ficha(aprende.fichas(), F.r['gaveta'])
            if ficha and aprende.resolve_de(ficha, F.texto)[0] == 'sessao': return None      # é trabalho: só de quem responde primeiro
        F.soube, F.disse = True, F.r['texto']
        o_que_foi_dito_vai_ao_historico(F)
        F.log('cérebro respondeu (%s) a %s: quem respondeu: %s · entrou na conversa de mesa' % (F.r['degrau'], no_registro(q, '"%s"' % str(F.texto)[:60]), q.upper()))
        return F.disse
    except Exception as e: F.log('%s na conversa de mesa (fica calado): %s' % (q, str(e)[:160])); return None
