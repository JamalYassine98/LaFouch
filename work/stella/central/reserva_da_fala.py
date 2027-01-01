import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# FAZER E A RESERVA: cumprir a ferramenta que quem responde escolheu (_segue_a_memoria), e a conversa de quem responde sem o Intelecto: na nuvem, com o PC desligado, um
# motor da escada, com a ficha de quem fala (conversa). Nasceu como a fala do Argus (05/12 15:10) e morou na casa do conferidor até 01/01.
import re, time
import escada, caderno, personalidade
from fonte import confere   # as palavras da conferência: a regra única da fonte
import intelecto   # a junção: a fala que é só "Conferido" (so_conferencia)


# CONVERSAR COM O ARGUS (dono 05/12 15:10: "assim finalmente posso falar com meu primeiro robô"). O vigia da sala (central/vigia.py)
# manda a mensagem do dono, a tela que ele vê e a conversa recente; a Stella pensa com a FICHA DE PERSONALIDADE do Argus (identidade/)
# e responde no jeito dele. O que as ferramentas daqui não resolvem vai à sessão dele (dono 15/12); o selo vem da conferência.
def _ficha(pergunta=''):
    t = personalidade.jeito('argus') or 'Você é o Argus, o fiscal sério e leal da loja LaFouch. Fala pouco, só com fato, chama o dono de "senhor".'
    # O QUE A STELLA TE PASSA (dono 06/12 18:39: um caderno SÓ, o da Stella — a base dela + a seção do Argus), relido a cada mensagem
    try:
        import caderno
        b = caderno.base('argus', pergunta, teto=1500)
        # B3 (dono 08/12, work/esbocos/cerebro-final): CONSULTAR, NÃO DECORAR — o caderno vem curto (o mais perto da pergunta) e o time
        # agora saiu daqui: o resto o robô CONSULTA quando precisa (cerebro/fonte/ferramentas.py: memoria, casos, mudou_hoje, tela, botao)
        if b: t += '\n\nO QUE A STELLA TE ENSINOU (o caderno dela, o mais perto desta pergunta; o resto, consulte "memoria"):\n' + b
        # B5 (dono 06/12 23:55): o que o DONO ensinou ("Argus, aprende: …") e os casos parecidos que ele já viveu (deu certo / errado)
        import licoes; ap = licoes.para_o_motor('argus', pergunta, quem='dono')   # a escada da conversa é do DONO: o atendimento só chega aqui com o carimbo dele (caminho_da_fala.atende)
        if ap: t += '\n\n' + ap[:1600]
    except Exception: pass
    # O CORPO É UM FATO DESTE INSTANTE (10/12 11:09: logo depois do atalho dizer "Estou no PC", o cérebro respondeu três vezes "estou na
    # nuvem. Conferido." — lia a conversa antiga e chutava): onde ele está vai em TODA pergunta, numa linha, e vale mais que a conversa.
    try:
        v = ferramentas_().viva('onde estou', 'argus')
        if v: t += ('\n\nONDE VOCÊ ESTÁ AGORA (fato deste instante — vale mais que qualquer coisa dita antes na conversa; se perguntarem onde '
                    'você está, cadê você, se está no PC ou na nuvem ou qual a sua versão, responda SÓ com isto): ' + v)
    except Exception: pass
    try:
        import ficha_da_pessoa; p = ficha_da_pessoa.leva('argus', pergunta, eu=False)      # com quem ele fala (P75)
        if p: t += '\n\n' + p
    except Exception: pass
    return t


PRAZO_CONVERSA = 25   # segundos por degrau na conversa: o dono não fica esperando (passou, o próximo degrau responde)


ONDE = {'laboratorio': 'na SALA DO LABORATÓRIO, conversando com o dono pelo app LaFouch Teste (no celular dele)',
        'sala': 'no SEU ESCRITÓRIO (a Sala do Argus, dentro da Stella, no app do dono), conversando com o dono',
        'mesa': 'na MESA DE REUNIÃO da Stella, com o dono (os outros robôs ainda não chegaram: você é o primeiro)'}


