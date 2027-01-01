"""AS CONVERSAS EM ESPERA: a cabeça ainda trabalha no que subiu, ou falta um motor para pensar. Ficam guardadas na caixa do PC, e sobrevivem a religar.

    espera_a_cabeca (a fala dos outros que ele chamou já aparece) → mostra_o_passo (o balão diz o que ela faz, ou por que espera)
    → a_cabeca_terminou, cada uma na sua linha: ◇ ensinou alguma coisa? → a fala, com as palavras de quem a pediu → ◇ mandou um arquivo?
    → ◇ mexeu no projeto? o senhor fica sabendo → a resposta volta ao pedido
    espera_um_motor → um_motor_voltou: a conversa é pensada de novo

Não há prazo: a espera acaba quando a cabeça acaba, cai ou para, e quem diz é ela (caminho_da_cabeca.como_esta).
É o "A CABEÇA TERMINOU" da página A SAÍDA e o "A CONVERSA ESPERA" da página O CAMINHO DA MENSAGEM do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, re, threading, time, urllib.error
import aula_da_fala, caminho_da_cabeca, conversa, escada, pedido_do_app, registro_da_cabeca, saida, vontade, cadernos, fio_da_conversa, estantes; from intelecto import leitura
import caminho_da_fala as caminho, resposta_da_cabeca as resposta_dela
from fonte.elia import a_trava, a_aula_do_dia

MOTOR_NA_NUVEM = 70 * 60        # segundos: a máquina da nuvem é paga, e não fica de pé à espera de um motor mais do que isto. No PC espera-se até ele voltar
_TRAVA = threading.RLock()
_CONTANDO = set()               # os pedidos cuja resposta está sendo contada agora, cada um na sua linha


# ── a lista, na caixa ─────────────────────────────────────────────────────────────────────────

def _arquivo(CX): return os.path.join(CX, 'conversas-pc.json')


def lista(CX):
    try: return json.load(open(_arquivo(CX), encoding='utf-8'))
    except (OSError, ValueError): return []


def _guarda(CX, doc, **mais):
    with _TRAVA: L = lista(CX); L.append({'doc': pedido_do_app.guardavel(doc), 'em': doc.get('_desde') or time.time(), **mais}); _escreve(CX, L)


def _muda(CX, c, faz):
    """esta conversa muda (faz → ela de novo) ou sai (faz → None); as que chegaram enquanto isso ficam como estão"""
    with _TRAVA: _escreve(CX, [x for x in (faz(x) if x['doc'].get('_id') == c['doc'].get('_id') else x for x in lista(CX)) if x])


def _escreve(CX, L):
    """a lista troca inteira: quem a lê nesta hora, noutra linha, nunca a vê pela metade"""
    with open(_arquivo(CX) + '.novo', 'w', encoding='utf-8') as f: json.dump(L, f, ensure_ascii=False)
    os.replace(_arquivo(CX) + '.novo', _arquivo(CX))


def espera_a_cabeca(CX, doc, sessao, id_, fala, outros=(), antes=()):
    """a fala subiu: fala = {quem, em, lugar, texto, ferramenta: a que ele escolheu e só a cabeça roda} · outros = as falas de quem respondeu junto: já estão
    prontas, e aparecem já"""
    outros = [*(antes or ()), *(outros or ())]; _guarda(CX, doc, sessao=sessao, id=id_, fala=fala, outros=outros)
    try: outros and pedido_do_app.mostra(doc, 'ja', json.dumps(_na_ordem(doc, outros), ensure_ascii=False))
    except Exception as e: print('a fala dos outros (vai com a resposta): %s' % str(e)[:160], flush=True)


def _na_ordem(doc, falas): return saida.para_o_app(falas[0], falas[1:], (doc.get('dados') or {}).get('biblia'))      # o app escreve cada fala uma vez, na ordem em que aparecem


def espera_um_motor(CX, doc): _guarda(CX, doc, motor=True)


# ── enquanto esperam, e quando o que esperavam chega ───────────────────────────────────────────────────────

def olha(CX, de_novo, log=print):
    """de cada conversa que espera: o que ela esperava chegou? · de_novo(pedido) = como pensar de novo a que esperava um motor"""
    for c in lista(CX):
        try:
            if c.get('motor'): um_motor_voltou(CX, c, de_novo, log); continue
            r = {} if c.get('resposta') else caminho_da_cabeca.como_esta({'id': c['id'], 'papel': c['sessao']}) or {}
            if c.get('resposta') or r.get('estado') in resposta_dela.ACABOU: _na_linha_dela(CX, c, r, log)
            else: mostra_o_passo(CX, c, r, log)
        except Exception as e: log('a conversa que espera (segue esperando): %s' % str(e)[:200])


def _na_linha_dela(CX, c, r, log):
    """contar leva segundos, e uma fala nova não espera por isso: cada resposta é contada na linha dela, uma vez só"""
    id_ = c['doc'].get('_id')
    if id_ in _CONTANDO: return
    def conta():
        try: a_cabeca_terminou(CX, c, r, log)
        except Exception as e: log('a resposta da cabeça (segue esperando): %s' % str(e)[:200])
        finally: _CONTANDO.discard(id_)
    _CONTANDO.add(id_); threading.Thread(target=conta, daemon=True).start()


def mostra_o_passo(CX, c, r, log=print):
    """O BALÃO MOSTRA O PASSO da cabeça, só quando muda; ou por que o pedido espera (r = a resposta até agora)"""
    p = r['motivo'] if r.get('estado') == resposta_dela.ADIADO else registro_da_cabeca.passo(c['id'], c['sessao'])
    if not p or p == c.get('passo'): return
    try: pedido_do_app.mostra(c['doc'], 'andamento', p); _muda(CX, c, lambda x: dict(x, passo=p))
    except Exception as e: log('o passo da cabeça (segue): %s' % str(e)[:160])


def um_motor_voltou(CX, c, de_novo, log=print):
    """a conversa que esperava um motor é pensada de novo, na linha dela. Na nuvem, passou do prazo: ele diz que não conseguiu"""
    if casa.na_nuvem() and time.time() - c['em'] > MOTOR_NA_NUVEM:
        if _entrega(c, {'texto': 'Não consegui confirmar a tempo, senhor. Pergunte de novo, por favor.'}, log): _muda(CX, c, lambda x: None)
    elif escada.alguem_pode():
        log('um motor voltou: penso de novo %s' % c['doc'].get('_id'))
        _muda(CX, c, lambda x: None); de_novo(dict(c['doc'], acao='conversa', _desde=c['em']))   # (sai da lista antes: se faltar motor outra vez, ela volta a ela)


def a_cabeca_terminou(CX, c, r, log=print):
    """A CABEÇA TERMINOU (r = a resposta dela): a fala fica pronta e volta à conversa"""
    resposta = c.get('resposta')   # (já estava pronta, e a nuvem não a recebeu: só se entrega)
    if not resposta: cadernos.na_caixa(CX); resposta = _a_resposta(CX, c, r, log); _muda(CX, c, lambda x: dict(x, resposta=resposta))
    if _entrega(c, resposta, log): _muda(CX, c, lambda x: None)


def _entrega(c, resposta, log):
    """→ True: a conversa já não espera (foi respondida, ou a nuvem a recusou: repetir não muda). False: tenta de novo na próxima volta"""
    id_ = c['doc'].get('_id')
    try: pedido_do_app.responde(c['doc'], resposta); log('a conversa que esperava foi respondida: %s' % id_); return True
    except urllib.error.HTTPError as e:
        if e.code < 500: log('a nuvem recusou a resposta (%s): %s — não adianta tentar de novo' % (e, id_)); return True
        log('a resposta que esperava (tenta de novo): %s' % e)
    except Exception as e: log('a resposta que esperava (tenta de novo): %s' % str(e)[:200])
    return False


def _a_resposta(CX, c, r, log):
    """do que a cabeça disse à fala que vai ao dono, com as palavras de quem subiu"""
    fala = c['fala']; q = fala['quem']; pronto = r.get('estado') == 'pronto'
    (explicou, c1), (dele, c2) = (o_que_ela_ensinou(CX, c, x, log) for x in (resposta_dela.partes(r.get('resumo')) if pronto else ('', ''))); cartao = c1 or c2
    conta = q == casa.STELLA and explicou and not _e_perigo(fala['texto'])
    if not conta: dele = _o_que_dizer(c, r, '\n\n'.join(x for x in (explicou, dele) if x), log)
    texto, anexo = saida.arquivo(dele, c['id'], CX, log)
    if conta: texto = a_stella_conta(CX, fala, explicou, '' if anexo and re.fullmatch(r'ARQUIVO\s*\{[^{}]*\}', dele) else texto, anexo, log)
    texto = '\n\n'.join(x for x in (texto, aula_da_fala.quem_fez(cartao)) if x)
    if q in casa.SO_DO_DONO: texto = _a_trava(texto, fala['texto'], a_aula_do_dia.aula_aberta(c['doc'].get('dados') or {}), pronto, log)
    try: conversa.lembra(q, fala['lugar'], fala['em'], fala['texto'], texto)     # no histórico de quem respondeu, na mesma linha da fala dele
    except Exception as e: log('a resposta da cabeça no histórico (segue): %s' % str(e)[:160])
    dela = {'de': q, 'texto': texto + _mexeu_no_projeto(c, r), **({'aula': cartao} if cartao else {}), **({'arquivo': anexo} if anexo else {})}
    return _na_ordem(c['doc'], [*(c.get('outros') or ()), dela])


def o_que_ela_ensinou(CX, c, dito, log=print):
    """◇ PROPÕE UMA AULA? O bloco sai da fala. Quem sobe, aprende: a ficha entra na memória na hora; só o material e a receita viram cartão
    → (a fala, o cartão ou None)"""
    q = c['fala']['quem']; so_ela = dito.startswith('AULA')
    try:
        dito, cartao = aula_da_fala.tira(dito, c['id'], CX, q if q in casa.SO_DO_DONO else None)
        if cartao and not aula_da_fala.espera_o_dono(CX, cartao):
            threading.Thread(target=aula_da_fala.aprende_na_hora, args=(CX, cartao['id'], q, log), daemon=True).start(); cartao = None
            if so_ela: dito = ''                 # (a parte era só o bloco: sem cartão, não há rascunho a anunciar)
        return dito, cartao
    except Exception as e: log('a aula que veio na fala (segue sem ela): %s' % str(e)[:160]); return dito, None


def _o_que_dizer(c, r, dito, log):
    """o que a cabeça trouxe; ou que parou, ou que não conseguiu, e por quê"""
    estado, motivo, q = r.get('estado'), r.get('motivo'), c['fala']['quem']
    if c['sessao'] == 'ARGUS': return resposta_dela.ao_dono(dito) if dito else resposta_dela.como_acabou(r)
    if estado == 'pronto': return dito or 'Pronto, senhor.'
    if estado == 'parado' and not motivo: return resposta_dela.como_acabou(r)      # o dono mandou parar
    if q in casa.SO_DO_DONO: log('%s não respondeu (%s): %s' % (q, estado, str(motivo)[:200])); return 'Não consegui pensar nisso agora, senhor. Pode me dizer de novo?'
    if estado == 'parado': return 'Parei, senhor: %s.' % motivo
    return 'Não consegui, senhor%s.' % (': ' + str(motivo)[:200] if motivo else '')


def _mexeu_no_projeto(c, r):
    """◇ MEXEU NO PROJETO? O senhor fica sabendo, no fim do balão, seja de quem for: fica no ramo dela, e nada entra sozinho. É um aviso da casa, e não uma fala: não vai
    ao histórico de quem respondeu. (Com a Elia não se trabalha)"""
    n = r.get('mudou') if c['fala']['quem'] not in casa.SO_DO_DONO else 0
    return '\n\n(Mudou %d arquivo%s no projeto. Nada entrou ainda: espera conferir.)' % (n, 's' if n > 1 else '') if n else ''


def a_stella_conta(CX, fala, explicou, dele, anexo=None, log=print):
    """A STELLA CONTA, com as palavras dela, o que a cabeça lhe explicou ou fez. O que é para ele receber como está (dele, e o arquivo) vai embaixo, inteiro, e ela sabe
    disso: não o diz também"""
    ferramenta = fala.get('ferramenta'); vai = ' e '.join(x for x in ('"%s"' % ' '.join(dele.split())[:300] if dele else '', 'o arquivo "%s"' % anexo['nome'] if anexo else '') if x)
    junto = '\n(Embaixo da sua fala ele já recebe, inteiro: %s. Diga só o que é, sem repetir o que está ali.)' % vai if vai else ''
    contou = vontade.aprendeu(fala['texto'], explicou + junto, fio_da_conversa.fio(casa.STELLA, fala['texto']), CX, log, ferramenta=ferramenta) or explicou
    texto = contou + ('\n\n' + dele if dele else '')
    threading.Thread(target=_ela_guarda_e_segue, args=(CX, fala['texto'], explicou, texto, ferramenta, log), daemon=True).start()
    return texto


def _ela_guarda_e_segue(CX, frase, explicou, disse, ferramenta, log):
    """Pediu ajuda: é lição, e vai ao diário dela. Usou uma ferramenta que só a cabeça roda: é resultado, e não vai. Depois, ela segue livre"""
    if ferramenta: veio = 'ele disse "%s"; eu escolhi a ferramenta "%s", e veio: %s' % (frase[:300], ferramenta, explicou[:600])
    else:
        veio = 'ele disse "%s"; eu não sabia, pedi ajuda, e me explicaram: %s' % (frase[:300], explicou[:600])
        try: vontade.guarda(frase, explicou, CX, log)
        except Exception as e: log('o que ela aprendeu não foi ao diário (segue): %s' % str(e)[:160])
    caminho.ela_segue(CX, log, (veio, disse))


def _e_perigo(frase):
    """num perigo, a explicação vai direto: ela não conta com as palavras dela (a mesma leitura da conversa)"""
    try: f = leitura.lida(frase, casa.STELLA, quem='dono'); return bool(f) and f.get('grupo') == estantes.PERIGO
    except Exception: return False


def _a_trava(texto, frase, aula, pronto, log):
    """OS VERSÍCULOS DA ELIA: o que a cabeça escreveu também passa pela trava. Sem a conferência, não sai (não respondeu: a pergunta da aula continua no ar)"""
    try: certo = a_trava.trava(texto, frase, a=aula, segue=not pronto)
    except Exception as e: log('a trava do versículo (a fala não sai sem ela): %s' % str(e)[:160]); certo = ''
    return certo or 'Não consegui conferir o texto agora, senhor. Pergunte de novo, por favor.'
