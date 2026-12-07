import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · o Argus PEDE À STELLA (dono 05/12 14:33: "um cérebro só"). O cérebro é dela (work/stella/cerebro/escada.py); aqui mora só
# o que é do Argus: o OFÍCIO dele (conferir telas do app) e o que conta como resposta certa. O programa mede tudo (regra 18); a
# Stella só OLHA o que o programa já achou suspeito e diz, em palavras, o que parece ser. Nunca dá nem tira o selo.
import os
sys.path.insert(0, casa.cerebro()); import escada, caderno   # o cérebro e o caderno da Stella (um só para os seis)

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
    licao = caderno.texto_exemplos('argus', linhas or [])   # C2: o que o dono já julgou em casos parecidos vem antes (ela aprende)
    p = escada.pensa(licao + PERGUNTA_FOTO % lista, [foto], aceita=serve, ate=ate, de=de)
    r, degrau = p['resposta'], p['degrau']
    if r is None and p.get('ultima'): r, degrau = p['ultima'][0], p['ultima'][1] + ', sem certeza'   # ninguém teve certeza: a melhor tentativa, dita como tal
    it = [x for x in ((r or {}).get('itens') or []) if isinstance(x, dict)]
    return {'itens': sorted(it, key=lambda x: int(x.get('n', 0) or 0)), 'degrau': degrau, 'caminho': p['caminho'], 'segundos': round(time.time() - t, 1),
            'licoes': licao.count(' → o dono disse ')}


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
# e responde no jeito dele. Só os degraus grátis. Não muda nada no app nem dá selo: ele só olha e conta (a ficha manda).
def _ficha(pergunta=''):
    try: t = open(casa.robo('argus', 'identidade', 'PERSONALIDADE-ARGUS.md'), encoding='utf-8').read().split('## Exemplos de fala')[0].split('## Voz')[0][:3500]   # os exemplos são do JEITO de falar: o modelo pequeno os repetia como fato (06/12 20:36)
    except OSError: t = 'Você é o Argus, o fiscal sério e leal da loja LaFouch. Fala pouco, só com fato, chama o dono de "senhor".'
    # O QUE A STELLA TE PASSA (dono 06/12 18:39: um caderno SÓ, o da Stella — a base dela + a seção do Argus), relido a cada mensagem
    try:
        sys.path.insert(0, casa.cerebro()); import caderno
        b = caderno.base('argus', pergunta)
        if b: t += '\n\nO QUE A STELLA TE ENSINOU (o caderno dela):\n' + b[:5200]
        # R1 da RECEPÇÃO (dono 22:34): o que o time está fazendo AGORA, do próprio projeto (docs/STATUS.md) — para responder o simples
        # ("o que a APP está fazendo?", "a v659 saiu?") sem inventar e sem acordar ninguém
        import consulta; st = consulta.status()
        if st: t += '\n\nO TIME AGORA (docs/STATUS.md — use para perguntas sobre quem faz o quê; sem a resposta aqui, diga "Não sei, senhor — chamo a <SESSÃO>?"):\n' + st[:1800]
        # B5 (dono 06/12 23:55): o que o DONO ensinou ("Argus, aprende: …") e os casos parecidos que ele já viveu (deu certo / errado)
        import aprende; ap = aprende.para_o_cerebro('argus', pergunta)
        if ap: t += '\n\n' + ap[:1600]
    except Exception: pass
    return t


PRAZO_CONVERSA = 25   # segundos por degrau na conversa: o dono não fica esperando (passou, o próximo degrau responde)


ONDE = {'laboratorio': 'na SALA DO LABORATÓRIO, conversando com o dono pelo app LaFouch Teste (no celular dele)',
        'sala': 'no SEU ESCRITÓRIO (a Sala do Argus, dentro da Stella, no app do dono), conversando com o dono',
        'mesa': 'na MESA DE REUNIÃO da Stella, com o dono (os outros robôs ainda não chegaram: você é o primeiro)'}


def _telas():
    try:
        sys.path.insert(0, casa.cerebro()); import caminhos; return caminhos.telas()
    except Exception: return []


_VAZIAS = set('a o e é de do da dos das que em no na nos nas um uma uns umas para pra por com sem se ao aos à às ele ela isso esse essa este esta '
              'não nao sim mais muito já ja eu você voce senhor tela está esta estão tem há foi ser são sao como mas ou'.split())


def _palavras(t):
    import unicodedata, re
    t = unicodedata.normalize('NFD', (t or '').lower()); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return [w for w in re.findall(r'[a-z0-9]+', t) if len(w) > 2 and w not in _VAZIAS]


def sem_fonte(fatos, fontes, mensagem=''):
    """os fatos que NÃO aparecem na fonte que ela disse (a conferência do ponto 2). Um fato vale se a maior parte das palavras dele está na
    fonte; 'conta' vale se os números dele saem dos números da mensagem (a conta pode dar um número novo, as palavras não)."""
    if not isinstance(fatos, list): return []   # sem a lista (molde antigo): nada a conferir aqui — a prova de raciocínio mede
    ruins = []
    for f in fatos:
        if not isinstance(f, dict) or not str(f.get('diz') or '').strip(): continue
        fonte = str(f.get('fonte') or '').lower(); diz = _palavras(f.get('diz'))
        if fonte == 'conta':
            base = set(_palavras(mensagem)) | {w for v in fontes.values() for w in _palavras(v)}
            if [w for w in diz if not w.isdigit() and w not in base]: ruins.append(f)
            continue
        txt = set(_palavras(fontes.get(fonte, '')))
        if not txt: ruins.append(f); continue
        conteudo = [w for w in diz if not w.isdigit()] or diz
        if conteudo and sum(w in txt for w in conteudo) / len(conteudo) < 0.6: ruins.append(f)
    return ruins


