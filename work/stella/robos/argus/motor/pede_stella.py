import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · o Argus PEDE À STELLA (dono 05/12 14:33: "um cérebro só"). O cérebro é dela (work/stella/cerebro/escada.py); aqui mora só
# o que é do Argus: o OFÍCIO dele (conferir telas do app) e o que conta como resposta certa. O programa mede tudo (regra 18); a
# Stella só OLHA o que o programa já achou suspeito e diz, em palavras, o que parece ser. Nunca dá nem tira o selo.
import os, json, re, time
sys.path[:0] = [casa.cerebro(), casa.memoria()]; import escada, caderno
from fonte import confere   # as palavras da conferência: a regra única da fonte (13/12: aqui havia um atalho para ela)   # o cérebro e o caderno da Stella (um só para os seis)
import intelecto   # a junção: a fala que é só "Conferido" (so_conferencia)

PERGUNTA = ('Você confere um app de loja. A 1ª imagem é a tela de HOJE e a 2ª o RETRATO APROVADO pelo dono. O programa mediu esta '
            'diferença: "%s". Responda SÓ com JSON: {"veredito": "defeito" | "igual" | "nao_sei", "certeza": 0 a 1, "motivo": '
            'uma frase em português simples, sem termos técnicos}. "igual" = a diferença não se vê ou não muda nada para quem usa.')


def olha(diferenca, foto_hoje, foto_retrato, ate=escada.GRATIS):
    """A Stella olha UM suspeito do Argus. Volta {'veredito', 'certeza', 'motivo', 'degrau', 'caminho'}. Padrão: só os degraus
    grátis (regra 23); ate=None sobe até o Opus (só com o dono autorizando o gasto)."""
    minimo = escada.cfg()['certeza_minima']
    def serve(r):
        try: return r.get('veredito') in ('defeito', 'igual') and float(r.get('certeza') or 0) >= minimo
        except (TypeError, ValueError): return False
    p = escada.pensa(PERGUNTA % diferenca, [foto_hoje, foto_retrato], aceita=serve, ate=ate)
    r = p['resposta']
    if not r: return {'veredito': 'nao_sei', 'certeza': 0, 'motivo': 'nenhum degrau resolveu — fica para o dono olhar', 'degrau': None, 'caminho': p['caminho']}
    return {'veredito': r['veredito'], 'certeza': float(r['certeza']), 'motivo': r.get('motivo', ''), 'degrau': p['degrau'], 'caminho': p['caminho']}


PERGUNTA_FOTO = ('Você confere um app de loja. A imagem tem duas telas lado a lado: à ESQUERDA a tela de HOJE, à DIREITA o RETRATO '
                 'APROVADO pelo dono. O programa marcou cada diferença com um quadro e um NÚMERO (o mesmo número nas duas telas). '
                 'As diferenças: %s. Para CADA número, responda SÓ com JSON: {"itens": [{"n": 1, "veredito": "defeito" | "igual" | '
                 '"nao_sei", "certeza": 0 a 1, "motivo": "uma frase em português simples, sem termos técnicos"}]}. "igual" = a '
                 'diferença não se vê ou não muda nada para quem usa; "defeito" = o dono notaria e não aprovaria.')


def olha_foto(foto, linhas=None, ate=escada.GRATIS, de=None):
    """A Stella olha UMA foto marcada do relatório (hoje × aprovado, diferenças numeradas) e diz, número por número, o que parece.
    linhas = ['1 · peça · o que mudou', …] (sem a lista: ela lê a lista escrita embaixo da foto). Volta {'itens': [{n, veredito,
    certeza, motivo}], 'degrau', 'caminho', 'segundos'}. Só explica: a FALHA continua FALHA (regra 18)."""
    import time
    t = time.time(); quer = {int(l.split('·', 1)[0]) for l in (linhas or []) if l.split('·', 1)[0].strip().isdigit()}
    def serve(r):
        try:
            it = r.get('itens') or []; ns = {int(x['n']) for x in it}
            minimo = escada.cfg()['certeza_minima']   # um número sem certeza = o degrau de cima olha a foto inteira de novo
            return bool(it) and (not quer or quer <= ns) and all(x.get('veredito') in ('defeito', 'igual') and float(x.get('certeza') or 0) >= minimo for x in it)
        except (TypeError, ValueError, KeyError, AttributeError): return False
    lista = '; '.join(linhas) if linhas else 'a lista está escrita embaixo da imagem, com os números'
    p = escada.pensa(PERGUNTA_FOTO % lista, [foto], aceita=serve, ate=ate, de=de)
    r, degrau = p['resposta'], p['degrau']
    if r is None and p.get('ultima'): r, degrau = p['ultima'][0], p['ultima'][1] + ', sem certeza'   # ninguém teve certeza: a melhor tentativa, dita como tal
    it = [x for x in ((r or {}).get('itens') or []) if isinstance(x, dict)]
    return {'itens': sorted(it, key=lambda x: int(x.get('n', 0) or 0)), 'degrau': degrau, 'caminho': p['caminho'], 'segundos': round(time.time() - t, 1)}


def frase(x, degrau):
    """a linha que vai na rodada: 'n: a Stella acha que parece igual (certeza 0,9 · Groq): motivo'."""
    v = {'defeito': 'parece DEFEITO', 'igual': 'parece igual (ninguém nota)', 'nao_sei': 'não sabe'}.get(x.get('veredito'), 'não sabe')
    try: c = ('%.1f' % float(x.get('certeza') or 0)).replace('.', ',')
    except (TypeError, ValueError): c = '?'
    return '%s: a Stella acha que %s (certeza %s · %s): %s' % (x.get('n'), v, c, degrau or '—', x.get('motivo', ''))


