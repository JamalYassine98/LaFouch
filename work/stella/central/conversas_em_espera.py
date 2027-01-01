"""AS CONVERSAS EM ESPERA: a cabeça ainda trabalha no que subiu, ou falta um motor para pensar. Ficam guardadas na caixa do PC, e sobrevivem a religar.

    espera_a_cabeca → mostra_o_passo (o balão diz o que ela faz) → a_cabeca_terminou: ◇ ensinou alguma coisa? → a fala, com as palavras de
    quem a pediu → ◇ mandou um arquivo? → a resposta volta ao pedido
    espera_um_motor → um_motor_voltou: a conversa é pensada de novo

É o "A CABEÇA TERMINOU" da página A SAÍDA e o "A CONVERSA ESPERA" da página O CAMINHO DA MENSAGEM do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, subprocess, threading, time, urllib.error
import aprende, aula_da_fala, bibliotecaria, caminho_da_cabeca, conversa, escada, pedido_do_app, registro_da_cabeca, saida, vontade
import caminho_da_fala as caminho, pedido_a_cabeca as pedido, resposta_da_cabeca as resposta_dela
from fonte import biblia

PRAZO = caminho_da_cabeca.TEMPO_MAX + 600   # segundos: passou disso sem notícia, ninguém mais vem
_TRAVA = threading.RLock()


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


def _escreve(CX, L): json.dump(L, open(_arquivo(CX), 'w', encoding='utf-8'), ensure_ascii=False)


def espera_a_cabeca(CX, doc, sessao, id_, fala, outros=()):
    """a fala subiu: fala = {quem, em, lugar, texto, ferramenta: a que ele escolheu e só a cabeça roda} · outros = as falas de quem respondeu junto"""
    _guarda(CX, doc, sessao=sessao, id=id_, fala=fala, outros=list(outros))


def espera_um_motor(CX, doc): _guarda(CX, doc, motor=True)


# ── enquanto esperam, e quando o que esperavam chega ───────────────────────────────────────────────────────

def olha(CX, de_novo, log=print):
    """de cada conversa que espera: o que ela esperava chegou? · de_novo(pedido) = como pensar de novo a que esperava um motor"""
    for c in lista(CX):
        try: um_motor_voltou(CX, c, de_novo, log) if c.get('motor') else (a_cabeca_terminou(CX, c, log) or mostra_o_passo(CX, c, log))
        except Exception as e: log('a conversa que espera (segue esperando): %s' % str(e)[:200])


def mostra_o_passo(CX, c, log=print):
    """O BALÃO MOSTRA O PASSO da cabeça, só quando muda"""
    p = registro_da_cabeca.passo(c['id'], c['sessao'])
    if not p or p == c.get('passo'): return
    try: pedido_do_app.mostra(c['doc'], 'andamento', p); _muda(CX, c, lambda x: dict(x, passo=p))
    except Exception as e: log('o passo da cabeça (segue): %s' % str(e)[:160])


def um_motor_voltou(CX, c, de_novo, log=print):
    """a conversa que esperava um motor é pensada de novo, na linha dela. Passou do prazo: ele diz que não conseguiu"""
    if time.time() - c['em'] > PRAZO:
        if _entrega(c, {'texto': 'Não consegui confirmar a tempo, senhor. Pergunte de novo, por favor.'}, log): _muda(CX, c, lambda x: None)
    elif escada.claude_pode() or escada.cotas.pode('groq'):   # algum motor pode pensar: o plano, os créditos do mês, ou a cota do Groq
        log('um motor voltou: penso de novo %s' % c['doc'].get('_id'))
        _muda(CX, c, lambda x: None); de_novo(dict(c['doc'], acao='conversa', _desde=c['em']))   # (sai da lista antes: se faltar motor outra vez, ela volta a ela)


def a_cabeca_terminou(CX, c, log=print):
    """A CABEÇA TERMINOU: a resposta fica pronta e volta à conversa. → False: ela ainda trabalha"""
    resposta = c.get('resposta')   # (já estava pronta, e a nuvem não a recebeu: só se entrega)
    if not resposta:
        r = resposta_dela.le(casa.raiz(), {'id': c['id'], 'papel': c['sessao']}) or {}
        if r.get('estado') not in resposta_dela.ACABOU and time.time() - c['em'] < PRAZO: return False
        aprende.na_caixa(CX); resposta = _a_resposta(CX, c, r, log); _muda(CX, c, lambda x: dict(x, resposta=resposta))
    if _entrega(c, resposta, log): _muda(CX, c, lambda x: None)
    return True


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
    ela_conta = q == casa.STELLA and pronto and not _e_perigo(fala['texto'])
    dito, cartao = o_que_ela_ensinou(CX, c, resposta_dela.para_o_dono(r.get('resumo')), log) if pronto else ('', None)
    texto, anexo = saida.arquivo(_o_que_dizer(c, r, dito, ela_conta, log), c['id'], CX, log)
    if ela_conta: texto = a_stella_conta(CX, fala, texto, cartao, log)
    if q in casa.SO_DO_DONO: texto = _a_trava(texto, fala['texto'], biblia.aula_aberta(c['doc'].get('dados') or {}), pronto, log)
    try: conversa.lembra(q, fala['lugar'], fala['em'], fala['texto'], texto)     # no histórico de quem respondeu, na mesma linha da fala dele
    except Exception as e: log('a resposta da cabeça no histórico (segue): %s' % str(e)[:160])
    return saida.para_o_app({'de': q, 'texto': texto, **({'aula': cartao} if cartao else {}), **({'arquivo': anexo} if anexo else {})}, c.get('outros'), (c['doc'].get('dados') or {}).get('biblia'))


def o_que_ela_ensinou(CX, c, dito, log=print):
    """◇ PROPÕE UMA AULA? O bloco sai da fala. Quem sobe, aprende: a ficha entra na memória na hora; só o material e a receita viram cartão
    → (a fala, o cartão ou None)"""
    q = c['fala']['quem']
    try:
        dito, cartao = aula_da_fala.tira(dito, c['id'], CX, q if q in casa.SO_DO_DONO else None)
        if cartao and not aula_da_fala.espera_o_dono(CX, cartao):
            threading.Thread(target=aula_da_fala.aprende_na_hora, args=(CX, cartao['id'], q, log), daemon=True).start(); cartao = None
        return dito, cartao
    except Exception as e: log('a aula que veio na fala (segue sem ela): %s' % str(e)[:160]); return dito, None


def _o_que_dizer(c, r, dito, ela_conta, log):
    """o que a cabeça trouxe; ou que parou, ou que não conseguiu, e por quê"""
    estado, motivo, q = r.get('estado'), r.get('motivo'), c['fala']['quem']
    if c['sessao'] == 'ARGUS': return resposta_dela.ao_dono(dito) if dito else resposta_dela.como_acabou(r)
    if estado == 'pronto': return (dito or 'Pronto, senhor.') + _mexeu_no_projeto(c, r, ela_conta, log)
    if estado == 'parado' and not motivo: return resposta_dela.como_acabou(r)      # o dono mandou parar
    if q in casa.SO_DO_DONO: log('%s não respondeu (%s): %s' % (q, estado, str(motivo)[:200])); return 'Não consegui pensar nisso agora, senhor. Pode me dizer de novo?'
    if estado == 'parado': return 'Parei, senhor: %s.' % motivo
    return 'Não consegui, senhor%s.' % (': ' + str(motivo)[:200] if motivo else ' (o PC não terminou a tempo)')


def _mexeu_no_projeto(c, r, ela_conta, log):
    """◇ MEXEU NO PROJETO? Fica no ramo dela, e nada entra sozinho. Quando é a Stella quem conta, isso não é coisa dela: vai ao registro"""
    if c['fala']['quem'] in casa.SO_DO_DONO: return ''
    p = {'id': c['id'], 'papel': c['sessao']}; raiz = casa.raiz()
    L = subprocess.run(['git', '-C', raiz, 'diff', '--name-only', '%s...%s' % (r.get('commit', ''), resposta_dela.guardado(raiz, p))], capture_output=True, text=True).stdout.split()
    L = [x for x in L if not x.startswith(pedido.PASTA + '/')]
    if not L: return ''
    if ela_conta: log('o pedido %s mudou no ramo dele: %s' % (c['id'], ', '.join(L[:6]))); return ''
    return ' (mudou %d arquivo%s — esperando a %s conferir)' % (len(L), 's' if len(L) > 1 else '', c['sessao'])


def a_stella_conta(CX, fala, explicou, cartao, log=print):
    """A STELLA CONTA, com as palavras dela, o que a cabeça lhe explicou ou fez. Num texto comprido, o que ele pediu vai também inteiro"""
    ferramenta = fala.get('ferramenta'); contou = vontade.aprendeu(fala['texto'], explicou, bibliotecaria.fio(casa.STELLA, fala['texto']), CX, log, ferramenta=ferramenta)
    texto = explicou if not contou else contou if cartao or len(explicou) <= 700 else contou + '\n\n' + explicou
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
    try: f = aprende.lida(frase, casa.STELLA, quem='dono'); return bool(f) and f.get('grupo') == bibliotecaria.PERIGO
    except Exception: return False


def _a_trava(texto, frase, aula, pronto, log):
    """OS VERSÍCULOS DA ELIA: o que a cabeça escreveu também passa pela trava. Sem a conferência, não sai (não respondeu: a pergunta da aula continua no ar)"""
    try: certo = biblia.trava(texto, frase, a=aula, segue=not pronto)
    except Exception as e: log('a trava do versículo (a fala não sai sem ela): %s' % str(e)[:160]); certo = ''
    return certo or 'Não consegui conferir o texto agora, senhor. Pergunte de novo, por favor.'
