"""QUERER E ESCOLHER: a vontade, uma só, na conversa e no tempo livre. Dois tempos do mesmo pensamento, com o livro do tempo livre.

    1º TEMPO · PENSA E QUER: com quem ela é, o dia, e o que aconteceu → o que acha disso, o que importa, o que quer e por quê, e do que quer se lembrar → vai à memória
       (SABER OU IMAGINAR: o que ela deu por sabido está escrito no que ela tem? O que não está, a mesa do 2º tempo diz)
    2º TEMPO · ESCOLHE, E DESENVOLVE: já lembrando, e só agora vendo a lista do que pode → que lembranças estão por trás, o que escolheu, o que vai dizer, o que ainda falta fazer, e escolhe uma coisa
       ◇ ia falar, e ela mesma escreveu que falta fazer, ou que não lembra? OLHA OUTRA VEZ, uma vez só: a promessa vira a escolha
       → FALAR: escreve a fala (escrever) · UMA FERRAMENTA: o que entrega a ela, e o aviso, se ela avisa · PEDIR AJUDA: o que pede a quem pensa mais fundo

NA CONVERSA, SEM RASCUNHO (RASCUNHO; dono 02/01): ela segue o que o senhor quis dizer. No 1º tempo só diz do que quer se lembrar; no 2º, marca e escolhe; e a fala nasce do "Quer dizer", sem ensaio. O que
ela pensaria por escrito era quase a fala, escrita duas vezes. No tempo livre, em que ninguém espera, ela pensa por escrito como sempre.

CADA TEMPO TEM A SUA MESA (dono 31/12: o que está pronto na frente dela, ela copia). Para pensar: o que viveu, e o que foi dito, contado. Para escolher: o que quis, o que lembrou, e a lista do que pode.
Para escrever: só o que decidiu dizer, e as lembranças que apontou. Querer, falar e escrever variam, como em qualquer pessoa (SOLTA); ler e escolher a situação, não. O formulário é do livro: o que ele
não ensina, não se pergunta. São as caixas do meio da página "PENSAR E QUERER" do circuito, e a página "A VIDA DELA · o que a faz querer"."""
import time
from . import escrever, livros, modelo, ouvir

SOLTA = .7
LEMBRADO = ('a conversa', 'quem eu sou', 'com quem eu falo', 'não é lembrança', 'não lembro')      # o que mais pode estar atrás do que ela diz, além de uma lembrança com número
AJUDA = 'pedir ajuda'
RASCUNHO = False                # na conversa, ela pensa e ensaia por escrito antes de falar? Ligar de volta: True, e fora as aulas 07 (fala-em-conversa) e 03 (fala-em-linhas), que ensinam a falar sem ele


def _nada(t): return str(t or '').strip(' ."').lower() in ('', 'nada', 'não', 'nenhuma', 'não falta nada')