def sem_fonte(fatos, fontes, mensagem=''):
    """PENSAR E CONFERIR = EXERCÍCIO (dono 07/12): os fatos que NÃO aparecem na fonte que ela disse. Um fato vale se a maior parte das
    palavras dele está na fonte; 'conta' vale se as palavras saem da mensagem (a conta pode dar um número novo); regra e língua são
    raciocínio (o estudo quieto confere). Nunca cala a resposta: o estranho vira CASO PARA ESTUDO."""
    if not isinstance(fatos, list): return []
    ruins = []
    for f in fatos:
        if not isinstance(f, dict) or not str(f.get('diz') or '').strip(): continue
        fonte = str(f.get('fonte') or '').lower(); diz = confere.palavras(f.get('diz'))
        if fonte in ('regra', 'lingua', 'língua', 'pessoas'): continue
        if fonte == 'conta':
            base = set(confere.palavras(mensagem)) | {w for v in fontes.values() for w in confere.palavras(v)}
            if [w for w in diz if not w.isdigit() and w not in base]: ruins.append(f)
            continue
        txt = set(confere.palavras(fontes.get(fonte, '')))
        if not txt: ruins.append(f); continue
        conteudo = [w for w in diz if not w.isdigit()] or diz
        if conteudo and sum(w in txt for w in conteudo) / len(conteudo) < 0.6: ruins.append(f)
    return ruins


def _mesma_resposta(a, b):
    """duas respostas da conversa CONCORDAM? (texto livre nunca sai igual): os mesmos números."""
    num = lambda j: sorted(re.findall(r'\d+(?:[.,]\d+)?', j.get('resposta') or ''))
    return num(a) == num(b)


PROMETE = re.compile(r'\bvou (pedir|chamar|verificar|conferir|perguntar|avisar)|respondo assim que|\b(avisei|chamei|enviei|mandei)\b|\bfo(i|ram) enviad', re.I)   # a promessa de buscar ou fazer — e o "já avisei/enviei" — sem recado nem chamada: a conversa a cumpre, chamando a sessão dele


SESSAO_RECEBE = 'Recebido, senhor. Faço isso na minha sessão do PC, confiro e respondo aqui quando terminar.'


def _segue_a_memoria(mensagem, ferramenta, caminho, ficha=None, *, quem=None, sessao='ARGUS'):
    """A FERRAMENTA QUE QUEM RESPONDE ESCOLHEU, CUMPRIDA. A que FAZ: o código a roda (a Fonte), e o que aconteceu volta a quem fez, que é quem conta (`veio`); o `texto` é o aviso, a reserva. Não achou o que fazer (a tela
    sem retrato), ou é das que SÓ A CABEÇA FAZ: vai a ela, com o nome da ferramenta (`chama`). ficha = o que já se aprendeu para este pedido: os passos, a regra e a forma, se foi com esta ferramenta ·
    quem = de quem são as mãos · sessao = a cabeça de quem responde (pedido_a_cabeca.sessao_de) → o resultado, ou None: não é para fazer, ou as mãos não acharam o alvo na frase"""
    ganha = ferramentas_().a_ficha_de(ferramenta)
    if ganha: ficha, ferramenta = ganha, 'maos'      # a que ele ganhou: quem refaz os passos da receita são as mãos
    r_ = (ficha or {}).get('resolve') or {}; r_ = r_ if r_.get('ferramenta') == ferramenta else {}; dela = ferramenta if ferramentas_().da_sessao(ferramenta) else None
    if ferramenta in ferramentas_().FAZEM:
        t_ = time.time(); res = ferramentas_().consulta({'onde': ferramenta, 'busca': mensagem, 'quem': quem, 'passos': r_.get('passos')}, (sessao or 'ARGUS').lower())
        caminho.append('a ferramenta %s: o código fez (⏱ %.1f s)' % (ferramenta, time.time() - t_))
        if res and not res.startswith(('não achei', 'a ferramenta', 'consulta inválida')) and 'FALHOU' not in res:
            m_ = re.match(r'\s*(ARQUIVO\{[^{}]*\})\s*', res); res = res[m_.end():] if m_ else res   # a foto (a marca) vai na frente
            return {'texto': ('Senhor, ' if res.startswith(('não ', 'já ')) else 'Feito, senhor: ') + res, 'veio': ' · '.join([res] + ['%s: %s' % (n, r_[n]) for n in ('regra', 'forma') if r_.get(n)]), 'foto': m_.group(1) if m_ else '',
                    'degrau': 'Ferramenta', 'caminho': caminho, 'consultas': [ferramenta]}
        if ferramenta == 'maos': caminho.append('as mãos não acharam o alvo na frase (%s): o cérebro decide' % res[:80]); return None   # "toque nele": quem sabe o que é "ele" é a conversa
        caminho.append('a ferramenta não achou o que fazer (%s): vai à sessão' % res[:80])
    elif not dela: return None
    caminho.append('trabalho para a sessão (o plano primeiro)' + (', com a ferramenta %s' % dela if dela else ''))
    return {'texto': SESSAO_RECEBE, 'chama': {'sessao': sessao, 'tarefa': (mensagem or '')[:400], **({'ferramenta': dela} if dela else {})}, 'degrau': 'Escada', 'caminho': caminho, 'consultas': [dela] * bool(dela)}


