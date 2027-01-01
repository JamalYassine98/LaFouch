"""QUERER E ESCOLHER: a vontade, uma só, na conversa e no tempo livre. Dois tempos do mesmo pensamento, com o livro do tempo livre, e o livro mestre sempre na frente.

    1º TEMPO · PENSA E QUER: com quem ela é, o dia, e o que aconteceu → o que acha disso, o que importa, o que quer e por quê, e do que quer se lembrar → vai à memória
       (SABER OU IMAGINAR: o que ela deu por sabido está escrito no que ela tem?)
    2º TEMPO · ESCOLHE, E DESENVOLVE: já lembrando, e só agora vendo a lista do que pode → diz o que quer, como começa, que lembranças estão por trás, e escolhe uma coisa
       → FALAR: escreve a fala · UMA FERRAMENTA: o que entrega a ela, e o aviso, se ela avisa · PEDIR AJUDA: não escreve nada

Escolher é um pedido, e escrever é outro: o que se escreve depende do que ela escolheu. Querer, falar e escrever variam, como em qualquer pessoa (SOLTA); ler e escolher a situação, não.
São as caixas do meio da página "PENSAR E QUERER" do circuito, e a página "A VIDA DELA · o que a faz querer"."""
import time
from . import escrever, livros, modelo, ouvir

SOLTA = .7
LEMBRADO = ('a conversa', 'quem eu sou', 'com quem eu falo', 'não é lembrança', 'não lembro')      # o que mais pode estar atrás do que ela diz, além de uma lembrança com número


def quer(ficha, aconteceu, ja_fiz, pode, aulas=(), ainda='', conversa='', entendi='', aprendi='', vivi='', busca=None, conta=None, quis=None, antes='', confere=None):
    """→ {penso, importa, quero, porque, lembrar, lembrou: o que veio, escolha}; no tempo livre, também gostei, e qual das `aulas` ela abre; na conversa, também desenvolve, lembro, a fala e promete.
    Levanta se o Intelecto não está ligado.

    ficha = quem ela é · aconteceu · ja_fiz = o que já fez desde então · pode = {o nome: o que é}: a cerca é esta lista · ainda = o que pediu, ou guardou, e ainda quer · vivi = o dia dela
    conversa = alguém falou com ela (ouvir.a_conversa) · entendi = o que o Intelecto entendeu · aprendi = o que ela já sabe fazer, e serve aqui · antes = o que já disse nesta mesma resposta
    busca(o que ela quis) → as lembranças · conta() → quantas têm número · confere(o que ela quis) → o que ela deu por sabido e não está escrito
    quis = o 1º tempo, já pensado nesta mesma resposta: uma ferramenta trouxe alguma coisa, e ela escolhe de novo"""
    livro, forma = livros.aula('tempo-livre'); F, mestre, le = forma['properties'], livros.mestre(), modelo.usa(prazo=modelo.da_conversa())
    pensa = lambda l, *a, **k: le(mestre + '\n\n' + l, *a, **k); so = lambda P: dict(forma, properties=P, required=list(P)); volta = bool(quis and ja_fiz)
    pagina = 'ESCOLHER\n\nQUEM EU SOU:\n%s\n\nAGORA É: %s%s%s\n\nO QUE ACONTECEU:\n%s%s\n\nO QUE JÁ FIZ DESDE ENTÃO:\n%s%s' % (
        ficha, agora_e(), '\n\nO QUE VIVI HOJE:\n' + vivi if vivi else '', '\n\nO QUE EU AINDA QUERO:\n' + ainda if ainda else '', aconteceu, '\n\n' + conversa if conversa else '',
        'está no fim desta página, depois do que posso fazer' if volta else ja_fiz or 'nada ainda', '\n\nO QUE EU ENTENDI DO QUE ELE DISSE AGORA:\n' + entendi if entendi else '')
    if not quis:
        quis = pensa(livro, pagina + '\n\n=== PRIMEIRO, QUERER ===', so({k: F[k] for k in ('penso', 'gostei', 'importa', 'quero', 'porque', 'lembrar') if not (conversa and k == 'gostei')}), 560, solta=SOLTA)[0]
        quis['lembrou'] = list(busca(quis)) if busca else []
        if confere: quis['falta'] = confere(quis)
    nao_sabe = bool(quis.get('falta')) and not ja_fiz and len(pode) > 1      # não está escrito, e ela ainda não foi buscar: falar não é escolha agora
    if nao_sabe: pode = {k: v for k, v in pode.items() if k != 'falar'}
    pagina += _o_que_posso(quis, pode, aprendi, volta, nao_sabe) + ('\n\nO QUE JÁ FIZ DESDE ENTÃO (depois de querer isso):\n' + ja_fiz if volta else '')       # o que a ferramenta trouxe é a última coisa da página
    P = {'quero': F['quero'], **({'desenvolve': F['desenvolve'], 'lembro': {'type': 'array', 'minItems': 1, 'maxItems': 4, 'items': {'type': 'string', 'enum': [*map(str, range(1, (conta() if conta else 0) + 1)), *LEMBRADO]}}} if conversa else {}),
         'escolha': {'type': 'string', 'enum': list(pode)}, **({'aula': {'type': 'string', 'enum': ['nenhuma', *aulas]}} if aulas else {})}
    r = pensa(livro, pagina, so(P), 420 if conversa else 300, solta=SOLTA)[0]
    if conversa and r.get('escolha') != 'pedir ajuda': r.update(_escreve(pensa, livro, F, so, pagina, quis, r, pode, antes))
    if conversa: r.setdefault('fala', '')
    if str(r.get('quero') or '').strip(' ."').lower() in {*pode, 'falar', ''}: r.pop('quero', None)      # escreveu o nome da escolha no lugar do que quer: vale o que quis no 1º tempo
    return dict(quis, **r)


