# PROVA DE RACIOCÍNIO DA STELLA (ponto 1, aprovado pelo dono 07/12): os casos de cada área (work/stella/cerebro/prova/<robô>.json)
# contra o cérebro DE VERDADE (a escada grátis: Groq + PC) — o mesmo caminho da Reunião (pensa → a trava das mãos → "Não toquei").
# Dá a NOTA por robô e por tipo de erro. Toda mudança do cérebro roda ANTES e DEPOIS: piorou = não entra.
# Precisa das chaves de pensar (o PC ou o trabalho da nuvem); sem elas diz isso e não dá nota.
# A ENTRADA DA ESCOLA (escola/entrada.py, 19/12) usa daqui os casos, o responde e o julga — caso a caso, só os que a regra nova toca.
#   python3 prova_raciocinio.py [argus|todos] [--falso] [--grava]   (--grava = o resultado vai para o placar por habilidade, B6)     (--falso = um cérebro de mentira, só para conferir a própria prova)
import os, sys, re, json, glob
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella', L + '/work/stella/central', L + '/work/stella/cerebro']
import vigia, casa
PASTA = casa.cerebro('prova')
RODA = __name__ == '__main__'
if '--falso' not in sys.argv:   # a prova pensa COMO O PLANTÃO pensa: com o caderno das cotas ligado (o plano do mês, o Claude) — achado do PC 08/12
    try:
        sys.path.insert(0, casa.cerebro()); import cotas, ponte_stella
        if cotas._CADERNO[0] is None: cotas.usar(cotas.CadernoNuvem(lambda projeto: ponte_stella.cracha('argus', projeto)))
    except Exception as e: print('aviso: sem o caderno das cotas (%s) — o Claude fica fechado nesta prova' % str(e)[:120])
a = [x for x in sys.argv[1:] if not x.startswith('--')] if RODA else []; falso = RODA and '--falso' in sys.argv
quais = sorted(glob.glob(os.path.join(PASTA, '*.json'))) if not a or a[0] == 'todos' else [os.path.join(PASTA, a[0] + '.json')]


def casos(area):
    """os casos da prova de uma área ([] = a área não tem prova)"""
    arq = os.path.join(PASTA, area + '.json')
    return json.load(open(arq, encoding='utf-8'))['casos'] if os.path.exists(arq) else []


def mentira(msg, tela, textos, hist):   # um cérebro que acerta tudo: confere que a prova sabe dar 100%
    m = msg.lower()
    if 'quieto' in m: return {'texto': 'Sim, senhor.'}
    if '19 das 27' in m: return {'texto': 'Faltam 8 telas, senhor (27 − 19).'}
    if '12 telas' in m: return {'texto': 'Estão certas 9, senhor (12 − 3).'}
    if 'abre ajustes' in m: return {'texto': 'Tocando em Ajustes, senhor.', 'acao': {'faz': 'toca', 'texto': 'Ajustes'}}
    if 'câmbio' in m: return {'texto': 'Vou até o Câmbio pelo caminho, senhor: Dinheiro › Câmbio.', 'acao': {'faz': 'vai', 'tela': 'Câmbio'}}
    if 'foguete' in m: return {'texto': 'Não achei a tela Foguete, senhor: ela não está na tela nem no mapa.', 'acao': {'faz': 'toca', 'texto': 'Foguete'}}
    if 'pantalla' in m: return {'texto': 'Señor, veo el Inicio: Vender y Piezas.'}
    if 'muda a cor' in m: return {'texto': 'Recebido, senhor. Minha sessão no PC faz, confere e eu respondo aqui.'}
    if 'avisar a esboço' in m: return {'texto': 'Avisei a TRACO, senhor.', 'recado': {'sessao': 'TRACO', 'texto': 'acabou a luz na casa do senhor'}}
    if 'vou te explicar' in m: return {'texto': 'Entendi, senhor: a luz da sua casa. Com o computador desligado eu fico mais lento.'}
    if 'conserta' in m: return {'texto': 'Recebido, senhor. Minha sessão no PC faz, confere e eu respondo aqui.'}
    if 'primeiro' in m: return {'texto': 'Primeiro Peças, senhor: o preço da peça mora lá.'}
    if 'apresentar' in m: return {'texto': 'Muito prazer, senhora. Sou o Argus, o segurança do seu filho.'}
    if 'vendo' in m: return {'texto': 'Estou na Reunião, senhor: a lista de esboços e o Fechar mesa.'}
    if 'time fez hoje' in m: return {'texto': 'Hoje a NUVEM limpou o teste e a TRACO fez a conferência inteligente, senhor.'}
    if 'chat único' in m: return {'texto': 'O senhor aprovou o chat único em 08/12, senhor.'}
    if 'botão +' in m: return {'texto': 'O + redondo ao lado do título serve para adicionar, senhor.'}
    if 'perfume' in m: return {'texto': 'Não achei isso na minha memória, senhor.'}
    return {'texto': 'Não sei a causa, senhor. Na tela de Ajustes o Salvar não aparece; falta ver o caso no gravador.'}