def ferramentas_():
    """a Fonte (as ferramentas da casa), pelo endereço da casa"""
    from fonte import ferramentas; return ferramentas


def conversa(mensagem, tela=None, textos=(), historico=(), ate=escada.GRATIS, lugar='laboratorio', imagens=(), caminho_='conversa', maos_de=None):
    """a resposta do Argus a UMA mensagem do dono. Volta {'texto', 'degrau', 'caminho'}; texto None = ninguém conseguiu pensar."""
    ferramentas = ferramentas_()   # B3: as ferramentas de consulta (a casa da Stella)
    h = ' | '.join('%s: %s' % ('dono' if m.get('de') == 'dono' else (m.get('sessao') or 'claude'), (m.get('texto') or '')[:200]) for m in list(historico)[-6:])
    # A PERGUNTA NUNCA SE PERDE NA FICHA (14/12 13:55: o Haiku pelo plano respondeu "Recebi a ficha de personalidade do Argus, mas a
    # mensagem não diz o que o senhor quer que eu faça com ela"): a ficha vem marcada como QUEM VOCÊ É, e a mensagem do dono vai sempre
    # por ÚLTIMO (pensa_), depois de tudo o que se soma ao pedido (a foto, as consultas)
    p = ('QUEM VOCÊ É (a sua ficha — não é o pedido; o pedido é a mensagem do dono, no fim):\n%s\n\nVocê está %s. A tela do SEU aparelho (a que '
         'o dono vê pela tua câmera) agora: %s%s. A conversa até aqui: %s. A mensagem do dono vem NO FIM, depois destas instruções.\nResponda como o Argus, na língua da mensagem (português ou '
         'espanhol), no máximo 3 frases curtas. PENSE COMO UMA PESSOA LÓGICA (dono 09/12: "por que você dá regras que impedem o Argus de '
         'ter raciocínio lógico?"): deduza, faça contas, junte o que o dono disse com o que você vê, explique, converse. Os limites DUROS '
         'não são seus — o CÓDIGO os garante: o selo e a conferência das telas são das suas regras fixas; nada '
         'mexe na loja. Por isso, na conversa, você é livre para pensar. UM cuidado só: um FATO DO PROJETO que você não leu '
         '(uma causa, um número, uma decisão, o que um botão faz) não se afirma como certo — consulte, passe ao olho, ou diga "acho" / '
         '"não sei". O que o DONO te conta (a casa, a luz, o PC, o que ele fez) é fato: acredite. Gente (a mãe, um cliente, um '
         'cumprimento) é gente: responda caloroso, no seu jeito sério. Se o dono disser que você não entendeu, REPENSE e responda '
         'diferente. AS SUAS FERRAMENTAS são a lista de consultas abaixo — TODAS, sempre com você (dono 15/12) — mais os olhos; abaixo, o jeito de '
         'pedir cada uma (a que a sua sessão roda você pede igual: o pedido vai a ela). O que nenhuma faz, a sua sessão no PC faz (adiante): um '
         'pedido do dono nunca se recusa por faltar ferramenta. MEXER NUMA TELA (tocar, abrir, ir até ela) é a consulta "maos", e só quando o dono MANDAR; '
         'ver a tela DELE é a "tela_do_dono"; nunca diga que tocou, abriu ou viu sem ela ter respondido. A conversa não é a tela (não comente as mensagens como se estivessem nela). Pedido de '
         'silêncio = só "Sim, senhor." '
         'CONSULTAR, NÃO INVENTAR (B3): se precisar de um FATO que não está aqui (uma decisão do dono, o que mudou hoje, como uma tela foi '
         'aprovada, o que um botão faz, um caso parecido), NÃO responda ainda: ponha SÓ {"consulta": {"onde": "<ferramenta>", "busca": "<o '
         'quê, poucas palavras>"}} — ferramentas: ' + ferramentas.lista() + '. O sistema consulta e te pergunta de novo com o que achou. '
         'Não consulte o que já está na tela, na conversa ou na mensagem, nem para gente (a gentileza). A consulta não achou = diga que não sabe '
         '(nunca chute). AVISAR O CLAUDINHO (a sessão do Claude de fora; um recado do dono: "avisa o Claudinho que…"): ponha {"recado": {"sessao": '
         '"CLAUDINHO", "texto": "<o recado, em uma frase>"}, "resposta": "Avisei o Claudinho, senhor.", "certeza": 0.9} — o recado vai na '
         'mesa com o nome dele e o acorda. OS OLHOS SÃO AS SUAS FERRAMENTAS (dono 15/12): se o que falta é coisa que se acha lendo o projeto ou '
         'rodando algo (contar no mapa, conferir um esboço, o código de uma tela, a nuvem), NÃO pergunte se pode: passe você mesmo o trabalho à sua '
         'sessão, que o reparte entre os olhos (oito, iguais, sem nome: o que estiver livre faz — esboços, o código do app, o site, functions e regras, o computador, conferir as telas) — pondo {"chama": {"sessao": "ARGUS", "tarefa": "<o trabalho, uma frase>"}, "resposta": "Vou pôr um olho '
         'nisso, senhor; respondo assim que ele terminar.", "certeza": 0.9}. Nunca para conversa. '
         'A SUA SESSÃO NO PC É A ÚLTIMA FERRAMENTA (dono 14/12: "se a Stella souber o contexto pela memória, ela deduz quais ferramentas '
         'usar; se não tiver ferramenta, aí vai o Argus no PC"): quando o dono MANDA FAZER algo que nada acima resolve — mudar o app, '
         'consertar, rodar um trabalho no projeto —, ponha {"chama": {"sessao": "ARGUS", "tarefa": "<a ordem, numa frase>"}, "resposta": '
         '"Recebido, senhor. Minha sessão no PC faz, confere e eu respondo aqui.", "certeza": 0.9}. Ela custa o plano: nunca para o que '
         'a tela, a memória, uma consulta, um toque ou um olho já resolvem (conferir a tela = olhar a tela, não chamar a sessão). '
         'Responda SÓ com JSON e SEMPRE com "certeza" (0 a 1: o quanto você tem certeza de que a resposta está certa; na dúvida, baixa — e '
         'com a certeza baixa, DIGA isso na resposta: "não tenho certeza, senhor") e "tipo" (pessoas · conta · tela · toque · regra · '
         'andamento · outro) e "lingua" ("pt" ou "es": a língua em que você escreveu a resposta). PENSE ANTES (dono 07/12): ponha também "fatos", a lista do que você afirma, cada um com a FONTE de onde '
         'tirou — [{"diz": "o botão Salvar não está na tela", "fonte": "tela"}]; fontes: tela · conversa · mensagem · ficha · conta (com os '
         'números da mensagem) · regra (lógica ou o seu trabalho) · língua · pessoas (a gentileza) · consulta (o que a consulta achou). Não invente botão, número nem causa. '
         'Por exemplo: '
         '{"resposta": "…", "certeza": 0.9}.'
         ) % (_ficha(mensagem), ONDE.get(lugar, ONDE['laboratorio']), tela or ('(não consegui ler a tela)' if lugar == 'laboratorio' else '(daqui você não vê a tela dele)'), (' — o que aparece nela (o que dá para tocar): ' + ' · '.join(list(textos)[:30])) if textos else '',
              h or '(começo da conversa)')
    if imagens: p += ('\n\nA FOTO (aprovado 13/12): o dono mandou %s junto com a mensagem — ela está anexada aqui; olhe-a e responda sobre ela '
                      '(o que você vê nela é fonte "foto"). Não invente o que não dá para ver.' % ('uma foto' if len(imagens) == 1 else '%d fotos' % len(imagens)))
    minimo = escada.cfg()['certeza_minima']; n_cons = [0]   # B3: quantas consultas nesta mensagem
    def serve(j):   # uma resposta escrita E com certeza (sem o número = aceita, como antes); na dúvida, sobe um degrau
        if isinstance(j.get('consulta'), dict) and n_cons[0] < ferramentas.MAX_CONSULTAS: return True   # B3: pedir uma consulta também serve
        if not (isinstance(j.get('resposta'), str) and j['resposta'].strip()): return False
        try: return j.get('certeza') is None or float(j['certeza']) >= minimo
        except (TypeError, ValueError): return True
    # 08/12: os degraus por pergunta. O Groq responde; com certeza = vale; sem certeza ou fora = o Claude (pelo plano do mês) recebe os
    # FATOS + o rascunho dele e DECIDE, começando no degrau que a rota escolhe (11/12: o modelo de pensar do PC saiu da conversa)
    fim_ = '\n\nA MENSAGEM DO DONO, a que você responde agora (tudo acima é contexto): "%s"' % (mensagem or '')[:1500]
    pensa_ = lambda q: (lambda q: escada.conversa(q, aceita=serve, prazo=PRAZO_CONVERSA, compara=_mesma_resposta, peso=escada.peso.da_pergunta(mensagem), imagens=imagens, direto=caminho_ == 'claude') if ate == escada.GRATIS else escada.pensa(q, imagens, aceita=serve, prazo=PRAZO_CONVERSA))(q + fim_)
    achou, caminho, gasto = [], [], {'usd': 0.0, 'pedacos': 0}   # a CONTA da mensagem inteira (escada inteligente, peça 4)
    usou = []   # as consultas que a resposta usou (vão ao caso: resposta de consulta não vira resposta pronta)
    while True:   # B3: o laço das consultas — pensa; pediu consulta (e ainda pode) = consulta e pensa de novo com o que achou
        t_ = time.time(); r = pensa_(p); caminho += r['caminho'] + ['⏱ %.1f s' % (time.time() - t_)]   # o cronômetro de cada motor
        for k in gasto: gasto[k] += (r.get('gasto') or {}).get(k, 0)
        # ninguém teve certeza (ou os pagos estão sem créditos): fala a melhor resposta que deu para ler — nunca fica mudo por isso
        j = r['resposta'] or ((r.get('ultima') or (None,))[0] if isinstance((r.get('ultima') or (None,))[0], dict) else None)
        if not (j and isinstance(j.get('consulta'), dict)): break
        if ferramentas.da_sessao(j['consulta'].get('onde')):   # a ferramenta que a SESSÃO dele roda (conferir o app, o selo, o esboço…): o pedido vai a ela, com o nome (pedido_a_cabeca.da_conversa)
            j = dict(j, resposta='Recebido, senhor. Minha sessão faz, confere e eu respondo aqui.', chama={'sessao': 'ARGUS', 'tarefa': mensagem, 'ferramenta': j['consulta']['onde']}); j.pop('consulta'); break
        if n_cons[0] >= ferramentas.MAX_CONSULTAS: break
        n_cons[0] += 1; c = j['consulta']; t_ = time.time(); res = ferramentas.consulta(dict(c, quem=maos_de) if c.get('onde') in ferramentas.FAZEM else c, 'argus'); usou.append(str(c.get('onde'))); caminho.append('⏱ consulta %.1f s' % (time.time() - t_))
        achou.append(res); caminho.append('consultou %s "%s"%s' % (c.get('onde'), str(c.get('busca') or '')[:40], (' → ' + res[:220]) if 'FALHOU' in res else ''))   # a falha da ferramenta aparece no registro
        p += ('\n\nCONSULTA %d (%s · "%s") — O QUE ACHOU (fonte "consulta"):\n%s\n' % (n_cons[0], c.get('onde'), str(c.get('busca') or '')[:60], res)
              + ('Agora RESPONDA (sem mais consultas).' if n_cons[0] >= ferramentas.MAX_CONSULTAS else 'Responda, ou peça mais UMA consulta se ainda faltar.'))
    r = dict(r, caminho=caminho)
    if j and isinstance(j.get('consulta'), dict) and not (isinstance(j.get('resposta'), str) and j['resposta'].strip()):
        j = dict(j, resposta='Não achei isso na minha memória, senhor.')   # pediu consulta além do limite: nunca inventa, diz que não achou
    t = j.get('resposta') if j and isinstance(j.get('resposta'), str) else None
    ch = j.get('chama') if j else None   # o Argus passa o trabalho à sessão dele (pelo PC), que o reparte entre os olhos: uma tarefa curta
    ch = {'sessao': casa.olho(ch['sessao']), 'tarefa': ch['tarefa'].strip()[:400], **({'ferramenta': ch['ferramenta']} if ferramentas.da_sessao(ch.get('ferramenta')) else {})} if (isinstance(ch, dict) and isinstance(ch.get('sessao'), str)
          and casa.olho(ch['sessao']) == 'ARGUS' and isinstance(ch.get('tarefa'), str) and ch['tarefa'].strip()) else None
    rc = j.get('recado') if j else None   # o recado do dono à sessão de fora (dono 09/12: avisar a sessão de que acabou a luz; desde 20/12 só existe o Claudinho)
    rc = {'sessao': casa.olho(rc['sessao']), 'texto': rc['texto'].strip()[:400]} if (isinstance(rc, dict) and isinstance(rc.get('sessao'), str)
          and casa.olho(rc['sessao']) == casa.SESSAO and isinstance(rc.get('texto'), str) and rc['texto'].strip()) else None
    feito_ = bool(usou)   # algo rodou de verdade nesta resposta (uma consulta)
    if t and not ch and not rc and (mensagem or '').strip() and (PROMETE.search(t) or (not feito_ and intelecto.so_conferencia(t))):
        # prometeu sem chamar ninguém, ou disse "Conferido" sem nada ter rodado (o print do dono 15/12 12:41: "muda a cor do botão" → "Conferido,
        # senhor."): o pedido do dono vai à sessão dele, que faz de verdade (antes: "pergunte de novo que eu chamo")
        ch = {'sessao': 'ARGUS', 'tarefa': mensagem.strip()[:400]}
        if not PROMETE.search(t): t = 'Recebido, senhor. Minha sessão faz, confere e eu respondo aqui.'
    # o que a conferência estranhar (fato sem a fonte que ela disse) vai INTEIRO ao dono e volta em 'estranhos' → caso PARA ESTUDO
    fontes = {'tela': ' '.join([tela or ''] + list(textos)), 'conversa': ' '.join((m.get('texto') or '') for m in historico),
              'mensagem': mensagem or '', 'ficha': _ficha(mensagem), 'consulta': ' '.join(achou)}
    estranhos = sem_fonte(j.get('fatos'), fontes, mensagem) if j else []
    return {'texto': t.strip() if t else None, 'chama': ch, 'recado': rc, 'degrau': r['degrau'], 'caminho': r['caminho'], 'gasto': gasto, 'consultas': usou,
            'tipo': str(j.get('tipo') or '')[:20] or None if j else None,   # o TIPO que o motor disse (G3): o veredito do dono ensina a escada por ele
            'lingua': j.get('lingua') if j and j.get('lingua') in ('pt', 'es') else None,   # quem escreveu sabe a língua (11/12): vai ao estúdio da voz
            'estranhos': [{'diz': str(f.get('diz'))[:200], 'fonte': str(f.get('fonte'))[:20]} for f in estranhos]}