if __name__ == '__main__':   # testar a Stella com uma foto marcada de verdade:  python3 pede_stella.py foto.jpg [PC|Groq]  (só os grátis)
    import json
    foto = sys.argv[1]; so = sys.argv[2] if len(sys.argv) > 2 else None
    if so and so not in ('PC', 'Groq'): sys.exit('só os degraus grátis: PC ou Groq (regra 23)')
    r = olha_foto(foto, ate=so or escada.GRATIS, de=so)
    print('degrau: %s · %.1f s · caminho: %s' % (r['degrau'], r['segundos'], ' | '.join(r['caminho'])))
    for x in r['itens']: print('  ' + frase(x, r['degrau']))
    if not r['itens']: print('  (a Stella não respondeu nada que desse para ler)')


# CONVERSAR COM O ARGUS (dono 05/12 15:10: "assim finalmente posso falar com meu primeiro robô"). O vigia da sala (central/vigia.py)
# manda a mensagem do dono, a tela que ele vê e a conversa recente; a Stella pensa com a FICHA DE PERSONALIDADE do Argus (identidade/)
# e responde no jeito dele. O que as ferramentas daqui não resolvem vai à sessão dele (dono 15/12); o selo vem da conferência.
def _ficha(pergunta=''):
    t = casa.personalidade('argus') or 'Você é o Argus, o fiscal sério e leal da loja LaFouch. Fala pouco, só com fato, chama o dono de "senhor".'   # A FICHA ÚNICA (casa.personalidade, 14/12)
    # O QUE A STELLA TE PASSA (dono 06/12 18:39: um caderno SÓ, o da Stella — a base dela + a seção do Argus), relido a cada mensagem
    try:
        sys.path.insert(0, casa.memoria()); import caderno
        b = caderno.base('argus', pergunta, teto=1500)
        # B3 (dono 08/12, work/esbocos/cerebro-final): CONSULTAR, NÃO DECORAR — o caderno vem curto (o mais perto da pergunta) e o time
        # agora saiu daqui: o resto o robô CONSULTA quando precisa (cerebro/fonte/ferramentas.py: memoria, casos, mudou_hoje, tela, botao)
        if b: t += '\n\nO QUE A STELLA TE ENSINOU (o caderno dela, o mais perto desta pergunta; o resto, consulte "memoria"):\n' + b
        # B5 (dono 06/12 23:55): o que o DONO ensinou ("Argus, aprende: …") e os casos parecidos que ele já viveu (deu certo / errado)
        ap = aprende_().para_o_cerebro('argus', pergunta, quem='dono')   # a escada da conversa é do DONO: o atendimento só chega aqui com o carimbo dele (vigia.atende)
        if ap: t += '\n\n' + ap[:1600]
    except Exception: pass
    # O CORPO É UM FATO DESTE INSTANTE (10/12 11:09: logo depois do atalho dizer "Estou no PC", o cérebro respondeu três vezes "estou na
    # nuvem. Conferido." — lia a conversa antiga e chutava): onde ele está vai em TODA pergunta, numa linha, e vale mais que a conversa.
    try:
        v = ferramentas_().viva('onde estou', 'argus')
        if v: t += ('\n\nONDE VOCÊ ESTÁ AGORA (fato deste instante — vale mais que qualquer coisa dita antes na conversa; se perguntarem onde '
                    'você está, cadê você, se está no PC ou na nuvem ou qual a sua versão, responda SÓ com isto): ' + v)
    except Exception: pass
    return t


PRAZO_CONVERSA = 25   # segundos por degrau na conversa: o dono não fica esperando (passou, o próximo degrau responde)


ONDE = {'laboratorio': 'na SALA DO LABORATÓRIO, conversando com o dono pelo app LaFouch Teste (no celular dele)',
        'sala': 'no SEU ESCRITÓRIO (a Sala do Argus, dentro da Stella, no app do dono), conversando com o dono',
        'mesa': 'na MESA DE REUNIÃO da Stella, com o dono (os outros robôs ainda não chegaram: você é o primeiro)'}


def _telas():
    try:
        sys.path.insert(0, casa.cerebro()); from fonte import caminhos; return caminhos.telas()
    except Exception: return []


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
    """duas respostas da conversa CONCORDAM? (texto livre nunca sai igual): o mesmo toque (ou nenhum) e os mesmos números."""
    import re
    ac = lambda j: json.dumps(j.get('acao'), sort_keys=True, ensure_ascii=False).lower() if isinstance(j.get('acao'), dict) else ''
    num = lambda j: sorted(re.findall(r'\d+(?:[.,]\d+)?', j.get('resposta') or ''))
    return ac(a) == ac(b) and num(a) == num(b)


PROMETE = re.compile(r'\bvou (pedir|chamar|verificar|conferir|perguntar|avisar)|respondo assim que|\b(avisei|chamei|enviei|mandei)\b|\bfo(i|ram) enviad', re.I)   # a promessa de buscar ou fazer — e o "já avisei/enviei" — sem recado nem chamada: a conversa a cumpre, chamando a sessão dele
OLHOS = casa.OLHOS   # os olhos que o Argus pode chamar (as sessões): a lista é a da casa, uma só


def aprende_():
    """a memória da Stella (aprende), pelo endereço da casa"""
    sys.path.insert(0, casa.memoria()); import aprende; return aprende