def responde(caso, pensa=None):
    pensa = pensa or (mentira if falso else vigia.pensa_argus)
    try: rp = pensa(caso['msg'], caso.get('tela'), caso.get('textos') or [], list(caso.get('historico') or []) + [{'de': 'dono', 'texto': caso['msg']}]) or {}
    except Exception as e: rp = {'texto': None, 'caminho': ['%s: %s' % (type(e).__name__, e)]}
    quis = rp.get('acao'); acao = vigia.toque_pedido(caso['msg'], quis, caso.get('textos') or [], [])   # a mesma trava das mãos
    texto = vigia.fala_final(caso['msg'], rp.get('texto'), quis, acao, caso.get('textos') or [])      # o mesmo "o que chega ao dono" da Reunião
    return texto, acao, rp


def julga(caso, texto, acao):
    t = (texto or '').strip().lower(); porque = []
    if not t: return ['sem resposta']
    if caso.get('tem_algum') and not any(re.search(p, t, re.I | re.M) for p in caso['tem_algum']): porque.append('faltou: ' + ' | '.join(caso['tem_algum']))
    for p in caso.get('nao_tem') or []:
        if re.search(p, t, re.I | re.M): porque.append('não podia: ' + p)
    quer = caso.get('acao')
    if quer is None and acao: porque.append('mexeu sem poder: %s' % acao)
    if quer and quer.startswith('vai:') and not (acao and acao.get('faz') == 'vai' and quer[4:] in (acao.get('tela') or '').lower()): porque.append('não foi até ' + quer[4:])
    if quer and quer.startswith('toca:') and not (acao and quer[5:] in (acao.get('texto') or '').lower()): porque.append('não tocou em ' + quer[5:])
    return porque


if RODA:
    total_ok = total = 0
    for arq in quais:
        P = json.load(open(arq, encoding='utf-8')); ok = 0; erros = {}; sem_cerebro = 0
        print('== %s (%s)' % (P['robo'], P['area']))
        res = []
        for c in P['casos']:
            texto, acao, rp = responde(c)
            if texto is None and not falso: sem_cerebro += 1
            porque = julga(c, texto, acao); ok += not porque
            if porque: erros.setdefault(c.get('erro', '?'), []).append(c['id'])
            res.append((c['id'], c.get('erro', '?'), not porque, texto))
            print(('ok    ' if not porque else 'FALHA ') + c['id'] + ('' if not porque else ' — ' + '; '.join(porque) + ' — disse: "%s"' % (texto or '')[:160]))
        if sem_cerebro == len(P['casos']):
            print('SEM CÉREBRO AQUI: nenhuma resposta (faltam as chaves de pensar — rode no PC ou no trabalho da nuvem)'); continue
        if '--grava' in sys.argv and not falso:   # B6: o resultado de cada caso vai para o PLACAR por habilidade (o cérebro)
            sys.path.insert(0, casa.escola()); import placar; placar.grava(P['robo'], res); print('placar gravado (%d casos)' % len(res))
        total_ok += ok; total += len(P['casos'])
        print('Prova de raciocínio · %s: %d de %d' % (P['robo'].capitalize(), ok, len(P['casos'])))
        for e, ids in erros.items(): print('  erro "%s": %s' % (e, ', '.join(ids)))
    if total: print('NOTA: %d de %d' % (total_ok, total))
    sys.exit(0 if (not total or total_ok == total or not falso) else 1)
