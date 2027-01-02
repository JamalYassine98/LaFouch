"""QUERER E ESCOLHER: a vontade, uma só, na conversa e no tempo livre.

    NA CONVERSA (conversa), UM PEDIDO SÓ, TRÊS LINHAS: o que ele quis dizer → falar, ou o que vai fazer → a fala, que já aparece enquanto se escreve (dono 02/01: quem guia é o livro; o formulário leva só o que o
        programa precisa saber). Depois da fala, na mesma folha, o que fica para ela: o que disse, contado, e o que escolheu. Escolheu uma ferramenta: no lugar da fala vai o que entrega a ela
    NO TEMPO LIVRE (quer), DOIS TEMPOS, porque ninguém espera: PENSA E QUER → vai à memória → ESCOLHE, já lembrando, e só então vendo a lista do que pode

O QUE NÃO MUDA DE UMA FALA PARA A OUTRA VAI COM O LIVRO: quem ela é, e o que pode fazer. Fica lido e guardado na vaga dele (modelo), e cada fala só lê o que é dela: a memória, a conversa, e o que ele disse.
Querer e falar variam, como em qualquer pessoa (SOLTA). São as caixas do meio da página "PENSAR E QUERER" do circuito, e a página "A VIDA DELA · o que a faz querer"."""
import time
from . import escrever, livros, modelo, ouvir

SOLTA = .7
FALAR, AJUDA, EM_LINHAS = 'falar', 'pedir ajuda', 'entregar em linhas'


# ── NA CONVERSA: UM PEDIDO SÓ ───────────────────────────────────────────────────────────────────────

def conversa(eu, sei_fazer, pode, mesa, disse, entendi='', ainda=0, aulas=(), entrega=lambda e: False, avisa=lambda e: False, antes=''):
    """→ {quero: o que ele quis dizer, escolha, fala, e, se falou: disse, escolhi, da_vontade; se não: com (o que entrega), aula}. Levanta se o Intelecto não está ligado, ou não respondeu a tempo.

    eu = quem ela é · sei_fazer = {o nome: o que é}: a lista inteira, sempre a mesma: vai com o livro · pode = as que cabem agora: a cerca é esta · mesa = o que lembra, a conversa até aqui, e o que já fez ·
    disse = as palavras dele · entendi = o que querem dizer, se já se leu (a Elia; a volta de uma ferramenta) · ainda = quantas coisas ela ainda quer · entrega(a escolha) → leva um pedido escrito por ela? ·
    avisa(a escolha) → ela diz antes o que vai fazer? · antes = o que já disse nesta mesma resposta"""
    livro, forma = livros.aula(livros.CONVERSA); so = [n for n in pode if n in sei_fazer]
    livro += '\n\nQUEM EU SOU:\n%s\n\nO QUE EU POSSO FAZER:\n%s' % (eu, '\n'.join('"%s" — %s' % x for x in sei_fazer.items()))
    pagina = '%s%s\n\n%s' % (mesa, '' if len(so) == len(sei_fazer) else '\n\nDESTA VEZ, SÓ POSSO: ' + ', '.join('"%s"' % n for n in so), o_que_ele_disse(disse, entendi))
    r = modelo.usa(prazo=modelo.da_conversa())(livro, pagina, {'anyOf': _casos(forma['properties'], so, entendi, ainda, aulas, entrega, avisa)}, 1100, solta=livros.da_fala()[livros.CONVERSA].get('solta', SOLTA),
                                               ve=escrever.ao_escrever('Vontade', antes=antes, monta=lambda f: f.get('fala') if f.get('escolha') == FALAR else f.get('aviso')))[0]
    if r.get('escolha') not in pode: raise RuntimeError('a escolha dela não veio: %s' % str(r)[:120])
    r = {k: v if k == 'fala' else ' '.join(str(v or '').split()) for k, v in livros.inteiro(r, forma).items()}
    return dict(r, quero=entendi or ouvir.quis_dizer(r), fala=escrever.cola([r.get('fala') or r.get('aviso') or '']))