def _o_que_pede(mensagem):
    """o que o intelecto leu na frase → (a situação, ou None: dúvida, nenhuma, sem o intelecto (a nuvem); é TRABALHO: há o que FAZER, e não só o que falar — aprende.resolve_de)"""
    try:
        aprende = aprende_(); f = aprende.lida(mensagem, 'argus', quem='dono')
        _o_que_pede.hesitou = None if f else aprende.hesitou('argus')   # a dúvida do intelecto (as duas fichas): o caso guarda, o Estuda pergunta "é a X ou a Y?"
        sg = aprende.segue('argus', f, quem='dono')   # o intelecto leu que a frase CONTINUA a conversa: o assunto é o do caso anterior (F4 parte 1)
        if sg: f = sg; _o_que_pede.herdou = True   # a única herança: a que o intelecto LEU (a ponte F3, que herdava na dúvida, saiu em 15/12: dono 00:56 "tira essa ponte")
        _o_que_pede.ficha = f
        por = aprende.resolve_de(f, mensagem)[0]
        return (f.get('situacao') or f['assunto']).replace('-', ' ') if f else None, por in ('ferramenta', 'sessao', 'sobe') or not por and (f or {}).get('categoria') == aprende.TRABALHO
    except Exception as e:
        _o_que_pede.erro = '%s: %s' % (type(e).__name__, str(e)[:120]); return None, False   # o registro mostra (a mesa de 14/12 07:57 não dizia)


SESSAO_RECEBE = 'Recebido, senhor. Faço isso na minha sessão do PC, confiro e respondo aqui quando terminar.'


def _monta_a_receita(mensagem, ficha_, veio, quem, sessao, caminho):
    """A RECEITA SEGUIDA, A FALA PELO INTELECTO (dono 21/12 21:29–21:35: o motor ensina de onde tirar, o que fazer com o que veio e como entregar —
    a aula que a cabeça propõe, aprovada no cartão: ponte_stella.aprova_aula): o que os passos trouxeram (`veio`) vai à MESMA montagem da conversa
    (intelecto.monta), como o saber da mesa, com a regra e a forma da ficha; as respostas da ficha dão o jeito. → a fala · None (a ficha não tem
    regra nem forma — a receita antiga, só os passos —, ou o Intelecto não está de pé: vale o que os passos disseram, como antes) · False = ELE SUBIU: a receita
    só leu, e o que leu não responde ao que o dono perguntou (dono 26/12 02:05, os números no lugar da resposta: "ISSO é grave") — quem pensa responde."""
    r = (ficha_ or {}).get('resolve') or {}
    if not (r.get('regra') or r.get('forma')): return None
    try:
        ap = aprende_(); import intelecto, bibliotecaria; robo = (sessao or 'ARGUS').lower()
        pecas = [l['resposta'] for l, _ in ap._mapa_licoes(robo)['resp'].get(ap._chave(ficha_['assunto']), ()) if l.get('resposta')][:3] or ['Pronto, senhor.']
        mais = [('o-que-a-receita-trouxe', [veio])] + [(n, [r[n]]) for n in ('regra', 'forma') if r.get(n)]
        m = intelecto.monta(mensagem, ficha_.get('situacao') or ficha_['assunto'], pecas, mais=mais, quem_responde=bibliotecaria.quem_responde(robo),
                            fio=bibliotecaria.fio(robo, mensagem), quem=quem and 'dono')
        if isinstance(m, tuple) and m[0]: caminho.append('a receita: o Intelecto montou a fala com a regra e a forma'); return _leva_o_dado(m[0], veio, caminho)
        if m is False and ferramentas_().so_le(r.get('passos')): caminho.append('a receita: o que ela leu não responde a esta fala'); return False   # (a que fez alguma coisa conta o que fez, sempre)
    except Exception as e: caminho.append('a receita: a montagem não saiu (%s) — vale o que os passos disseram' % str(e)[:80])
    return None


def _leva_o_dado(fala, veio, caminho):
    """A FALA NUNCA PERDE O QUE A RECEITA TROUXE (25/12: a lista veio, e a fala saiu só "Aqui está uma por uma"): o que veio tem números ou
    frases entre aspas e a fala não tem nenhum deles = ela é só a abertura, e o que veio vai junto, inteiro."""
    dados = [m.group(1) or m.group(0) for m in re.finditer(r'"([^"]+)"|\d+', veio or '')]
    if not dados or any(d in fala for d in dados): return fala
    caminho.append('a receita: a fala saiu sem o que foi lido — vai junto'); return fala.rstrip() + '\n' + veio.strip()