def conversa(mensagem, tela=None, textos=(), historico=(), ate=escada.GRATIS, lugar='laboratorio'):
    """a resposta do Argus a UMA mensagem do dono. Volta {'texto', 'degrau', 'caminho'}; texto None = ninguém conseguiu pensar."""
    h = ' | '.join('%s: %s' % ('dono' if m.get('de') == 'dono' else (m.get('sessao') or 'claude'), (m.get('texto') or '')[:200]) for m in list(historico)[-6:])
    p = ('%s\n\nVocê está %s. A tela do SEU aparelho (a que '
         'o dono vê pela tua câmera) agora: %s%s. A conversa até aqui: %s. A mensagem do dono: "%s".\nResponda como o Argus, na língua da mensagem (português ou '
         'espanhol), no máximo 3 frases curtas, só com o que você sabe (a tela, a conversa e a sua ficha); quando não sabe, diga o que '
         'falta para saber. Você só olha e conta: não promete mudar o app nem dar selo. O QUE VOCÊ JÁ FAZ: ler a tela que o dono vê, '
         'conversar e TOCAR um botão no SEU aparelho (o LaFouch Teste do Argus, que o dono vê pela tua câmera na Reunião — nunca no '
         'celular dele): para tocar, ponha na resposta "acao": {"faz": "toca", "texto": "<o texto visível do botão ou da linha>"} e diga '
         'em "resposta" o que vai tocar. Um toque por mensagem. O QUE AINDA NÃO FAZ: chamar ou acordar as sessões, mudar o app de '
         'verdade, ensinar. Se pedirem uma dessas, diga numa frase só que ainda não faz isso e que vem nas próximas aulas — NUNCA '
         'invente o motivo (permissão, comando, acesso). Quando não sabe a CAUSA de um problema, responda "Não sei a causa, senhor." e '
         'pare. A conversa NÃO é a tela: nunca comente as mensagens nem diga que uma mensagem "está visível". Só toque quando o dono '
         'MANDAR tocar ou abrir algo; sem essa ordem, não ponha "acao". Se o dono pedir silêncio, responda só "Sim, senhor." Responda SÓ com JSON: '
         '{"resposta": "…"} ou {"resposta": "…", "acao": {"faz": "toca", "texto": "…"}} ou, para IR até uma tela (o caminho o seu '
         'aparelho já sabe), {"resposta": "…", "acao": {"faz": "vai", "tela": "<nome da tela>"}} — telas: ' + ', '.join(_telas()) + '. '
         'PENSE ANTES (dono 07/12): ponha também "fatos": a lista do que você afirma, cada um com a FONTE de onde tirou — '
         '[{"diz": "o botão Salvar não está na tela", "fonte": "tela"}] — fontes: tela · conversa · mensagem · ficha · conta (uma conta '
         'com os números da mensagem). O que não tem fonte você NÃO afirma: diga "Não sei, senhor" e o que falta para saber.'
         ) % (_ficha(mensagem), ONDE.get(lugar, ONDE['laboratorio']), tela or ('(não consegui ler a tela)' if lugar == 'laboratorio' else '(daqui você não vê a tela dele)'), (' — o que aparece nela (o que dá para tocar): ' + ' · '.join(list(textos)[:30])) if textos else '',
              h or '(começo da conversa)', (mensagem or '')[:500])
    pede = lambda q: escada.pensa(q, (), aceita=lambda j: isinstance(j.get('resposta'), str) and bool(j['resposta'].strip()), ate=ate, prazo=PRAZO_CONVERSA,
                                  ordem=escada.PENSAR if ate == escada.GRATIS else None)   # B1: o Groq pensa, o PC é a reserva
    r = pede(p)
    # PENSAR E CONFERIR (ponto 2, aprovado pelo dono 07/12): cada fato que ela afirma tem de existir na fonte que ela disse — regra fixa
    # no código, não depende de lembrar. Fato sem fonte: volta UMA vez com o motivo; de novo sem fonte = "Não sei, senhor".
    fontes = {'tela': ' '.join([tela or ''] + list(textos)), 'conversa': ' '.join((m.get('texto') or '') for m in historico),
              'mensagem': mensagem or '', 'ficha': _ficha(mensagem)}
    sem = sem_fonte((r['resposta'] or {}).get('fatos'), fontes, mensagem) if r['resposta'] else []
    if sem:
        r2 = pede(p + '\nCONFERÊNCIA: estes fatos NÃO estão na fonte que você disse: ' + ' · '.join('"%s" (%s)' % (f.get('diz'), f.get('fonte')) for f in sem)[:600] +
                  '. Responda de novo só com o que tem fonte; o resto, diga que não sabe e o que falta.')
        if r2['resposta'] and not sem_fonte(r2['resposta'].get('fatos'), fontes, mensagem): r = dict(r2, caminho=r['caminho'] + ['conferência: refez'] + r2['caminho'])
        else: r = dict(r, resposta={'resposta': 'Não sei, senhor — não achei isso na tela nem na conversa.'}, caminho=r['caminho'] + ['conferência: sem fonte'])
    t = (r['resposta'] or {}).get('resposta') if r['resposta'] else None
    a = (r['resposta'] or {}).get('acao') if r['resposta'] else None
    a = a if isinstance(a, dict) and ((a.get('faz') == 'toca' and isinstance(a.get('texto'), str) and a['texto'].strip())
                                      or (a.get('faz') == 'vai' and isinstance(a.get('tela'), str) and a['tela'].strip())) else None
    return {'texto': t.strip()[:480] if t else None, 'acao': a, 'degrau': r['degrau'], 'caminho': r['caminho']}