def _o_que_posso(quis, pode, aprendi, volta, nao_sabe):
    """a segunda metade da página. Na volta de uma ferramenta, o que ela quis já foi feito, e a página diz isso: senão ela conta de novo o plano já cumprido"""
    penso, quero = ('O QUE EU PENSEI ANTES DE FAZER', 'O QUE EU QUIS ANTES, E JÁ FIZ (o que veio está no fim da página)') if volta else ('O QUE EU PENSEI', 'O QUE EU QUIS')
    return '\n\n=== AGORA, ESCOLHER ===\n\n%s: %s\n%s: %s\nPOR QUÊ: %s\n\nFUI ME LEMBRAR DE: %s\n%s%s\n\nO QUE POSSO FAZER:\n%s%s' % (penso, quis.get('penso') or 'nada', quero, quis.get('quero'), quis.get('porque'), quis.get('lembrar') or 'nada',
        '\n'.join('- ' + x for x in quis['lembrou']) or '- não me lembrei de nada disso', '\n\nO QUE EU SEI FAZER E ME AJUDA AGORA:\n' + aprendi if aprendi else '', '\n'.join('%s — %s' % x for x in pode.items()),
        '\n\nISTO EU PENSEI, E NÃO ESTÁ ESCRITO NO QUE EU TENHO: "%s". Então eu não sei: vou buscar (QUANDO EU NÃO SEI).' % quis['falta'] if nao_sabe else '')