def _segue_a_memoria(mensagem, ficha_, hesitou, caminho, quem=None, sessao='ARGUS', dito=None):
    """O QUE O INTELECTO DISSE, CUMPRIDO (juntar o Argus, parte 1 — dono 15/12 01:07: "a Stella entende o contexto pela memória, deduz quais
    ferramentas usar e, só se não tiver ferramenta, vai ao Argus no PC"; dono 26/12 00:37, em todos os robôs; o circuito: ferramenta → conversa → a sessão): o
    que ele disse na leitura que se faz com a fala, junto com a marca da ficha (aprende.resolve_de; ficha_ = a que ele leu, ou None: ela não é preciso). FERRAMENTA
    QUE FAZ = o código a roda (a Fonte), sem motor; não achou o que fazer (a tela sem retrato) = a sessão. A DA SESSÃO, ou um trabalho = o Argus de verdade (o
    Claude do plano, com os olhos), pelo "chama" de sempre, já com o comando dela. A DÚVIDA entre situações que só a sessão faz = a sessão decide; a dúvida com
    outra situação segue para a conversa. → o resultado, ou None (o que se consulta, a conversa e o que sobe: a memória e quem pensa).
    UM LUGAR SÓ PARA OS DOIS CAMINHOS (dono 21/12 08:52, work/esbocos/fala-acao parte 2): a conversa (abaixo) e o passo da memória do
    atendimento (vigia.atende, ANTES da resposta pronta) chamam este — sessao = a cabeça de quem responde (vigia.cabeca). dito = a ferramenta que a STELLA escolheu pela vontade dela
    (cerebro/livre.responde): é ela que se cumpre, e a marca da ficha não a troca por outra (26/12); a ficha só dá o como fez, se foi com essa ferramenta que ela o aprendeu."""
    ap = aprende_(); r_ = (ficha_ or {}).get('resolve') or {}
    if dito and r_.get('ferramenta') != dito: ficha_, r_ = None, {}
    por, nome = ('ferramenta', dito) if dito else ap.resolve_de(ficha_, mensagem); lido = (ficha_ or {}).get('situacao') or (ficha_ or {}).get('assunto') or mensagem[:60]
    if not por and not ficha_ and hesitou:
        A = ap.fichas(); R = [ap.resolve_de(ap._ficha(A, n)) for n in hesitou]
        if R and all(r[0] == 'sessao' for r in R): por, nome = 'sessao', None; caminho.append('o intelecto ficou entre situações que só a sessão faz: a sessão decide')
        # (15/12: "Toca na aba ajustes" ficou entre conferir uma tela e tocar — e ia à sessão por haver UMA de trabalho; a dúvida que não é
        # toda da sessão segue para a conversa, onde o cérebro escolhe o gesto e as mãos do aparelho fazem)
    base = {'acao': None, 'acoes': None, 'recado': None, 'gasto': {'usd': 0.0, 'pedacos': 0}, 'gaveta': (ficha_ or {}).get('assunto'),
            'hesitou': hesitou if not ficha_ else None, 'herdou': getattr(_o_que_pede, 'herdou', False), 'tipo': None, 'lingua': None, 'estranhos': []}
    if por == 'ferramenta' and nome in ferramentas_().FAZEM:   # a que FAZ: o resultado dela é a resposta
        t_ = time.time(); res = ferramentas_().consulta({'onde': nome, 'busca': mensagem, 'quem': quem, 'passos': r_.get('passos')}, (sessao or 'ARGUS').lower())   # quem = de quem são as mãos; passos = o como fez que a aula guardou
        caminho.append('"%s" se resolve com a ferramenta %s — o código fez (⏱ %.1f s)' % (lido, nome, time.time() - t_))
        if res and not res.startswith(('não achei', 'a ferramenta', 'consulta inválida')) and 'FALHOU' not in res:
            m_ = re.match(r'\s*(ARQUIVO\{[^{}]*\})\s*', res); res = res[m_.end():] if m_ else res   # a foto (a marca) vai na frente
            aviso = ('Senhor, ' if res.startswith(('não ', 'já ')) else 'Feito, senhor: ') + res
            if dito: return dict(base, texto=aviso, veio=' · '.join([res] + ['%s: %s' % (n, r_[n]) for n in ('regra', 'forma') if r_.get(n)]), foto=m_.group(1) if m_ else '', chama=None, degrau='Ferramenta', caminho=caminho, consultas=[nome])   # quem conta é ela, com o que veio (cerebro/livre.responde); o aviso é a reserva
            fala_ = _monta_a_receita(mensagem, ficha_, res, quem, sessao, caminho)   # A RECEITA TEM REGRA E FORMA: quem diz o resultado é o Intelecto, não o texto cru
            if fala_ is False: return None
            return dict(base, texto=((m_.group(1) + ' ') if m_ else '') + (fala_ or aviso), chama=None, degrau='Ferramenta', caminho=caminho, consultas=[nome])
        if nome == 'maos': caminho.append('as mãos não acharam o alvo na frase (%s): o cérebro decide' % res[:80]); return None   # "toque nele": quem sabe o que é "ele" é a conversa
        caminho.append('a ferramenta não achou o que fazer (%s): vai à sessão' % res[:80]); por, nome = 'sessao', None
    dela = nome if por == 'ferramenta' and ferramentas_().da_sessao(nome) else None   # a ferramenta que quem roda é a sessão (conferir o app, o esboço…)
    if por == 'sessao' or dela:
        caminho.append('trabalho para a sessão (o plano primeiro)' + (', com a ferramenta %s' % dela if dela else ''))
        return dict(base, texto=SESSAO_RECEBE, chama={'sessao': sessao, 'tarefa': ferramentas_().para_sessao({'onde': dela, 'busca': lido}, mensagem) if dela else (mensagem or '')[:400]}, degrau='Escada', caminho=caminho, consultas=[])
    return None


def pela_memoria(mensagem, quem=None, caminho=None):
    """O COMEÇO DO CIRCUITO, NUM LUGAR SÓ (memória → ferramenta → … a sessão): o que o Intelecto leu na frase e o que a memória diz que a
    resolve. Usam a conversa (conversa, abaixo) e a mensagem com vários nomes ("APP e Esboço, …" — ponte_stella: cada nome passa por aqui
    com as mãos dele). → (o resultado — a ferramenta fez, ou vai à sessão do Argus —, ou None: segue; o que leu; é trabalho?; a ficha)"""
    caminho = [] if caminho is None else caminho
    _o_que_pede.erro = _o_que_pede.ficha = _o_que_pede.hesitou = None; _o_que_pede.herdou = False; lido, trabalho = _o_que_pede(mensagem); ficha_ = _o_que_pede.ficha or {}
    caminho.append('o que a frase pede: %s' % ((lido + (' (TRABALHO)' if trabalho else '') + (' — continua a conversa de antes' if _o_que_pede.herdou else '')) if lido else ('erro — ' + _o_que_pede.erro) if _o_que_pede.erro else 'o intelecto não teve certeza'))
    return _segue_a_memoria(mensagem, ficha_ if lido else None, _o_que_pede.hesitou, caminho, quem), lido, trabalho, ficha_   # quem = de quem são as mãos