def _casos(F, pode, entendi, ainda, aulas, entrega, avisa):
    """O FORMULÁRIO DE CADA ESCOLHA: fala, e conta o que disse · entrega um pedido, com o aviso se ela avisa · só escolhe. O que já se entendeu não se pergunta"""
    um_de = lambda X: {'type': 'string', 'enum': list(X)}; com_aula = ['estudar'] if aulas and 'estudar' in pode else []
    def caso(quais, *campos):
        P = {**({} if entendi else {'o_senhor': F['o_senhor']}), 'escolha': um_de(quais), **dict(c if isinstance(c, tuple) else (c, F[c]) for c in campos)}
        return {'type': 'object', 'properties': P, 'required': list(P), 'additionalProperties': False}
    outras = [n for n in pode if n != FALAR and n not in com_aula]; levam = [n for n in outras if entrega(n) and n != AJUDA]; da = [('da_vontade', um_de(['nenhuma', *(chr(97 + i) for i in range(ainda))]))] * bool(ainda)
    return [caso(q, *c) for q, c in (([FALAR] if FALAR in pode else [], ('fala', 'disse', 'escolhi', *da)), ([AJUDA] if AJUDA in pode else [], ('com', *da)),
                                     ([n for n in levam if avisa(n)], ('aviso', 'com')), ([n for n in levam if not avisa(n)], ('com',)), ([n for n in outras if n not in levam and n != AJUDA], ()),
                                     (com_aula, (('aula', um_de(['nenhuma', *aulas])),))) if q]


def o_que_ele_disse(disse, entendi=''):
    """uma vez só, e no fim da página: as palavras dele, entre aspas, e ao lado o que querem dizer, se já se leu. Soltas em dois lugares, o “eu” dele às vezes virava ela"""
    return 'O QUE ELE DISSE AGORA (é a isto que eu respondo):\n"%s"' % disse + ('\nQuer dizer: %s' % entendi if entendi else '')


def em_linhas(eu, mesa, disse, entendi, antes=''):
    """ESCOLHEU ENTREGAR EM LINHAS (uma lista, uma receita): escreve-se com o livro curto disso → {'fala', 'disse'}"""
    return escrever.linhas('QUEM EU SOU:\n%s\n\n%s\n\n%s' % (eu, mesa, o_que_ele_disse(disse, entendi)), SOLTA, antes)


# ── NO TEMPO LIVRE: PENSA, QUER, LEMBRA E ESCOLHE ─────────────────────────────────────────────────