def quer(ficha, aconteceu, ja_fiz, pode, aulas=(), ainda=(), vivi='', conversa=None, aprendi='', busca=None, conta=lambda: 0, lembradas=lambda apontou: [], confere=None, quis=None, antes='', entrega=lambda e: False):
    """→ {penso, importa, quero, porque, lembrar, lembrou: o que veio, escolha}; no tempo livre, também gostei, e qual das `aulas` ela abre; na conversa, também reler, da_vontade, lembro, escolhi,
    desenvolve, falta_fazer, e a fala ou o que entrega (com). Levanta se o Intelecto não está ligado.

    ficha = quem ela é · ja_fiz = o que já fez desde então · pode = {o nome: o que é}: a cerca é esta lista · ainda = [o que ainda quer] · vivi = o dia dela · aprendi = a dica da leitura
    conversa = alguém falou com ela: {ate_aqui: o que já se disse, disse: as palavras dele agora, entendi: o que querem dizer, reler: há uma fala dela de antes}
    busca(o que ela quis) → as lembranças · conta() → quantas têm número · lembradas(o que ela apontou) → as que vão a quem escreve · confere(o que ela quis) → o que deu por sabido, e não está escrito
    quis = o 1º tempo, já pensado nesta mesma resposta: uma ferramenta trouxe alguma coisa, e ela escolhe de novo · antes = o que já disse nela · entrega(a escolha) → ela leva um pedido escrito?"""
    livro, forma = livros.aula('tempo-livre'); le = modelo.usa(prazo=modelo.da_conversa()); volta = bool(quis and ja_fiz)
    pede = lambda pagina, campos, teto, **mais: _preenche(le, livro, forma, pagina, campos, teto, **mais)
    mesa = _a_mesa(ficha, aconteceu, 'está no fim desta página, depois do que posso fazer' if volta else ja_fiz, vivi, ainda, conversa)
    if not quis and conversa and not RASCUNHO:
        quis = pede(mesa + '\n\n=== PRIMEIRO, QUERER ===', ['lembrar', *(['reler'] if conversa['reler'] else [])], 80); quis.update(quero=conversa['entendi'] or conversa['disse'], porque='foi o que ele quis dizer')
        quis['lembrou'] = list(busca(quis)) if busca else []
    elif not quis:
        quis = pede(mesa + '\n\n=== PRIMEIRO, QUERER ===', ['penso', *([] if conversa else ['gostei']), 'importa', 'quero', 'porque', 'lembrar', *(['reler'] if conversa and conversa['reler'] else [])], 560)
        quis['lembrou'] = list(busca(quis)) if busca else []
        if confere: quis['falta'] = confere(quis)
    mesa += _o_que_posso(quis, pode, aprendi, volta, ja_fiz)
    r = _escolhe(pede, mesa, pode, aulas, ainda, conversa, conta)
    if conversa:
        if r.get('escolha') == 'falar': r.update(_fala(ficha, conversa, ja_fiz, quis, r, lembradas(r.get('lembro') or ()), antes))
        elif entrega(r.get('escolha')): r.update(_entrega(pede, mesa, quis, r, pode, antes))
        r.setdefault('fala', '')
    elif entrega(r.get('escolha')): r.update(_entrega(pede, mesa, quis, r, pode, antes))
    if str(r.get('quero') or '').strip(' ."').lower() in {*pode, 'falar', ''}: r.pop('quero', None)      # escreveu o nome da escolha no lugar do que quer: vale o que quis no 1º tempo
    return dict(quis, **r)


def _preenche(le, livro, forma, pagina, campos, teto, **mais):
    """um pedido: os campos do formulário que este tempo usa, na ordem em que se preenchem; um campo montado aqui vem como (nome, o que cabe nele)"""
    F = forma['properties']; P = {k: x for k, x in ((c, F.get(c)) if isinstance(c, str) else c for c in campos) if x}; forma = dict(forma, properties=P, required=list(P))
    return livros.inteiro(le(livro, pagina, forma, teto, solta=SOLTA, **mais)[0], forma)


# ── A MESA DE PENSAR, E A DE ESCOLHER ─────────────────────────────────────────────────────────────

def _a_mesa(ficha, aconteceu, ja_fiz, vivi, ainda, conversa):
    c = conversa or {}; letras = '\n'.join('[%s] %s' % (chr(97 + i), x) for i, x in enumerate(ainda))
    return '\n\n'.join(t + x for t, x in (('QUEM EU SOU:\n', ficha), ('AGORA É: ', agora_e()), ('O QUE VIVI HOJE:\n', vivi), ('O QUE EU AINDA QUERO:\n', letras), ('O QUE ACONTECEU:\n', aconteceu),
                                          ('A CONVERSA ATÉ AQUI:\n', c.get('ate_aqui')), ('O QUE JÁ FIZ DESDE ENTÃO:\n', ja_fiz or 'nada ainda'), ('', conversa and _o_que_ele_disse(c))) if x)


def _o_que_ele_disse(c):
    """uma vez só: as palavras dele, entre aspas, e ao lado o que querem dizer. Soltas em dois lugares, o “eu” dele às vezes virava ela"""
    return 'O QUE ELE DISSE AGORA (é a isto que eu respondo):\n"%s"' % c['disse'] + ('\nQuer dizer: %s' % c['entendi'] if c['entendi'] else '')


def _o_que_posso(quis, pode, aprendi, volta, ja_fiz):
    """a segunda metade da página. Na volta de uma ferramenta, o que ela quis já foi feito, e a página diz isso: senão ela conta de novo o plano já cumprido"""
    penso, quero = ('O QUE EU PENSEI ANTES DE FAZER', 'O QUE EU QUIS ANTES, E JÁ FIZ (o que veio está no fim da página)') if volta else ('O QUE EU PENSEI', 'O QUE EU QUIS')
    pensou = '%s: %s\n%s: %s\nPOR QUÊ: %s\n\n' % (penso, quis.get('penso') or 'nada', quero, quis.get('quero'), quis.get('porque')) if 'penso' in quis else ''      # sem rascunho, o que ele quer já está em O QUE ELE DISSE AGORA
    return '\n\n=== AGORA, ESCOLHER ===\n\n%sFUI ME LEMBRAR DE: %s\n%s%s%s\n\nO QUE POSSO FAZER:\n%s%s' % (pensou, quis.get('lembrar') or 'nada',
        '\n'.join('- ' + x for x in quis['lembrou']) or '- não me lembrei de nada disso', '\n\nISTO EU PENSEI, E NÃO ESTÁ ESCRITO NO QUE EU TENHO: "%s"' % quis['falta'] if quis.get('falta') and not ja_fiz else '',
        '\n\nO QUE EU SEI FAZER E ME AJUDA AGORA:\n' + aprendi if aprendi else '', '\n'.join('%s — %s' % x for x in pode.items()), '\n\nO QUE JÁ FIZ DESDE ENTÃO (depois de querer isso):\n' + ja_fiz if volta else '')       # o que a ferramenta trouxe é a última coisa da página