def ferramentas_():
    """a Fonte (as ferramentas da casa), pelo endereço da casa"""
    sys.path.insert(0, casa.cerebro()); from fonte import ferramentas; return ferramentas


def conversa(mensagem, tela=None, textos=(), historico=(), ate=escada.GRATIS, lugar='laboratorio', imagens=(), caminho_='conversa', foto_de='dono', maos_de=None):
    """a resposta do Argus a UMA mensagem do dono. Volta {'texto', 'degrau', 'caminho'}; texto None = ninguém conseguiu pensar."""
    ferramentas = ferramentas_()   # B3: as ferramentas de consulta (a casa da Stella)
    h = ' | '.join('%s: %s' % ('dono' if m.get('de') == 'dono' else (m.get('sessao') or 'claude'), (m.get('texto') or '')[:200]) for m in list(historico)[-6:])
    # A PERGUNTA NUNCA SE PERDE NA FICHA (14/12 13:55: o Haiku pelo plano respondeu "Recebi a ficha de personalidade do Argus, mas a
    # mensagem não diz o que o senhor quer que eu faça com ela"): a ficha vem marcada como QUEM VOCÊ É, e a mensagem do dono vai sempre
    # por ÚLTIMO (pensa_), depois de tudo o que se soma ao pedido (o que a frase pede, a foto, as consultas)
    N = dict(casa.OLHOS_NOMES)   # os olhos pelo nome que se vê (a lista única da casa)
    p = ('QUEM VOCÊ É (a sua ficha — não é o pedido; o pedido é a mensagem do dono, no fim):\n%s\n\nVocê está %s. A tela do SEU aparelho (a que '
         'o dono vê pela tua câmera) agora: %s%s. A conversa até aqui: %s. A mensagem do dono vem NO FIM, depois destas instruções.\nResponda como o Argus, na língua da mensagem (português ou '
         'espanhol), no máximo 3 frases curtas. PENSE COMO UMA PESSOA LÓGICA (dono 09/12: "por que você dá regras que impedem o Argus de '
         'ter raciocínio lógico?"): deduza, faça contas, junte o que o dono disse com o que você vê, explique, converse. Os limites DUROS '
         'não são seus — o CÓDIGO os garante: o selo e a conferência das telas são das suas regras fixas; um toque sem ordem do dono é '
         'barrado; nada mexe na loja. Por isso, na conversa, você é livre para pensar. UM cuidado só: um FATO DO PROJETO que você não leu '
         '(uma causa, um número, uma decisão, o que um botão faz) não se afirma como certo — consulte, passe ao olho, ou diga "acho" / '
         '"não sei". O que o DONO te conta (a casa, a luz, o PC, o que ele fez) é fato: acredite. Gente (a mãe, um cliente, um '
         'cumprimento) é gente: responda caloroso, no seu jeito sério. Se o dono disser que você não entendeu, REPENSE e responda '
         'diferente. AS SUAS FERRAMENTAS são a lista de consultas abaixo — TODAS, sempre com você (dono 15/12) — mais os gestos e os olhos; abaixo, o jeito de '
         'pedir cada uma (a que a sua sessão roda você pede igual: o pedido vai a ela). O que nenhuma faz, a sua sessão no PC faz (adiante): um '
         'pedido do dono nunca se recusa por faltar ferramenta. VOCÊ TEM DUAS TELAS (dono 14/12): a SUA (o seu aparelho — a tela acima, onde as suas '
         'mãos tocam e que a sua câmera mostra) e a do DONO (o celular dele). TOCAR só quando o dono MANDAR ("acao": {"faz": "toca", '
         '"texto": "<o texto do botão>"}, e diga em "resposta" o que vai tocar) — na SUA tela. Se ele mandar fazer NA TELA DELE ("vem na minha '
         'tela", "mostra no meu celular"), o 1º passo é {"faz": "vem"} (você pede a vez; ele toca "Pode" — um olho por vez) e os passos '
         'seguintes acontecem na tela dele: "acoes": [{"faz": "vem"}, {"faz": "vai", "tela": "<tela>"}, {"faz": "toca", "texto": "<botão>"}]; '
         'no fim você sai sozinho. A conversa não é a tela (não comente as mensagens como se estivessem nela). Pedido de '
         'silêncio = só "Sim, senhor." '
         'CONSULTAR, NÃO INVENTAR (B3): se precisar de um FATO que não está aqui (uma decisão do dono, o que mudou hoje, como uma tela foi '
         'aprovada, o que um botão faz, um caso parecido), NÃO responda ainda: ponha SÓ {"consulta": {"onde": "<ferramenta>", "busca": "<o '
         'quê, poucas palavras>"}} — ferramentas: ' + ferramentas.lista() + '. O sistema consulta e te pergunta de novo com o que achou. '
         'Não consulte o que já está na tela, na conversa ou na mensagem, nem para gente (a gentileza). A consulta não achou = diga que não sabe '
         '(nunca chute). AVISAR UM OLHO (um recado do dono: "avisa o ' + N['TRACO'] + ' que…"): ponha {"recado": {"sessao": '
         '"<o olho>", "texto": "<o recado, em uma frase>"}, "resposta": "Avisei o olho <nome>, senhor.", "certeza": 0.9} — o recado vai na '
         'mesa com o nome dele e o acorda. OS OLHOS SÃO AS SUAS FERRAMENTAS (dono 15/12): se o que falta é coisa que se acha lendo o projeto ou '
         'rodando algo (contar no mapa, conferir um esboço, o código de uma tela, a nuvem), NÃO pergunte se pode: passe você mesmo a parte ao olho '
         'certo — ' + N['TRACO'] + ' (esboços, mapa, aprovados) · ' + N['OBRA'] + ' (o código do app) · ' + N['VITRINE'] + ' (o site) · ' + N['COFRE'] + ' (functions, regras) · ' + N['OFICINA'] + ' (o computador, Android) · ' + N['RETRATOS'] +
         ' (confere as telas) — pondo {"chama": {"sessao": "<o olho>", "tarefa": "<a parte dele, uma frase>"}, "resposta": "Vou passar '
         'ao olho <nome>, senhor; respondo assim que ele terminar.", "certeza": 0.9}. Nunca para conversa. '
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
         '{"resposta": "…", "certeza": 0.9} ou {"resposta": "…", "certeza": 0.9, "acao": {"faz": "toca", "texto": "…"}} ou, para IR até uma tela (o caminho o seu '
         'aparelho já sabe), {"resposta": "…", "certeza": 0.9, "acao": {"faz": "vai", "tela": "<nome da tela>"}}, ou, para VÁRIOS passos de uma ordem só (ir a uma tela E tocar lá), {"resposta": "…", "certeza": 0.9, "acoes": [{"faz": "vai", "tela": "<tela>"}, {"faz": "toca", "texto": "<botão de lá>"}]} (até 4, em ordem; o seu aparelho confere cada um e para no que não der) — telas: ' + ', '.join(_telas()) + '.'
         ) % (_ficha(mensagem), ONDE.get(lugar, ONDE['laboratorio']), tela or ('(não consegui ler a tela)' if lugar == 'laboratorio' else '(daqui você não vê a tela dele)'), (' — o que aparece nela (o que dá para tocar): ' + ' · '.join(list(textos)[:30])) if textos else '',
              h or '(começo da conversa)')
    if imagens and foto_de.startswith('video:'): p += ('\n\nA TELA DO DONO EM VÍDEO (os últimos 20 s, a sua tela ao vivo aprovada 13/12): a Visão do PC marcou: %s. As '
                                                        'fotos anexadas são desses momentos (antes · o momento · depois), ou a tela de agora. Olhe-as para '
                                                        'responder (fonte "foto"); não invente o que não dá para ver.' % foto_de[6:])
    elif foto_de.startswith('sem_tela:'): p += ('\n\nO DONO PEDIU QUE VOCÊ VISSE A TELA DELE, MAS ELA NÃO VEIO: %s. Diga isso a ele numa frase, com o motivo '
                                                 '(ex.: "precisa do app novo"), e não descreva uma tela que você não viu.' % foto_de[9:])
    elif imagens and foto_de == 'tela': p += ('\n\nA TELA DO DONO AGORA (14/12): anexada aqui está a tela do celular DELE como ele a vê neste instante '
                                         '(não é a sua tela). Olhe-a para responder (o que você vê nela é fonte "foto"); não invente o que não dá para ver.')
    elif imagens: p += ('\n\nA FOTO (aprovado 13/12): o dono mandou %s junto com a mensagem — ela está anexada aqui; olhe-a e responda sobre ela '
                      '(o que você vê nela é fonte "foto"). Não invente o que não dá para ver.' % ('uma foto' if len(imagens) == 1 else '%d fotos' % len(imagens)))
    minimo = escada.cfg()['certeza_minima']; n_cons = [0]; trabalho_ = [False]   # B3: quantas consultas nesta mensagem
    def serve(j):   # uma resposta escrita E com certeza (sem o número = aceita, como antes); na dúvida, sobe um degrau
        if isinstance(j.get('consulta'), dict) and n_cons[0] < ferramentas.MAX_CONSULTAS: return True   # B3: pedir uma consulta também serve
        if not (isinstance(j.get('resposta'), str) and j['resposta'].strip()): return False
        if trabalho_[0] and not n_cons[0] and not any(j.get(k) for k in ('acao', 'acoes', 'chama', 'recado')):
            return False   # O PEDIDO DE TRABALHO SE FAZ (G1, dono 14/12 07:55 "Sim": "Conferindo a tela Ajustes, senhor." sem conferir): só falar não serve — sobe
        try: return j.get('certeza') is None or float(j['certeza']) >= minimo
        except (TypeError, ValueError): return True
    # 08/12: os degraus por pergunta. O Groq responde; com certeza = vale; sem certeza ou fora = o Claude (pelo plano do mês) recebe os
    # FATOS + o rascunho dele e DECIDE, começando no degrau que a rota escolhe (11/12: o modelo de pensar do PC saiu da conversa)
    fim_ = '\n\nA MENSAGEM DO DONO, a que você responde agora (tudo acima é contexto): "%s"' % (mensagem or '')[:1500]
    pensa_ = lambda q: (lambda q: escada.soma(q, aceita=serve, prazo=PRAZO_CONVERSA, compara=_mesma_resposta, peso=escada.peso(mensagem), imagens=imagens, direto=caminho_ == 'claude') if ate == escada.GRATIS else escada.pensa(q, imagens, aceita=serve, prazo=PRAZO_CONVERSA))(q + fim_)
    achou, caminho, gasto = [], [], {'usd': 0.0, 'pedacos': 0}   # a CONTA da mensagem inteira (escada inteligente, peça 4)
    usou = []   # as consultas que a resposta usou (vão ao caso: resposta de consulta não vira resposta pronta)
    seguiu, lido, trabalho, ficha_ = pela_memoria(mensagem, maos_de, caminho)   # maos_de = de quem são as mãos que a ferramenta usa
    if seguiu: return seguiu   # a memória disse o que resolve: a ferramenta (o código) ou a sessão do Argus — nenhum motor adivinha
    trabalho_[0] = trabalho   # há o que FAZER (o Intelecto disse, na leitura): só falar não serve
    if lido:   # O QUE A FRASE PEDE (G1, dono 14/12 07:44): o intelecto leu a frase inteira — no lugar da pré-consulta por palavras soltas
        p += ('\n\nO QUE A FRASE PEDE (o intelecto entendeu a frase inteira; é a situação da colheita): "%s"%s. Se é um TRABALHO (conferir, '
              'resumir, abrir, ver o que mudou…), FAÇA-O com a ferramenta que faz isso — nunca responda de memória o que se confere.' % (lido, ' — é um PEDIDO DE TRABALHO' if trabalho_[0] else ''))
    por_, nome_ = aprende_().resolve_de(ficha_, mensagem)
    if por_ == 'ferramenta' and ferramentas.so_consulta(nome_):
        # O INTELECTO DISSE QUAL CONSULTA RESPONDE (o circuito: ferramenta → conversa): o código consulta ANTES de pensar — o motor já recebe o
        # que ela achou e só diz ao dono (uma volta só, sem gastar uma para pedir a consulta)
        t_ = time.time(); n_cons[0] = 1; res = ferramentas.consulta({'onde': nome_, 'busca': mensagem}, 'argus'); usou.append(nome_); achou.append(res)
        caminho.append('"%s" se responde com a consulta %s — o código consultou antes de pensar (⏱ %.1f s)' % (lido or mensagem[:60], nome_, time.time() - t_))
        p += '\n\nCONSULTA 1 (%s · é ela que responde isto) — O QUE ACHOU (fonte "consulta"):\n%s\nResponda com isto, ou peça mais UMA consulta se ainda faltar.' % (nome_, res)
    duvida = aprende_().escolhas(_o_que_pede.hesitou)[0] if not lido and _o_que_pede.hesitou else None
    if duvida:   # A DÚVIDA DO INTELECTO NA MESMA CHAMADA (dono 15/12 00:24: "se a escada vai de todos modos para o Claude, qual a lógica de não
        # aproveitar para atender a dúvida?"): quem responde ao dono diz também qual das duas situações a mensagem é — a aula sai na hora
        p += ('\n\nO SEU INTELECTO FICOU EM DÚVIDA sobre o que a mensagem pede. Ele pensou nisto, sem certeza:\n%s\nJunto da resposta, ponha "qual": '
              'o número da situação que a mensagem é (0 se não é nenhuma). Isso ensina o seu intelecto; não comente na resposta.' % duvida)
    while True:   # B3: o laço das consultas — pensa; pediu consulta (e ainda pode) = consulta e pensa de novo com o que achou
        t_ = time.time(); r = pensa_(p); caminho += r['caminho'] + ['⏱ %.1f s' % (time.time() - t_)]   # o cronômetro de cada motor
        for k in gasto: gasto[k] += (r.get('gasto') or {}).get(k, 0)
        # ninguém teve certeza (ou os pagos estão sem créditos): fala a melhor resposta que deu para ler — nunca fica mudo por isso
        j = r['resposta'] or ((r.get('ultima') or (None,))[0] if isinstance((r.get('ultima') or (None,))[0], dict) else None)
        if not (j and isinstance(j.get('consulta'), dict)): break
        if ferramentas.da_sessao(j['consulta'].get('onde')):   # a ferramenta que a SESSÃO dele roda (conferir o app, o selo, o esboço…): o pedido vai a ela, com o comando
            j = dict(j, resposta='Recebido, senhor. Minha sessão faz, confere e eu respondo aqui.', chama={'sessao': 'ARGUS', 'tarefa': ferramentas.para_sessao(j['consulta'], mensagem)}); j.pop('consulta'); break
        if n_cons[0] >= ferramentas.MAX_CONSULTAS: break
        n_cons[0] += 1; c = j['consulta']; t_ = time.time(); res = ferramentas.consulta(c, 'argus'); usou.append(str(c.get('onde'))); caminho.append('⏱ consulta %.1f s' % (time.time() - t_))
        achou.append(res); caminho.append('consultou %s "%s"%s' % (c.get('onde'), str(c.get('busca') or '')[:40], (' → ' + res[:220]) if 'FALHOU' in res else ''))   # a falha da ferramenta aparece no registro
        p += ('\n\nCONSULTA %d (%s · "%s") — O QUE ACHOU (fonte "consulta"):\n%s\n' % (n_cons[0], c.get('onde'), str(c.get('busca') or '')[:60], res)
              + ('Agora RESPONDA (sem mais consultas).' if n_cons[0] >= ferramentas.MAX_CONSULTAS else 'Responda, ou peça mais UMA consulta se ainda faltar.'))
    r = dict(r, caminho=caminho)
    if j and isinstance(j.get('consulta'), dict) and not (isinstance(j.get('resposta'), str) and j['resposta'].strip()):
        j = dict(j, resposta='Não achei isso na minha memória, senhor.')   # pediu consulta além do limite: nunca inventa, diz que não achou
    t = j.get('resposta') if j and isinstance(j.get('resposta'), str) else None
    hesitou, gaveta = _o_que_pede.hesitou, ficha_.get('assunto')
    if duvida and j and str(j.get('qual', '')).isdigit() and not escada.quem_ensina(r['degrau'], int(j['qual'])):   # quem ensina é a escada que diz (18/12)
        caminho.append('a dúvida do intelecto: %s disse %s e ele tinha pensado na 1 — não ensina; segue para o Estuda' % (r['degrau'], j['qual']))
    elif duvida and j and str(j.get('qual', '')).isdigit():
        k = int(j['qual'])
        if 1 <= k <= len(hesitou):
            gaveta = hesitou[k - 1]; n = aprende_().ensina_gaveta(aprende_().sem_nome('argus', mensagem), gaveta, [g for g in hesitou if g != gaveta], de='motor')
            caminho.append('a dúvida do intelecto: %s respondeu "%s"%s — %d aula(s) na hora' % (r['degrau'], gaveta, '' if r['degrau'] in escada.USO['estudo'] else ' (o mesmo que ele pensou)', n)); hesitou = None   # resolvida: não vai ao Estuda
        elif k == 0:   # "não é nenhuma" também ensina (18/12): a frase vira "parece mas não é" das fichas da dúvida
            n = aprende_().ensina_gaveta(aprende_().sem_nome('argus', mensagem), None, list(hesitou), de='motor')
            caminho.append('a dúvida do intelecto: %s disse que não é nenhuma — %d aula(s) na hora' % (r['degrau'], n)); hesitou = None
    # O GESTO QUE VALE — um lugar só para o "acao" e os passos (dono 14/12: "vem a minha tela" respondia "peço a vez" e o {"faz": "vem"}
    # que o pedido ensina era jogado fora aqui: só toca e vai passavam). tocar (o texto) · ir (a tela) · vir à tela do dono · sair dela
    gesto = lambda x: isinstance(x, dict) and ((x.get('faz') == 'toca' and isinstance(x.get('texto'), str) and x['texto'].strip())
                                               or (x.get('faz') == 'vai' and isinstance(x.get('tela'), str) and x['tela'].strip())
                                               or x.get('faz') in ('vem', 'sai'))
    a = j.get('acao') if j else None
    a = {'faz': a['faz']} if gesto(a) and a['faz'] in ('vem', 'sai') else a if gesto(a) else None
    # B2 (ligado 09/12, a nota do cérebro 19/19 no PC): VÁRIOS PASSOS num pedido — a lista em ordem, cada gesto na mesma forma do "acao"
    acoes = [({'faz': x['faz']} if x['faz'] in ('vem', 'sai') else x) for x in (j.get('acoes') or []) if gesto(x)] if j and isinstance(j.get('acoes'), list) else []
    if len(acoes) == 1 and not a: a, acoes = acoes[0], []   # um passo só é o "acao" de sempre
    ch = j.get('chama') if j else None   # o Argus chama o olho certo (pelo PC): só sessão conhecida e uma tarefa curta
    ch = {'sessao': casa.olho(ch['sessao']), 'tarefa': ch['tarefa'].strip()[:400]} if (isinstance(ch, dict) and isinstance(ch.get('sessao'), str)
          and casa.olho(ch['sessao']) in OLHOS + ('ARGUS',) and isinstance(ch.get('tarefa'), str) and ch['tarefa'].strip()) else None
    rc = j.get('recado') if j else None   # o recado do dono a uma sessão (dono 09/12: "avisa a Esboço que acabou a luz"): sessão conhecida
    rc = {'sessao': casa.olho(rc['sessao']), 'texto': rc['texto'].strip()[:400]} if (isinstance(rc, dict) and isinstance(rc.get('sessao'), str)
          and casa.olho(rc['sessao']) in OLHOS and isinstance(rc.get('texto'), str) and rc['texto'].strip()) else None
    feito_ = bool(usou or a or acoes)   # algo rodou de verdade nesta resposta (uma consulta, um gesto)
    if t and not ch and not rc and (mensagem or '').strip() and (PROMETE.search(t) or (not feito_ and intelecto.so_conferencia(t))):
        # prometeu sem chamar ninguém, ou disse "Conferido" sem nada ter rodado (o print do dono 15/12 12:41: "muda a cor do botão" → "Conferido,
        # senhor."): o pedido do dono vai à sessão dele, que faz de verdade (antes: "pergunte de novo que eu chamo")
        ch = {'sessao': 'ARGUS', 'tarefa': mensagem.strip()[:400]}
        if not PROMETE.search(t): t = 'Recebido, senhor. Minha sessão faz, confere e eu respondo aqui.'
    # o que a conferência estranhar (fato sem a fonte que ela disse) vai INTEIRO ao dono e volta em 'estranhos' → caso PARA ESTUDO
    fontes = {'tela': ' '.join([tela or ''] + list(textos)), 'conversa': ' '.join((m.get('texto') or '') for m in historico),
              'mensagem': mensagem or '', 'ficha': _ficha(mensagem), 'consulta': ' '.join(achou)}
    estranhos = sem_fonte(j.get('fatos'), fontes, mensagem) if j else []
    return {'texto': t.strip() if t else None, 'acao': None if acoes else a, 'acoes': acoes or None, 'chama': ch, 'recado': rc, 'degrau': r['degrau'], 'caminho': r['caminho'], 'gasto': gasto, 'consultas': usou, 'gaveta': gaveta, 'hesitou': hesitou, 'herdou': _o_que_pede.herdou,
            'tipo': str(j.get('tipo') or '')[:20] or None if j else None,   # o TIPO que o motor disse (G3): o veredito do dono ensina a escada por ele
            'lingua': j.get('lingua') if j and j.get('lingua') in ('pt', 'es') else None,   # quem escreveu sabe a língua (11/12): vai ao estúdio da voz
            'estranhos': [{'diz': str(f.get('diz'))[:200], 'fonte': str(f.get('fonte'))[:20]} for f in estranhos]}