def quer(ficha, aconteceu, ja_fiz, pode, aulas=(), ainda=(), vivi='', busca=None, entrega=lambda e: False):
    """→ {penso, gostei, importa, quero, porque, lembrar, lembrou: o que veio, escolha, e qual das `aulas` ela abre, ou o que entrega (com)}. Levanta se o Intelecto não está ligado.

    ficha = quem ela é · ja_fiz = o que já fez desde então · pode = {o nome: o que é}: a cerca é esta lista · ainda = [o que ainda quer] · vivi = o dia dela · busca(o que ela quis) → as lembranças ·
    entrega(a escolha) → ela leva um pedido escrito?"""
    livro, forma = livros.aula('tempo-livre'); le = modelo.usa(prazo=modelo.da_conversa()); pede = lambda pagina, campos, teto: _preenche(le, livro, forma, pagina, campos, teto)
    mesa = '\n\n'.join(t + x for t, x in (('QUEM EU SOU:\n', ficha), ('AGORA É: ', agora_e()), ('O QUE VIVI HOJE:\n', vivi), ('O QUE EU AINDA QUERO:\n', '\n'.join('[%s] %s' % (chr(97 + i), x) for i, x in enumerate(ainda))),
                                          ('O QUE ACONTECEU:\n', aconteceu), ('O QUE JÁ FIZ DESDE ENTÃO:\n', ja_fiz or 'nada ainda')) if x)
    quis = pede(mesa + '\n\n=== PRIMEIRO, QUERER ===', ['penso', 'gostei', 'importa', 'quero', 'porque', 'lembrar'], 560); quis['lembrou'] = list(busca(quis)) if busca else []
    mesa += '\n\n=== AGORA, ESCOLHER ===\n\nO QUE EU PENSEI: %s\nO QUE EU QUIS: %s\nPOR QUÊ: %s\n\nFUI ME LEMBRAR DE: %s\n%s\n\nO QUE POSSO FAZER:\n%s' % (quis.get('penso') or 'nada', quis.get('quero'), quis.get('porque'), quis.get('lembrar') or 'nada',
        '\n'.join('- ' + x for x in quis['lembrou']) or '- não me lembrei de nada disso', '\n'.join('%s — %s' % x for x in pode.items()))
    r = pede(mesa, ['quero', ('escolha', {'type': 'string', 'enum': list(pode)}), ('aula', {'type': 'string', 'enum': ['nenhuma', *aulas]} if aulas else None)], 300)
    if entrega(r.get('escolha')): r.update(_entrega(pede, mesa, quis, r, pode))
    if str(r.get('quero') or '').strip(' ."').lower() in {*pode, ''}: r.pop('quero', None)      # escreveu o nome da escolha no lugar do que quer: vale o que quis no 1º tempo
    return dict(quis, **r)


def _preenche(le, livro, forma, pagina, campos, teto):
    """um pedido: os campos do formulário que este tempo usa, na ordem em que se preenchem; um campo montado aqui vem como (nome, o que cabe nele)"""
    F = forma['properties']; P = {k: x for k, x in ((c, F.get(c)) if isinstance(c, str) else c for c in campos) if x}; forma = dict(forma, properties=P, required=list(P))
    return livros.inteiro(le(livro, pagina, forma, teto, solta=SOLTA)[0], forma)


def _entrega(pede, mesa, quis, r, pode):
    """O QUE ELA ENTREGA À FERRAMENTA: o pedido inteiro"""
    from fonte import ferramentas
    e = r['escolha']; ferramentas.no_balao()      # ela prepara o que entrega: o balão diz
    mesa += '\n\n=== JÁ ESCOLHI ===\n\nO QUE EU QUERO AGORA: %s\nESCOLHI: %s — %s\n\nAGORA, UMA COISA. Em "com": o que você ENTREGA à ferramenta "%s", inteiro e sozinho — ela não ouviu a conversa.' % (r.get('quero') or quis.get('quero'), e, pode.get(e, ''), e)
    return {k: ' '.join(str(v or '').split()) for k, v in pede(mesa, [('com', {'type': 'string', 'maxLength': 160})], 130).items()}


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


def aprendi(frase, pode):
    """O QUE O INTELECTO LHE DISSE, para a hora de escolher, quando a fala já foi lida por inteiro (a da Elia): a ferramenta que lhe pareceu servir, ao ouvir. É só uma dica: quem escolhe é ela"""
    from fonte import o_que_fazer; f = ouvir.leu(frase); n = str(f.get('o_que_fazer') or '')
    if n in pode: return '- ele %s: %s. Ao ouvir, a ferramenta que me pareceu servir foi "%s" (é uma primeira impressão: quem escolhe sou eu, olhando a lista).' % (f.get('ele'), f.get('acao'), n)
    if n == o_que_fazer.OUTRA and f.get('ele') != 'comentou': return '- ele %s: %s. Ao ouvir, nenhuma ferramenta me pareceu servir (é uma primeira impressão: a lista do que eu posso está logo abaixo, e se uma delas serve, é ela).' % (f.get('ele'), f.get('acao'))
    return ''
