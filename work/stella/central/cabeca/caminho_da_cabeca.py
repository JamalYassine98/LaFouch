"""A CABEÇA · do pedido à resposta: o Claude Code do PC, sem janela, pelo plano da semana.

    a caixa de pedidos (pedido_a_cabeca) → a vaga de quem responde (vagas) → ◇ já está aberta, e sem nada esperando?
        sim → ENTRA NA MESMA CONVERSA, sem esperar ela acabar · ◇ é do trabalho de outro? passa a quem o está fazendo
        não → a bateria decide: segue a conversa de antes, ou nasce outra
    → ELA PENSA E FAZ: primeiro o plano, e os créditos só se ele falhar (o que se diz a ela: instrucao · o que pode: travas)
    → ◇ um olho fez uma parte? ela é conferida
    → O QUE É PARA O SENHOR: cada pedido sai assim que a linha dele fica pronta, e a resposta fica guardada (resposta_da_cabeca)
    → a vez dela acabou: a conversa fecha · ◇ acabaram o plano e os créditos? o pedido é adiado, e continua quando o plano voltar
    MANDOU PARAR, PARA NA HORA · 1 HORA SEM NOTÍCIA, OU RELIGOU: o motivo volta à conversa, nunca o silêncio

Ninguém espera por relógio: quem espera pergunta como o pedido está (como_esta), e ele acaba quando ela acaba, cai ou para. Enquanto escreve, está viva.

É a página "A CABEÇA" do circuito, e se lê como ela. Quem a faz andar é o plantão, no PC; na nuvem, conversa_na_nuvem e trabalho_na_nuvem."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, re, subprocess, threading, time
import aviso, cotas, escada, instrucao, travas, vagas
import pedido_a_cabeca as pedido, registro_da_cabeca as registro, resposta_da_cabeca as resposta
from pedido_a_cabeca import PASTA, SESSOES, agora

JUNTOS = 8                      # quantos pedidos uma conversa atende ao mesmo tempo
TEMPO_MAX = 60 * 60             # segundos calada, sem escrever nada: travou, e para
MOTORES = ('haiku', 'sonnet', 'opus')
RELIGOU = 'o plantão do PC religou no meio do trabalho (o que já tinha sido feito está no ramo)'
_DESPERTADOR, _OLHEI = [None], []     # o aviso da hora em que o plano volta: um só · a caixa já foi lida desde que este programa nasceu?
_UMA_POR_VEZ = threading.Lock()   # o plantão, a conversa que acabou de pedir e o "pare" chamam ao mesmo tempo: um de cada vez


# ── UMA VOLTA ─────────────────────────────────────────────────────────────────────────────

def olha(raiz=None, claude=None, sessoes=SESSOES, avisa=print, so_deste_pc=False):
    """UMA VOLTA: o que ficou pronto é entregue, o que terminou fecha, e o que chegou à caixa começa. so_deste_pc = só os pedidos da conversa
    → [(o pedido, o estado)]"""
    with _UMA_POR_VEZ: feitos = _uma_volta(raiz or casa.raiz(), claude, sessoes, avisa, so_deste_pc)
    if any(estado in resposta.ACABOU for _, estado in feitos): aviso.acorda()      # (nem abriu, ou parou: quem espera fica sabendo já)
    return feitos


def anda(avisa=print):
    """DE PERTO, enquanto há alguém trabalhando: só lê o que ela escreveu, sem falar com o GitHub. Uma vaga ficou livre, ou o plano voltou: o que
    esperava por isso entra já. → True: ficou pronta alguma resposta (a ponte a entrega já)"""
    if _OLHEI and not vagas.RODANDO and not vagas.ADIADOS: return False
    try:
        with _UMA_POR_VEZ:
            acabaram, entregou = o_que_roda()
            for pid, estado in acabaram: avisa('trabalho %s → %s' % (pid, estado))
            if acabaram or not _OLHEI or any(map(_voltou, vagas.ADIADOS.values())): _uma_volta(casa.raiz(), None, SESSOES, avisa, so_deste_pc=True)
        return entregou or bool(acabaram)
    except Exception as e: avisa('trabalho (a olhada de perto, segue): %r' % e); return False


def _uma_volta(raiz, claude, sessoes, avisa, so_deste_pc):
    feitos, _ = o_que_roda()
    try: L = pedido.todos(raiz, os.path.join(sessoes, 'pedidos'), so_deste_pc); _OLHEI[:] = [True]
    except Exception as e: avisa('trabalho: não li os pedidos (%s)' % e); return feitos
    L += [p for pid, p in vagas.ADIADOS.items() if pid not in {x.get('id') for x in L}]      # (o do Claudinho também espera o plano, e so_deste_pc não o lê)
    voltam, chegaram = [], []
    for bruto in L:
        try: p = pedido.valida(bruto)
        except ValueError as e: pedido.recusa(bruto, e, avisa); continue
        if vagas.do_pedido(p['id']):
            if bruto.get('para'): para(p['id']); feitos.append((p['id'], 'parado'))
            continue
        r = resposta.le(raiz, p)                         # já começou uma vez: o mesmo pedido nunca roda duas vezes
        if not r and not bruto.get('para'): chegaram.append(p)
        elif r and r.get('estado') == resposta.ADIADO:
            if not _chegou_a_hora(p, r, voltam): continue
            if bruto.get('para'): _ninguem_mais_faz(raiz, p, r, sessoes, 'parado'); feitos.append((p['id'], 'parado'))
            else: voltam.append(dict(p, lugar=r.get('lugar'), parou=True))
        elif r and r.get('estado') == 'rodando' and r.get('onde') != 'nuvem':   # (o que a máquina do GitHub pegou é dela até o fim)
            try: _ninguem_mais_faz(raiz, p, r, sessoes, 'erro', RELIGOU); feitos.append((p['id'], 'erro'))
            except Exception as e: avisa('trabalho %s: não marquei o órfão (%s)' % (p['id'], e))
    for v, P in vagas.reparte(voltam + chegaram): feitos += _a_vaga(v, P, raiz, claude, sessoes, avisa)
    for pid, estado in feitos: v = vagas.do_pedido(pid); avisa('trabalho %s → %s%s' % (pid, estado, ' (%s)' % vagas.lugar(v.p) if v else ''))
    return feitos


def o_que_roda():
    """cada vaga ocupada: entrega o que ficou pronto, fecha a que terminou, e para a que está há 1 HORA SEM NOTÍCIA: calada, sem escrever nada
    → ([(o pedido que a abriu, o estado)], alguma resposta saiu?)"""
    acabaram, entregou = [], False
    for pid, v in list(vagas.RODANDO.items()):
        entregou = entrega(v) or entregou
        if v.proc.poll() is not None: acabaram.append((pid, fecha(v)))
        elif time.monotonic() - v.ultima >= TEMPO_MAX: para(pid, 'passou de %d min sem notícia' % (TEMPO_MAX // 60)); acabaram.append((pid, 'parado'))
    return acabaram, entregou


def como_esta(p):
    """COMO ESTÁ O PEDIDO, para quem espera por ele → a resposta até agora, ou None: ainda não começou. Ninguém mais vai respondê-lo (não está numa vaga, não foi
    adiado, nem espera na caixa)? ela diz isso: ninguém espera por quem não vem"""
    raiz = casa.raiz(); r = resposta.le(raiz, p)
    if vagas.do_pedido(p['id']) or (r.get('estado') in (*resposta.ACABOU, resposta.ADIADO) if r else pedido.na_caixa(p['id'])): return r
    r = resposta.le(raiz, p)                             # (acabou agora mesmo: a vaga só fica livre com a resposta guardada)
    return r if r and r.get('estado') != 'rodando' else dict(r or {}, estado='erro', motivo=RELIGOU if r else 'o pedido não está mais na caixa do PC')


def _a_vaga(v, P, raiz, claude, sessoes, avisa):
    """◇ A VAGA JÁ ESTÁ ABERTA? sim: entram na mesma conversa; não: ela se abre com eles. Não abriu: o motivo é a resposta. → [(o pedido, o estado)]"""
    if v is None:
        P = P[:JUNTOS]
        try: estado = comeca(raiz, P, claude, sessoes)
        except Exception as e:
            avisa('%s não começou (%s): %s' % (vagas.lugar(P[0]), ', '.join(p['id'] for p in P), e)); estado = 'rodando' if vagas.do_pedido(P[0]['id']) else 'erro'
            if estado == 'erro': resposta.guarda(vagas.pasta(P[0], sessoes), P, {'estado': 'erro', 'motivo': 'a cabeça não abriu (%s)' % str(e)[:200], 'lugar': vagas.lugar(P[0]), 'fim': agora()})
        return [(p['id'], estado) for p in P]
    if not v.aberta(): return []                         # (o que chega enquanto ela fecha entra quando acabar: anda)
    P = P[:max(0, JUNTOS - len(v.espera()))]
    return [(p['id'], 'rodando') for p in P] if P and entra_na_conversa(v, P) else []


# ── ENTRA NA MESMA CONVERSA ──────────────────────────────────────────────────────────────────────

def entra_na_conversa(v, P):
    """ENTRA NA MESMA CONVERSA, como mensagem nova, enquanto ela trabalha. → False: ela já tinha fechado"""
    try: ate_aqui = os.path.getsize(v.registro.name)
    except OSError: ate_aqui = 0
    if not v.diz('CHEGOU AGORA, enquanto você trabalha:\n\n' + instrucao.dos_pedidos(P)): return False
    v.P = v.P + P; v.desde.update({p['id']: ate_aqui for p in P})
    v.info['argus'] = v.info['argus'] + [p['id'] for p in P]; v.info['motores'].update({p['id']: o_motor(p)[0] for p in P})
    resposta.guarda(v.pasta, P, dict(v.info, comeco=agora())); return True


def passa_a_quem_faz(v, p, pid):
    """É DO TRABALHO DE OUTRO: o pedido passa, na hora, à conversa de quem o está fazendo. Ele acabou agora mesmo? Quem pegou faz"""
    la = vagas.do_pedido(pid)
    if la and la is not v and la.aberta() and entra_na_conversa(la, [dict(p, lugar=vagas.lugar(la.p))]): v.feitos.add(p['id'])
    elif p['id'] not in v.voltaram: v.voltaram.add(p['id']); v.diz('PEDIDO %s: aquele trabalho já terminou. Faça você o que o dono pediu.' % p['id'])


# ── ELA PENSA E FAZ ─────────────────────────────────────────────────────────────────────────

def comeca(raiz, P, claude=None, sessoes=SESSOES):
    """A VAGA SE ABRE com os pedidos P: a pasta, onde o trabalho do primeiro parou, ou no ponto do projeto que ele diz; a conversa que a bateria escolheu; e
    ela começa a pensar → o estado"""
    p = P[0]; claude = claude or escada.claude_bin(); pasta = vagas.pasta(p, sessoes)
    info = {'id': p['id'], 'papel': p['papel'], 'quem': p.get('quem'), 'commit': p['commit'], 'ramo': resposta.ramo(p), 'pedido_em': p.get('em'), 'comeco': agora(),
            'onde': 'nuvem' if casa.na_nuvem() else 'pc', 'argus': [x['id'] for x in P]}   # 'argus' = os pedidos desta conversa
    r = vagas.monta(raiz, pasta, 'lf-' + resposta.ramo(p), resposta.guardado(raiz, p) or p['commit'])
    if r.returncode: raise ValueError('não montei o commit %s: %s' % (p['commit'][:12], r.stderr[-200:]))
    if not claude:
        info.update(estado='erro', motivo='o Claude Code não está instalado no Ubuntu do PC (instalar e entrar com o login do plano)', fim=agora())
        resposta.guarda(pasta, P, info); return 'erro'
    info['lugar'] = vagas.lugar(p); info['continua'], info['sessao'] = vagas.continua(sessoes, vagas.lugar(p))
    if info['continua']: info['parados'] = vagas.conversa_de_antes(sessoes, vagas.lugar(p)).get('parados') or []
    M = {x['id']: o_motor(x) for x in P}; info['modelo'], info['peso'] = max(M.values(), key=lambda m: MOTORES.index(m[0]))   # o dela: o do pedido mais pesado
    info['motores'] = {pid: m[0] for pid, m in M.items()}
    _pensa(vagas.Vaga(P, info, pasta, sessoes, claude), 'api' if escada.plano_cheio() and escada.creditos() else 'plano')
    resposta.guarda(pasta, P, info); return 'rodando'


def o_motor(p):
    """o motor e o peso de um pedido: quem pediu já o escolheu, ou a escada, pelo peso do trabalho"""
    pela_escada, peso = escada.modelo_sessao(p['tarefa'], p.get('papel')); return p.get('modelo') or pela_escada, peso


def _pensa(v, conta):
    """ELA PENSA E FAZ: o Claude Code sem janela, na pasta da vaga. conta = 'plano': o login da semana, sem chave nenhuma no ambiente · 'api': os
    créditos. Tudo o que ela diz e faz vai ao registro, e o plantão acorda quando ela fala, acaba, ou se cala por uma hora"""
    info = v.info; info.update(estado='rodando', conta=conta)
    env = dict(escada.sem_as_chaves(guarda=True), LF_GIT='0', LF_RAIZ=v.pasta)
    if conta == 'api': env.pop('CLAUDE_CODE_OAUTH_TOKEN', None); env['ANTHROPIC_API_KEY'] = escada.chave_do_mes()      # (um login por vez)
    tarefa = instrucao.texto(v.P, bool(info.get('continua')), info.get('parados') or ())
    v.registro = open(os.path.join(v.sessoes, v.p['id'] + ('.saida' if conta == 'plano' else '.saida-api')), 'w', encoding='utf-8')
    v.proc = subprocess.Popen([v.claude, '-p', '--input-format', 'stream-json', *(['--resume', info['continua']] if info.get('continua') else []),
                               '--model', info['modelo'], '--output-format', 'stream-json', '--verbose', '--permission-mode', 'acceptEdits',
                               '--allowedTools', ' '.join(travas.pode()), '--disallowedTools', ' '.join(travas.NUNCA)],
                              cwd=v.pasta, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
    vagas.RODANDO[v.p['id']] = v; v.escuta = threading.Thread(target=_ouve, args=(v,), daemon=True); v.escuta.start()
    threading.Thread(target=_calou, args=(v,), daemon=True).start(); v.diz(tarefa)


def _ouve(v):
    """tudo o que ela diz vai ao registro, e cada linha é notícia dela. O plantão acorda quando ela fala, e quando acaba"""
    for l in v.proc.stdout:
        v.registro.write(l); v.registro.flush(); v.ultima = time.monotonic()
        if re.search(r'"type":\s*"(assistant|result)"', l): aviso.acorda()
    v.proc.wait(); aviso.acorda()


def _calou(v):
    """dorme até a hora em que o silêncio dela completaria 1 HORA, e acorda o plantão. Ela falou nesse meio-tempo? a hora recomeça dali"""
    while v.escuta.is_alive():
        falta = v.ultima + TEMPO_MAX - time.monotonic()
        if falta <= 0: aviso.acorda(); return
        v.escuta.join(falta)


# ── O QUE É PARA O SENHOR ────────────────────────────────────────────────────────────────────────

def entrega(v):
    """O QUE É PARA O SENHOR: cada pedido sai assim que ela escreve a linha dele; ninguém espera os outros. A vez dela acabou? a conversa fecha
    → True: alguma resposta saiu agora"""
    escrito = v.escrito(); prontas = registro.respostas(escrito); saiu = False
    for p in v.espera():
        if p['id'] not in prontas: continue
        de_outro = re.match(r'É DE\W+([a-z0-9-]+)', prontas[p['id']]['resumo'])
        if de_outro: passa_a_quem_faz(v, p, de_outro.group(1)); continue
        r = confere(v, p, dict(prontas[p['id']], estado='pronto', fim=agora()), escrito)
        resposta.guarda(v.pasta, [p], dict(v.info, id=p['id']), '', {p['id']: r}); v.feitos.add(p['id']); saiu = True
    if saiu and not registro.os_olhos(v): _os_olhos_se_levantam(v)
    fim = registro.acabou_a_vez(escrito)
    if fim and v.aberta(): _a_vez_acabou(v, fim)
    return saiu


def _a_vez_acabou(v, fim):
    """A VEZ DELA ACABOU, e daqui nada mais vem sozinho: a entrada fecha, ela sai, e quem ainda esperava ganha a resposta (fecha). Terminou bem, e faltou a linha de
    um pedido? Ela é lembrada, uma vez só"""
    calados = [p['id'] for p in v.espera() if p['id'] not in v.voltaram]
    if fim.get('is_error') or not calados: v.proc.stdin.close(); return
    v.voltaram.update(calados); v.diz(instrucao.FALTA_A_LINHA % ', '.join(calados))


def _os_olhos_se_levantam(v):
    """o pedido saiu, e nenhum olho trabalha: as mãos de cada um saem da sala, e o cômodo dele fecha no app (só agora: ela ainda confere a tela dele)"""
    maos = sys.modules.get('no_celular')
    for cadeira in sorted(v.cadeiras): maos and maos.levanta(cadeira)
    v.cadeiras.clear()


def confere(v, p, r, escrito):
    """◇ UM OLHO FEZ UMA PARTE? tem de haver a conferência dela (fonte/confere.py), e ela tem de ter passado: senão o pedido volta erro. Sem olho, não
    há parte a conferir: o que a ferramenta devolveu é a prova. → r, a resposta dele, com o que a conferência disse, e quantos arquivos do projeto mudou"""
    r['mudou'] = resposta.mudou_no_projeto(v.pasta, r.get('resumo'))
    try: c = json.load(open(os.path.join(v.pasta, PASTA, 'resultados', p['id'] + '.conferencia.json'), encoding='utf-8'))
    except (OSError, ValueError): c = None
    if c is None and not registro.chamou_um_olho(escrito, p['id'], [x['id'] for x in v.P]): r['conferencia'] = 'feito pelo Argus com as ferramentas dele, sem olho'
    elif c is None: r.update(estado='erro', motivo='o Argus não conferiu esta parte (confere.py parte)')
    elif not c.get('passou') and c.get('fazer') != 'usar a resposta do degrau de cima': r.update(estado='erro', motivo='a conferência não passou: ' + str(c.get('motivo'))[:300])
    else: r['conferencia'] = c.get('motivo')
    return r


# ── ELA TERMINOU ───────────────────────────────────────────────────────────────────────────

def fecha(v, estado=None, motivo=None):
    """ELA TERMINOU, ou parou (estado, motivo): a conversa fica guardada para a próxima vez, quem ainda esperava ganha a resposta, e só então a vaga
    fica livre. → o estado; 'rodando' = o plano falhou, e segue pelos créditos; 'adiado' = acabaram os dois, e espera o plano voltar"""
    try: v.fecha(); entrega(v); return _acaba(v, estado, motivo)
    finally: _os_olhos_se_levantam(v); v.solta()


def _acaba(v, estado, motivo):
    escrito, info, saiu, faltam = v.escrito(), v.info, v.proc.poll(), v.espera(); abriu, fim = registro.comeco_e_fim(escrito)
    info['fonte_chave'] = abriu.get('apiKeySource') or '?'        # 'none' = o login do plano · 'ANTHROPIC_API_KEY' = os créditos
    vagas.guarda_a_conversa(v, abriu.get('session_id'), saiu == 0 or bool(fim), [p['id'] for p in faltam] if estado == 'parado' else ())
    plano = escada.anota_plano(escrito, fim, info.get('conta'))    # o retrato do plano: é ele que decide o próximo trabalho
    if plano.get('semana') is not None or plano.get('cinco_horas') is not None: info['plano'] = {k: plano.get(k) for k in ('semana', 'cinco_horas', 'estado')}
    if faltam and not estado and (saiu != 0 or fim.get('is_error') or not fim):
        acabou = _acabou_o_dinheiro(info.get('conta'), fim, escrito, plano)
        if info.get('conta') == 'plano' and escada.creditos(): return _segue_pelos_creditos(v, faltam, fim, escrito, acabou)
        if acabou: return adia(v, faltam, fim, escrito, plano)
        if not fim: motivo = 'o programa dela fechou no meio do trabalho (saiu com %s)' % saiu
    info.update(estado=estado or ('pronto' if saiu == 0 and not fim.get('is_error') else 'erro'), saiu=saiu, fim=agora(), minutos=round((time.time() - v.comecou) / 60, 1), resumo=str(fim.get('result') or ''))
    _o_gasto(v, fim, escrito)
    if motivo: info['motivo'] = motivo
    prontas = registro.respostas(escrito, info['resumo'])
    if info['estado'] == 'pronto':
        for p in vagas.ADIADOS.values() if info.get('conta') == 'plano' else (): p['volta'] = 0      # (o plano voltou antes da hora: quem o esperava entra já)
        for p in faltam: prontas[p['id']] = confere(v, p, dict(prontas.get(p['id']) or {'resumo': info['resumo']}), escrito)
        _a_escada_aprende(v, prontas)
    if faltam: resposta.guarda(v.pasta, faltam, info, escrito, prontas)
    resposta.soma_o_gasto(v.pasta, [p for p in v.P if p['id'] in v.feitos], {k: info[k] for k in ('custo_usd', 'tokens', 'voltas', 'minutos', 'gasto_de') if info.get(k) is not None}, info)
    return info['estado']


# ── ACABOU O QUE A PAGA ──────────────────────────────────────────────────────────────────────────

def _acabou_o_dinheiro(conta, fim, escrito, plano):
    """◇ parou porque acabou o que a paga? Do plano, quem diz é o próprio Claude Code; dos créditos, a conta, que recusa por falta de saldo: o degrau fecha"""
    if conta == 'plano': return escada.bateu_limite(fim, escrito, plano)
    sem_saldo = bool(re.search('credit balance|usage limit', str(fim.get('result')), re.I))
    if sem_saldo: cotas.sem_credito('mes')
    return sem_saldo


def _segue_pelos_creditos(v, faltam, fim, escrito, cheio):
    """O PLANO FALHOU, pelo limite ou por outro motivo: o mesmo trabalho segue, uma vez só, pelos créditos do mês, na mesma pasta e na mesma conversa
    (dono 08/12: "precisa garantir que isso funciona")"""
    info = v.info; info.update(do_plano={'fim': agora(), 'voltas': fim.get('num_turns'), 'limite': cheio, 'resumo': str(fim.get('result') or escrito[-300:])[:300]})
    if info.get('sessao_id'): info['continua'] = info['sessao_id']
    nova = vagas.Vaga([dict(p, parou=True) for p in faltam], info, v.pasta, v.sessoes, v.claude); nova.comecou, nova.feitos = v.comecou, v.feitos
    _pensa(nova, 'api'); resposta.guarda(v.pasta, faltam, info, escrito); return 'rodando'


def adia(v, faltam, fim, escrito, plano):
    """ACABARAM O PLANO E OS CRÉDITOS, e o pedido não acaba: o que já estava feito fica no ramo dele, e ele continua sozinho quando o plano voltar. Na nuvem ninguém
    fica de pé à espera: o motivo volta. → o estado"""
    volta = float(plano.get('cheio_ate') or 0); volta = volta if volta > time.time() else time.time() + escada.quem_paga.DESCANSA; fica = not casa.na_nuvem()
    diz = 'O pedido está guardado, e continua sozinho quando o plano voltar' if fica else 'Peça de novo quando o plano voltar'
    v.info.update(estado=resposta.ADIADO if fica else 'erro', volta=volta, fim=agora(), motivo='acabaram o plano da semana e os créditos. %s, %s' % (diz, time.strftime('%d/%m às %H:%M', time.localtime(volta))))
    _o_gasto(v, fim, escrito); resposta.guarda(v.pasta, faltam, v.info, escrito)
    if fica: vagas.ADIADOS.update({p['id']: dict(p, volta=volta) for p in faltam}); _desperta()
    return v.info['estado']


def _voltou(p):
    """◇ já há com que pagar este pedido adiado? o plano voltou, ou há créditos de novo. Mandou parar: também já não espera"""
    return bool(p.get('para')) or p['volta'] <= time.time() or bool(escada.creditos())


def _chegou_a_hora(p, r, voltam=()):
    """◇ o plano já voltou para este pedido adiado (r = a resposta dele), e a vaga dele está livre? (voltam = os que voltam agora: só divide a vaga com quem
    era da mesma conversa). Não: ele continua à espera"""
    p = dict(p, volta=vagas.ADIADOS.pop(p['id'], r).get('volta') or 0); ali = [x for v in vagas.RODANDO.values() for x in v.P] + [x for x in voltam if x['id'] not in (r.get('argus') or ())]
    if _voltou(p) and r.get('lugar') not in map(vagas.lugar, ali): return True
    vagas.ADIADOS[p['id']] = p; _desperta(); return False


def _desperta():
    """O PLANO TEM HORA PARA VOLTAR, e o plantão acorda nela: ninguém pergunta antes"""
    if _DESPERTADOR[0]: _DESPERTADOR[0].cancel()
    faltam = [p['volta'] - time.time() for p in vagas.ADIADOS.values() if p['volta'] > time.time()]; _DESPERTADOR[0] = threading.Timer(min(faltam) + 1, aviso.acorda) if faltam else None
    if faltam: _DESPERTADOR[0].daemon = True; _DESPERTADOR[0].start()


def _o_gasto(v, fim, escrito):
    """o que esta vez gastou, a conversa inteira (não se reparte entre os pedidos dela); o que saiu dos créditos vai ao caderno das cotas"""
    info, pedacos = v.info, registro.gasto(escrito); info.update(voltas=fim.get('num_turns'), custo_usd=float(fim.get('total_cost_usd') or 0))
    if pedacos: info['tokens'] = pedacos
    if len(v.P) > 1: info['gasto_de'] = [p['id'] for p in v.P]
    if info.get('conta') == 'api' and info['custo_usd']:
        try: cotas.gastou('claude_mes_usd', info['custo_usd'])
        except Exception: pass


def _a_escada_aprende(v, prontas):
    """o motor desta vez deu conta de conferir todas as partes? a escada aprende, para quem fez"""
    info = v.info
    try: escada.anota_olho(info.get('papel'), info.get('peso') or 'normal', info.get('modelo'), not any('não conferiu' in str(r.get('motivo')) for r in prontas.values()))
    except Exception: pass


# ── MANDOU PARAR · O PC RELIGOU ─────────────────────────────────────────────────────────────────────

def para(pid, motivo=''):
    """o trabalho que leva este pedido para na hora, e o comando que ela rodava também (pedida para sair, ela o para; morta de uma vez, ele continuava). O que já
    estava pronto continua guardado, e a próxima vez segue nesta conversa. Sem motivo: foi o dono quem mandou"""
    v = vagas.do_pedido(pid)
    if not v: return False
    v.proc.terminate()
    try: v.proc.wait(10)
    except subprocess.TimeoutExpired: v.proc.kill(); v.proc.wait(10)
    fecha(v, 'parado', motivo); return True


def para_tudo(de=()):
    """MANDOU PARAR, PARA NA HORA (dono 26/12: "Parem imediatamente, OS DOIS"), também o que estava adiado. de = os nomes que ele disse; nenhum = todos
    → ([(quem, o que fazia)], [(quem, o que segue fazendo)])"""
    with _UMA_POR_VEZ:
        L = [(v.p['id'], p) for v in vagas.RODANDO.values() for p in v.espera()] + list(vagas.ADIADOS.items()); L = [(pid, pedido.de_quem(p), pedido.o_que_pede(p)) for pid, p in L]
        sai = [x for x in L if not de or x[1] in de]
        for pid in dict.fromkeys(x[0] for x in sai):
            if not para(pid): p = vagas.ADIADOS.pop(pid); _ninguem_mais_faz(casa.raiz(), p, resposta.le(casa.raiz(), p), SESSOES, 'parado')
    aviso.acorda(); return [x[1:] for x in sai], [x[1:] for x in L if x not in sai]


def _ninguem_mais_faz(raiz, p, r, sessoes, estado, motivo=''):
    """NINGUÉM MAIS TRABALHA NELE: o PC religou no meio, ou o senhor mandou parar o que estava adiado. A resposta (r) diz isso, e o que já tinha sido feito
    fica no ramo dele: se a pasta ainda é a desta conversa, também o que não tinha sido gravado"""
    pasta = vagas.pasta(dict(p, lugar=r.get('lugar')), sessoes)
    if not vagas.ainda_e_dela(pasta, r.get('argus') or [p['id']]): vagas.monta(raiz, pasta, 'lf-' + resposta.ramo(p), resposta.guardado(raiz, p))
    resposta.guarda(pasta, [p], dict(r, estado=estado, motivo=motivo, fim=agora()))