def _escolhe(pede, mesa, pode, aulas, ainda, conversa, conta):
    """O 2º TEMPO, e o olhar de novo. Falar é a última coisa de uma resposta: o que ela escreveu que falta fazer não se faria. Volta a ela, com isso escrito, e quem escolhe é ela (o que falta pode ser
    só um sentimento, e então ela fala)"""
    da = {'type': 'string', 'enum': ['nenhuma', *(chr(97 + i) for i in range(len(ainda)))]} if ainda else None; lembro = {'type': 'array', 'minItems': 1, 'maxItems': 4, 'items': {'type': 'string', 'enum': [*map(str, range(1, conta() + 1)), *LEMBRADO]}}
    ensaia = not conversa or RASCUNHO
    campos = [*['quero'] * ensaia, *([('da_vontade', da), ('lembro', lembro), 'escolhi', *['desenvolve'] * ensaia, 'falta_fazer'] if conversa else []), ('escolha', {'type': 'string', 'enum': list(pode)}), ('aula', {'type': 'string', 'enum': ['nenhuma', *aulas]} if aulas else None)]
    escolhe = lambda mesa: pede(mesa, campos, 460 if conversa else 300)
    r = escolhe(mesa); falta = o_que_falta(r)
    return escolhe(mesa + '\n\n=== ANTES DE FALAR, OLHE OUTRA VEZ ===\n\nEU IA ESCOLHER "falar", E ESCREVI QUE AINDA FALTA: ' + falta) if falta and len(pode) > 1 else r


def o_que_falta(r):
    """◇ ia falar, e ela mesma disse que falta fazer alguma coisa, ou que não lembra? → o que falta, ou ''"""
    if r.get('escolha') != 'falar': return ''
    if not _nada(r.get('falta_fazer')): return r['falta_fazer']
    return 'saber isto (marquei "não lembro")' if 'não lembro' in (r.get('lembro') or ()) else ''


# ── A MESA DE ESCREVER ─────────────────────────────────────────────────────────────────────────

def _fala(ficha, c, ja_fiz, quis, r, lembradas, antes):
    """ESCREVER É OUTRO PEDIDO, com outra mesa: quem ela é, a conversa, as lembranças que apontou, o que ele disse, e o que ela decidiu dizer (sem isso, um carinho ou um sim, vale o que quer). O que ela
    não sabe, e o que não fez, vão ditos: assim ela não o dá por certo, nem diz que vai ver. Disse que não é lembrança, é dela (um gosto, um sentimento)? então não falta estar escrito"""
    decidi = r['desenvolve'] if not _nada(r.get('desenvolve')) else r.get('quero') or quis.get('quero'); ele = _o_que_ele_disse(c) + ('\n\nO QUE EU DECIDI DIZER: ' + str(decidi) if RASCUNHO else '')
    nao_sei = quis.get('falta') if not ja_fiz and 'não é lembrança' not in (r.get('lembro') or ()) else ''
    mesa = '\n\n'.join(t + x for t, x in (('QUEM EU SOU:\n', ficha), ('AGORA É: ', agora_e()), ('A CONVERSA ATÉ AQUI:\n', c['ate_aqui']), ('O QUE EU LEMBRO, E SERVE AGORA:\n', '\n'.join(lembradas)), ('O QUE JÁ FIZ DESDE ENTÃO:\n', ja_fiz),
                                          ('ISTO NÃO ESTÁ ESCRITO NO QUE EU TENHO: ', nao_sei), ('ISTO EU NÃO FIZ: ', o_que_falta(r)), ('', ele)) if x)
    return escrever.fala(mesa, ele, SOLTA, antes)