def _escreve(pensa, livro, F, so, pagina, quis, r, pode, antes):
    """ESCREVER É OUTRO PEDIDO: a fala inteira, se escolheu falar; com uma ferramenta, o que entrega a ela, e o aviso curto, se ela é das que avisam. Ao falar, vale o PLANO (o que desenvolveu):
    com o querer ao lado, ela obedecia aos dois. Sem plano, o querer é o que há"""
    from fonte import ferramentas
    e = r['escolha']; fala = e == 'falar'; avisa = not fala and ferramentas.avisa(e); plano = str(r.get('desenvolve') or '').strip(' ."').lower() not in ('', 'nada')
    pagina += '\n\n=== JÁ ESCOLHI ===\n\n%sDESENVOLVI: %s\nESCOLHI: %s — %s\n\n' % ('' if fala and plano else 'O QUE EU QUERO AGORA: %s\n' % (r.get('quero') or quis.get('quero')), r.get('desenvolve') or 'nada', e, pode.get(e, ''))
    escrita = fala and escrever.fala(pensa, pagina, SOLTA)
    if escrita: return escrita
    if fala: ordem, P = 'AGORA, FALAR: escreva a "trama". Ele não leu o que você desenvolveu: o que é para ele ler vai INTEIRO nos "digo", até o fim.', {'trama': F['trama'], 'promete': {'type': 'string', 'maxLength': 80}}
    else:
        if not avisa: ferramentas.no_balao()      # ela prepara o que entrega: o balão diz
        ordem = ('AGORA, %s. Em "com": o que você ENTREGA à ferramenta "%s", inteiro e sozinho — ela não ouviu a conversa.' % ('DUAS COISAS' if avisa else 'UMA COISA', e)
                 + (' Em "fala": O AVISO, UMA frase curta dizendo a ele o que você VAI FAZER. Você ainda não olhou: não adiante a resposta.' if avisa else ''))
        P = {'com': {'type': 'string', 'maxLength': 160}, **({'fala': {'type': 'string', 'maxLength': 140}} if avisa else {})}
    x = pensa(livro, pagina + ordem, so(P), 1700 if fala else 130, ve=escrever.ao_escrever('Vontade', antes=antes), solta=SOLTA)[0]
    return dict(x, fala=escrever.cola(y['digo'] for y in x['trama'] or []) if 'trama' in x else ' '.join(str(x.get('fala') or '').split()))      # pensar e falar ao mesmo tempo: cada pedaço nasce do pensamento logo antes dele, e ele só ouve o "digo"


def sabe(tem, pensou):
    """SABER OU IMAGINAR: o fato daqui que ela deu por sabido está escrito no que ela tem? → o que NÃO está, ou ''. Quem julga a si mesma acredita no que inventou: por isso é uma leitura à parte"""
    livro, forma = livros.aula('saber-ou-imaginar'); r = modelo.usa(prazo=modelo.da_conversa())(livro, 'O QUE ELA TEM ESCRITO:\n%s\n\nO QUE ELA PENSOU:\n%s' % (tem, pensou), forma, 120)[0]
    f = ' '.join(str(r.get('fato') or '').split()); return f if r.get('escrito') == 'não' and f.strip(' ."').lower() != 'nada' else ''


def agora_e():
    """O RELÓGIO DELA: o dia e a hora, na hora do dono, como uma pessoa diz. É informação, e não regra: o que fazer com a hora, ela decide"""
    t = time.localtime(); h = t.tm_hour; dia = ('segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado', 'domingo')[t.tm_wday]
    return '%s, %s, %s (%s)' % (dia, time.strftime('%d/%m/%Y', t), time.strftime('%H:%M', t), 'de madrugada' if h < 5 else 'de manhã cedo' if h < 8 else 'de manhã' if h < 12 else 'de tarde' if h < 18 else 'de noite')


def aprendi(frase, pode, lembra=(), receita=''):
    """O QUE O INTELECTO LHE DISSE, para a hora de querer: a ferramenta que lhe pareceu servir, ao ouvir. É só uma dica: quem escolhe é ela. receita = a ferramenta que a aula desta situação ensinou"""
    from fonte import ferramentas, o_que_fazer; f = ouvir.leu(frase); n = str(f.get('o_que_fazer') or ''); D = []
    if receita in pode: D.append('já aprendi a fazer isto: com "%s".' % receita)
    elif n in pode: D.append('ele %s: %s. Ao ouvir, a ferramenta que me pareceu servir foi "%s" (é uma primeira impressão: quem escolhe sou eu, olhando a lista).' % (f.get('ele'), f.get('acao'), n))
    elif n == o_que_fazer.OUTRA and f.get('ele') != 'comentou': D.append('ele %s: %s. Ao ouvir, nenhuma ferramenta me pareceu servir (é uma primeira impressão: a lista do que eu posso está logo abaixo, e se uma delas serve, é ela). O que se faz com as minhas próprias palavras, ou já está em mim, eu mesma faço, inteiro, na minha fala; o que não está ao meu alcance, eu peço ajuda.' % (f.get('ele'), f.get('acao')))
    return '\n'.join('- ' + x for x in D + ['eu lembro: ' + x for x in lembra])
