"""O CAMINHO DA MENSAGEM: do pedido que a ponte pegou até a resposta que volta a ele.

    cada conversa na sua linha → o que vai junto com a fala → o atendimento único (e, enquanto isso, o balão conta ao vivo)
    → ◇ era só para o Claudinho? → ele responde na mesa
    → ◇ faltou motor?            → a conversa espera
    → ◇ era para avisar o Claudinho? → o recado vai à mesa dele
    → ◇ pediu ajuda?             → sobe à cabeça, e a resposta chega depois
    → a fala está pronta → a resposta volta ao pedido · falhou? volta o motivo

É a página "O CAMINHO DA MENSAGEM" do circuito, e se lê como ela. Quem chama é a ponte, no PC (ponte_stella), ou a máquina da nuvem (conversa_na_nuvem): o mesmo caminho."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import datetime, os, re, threading, urllib.parse, urllib.request
import balao, caminho_da_cabeca, conversa, conversa_de_mesa, conversas_em_espera, cracha, dono, escada, intelecto, pedido_a_cabeca, pedido_do_app, personalidade, quem_ouve, resposta_da_cabeca, saida, saude, vigia, cadernos, fichas, fio_da_conversa
import caminho_da_fala as caminho
from fonte.elia import a_aula_do_dia, para_a_cabeca
from voz import banco_da_voz


class Mensagem:
    """UMA MENSAGEM: o pedido do app, com o que ele traz"""

    def __init__(self, CX, doc, log=print, motor=None):
        d = self.dados = doc.get('dados') or {}
        self.CX, self.doc, self.log = CX, doc, log
        self.motor = motor                       # a prova troca o motor da escada por um de mentira
        self.lugar = d.get('lugar') if d.get('lugar') in ('sala', 'mesa') else 'sala'
        self.mesa = conversa_de_mesa.Mesa(str(d.get('texto') or '')[:500], self.lugar, doc.get('_id') or 'outra', log)   # já conta como aberta: o plantão não recomeça no meio dela
        self.fala = None                         # a fala atendida (caminho_da_fala.Fala): quem respondeu, e o quê
        self.outros = None                       # as falas dos outros que responderam junto


def nasce(CX, robo='argus', log=print):
    """O MESMO NASCIMENTO, no PC e na nuvem: a memória é a da caixa deste corpo; a hora, a do dono (o último fuso do celular dele); e o caderno das cotas é um
    só para todos, na nuvem, com o crachá do robô"""
    import cotas, livro_das_cotas
    cadernos.na_caixa(CX); cotas.usar(livro_das_cotas.LivroNaNuvem(lambda projeto: cracha.de(robo, projeto)))
    try: conversa.fuso()
    except Exception as e: log('o fuso do dono (sigo no relógio da máquina): %s' % str(e)[:160])


# ── CADA CONVERSA NA SUA LINHA ────────────────────────────────────────────────────────────────────

def abre(CX, doc, log=print):
    """CADA CONVERSA NA SUA LINHA: várias ao mesmo tempo, sem fila"""
    threading.Thread(target=atende, args=(Mensagem(CX, doc, log),), daemon=True).start()


def atende(M):
    """a mensagem inteira: A RESPOSTA VOLTA AO PEDIDO (ou o motivo, se falhou), e depois a fala ganha a voz"""
    try:
        resposta = segue(M)
        if resposta is None: pedido_do_app.terminou(M.CX, M.doc); return      # ficou esperando a cabeça, ou um motor: quem a guarda, e responde, é conversas_em_espera
        pedido_do_app.entrega(M.CX, M.doc, resposta, log=M.log)
        if 'junto' not in resposta: saude.parte('a voz da resposta', lambda: banco_da_voz.grava(M.CX, 'argus', resposta, M.log), M.log)
    except Exception as e: M.log('a conversa falhou: %s: %s' % (type(e).__name__, e)); pedido_do_app.falhou(M.CX, M.doc, e, M.log)
    finally: M.mesa.levanta()


def segue(M):
    """O CAMINHO, na ordem do desenho → a resposta, como vai ao app, ou None: ela chega depois"""
    o_que_vai_junto(M)
    F = o_atendimento(M)
    if F.levada: return {'texto': '', 'junto': M.mesa.levada_por}       # uma fala seguida levou esta: quem responde é ela, e o app tira este balão
    if F.so_o_claudinho: return {'texto': '', 'mesa': True}             # ERA SÓ PARA O CLAUDINHO? ele responde na mesa, e o app tira o balão
    if F.espera_motor: return a_conversa_espera(M)                      # FALTOU MOTOR?
    if F.r.get('recado'): o_recado_vai_a_mesa(M)                        # ERA PARA AVISAR O CLAUDINHO?
    if F.r.get('chama'):                                                # QUEM RESPONDEU PEDIU AJUDA?
        os_outros(M)
        if sobe_a_cabeca(M): return None
    return a_fala_esta_pronta(M)


# ── O QUE VAI JUNTO COM A FALA ─────────────────────────────────────────────────────────────────────

def o_que_vai_junto(M):
    """O QUE VAI JUNTO COM A FALA: quem fala (o carimbo que a nuvem dá pelo login dele; sem o do dono, é atendido como cliente), a foto, o fuso do
    celular e a aula aberta (a Elia)"""
    d = M.dados; cadernos.na_caixa(M.CX)
    M.foto = a_foto(M.CX, d.get('foto'), M.log)
    M.texto = str(d.get('texto') or '')[:1500]
    if M.foto and not M.texto.strip(): M.texto = '(o dono mandou só %s)' % ('um vídeo' if M.foto.endswith('.mp4') else 'uma foto')
    if not M.texto.strip(): raise ValueError('conversa sem texto')
    casa.fuso(str(d.get('fuso') or ''))                                 # daqui em diante, o que esta máquina mostrar sai na hora dele
    dono.falou(M.CX, 'chat' if M.lugar == 'sala' else 'mesa')           # ele está trabalhando: o estudo sozinho espera
    M.quem = 'dono' if M.doc.get('de') == 'dono' else 'cliente'
    if M.quem != 'dono': M.log('conversa SEM o carimbo de dono (de=%s): atendida como cliente — só a memória, sem mãos nem cabeça' % str(M.doc.get('de'))[:20])
    M.com = d['com'] if d.get('com') in casa.mesa(M.quem) else 'argus'  # com quem ele estava falando
    M.aula = a_aula_do_dia.aula_aberta(d) if M.com in casa.SO_DO_DONO else None


def a_foto(CX, onde, log=print):
    """a foto, ou o vídeo, que o dono mandou (o app o sobe antes, com o nome do pedido) → o arquivo no PC, ou None: não veio, ou fora do lugar combinado"""
    onde = str(onde or ''); m = re.match(r'^stellaFotos/conv[0-9]{10,24}\.(jpg|mp4)$', onde)
    if not m: return None
    try:
        q = urllib.request.Request('https://firebasestorage.googleapis.com/v0/b/%s.firebasestorage.app/o/%s?alt=media' % (casa.ESCRITORIO, urllib.parse.quote(onde, safe='')), headers={'Authorization': 'Bearer ' + cracha.de('argus')})
        cabe, e_isso = {'jpg': (1600 * 1024, lambda b: b[:3] == b'\xff\xd8\xff'), 'mp4': (60 * 1024 * 1024, lambda b: b[4:8] == b'ftyp')}[m[1]]
        with urllib.request.urlopen(q, timeout=180) as x: b = x.read(cabe + 1)
        if len(b) > cabe: raise ValueError('grande demais')
        if not e_isso(b): raise ValueError('não veio uma foto, nem um vídeo')
        pasta = os.path.join(CX, 'fotos-chat'); os.makedirs(pasta, exist_ok=True); arq = os.path.join(pasta, onde.split('/')[-1])
        open(arq, 'wb').write(b); return arq
    except Exception as e: log('a foto ou o vídeo do chat (segue só com o texto): %s' % str(e)[:160]); return None


# ── O ATENDIMENTO ÚNICO, e o balão que conta ao vivo ────────────────────────────────────────────────────────────

def o_atendimento(M):
    """O ATENDIMENTO ÚNICO: lê, pensa e responde (caminho_da_fala). Enquanto isso, O BALÃO CONTA AO VIVO"""
    d = M.dados
    na_escada = M.quem == 'dono' and M.com in casa.CORPOS and bool(M.motor or casa.na_nuvem())   # só na nuvem: lá não há Intelecto, e a cabeça é paga (regra 23). Nenhuma palavra da frase decide isso
    M.balao = M.mesa.balao = balao.Balao(M.doc, M.com, lambda: bool(M.mesa.levada_por), M.log)
    if 'com' in d and not na_escada: M.mesa.senta(M.quem, arrastou=bool(d.get('responde')))
    em = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z'
    F = M.fala = caminho.Fala(M.texto, em, M.CX, M.log, quem=M.quem, com=M.com, lugar=M.lugar, foto=M.foto, cita=str(d.get('responde') or '')[:30] or None,
                              aula=M.aula, mesa=M.mesa, na_escada=na_escada, motor=M.motor)
    quem_ouve.poe(M.balao.ouve)
    try: caminho.atende(F)
    finally: quem_ouve.poe(None); M.mesa.saiu.set()
    return F


# ── FALTOU MOTOR · AVISAR O CLAUDINHO · PEDIU AJUDA ────────────────────────────────────────────────────────

def a_conversa_espera(M):
    """A CONVERSA ESPERA: fica guardada, o balão avisa, e ela é pensada de novo quando um motor voltar"""
    conversas_em_espera.espera_um_motor(M.CX, M.doc); M.balao.passo(personalidade.sem_motor(M.fala.q)); M.log('conversa → esperando um motor: %s' % M.doc.get('_id'))


def o_recado_vai_a_mesa(M):
    """AVISAR O CLAUDINHO: o recado do dono vai à mesa dele, com o nome dele na frente. Não deu? O dono fica sabendo, em vez de ouvir que ele foi avisado"""
    try: vigia.ao_claudinho(M.fala.r['recado']['texto'])
    except (Exception, SystemExit) as e: M.log('o recado não foi ao Claudinho: %s' % str(e)[:160]); _diz_outra_coisa(M, 'Não consegui avisar o Claudinho, senhor: %s.' % pedido_do_app.em_palavras(e).rstrip('.'))


def _diz_outra_coisa(M, texto):
    """o que ele ia dizer não vale mais, e o histórico já o tinha: a mesma linha muda (o que fica escrito é o que o dono leu)"""
    F = M.fala; F.disse = texto; saude.parte('o que foi dito, no histórico', lambda: conversa.lembra(F.q, F.lugar, F.em, F.texto, texto), M.log)


def sobe_a_cabeca(M):
    """SOBE À CABEÇA: vai a fala, o fio e a ferramenta que ele escolheu. O “recebido” aparece já; a resposta, depois. → True: subiu. Não foi: ele diz"""
    F = M.fala; chama = F.r['chama']; sessao = chama['sessao']
    try:
        pedido = pedido_a_cabeca.da_conversa(chama, F.texto, ((' Ele mandou um VÍDEO junto: %s — tire quadros dele (ffmpeg) e leia-os (Read) antes de começar.' if M.foto.endswith('.mp4') else ' Ele mandou uma FOTO junto: %s — leia a imagem (Read) antes de começar.') % M.foto if M.foto else '') + o_que_a_cabeca_precisa(F))
        motor = escada.modelo_sessao(F.texto, sessao)[0] if sessao in pedido_a_cabeca.SO_DO_DONO else None   # (à Elia, o motor é o da pergunta dele: o texto da Bíblia que vai junto não é trabalho pesado)
        id_ = pedido_a_cabeca.pede(sessao, pedido, 'chat', modelo=motor, robo=F.q, trabalho=intelecto.mandou(F.texto), fala=F.texto)
        conversas_em_espera.espera_a_cabeca(M.CX, M.doc, sessao, id_, {'quem': F.q, 'em': F.em, 'lugar': F.lugar, 'texto': F.texto, **({'ferramenta': chama['ferramenta']} if chama.get('ferramenta') else {})}, M.outros, M.balao.conversaram)
    except Exception as e:
        _diz_outra_coisa(M, (F.disse + ' Senhor, não consegui passar o pedido a %s agora (%s).' % (resposta_da_cabeca.quem_faz(sessao), str(e)[:120])).strip()); return False
    if F.q == casa.STELLA and F.disse: M.balao.passo(F.disse[:200])
    M.log('conversa → pedido à cabeça: %s' % id_)
    if not casa.na_nuvem(): threading.Thread(target=caminho_da_cabeca.olha, kwargs={'avisa': M.log, 'so_deste_pc': True}, daemon=True).start()   # o bilhete entregue na mão: a cabeça o pega já. Na nuvem, quem a chama é a volta da máquina, depois de baixar o programa dela (conversa_na_nuvem.os_olhos)
    return True


def o_que_a_cabeca_precisa(F):
    """a fala sozinha não basta a quem não estava na conversa: o fio, o assunto que o Intelecto leu, e o que a fonte da Elia tem; e, aos outros,
    se a memória já tinha esta situação — toda subida ensina, e a aula dela é somada à mesma ficha"""
    import ficha_da_pessoa
    so_dele = F.q in casa.SO_DO_DONO; fio, pessoa, junto = (), '', ''
    try: pessoa = ficha_da_pessoa.leva(F.q, F.texto, eu=False)
    except Exception as e: F.log('a ficha dele para a cabeça (segue sem ela): %s' % str(e)[:120])
    try:
        fio = fio_da_conversa.fio(F.q, F.texto, F.aula_de(F.q)); assunto = None if so_dele else intelecto.assunto(F.texto)
        if fio: junto = ' A conversa até aqui (as falas de antes, para entender o pedido): ' + ' | '.join('%s: %s' % ('você' if q == 'robô' else q, t) for q, t in fio) + '.'
        if assunto: junto += ' O assunto (o Intelecto leu): "%s".' % assunto[0]
    except Exception as e: F.log('o fio para a cabeça (segue sem ele): %s' % str(e)[:120])
    if so_dele:
        try: junto = (junto + '\nO QUE A FONTE TEM:\n' + (para_a_cabeca.mostra(F.texto, F.aula_de(F.q), fio) or 'nada parecido, no texto nem nas aulas.'))[:7500 - len(F.texto)]   # (o pedido tem até 8.000 letras: pedido_a_cabeca.valida)
        except Exception as e: F.log('a fonte da Elia (segue sem ela): %s' % str(e)[:160])
    elif not (F.r.get('chama') or {}).get('ferramenta'):                # (escolheu a ferramenta: não falta ficha nem aula para esta fala)
        ficha = None
        try: ficha = fichas.acha(fichas.todas(), F.r['gaveta']) if F.r.get('gaveta') else None
        except Exception as e: F.log('a ficha desta fala (segue sem ela): %s' % str(e)[:120])
        junto += (' A MEMÓRIA JÁ TEM ESTA SITUAÇÃO ("%s", de %s), mas ainda manda subir: faça o que ele pediu e proponha a aula dela com o MESMO "situacao" e o mesmo "de_quem" (o bloco AULA{…} das regras gerais), ENSINANDO A FAZER — "receita" com os passos, a regra e a forma, ou "conversa" —, para da próxima vez o robô fazer sem subir.'
                  % (ficha.get('situacao') or ficha['assunto'], ficha.get('oficio')) if ficha else ' A MEMÓRIA NÃO TINHA ESTA FALA: faça o que ele pediu e proponha a ficha dela (o bloco AULA{…} das regras gerais).')
    return ('\n' + pessoa + '\n' if pessoa else '') + junto


# ── A FALA ESTÁ PRONTA ─────────────────────────────────────────────────────────────────────────

def a_fala_esta_pronta(M):
    """A FALA ESTÁ PRONTA. Ele chamou mais gente? A de quem respondeu vai já ao balão, e a de cada um quando fica pronta; a última vai com a resposta"""
    dele = saida.a_fala_pronta(M.fala, str(M.doc.get('_id') or M.fala.em))
    if M.outros is None: os_outros(M, dele)
    return saida.para_o_app(dele, M.outros, M.dados.get('biblia'), M.balao.conversaram)


def os_outros(M, dele=None):
    """as falas dos outros a quem ele falou junto (conversa_de_mesa.tambem). dele = a de quem respondeu primeiro: vai ao balão sem esperar por eles"""
    F = M.fala; M.outros = []; prontas = lambda: dele and M.balao.prontas(saida.para_o_app(dele, M.outros, M.dados.get('biblia'), M.balao.conversaram))
    if not F.tambem: return
    prontas()
    for q in F.tambem:
        try: fala = M.mesa.fala_de(F, q)
        except Exception as e: M.log('a conversa de mesa (segue só com quem respondeu): %s' % str(e)[:160]); return
        if not fala: continue
        M.outros.append(saida.de_quem(q, fala))
        if q is not F.tambem[-1]: prontas()