def _entrega(pede, mesa, quis, r, pode, antes):
    """O QUE ELA ENTREGA: à ferramenta, o pedido inteiro, e o aviso curto, se ela é das que avisam; a quem pensa mais fundo, o que ela quer saber ou ter"""
    from fonte import ferramentas
    e = r['escolha']; avisa = ferramentas.avisa(e)
    if not avisa and e != AJUDA: ferramentas.no_balao()      # ela prepara o que entrega: o balão diz
    mesa += '\n\n=== JÁ ESCOLHI ===\n\n%s: %s\nESCOLHI: %s — %s\n\nAGORA, %s. Em "com": %s' % ('O QUE EU QUERO AGORA' if r.get('quero') else 'O QUE ELE QUER', r.get('quero') or quis.get('quero'), e, pode.get(e, ''), 'DUAS COISAS' if avisa else 'UMA COISA',
        'o que você PEDE a quem pensa mais fundo, inteiro e sozinho.' if e == AJUDA else 'o que você ENTREGA à ferramenta "%s", inteiro e sozinho — ela não ouviu a conversa.' % e)
    if avisa: mesa += ' Em "fala": O AVISO, UMA frase curta dizendo a ele o que você VAI FAZER. Você ainda não olhou: não adiante a resposta.'
    x = pede(mesa, [('com', {'type': 'string', 'maxLength': 300 if e == AJUDA else 160}), *([('fala', {'type': 'string', 'maxLength': 140})] if avisa else [])], 130, ve=escrever.ao_escrever('Vontade', antes=antes))
    return {k: ' '.join(str(v or '').split()) for k, v in x.items()}


# ── SABER OU IMAGINAR · A HORA · A DICA ─────────────────────────────────────────────────────────────

def sabe(tem, pensou):
    """SABER OU IMAGINAR: o fato daqui que ela deu por sabido está escrito no que ela tem? → o que NÃO está, ou ''. Quem julga a si mesma acredita no que inventou: por isso é uma leitura à parte"""
    livro, forma = livros.aula('saber-ou-imaginar'); r = modelo.usa(prazo=modelo.da_conversa())(livro, 'O QUE ELA TEM ESCRITO:\n%s\n\nO QUE ELA PENSOU:\n%s' % (tem, pensou), forma, 120)[0]
    f = ' '.join(str(r.get('fato') or '').split()); return f if r.get('escrito') == 'não' and f.strip(' ."').lower() != 'nada' else ''


def aviso(ele_disse):
    """“ME AVISA ÀS 14:26”: o que ela lê na fala dele → {minutos, dia, hora, recado: o que ela vai escrever a ele nessa hora}. A conta da hora é do programa (com_o_senhor.a_hora)"""
    livro, forma = livros.capitulo('aviso'); return modelo.usa(prazo=modelo.da_conversa())(livro, 'AGORA É: %s\n\n%s' % (agora_e(), ele_disse), forma, 200)[0]


def agora_e():
    """O RELÓGIO DELA: o dia e a hora, na hora do dono, como uma pessoa diz. É informação, e não regra: o que fazer com a hora, ela decide"""
    t = time.localtime(); h = t.tm_hour; dia = ('segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado', 'domingo')[t.tm_wday]
    return '%s, %s, %s (%s)' % (dia, time.strftime('%d/%m/%Y', t), time.strftime('%H:%M', t), 'de madrugada' if h < 5 else 'de manhã cedo' if h < 8 else 'de manhã' if h < 12 else 'de tarde' if h < 18 else 'de noite')


def aprendi(frase, pode, receita=''):
    """O QUE O INTELECTO LHE DISSE, para a hora de querer: a ferramenta que lhe pareceu servir, ao ouvir. É só uma dica: quem escolhe é ela. receita = a ferramenta que a aula desta situação ensinou"""
    from fonte import o_que_fazer; f = ouvir.leu(frase); n = str(f.get('o_que_fazer') or '')
    if receita in pode: return '- já aprendi a fazer isto: com "%s".' % receita
    if n in pode: return '- ele %s: %s. Ao ouvir, a ferramenta que me pareceu servir foi "%s" (é uma primeira impressão: quem escolhe sou eu, olhando a lista).' % (f.get('ele'), f.get('acao'), n)
    if n == o_que_fazer.OUTRA and f.get('ele') != 'comentou': return '- ele %s: %s. Ao ouvir, nenhuma ferramenta me pareceu servir (é uma primeira impressão: a lista do que eu posso está logo abaixo, e se uma delas serve, é ela).' % (f.get('ele'), f.get('acao'))
    return ''
