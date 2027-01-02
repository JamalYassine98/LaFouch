# PROVA DAS FICHAS (01/01): só informação entra, e nada do que o dono disse se apaga. O que já deu errado, e não volta: a bronca que levou 5 das 6 linhas da ficha dele (P7) · o pedido, a pergunta e a queixa que viravam linha
# (P8) · a ficha do jogo numa bronca sobre a demora (P74) · a mesma frase, dita de novo, que não se guardava (P61) · outro respondia primeiro, e a informação se perdia; a lista sumia se o PC religava (P63) · "esquece", que não
# era ordem para ninguém (P15) · a ficha de atendimento na conversa com ele (P1). O modelo, a bibliotecária e a nuvem são de mentira; o resto é o código de verdade.
#     python3 prova_fichas.py          a prova do código, em qualquer máquina
#     python3 prova_fichas.py mede     SÓ NO PC, com o Intelecto ligado: quanto os quatro livros acertam, em falas inventadas que não estão neles. Não toca na memória
import contextlib, copy, json, os, re, subprocess, sys, tempfile, zlib
import numpy as np
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); MEDE = sys.argv[1:] == ['mede']
if not MEDE: os.environ['STELLA_PC'] = tempfile.mkdtemp(prefix='prova_fichas_'); os.environ.pop('STELLA_TRABALHO', None)   # nunca a Central de verdade
sys.path[:0] = [L + '/work/stella']
import casa, guarda
if not MEDE: guarda.NUVEM = guarda.SoCopia()
import arrumacao, atendimento, bibliotecaria, cadernos, conversa, ficha_da_pessoa, fichas, informacao, intelecto, leitor; from intelecto import curtos, leitura, livros, modelo
casos = []; ok = 0


def caso(nome, cond, det=''):
    global ok; ok += bool(cond); casos.append(('ok    ' if cond else 'FALHA ') + nome + ('' if cond else ' — %s' % (det,)))


# ── A MEDIDA, NO PC ─────────────────────────────────────────────────────────────────────────────
FALAS = (('Eu sou canhoto', 'conta', 'quem fala', 'sim'), ('Comprei uma furadeira ontem', 'conta', 'quem fala', 'não'), ('Meu vizinho cria galinhas', 'conta', 'outra pessoa', 'sim'), ('O bolo de laranja leva quatro ovos', 'conta', 'ninguém', 'sim'),
         ('Prefiro que me responda com poucas palavras', 'conta', 'quem fala', 'sim'), ('Moro perto do rio, dá para pescar lá?', 'conta', 'quem fala', 'sim'), ('Não, a consulta é às dez', 'corrige', None, None), ('Na verdade eu gosto de jiló', 'corrige', 'quem fala', 'sim'),
         ('Mudou, agora o meu vizinho cria patos', 'corrige', 'outra pessoa', None), ('Eu já te falei que não bebo leite!', 'corrige', 'quem fala', 'sim'), ('Isso eu nunca falei', 'nega', None, None), ('Não fui eu que gostei do filme, foi você', 'nega', 'quem ouve', None),
         ('Esquece essa história da furadeira', 'manda esquecer', None, None), ('Pode apagar o que eu contei do vizinho', 'manda esquecer', None, None), ('Que lentidão, hein', 'reclama ou elogia', None, None), ('Você não entendeu nada do que eu disse', 'reclama ou elogia', None, None),
         ('De novo isso? Você repete tudo', 'reclama ou elogia', None, None), ('Adorei o jeito que você contou a história', 'reclama ou elogia', None, None), ('Por que o céu é azul?', 'pergunta', None, None), ('Quanto tempo leva para cozinhar feijão?', 'pergunta', None, None),
         ('Pesquisa um hotel na praia para mim', 'pede', None, None), ('Para de falar e me escuta', ('pede', 'reclama ou elogia'), None, None), ('Boa noite, Stella', 'conversa', None, None), ('o senhor pediu para a Stella cantar', 'pede', None, None), ('o senhor perguntou do preço do frete', 'pergunta', None, None))
DELE = ['o senhor é canhoto', 'o senhor é alérgico a mel', 'o senhor mora perto do rio', 'o senhor gosta de jiló', 'o senhor acorda cedo']
FICHAS = (('o dono', DELE, 'O senhor gosta de jiló, que eu sei!', 'Você só fala a mesma coisa, que canseira', []), ('o dono', DELE, '', 'Não é nada disso, presta atenção quando eu falo!', []), ('o dono', DELE, '', 'Faz uma receita sem mel', []), ('o dono', DELE, '', 'O que você sabe de mim?', []),
          ('o dono', DELE, '', 'Estou muito bravo com você hoje', []), ('o dono', DELE, '', 'Quem te disse que eu gosto de jiló? Eu não!', [4]), ('o dono', DELE, 'O senhor mora perto do rio, não é?', 'Não moro mais', [3]), ('o dono', DELE, 'O senhor acorda cedo?', 'Esquece isso', [5]),
          ('consulta', ['a consulta é às nove', 'a consulta é com a dentista'], '', 'A consulta mudou para as dez', [1]), ('furadeira', ['o senhor comprou uma furadeira', 'a furadeira veio sem broca'], '', 'Esquece a história da furadeira', [1, 2]),
          ('bolo de laranja', ['o bolo de laranja leva seis ovos (a Stella contou, de cabeça)', 'o bolo de laranja assa em forno médio'], '', 'São quatro ovos, e não seis', [1]), ('o dono', ['o senhor não come jiló nem berinjela', 'o senhor é canhoto'], '', 'Berinjela eu como', []))
CHIPA = ('bolo de coco: 3 ovos, 1 xícara de coco e 1 copo de leite', 'Bolo de coco: 2 ovos, 2 xícaras de coco e manteiga.')      # parecidas, e não iguais (dono 02/01)
GUARDA = (('Abacaxi', [], 'Que fruta boa, senhor!', [], 0), ('Como se faz bolo de coco?', ['pesquisar_na_internet'], 'Vou procurar.\n\nBolo de coco:\n- 2 ovos\n- 2 xícaras de coco\n- manteiga\n1. Bata tudo.\n2. Asse.\n\nQuer outra, senhor?', [('bolo de coco', CHIPA[:1])], 1),
          ('Passa de novo o bolo?', [], 'Claro, senhor: 2 ovos e coco.', [('bolo de coco', CHIPA[1:])], 0), ('Quanto está o dólar?', ['pesquisar_na_internet'], 'Está em sete mil e quinhentos guaranis, senhor.', [], 0), ('O meu violão é de doze cordas', [], 'Que lindo, senhor!', [], 1), ('Quero te contar uma coisa', [], 'Conte, senhor.', [], 0))
PARES = ((('as receitas de bolo de coco', [CHIPA[0]]), ('bolo de coco', [CHIPA[1]]), 'a mesma coisa', 'não', 0), (('violão', ['o violão do senhor tem doze cordas']), ('violão do senhor', ['o violão do senhor é de doze cordas']), 'a mesma coisa', 'não', 1),
         (('geladeira', ['a geladeira nova é prata', 'a geladeira fica ao lado do armário branco']), ('armário branco', ['o armário branco tem quatro portas']), 'uma fala da outra', 'não', 0), (('feijão', ['o feijão cozinha em quarenta minutos']), ('arroz', ['o arroz cozinha em vinte minutos']), 'coisas separadas', 'não', 0),
         (('viagem à serra', ['a viagem à serra é em março']), ('hotel da serra', ['o hotel da serra foi reservado para a viagem de abril']), None, 'sim', 0), (('o dono', ['o senhor adora pimenta']), ('o dono', ['o senhor acorda cedo', 'o senhor não suporta pimenta']), None, 'sim', 0),
         (('o dono', ['o senhor gosta de pescar']), ('o dono', ['o senhor gosta de dormir na rede', 'o senhor é canhoto']), None, 'não', 0), (('chuva', ['o senhor acha a chuva boa para dormir']), ('guarda-chuva', ['o guarda-chuva do senhor é preto']), 'coisas separadas', 'não', 0))

def mede():
    def conta(nome, L):
        certo = sum(c for c, _ in L); print('%s: %d de %d' % (nome, certo, len(L))); print(''.join('   ERROU %s\n' % d for c, d in L if not c), end='')
    R = [(f, e, intelecto.de_quem(f)) for f, *e in FALAS]; em = lambda v, e: e is None or v in (e if isinstance(e, tuple) else (e,))
    conta('o que ele faz com a fala, de quem é e se dura (de-quem-e)', [(em(r.get('a_fala'), e[0]) and em(r.get('de_quem'), e[1]) and em(r.get('dura'), e[2]), '"%s" → %s' % (f, {k: r.get(k) for k in ('a_fala', 'fato', 'de_quem', 'dura')})) for f, e, r in R])
    def saiu(nome, linhas, ouviu, disse):
        r = curtos.cuida('%sO SENHOR: "%s"' % ('ANTES, A STELLA TINHA DITO: "%s"\n' % ouviu if ouviu else '', disse), '"%s" (dia a dia › coisas)\n%s' % (nome, informacao.numeradas(linhas, '   ')), 'dia a dia › coisas', [nome], 0, len(linhas), modelo.PORTA); return sorted({n for x in r if x.get('faz') != 'guardar' for n in x.get('saem') or []}), r
    conta('corrigir e esquecer', [(n == N, '"%s" em "%s" → %s' % (disse, nome, r)) for nome, linhas, ouviu, disse, N in FICHAS for n, r in [saiu(nome, linhas, ouviu, disse)]])
    def guardou(f, usou, resp, pastas):
        L = resp.split('\n') if usou else []; diz = 'O SENHOR: "%s"\n%s' % (f, 'A STELLA (usou: %s):\n%s' % (usou[0], '\n'.join('%d| %s' % x for x in enumerate(L, 1))) if usou else 'A STELLA (de cabeça): "%s"' % resp)
        return [x for x in curtos.cuida(diz, '\n'.join('"%s" (dia a dia › receitas)\n%s' % (n, informacao.numeradas(F, '   ')) for n, F in pastas), 'dia a dia › receitas', [n for n, _ in pastas], len(L), sum(len(F) for _, F in pastas), modelo.PORTA) if x.get('ja_diz') != 'sim']
    conta('como guardar', [(len(r) == n, '"%s" → %s' % (f, r)) for f, usou, resp, pastas, n in GUARDA for r in [guardou(f, usou, resp, pastas)]])
    conta('como juntar', [(s in (None, r.get('sao')) and b == r.get('brigam') and (s is None or len(r.get('iguais') or []) == n), '"%s" e "%s" → %s' % (x[0], y[0], r)) for x, y, s, b, n in PARES for r in [curtos.duas(x, y, modelo.PORTA)]])


if MEDE: mede(); sys.exit(0)


# ── O QUE É DE MENTIRA ──────────────────────────────────────────────────────────────────────────
CX = casa.pc_central(); cadernos.na_caixa(CX)


def sentido(t):
    x = np.zeros(512, np.float32)
    for w in intelecto.lista(t): x[zlib.crc32(w.encode()) % 512] += 1
    return x / (np.linalg.norm(x) or 1)


leitor.le = lambda m, falas: np.stack([sentido(t) for t in falas]); bibliotecaria.ligado = lambda: bibliotecaria._VIVO.setdefault('intelecto', {'m': 0, 'gavetas': {}, 'regua': {}, 'aulas': None})
JUNTAR = dict(sao='coisas separadas', nome='nada', iguais=[], nao_sao_informacao=[], brigam='não', linha_da_1=0, linha_da_2=0); DIZ, LEU = {('duas-fichas', ''): JUNTAR, ('o-que-ela-ensinou', ''): dict(ha_o_que_fazer='não', fichas=[])}, []                # {(o livro, a fala): o que o modelo diz}, e as páginas que ele leu


def usa(porta=None, prazo=120):
    def anota(livro, pagina, forma, *a, **k):
        m = next(m for m in ('ouvir-o-dono', 'com-quem-fala', 'de-quem-e', 'o-que-ainda-vale', 'o-que-ela-ensinou', 'duas-fichas') if livros.aula(m)[0] == livro); r = copy.deepcopy(next(r for (l, f), r in reversed(DIZ.items()) if l == m and f in pagina))
        for x in r.get('fichas') or []: x['saem'] = [int(n) for n, t in re.findall(r'Ficha (\d+): (.*)', pagina) if t in x['saem'] or n in map(str, x['saem'])]
        LEU.append((m, pagina)); assert not set(r) - set(forma['properties']), (m, set(r) - set(forma['properties'])); return dict({k: (v.get('enum') or [''])[-1] for k, v in forma['properties'].items()}, **r), .1, 9, {}
    return anota


modelo.a_segunda = lambda: 0; modelo.usa, modelo.vivo, modelo.ligado = usa, lambda *a, **k: True, contextlib.contextmanager(lambda *a, **k: (yield))
NADA = dict(fato='nada', de_quem='ninguém', quem='nada', dura='não', vale_para='todos', cita='ninguém')
DO_SENHOR = dict(de_quem='quem fala', quem='o senhor', dura='sim')
ficha = lambda nome: next((a for a in informacao.todas() if intelecto.chave(a['assunto']) == intelecto.chave(nome)), {})


def guardar(coisa, frase='nada', linhas=(0, 0), pasta='nova', ja='não', pra='coisas'): return dict(ha_o_que_fazer='sim', fichas=[dict(coisa=coisa, pasta=pasta, faz='guardar', saem=[], de_onde='ela pesquisou' if linhas[0] else 'ele contou', da_linha=linhas[0], ate_linha=linhas[1], frase=frase, ja_diz=ja, estante='dia a dia', prateleira=pra)])


def mexe(coisa, pasta, *saem, frase='nada'):
    """corrigir (com a certa) ou esquecer: as fichas que saem, ditas pelo texto; o número, quem dá é a página"""
    return dict(ha_o_que_fazer='sim', fichas=[dict(guardar(coisa, frase, pasta=pasta)['fichas'][0], faz='corrigir' if frase != 'nada' else 'esquecer', saem=saem)])


def disse(f, a_fala, contou='nada', ficha_='nenhuma', outra='nenhuma', assunto='', respondeu='stella', mesa=('argus', 'stella'), resposta='Está bem, senhor.', guarda_=True, usou=(), **p):
    """ele fala, a Stella ouve, alguém responde, e a informação vai à ficha: as funções de verdade, na ordem da conversa"""
    DIZ.update({('ouvir-o-dono', 'dono: ' + f): dict(o_senhor='falou', o_que_ele_achou='não disse', ficha=ficha_, outra_ficha=outra, assunto_do_pedido=assunto or 'conversa', continua='novo', ele='comentou', acao='nenhuma', que_acao='nenhuma', a_linha='nenhuma', o_que_fazer='conversar'),
                ('de-quem-e', f): dict(NADA, a_fala=a_fala, **p), ('com-quem-fala', f): dict(a_todos='não')})
    if contou != 'nada': DIZ['o-que-ela-ensinou', 'O SENHOR: "%s"' % f] = guardar(assunto, contou, pasta=ficha_ if ficha_ != 'nenhuma' else 'nova')
    leitura.pela_mesa(f, respondeu, mesa, quem='dono'); leitura.anota(f); pensa = informacao.apontada(f)
    if guarda_: informacao.guarda(f, respondeu); conversa.lembra(respondeu, 'sala', '2027-01-01T12:%02d:%02d.000Z' % divmod(len(LEU), 60), f, resposta, {'degrau': 'Vontade', 'consultas': list(usou), 'assunto': [assunto or 'conversa', False], 'quem': 'dono'})
    return pensa


def arruma():
    [arrumacao.o_que_vale(n, lambda t: None) for n in arrumacao.mexidas()]


# ── SÓ INFORMAÇÃO ENTRA, E VEM A FICHA DO ASSUNTO DE AGORA ───────────────────────────────────────────────
DELE = ['o senhor é alérgico a mel', 'o senhor gosta de jiló', 'o senhor é canhoto', 'o senhor mora perto do rio', 'o senhor acorda cedo']
for l in DELE: disse(l.replace('o senhor', 'eu'), 'conta', l, fato=l, **DO_SENHOR)
disse('o jogo da fazenda tem estações', 'conta', 'o jogo da fazenda tem estações do ano', assunto='jogo da fazenda', fato='o jogo tem estações', dura='sim'); arruma()
disse('comprei uma furadeira', 'conta', 'o senhor comprou uma furadeira', assunto='furadeira', respondeu='argus', fato='o senhor comprou uma furadeira', de_quem='quem fala', quem='o senhor')
arruma(); caso('o que ele conta de si vai à ficha dele; o do assunto, à do assunto, mesmo quando outro responde primeiro (P63)', ficha('o dono').get('contou') == DELE and ficha('furadeira').get('contou') == ['o senhor comprou uma furadeira'], informacao.todas())
antes = json.dumps([a['contou'] for a in informacao.todas()]); disse('bom dia', 'conversa'); disse('e as novidades?', 'pergunta', 'o senhor perguntou das novidades')
p = disse('Você demorou demais hoje', 'reclama ou elogia', 'o senhor reclamou da demora'); disse('canta uma música', 'pede', 'o senhor pediu uma música'); arruma()
pagina = next(p for m, p in reversed(LEU) if m == 'ouvir-o-dono' and 'demorou demais' in p)
caso('pedido, pergunta e queixa não viram linha, ainda que a leitura grande os anote (P8)', json.dumps([a['contou'] for a in informacao.todas()]) == antes, antes)
caso('a bronca não traz ficha nenhuma: a do jogo, que não é dela, nem vai à mesa (P74)', p == '' and 'jogo da fazenda' not in pagina, pagina[-900:])
disse('a consulta é às nove', 'conta', 'a consulta é às nove', assunto='consulta', fato='a consulta é às nove'); arruma(); disse('a dentista atende no centro', 'conta', 'a dentista da consulta atende no centro', 'consulta', assunto='consulta', fato='x'); arruma()
a = [disse('que horas era a consulta mesmo?', 'pergunta', ficha_='consulta', outra='furadeira', assunto='consulta') for _ in (1, 2)]
caso('a mesma frase, dita de novo, leva a ficha outra vez (P61); e quando junta duas coisas, vão as duas', a[0] == a[1] and 'às nove' in a[0] and 'furadeira' in a[0], a)
caso('a fala curta, que só continua, tem na mesa a ficha do assunto de antes', 'consulta' in [x['assunto'] for x in informacao.candidatas('e a outra?')])
disse('na quinta', 'conversa', 'a festa do bairro é na quinta', assunto='festa do bairro'); arruma(); caso('a resposta curta, que só a conversa explica, entra', ficha('festa do bairro').get('contou') == ['a festa do bairro é na quinta'])
arruma()

# ── NADA DO QUE ELE DISSE SE APAGA ─────────────────────────────────────────────────────────────────
DIZ['o-que-ela-ensinou', 'que canseira'] = mexe('repetição', 'o dono', *DELE)
disse('Para de repetir, que canseira', 'corrige', fato='o senhor não quer repetição', de_quem='quem fala', quem='o senhor'); arruma()
caso('a bronca lida como correção de tudo, pelas duas leituras, não tira linha nenhuma: nenhuma fala da coisa (P7)', ficha('o dono')['contou'] == DELE and not ficha('o dono').get('sairam'), ficha('o dono'))
DIZ['o-que-ela-ensinou', 'nunca falei de jiló'] = mexe('jiló', 'o dono', 'o senhor gosta de jiló')
disse('Eu nunca falei de jiló, quem gosta é você', 'nega', fato='o senhor não contou que gosta de jiló', de_quem='quem ouve', quem='quem ouve', resposta='Anotei.'); espera = [x for x in arrumacao.lista() if x.get('mexe')]
outro = subprocess.run([sys.executable, '-B', '-c', 'import sys; sys.path.insert(0, %r); import casa, arrumacao; print(len([x for x in arrumacao.lista() if x.get("mexe")]))' % (L + '/work/stella')], capture_output=True, text=True).stdout.strip()
caso('a lista fica escrita: o PC religou, e outro programa a lê (P63)', len(espera) == 1 and outro == '1', (espera, outro)); arruma(); S = ficha('o dono').get('sairam') or []
caso('“quem gosta é você” tira a linha da ficha DELE, e ela fica guardada, ligada ao que ele disse', 'o senhor gosta de jiló' not in ficha('o dono')['contou'] and [x['linha'] for x in S] == ['o senhor gosta de jiló'] and 'nunca falei de jiló' in S[0]['por'] and not arrumacao.lista(), ficha('o dono'))
disse('gosto de jiló sim', 'conta', fato='o senhor gosta de jiló', **DO_SENHOR); caso('ele disse de novo: a linha volta', ficha('o dono')['contou'][-1] == 'o senhor gosta de jiló' and not ficha('o dono').get('sairam'), ficha('o dono'))
DIZ['o-que-ela-ensinou', 'era o que eu disse antes'] = mexe('consulta', 'consulta', 'a consulta é às dez')
disse('a consulta mudou para as dez', 'corrige', ficha_='consulta', fato='a consulta é às dez'); DIZ['o-que-ela-ensinou', 'mudou para as dez'] = mexe('consulta', 'consulta', 'a consulta é às nove', frase='a consulta é às dez'); arruma(); c1 = ficha('consulta')
caso('a correção na ficha de um ASSUNTO também vale (P63), e a linha que sai aponta a que a corrigiu', c1['contou'] == ['a dentista da consulta atende no centro', 'a consulta é às dez'] and c1['sairam'][0]['por'] == 'a consulta é às dez', c1)
disse('não, era o que eu disse antes', 'nega', ficha_='consulta'); arruma(); c2 = ficha('consulta')
caso('caiu a que corrigia: a que ela tinha tirado volta ao lugar dela', c2['contou'] == ['a consulta é às nove', 'a dentista da consulta atende no centro'] and [x['linha'] for x in c2['sairam']] == ['a consulta é às dez'], c2)
DIZ['o-que-ela-ensinou', 'pode esquecer, isso você'] = mexe('furadeira', 'furadeira', 'o senhor comprou uma furadeira')
conversa.lembra('stella', 'sala', '2027-01-01T13:00:00.000Z', 'e a furadeira?', 'O senhor comprou uma furadeira.', {'degrau': 'Vontade', 'quem': 'dono'}); disse('pode esquecer, isso você inventou', 'manda esquecer'); arruma(); caso('“pode esquecer, isso”, sem dizer a coisa e sem pasta nenhuma apontada na hora: a pasta se acha pelo que ela tinha dito (dono 02/01); e pode voltar (devolve)', ficha('furadeira')['contou'] == [] and informacao.devolve('furadeira', 'o senhor comprou uma furadeira') and ficha('furadeira')['contou'], ficha('furadeira'))

# ── O QUE ELA ENSINOU, E AS FICHAS DE ANTES ─────────────────────────────────────────────────────────
R1, R2 = 'Mancha de vinho:\n- 1 copo de água\n- 2 colheres de açúcar\n1. Molhe.\n2. Esfregue.', 'Mancha de vinho:\n- 1 copo de leite\n1. Deixe de molho.'; DIZ['o-que-ela-ensinou', 'como se tira mancha'] = guardar('mancha de vinho', linhas=(3, 7), pra='limpeza'); DIZ['o-que-ela-ensinou', 'com sal, e não com'] = mexe('mancha de vinho', 'mancha de vinho', 'Mancha de vinho:', frase='a mancha de vinho sai com sal')
disse('como se tira mancha de vinho?', 'pergunta', assunto='mancha de vinho', resposta='Vou procurar, senhor.\n\n' + R1 + '\n\nMais alguma coisa?', usou=['pesquisar_na_internet']); arruma(); e = ficha('mancha de vinho').get('contou') or ['']
caso('o que ela pesquisou entra inteiro, com a lista e os passos, e de onde veio', len(e) == 1 and e[0].startswith(R1 + ' (a Stella contou; veio de: pesquisar na internet, em '), e)
DIZ['o-que-ela-ensinou', 'outro jeito de tirar'] = guardar('mancha de vinho', linhas=(1, 3), pasta='mancha de vinho'); disse('tem outro jeito de tirar a mancha?', 'pergunta', assunto='mancha de vinho', resposta=R2, usou=['pesquisar_na_internet']); arruma(); caso('parecida não é igual: as duas ficam, na mesma pasta (dono 02/01)', len(ficha('mancha de vinho')['contou']) == 2)
DIZ['o-que-ela-ensinou', 'passa de novo a mancha'] = guardar('mancha de vinho', 'a mancha sai com vinagre e sal'); disse('passa de novo a mancha', 'pede', assunto='as receitas de mancha', resposta='Com vinagre e sal, senhor.'); arruma(); caso('o que ela disse de cabeça não se guarda, diga o que disser a leitura; e o pedido não faz pasta', len(ficha('mancha de vinho')['contou']) == 2 and not ficha('as receitas de mancha'), ficha('mancha de vinho'))
p = disse('como era a da mancha?', 'pergunta', ficha_='mancha de vinho', assunto='mancha de vinho'); caso('a pasta vem inteira, com as fichas contadas', 'com 2 fichas:' in p and 'Ficha 2: Mancha de vinho:\n   - 1 copo de leite' in p, p)
disse('é com sal, e não com açúcar', 'corrige', ficha_='mancha de vinho', fato='sai com sal', dura='sim'); arruma(); caso('e o que ela disse errado sai com a correção dele', ficha('mancha de vinho')['contou'][-1] == 'a mancha de vinho sai com sal' and len(ficha('mancha de vinho')['sairam']) == 2, ficha('mancha de vinho'))
fichas.muda(lambda F: F + [{'assunto': 'rede nova', 'oficio': 'stella', 'nomes': [], 'fatos': {}, 'em': '2026-12-31', 'de': 'viveu', 'contou': ['o senhor armou a rede nova na varanda', 'o senhor pediu silêncio', 'o vizinho do senhor cria galinhas']}])
DIZ.update({('de-quem-e', 'armou a rede'): dict(NADA, a_fala='conta', fato='x', de_quem='quem fala', quem='o senhor', dura='sim'), ('de-quem-e', 'pediu silêncio'): dict(NADA, a_fala='pede'), ('de-quem-e', 'cria galinhas'): dict(NADA, a_fala='conta', fato='x', de_quem='outra pessoa', quem='o vizinho do senhor', dura='sim')}); arruma(); r = ficha('rede nova')
caso('a ficha de antes passa uma vez pela porta de hoje: o pedido sai, o do vizinho vai à ficha dele, e o resto fica', r['contou'] == ['o senhor armou a rede nova na varanda'] and len(r['sairam']) == 2 and ficha('o vizinho do senhor')['contou'] == ['o vizinho do senhor cria galinhas (o senhor contou)'] and r['separada'], (r, arrumacao.mexidas()))

informacao.poe('a segunda receita de cuscuz', 'cuscuz com leite'); informacao.poe('as receitas de cuscuz', 'cuscuz com 9 ovos'); DIZ['o-que-ela-ensinou', 'pode esquecer o cuscuz com 9 ovos'] = mexe('cuscuz', 'a segunda receita de cuscuz', 'cuscuz com 9 ovos'); disse('pode esquecer o cuscuz com 9 ovos', 'manda esquecer'); arruma()
caso('esquecer: a ficha diz em que pasta está, ainda que a leitura escreva o nome da outra (dono 02/01)', ficha('a segunda receita de cuscuz')['contou'] == ['cuscuz com leite'] and not ficha('as receitas de cuscuz')['contou'], (ficha('a segunda receita de cuscuz'), ficha('as receitas de cuscuz')))

# ── UMA FICHA AO LADO DA OUTRA ─────────────────────────────────────────────────────────────────────
while arrumacao.mexidas(): arruma()
caso('cada ficha é posta ao lado das vizinhas uma vez, e só de novo quando muda', not arrumacao.mexidas() and any(m == 'duas-fichas' for m, _ in LEU))
par = lambda a, b, **r: [DIZ.update({('duas-fichas', '1 "%s"' % x): dict(JUNTAR, **r)}) for x in (a, b)]
par('as receitas de tapioca', 'a segunda receita de tapioca', sao='a mesma coisa', nome='Tapioca', iguais=[dict(sai=2, fica=1)], nao_sao_informacao=[3])
for n, L in (('as receitas de tapioca', ['tapioca com queijo', 'a tapioca leva queijo', 'o senhor quer a tapioca']), ('a segunda receita de tapioca', ['tapioca com coco'])):
    for l in L: informacao.poe(n, l, estante=('dia a dia', 'receitas'))
DIZ['duas-fichas', '1 "a segunda receita de tapioca"'] = dict(JUNTAR, sao='a mesma coisa', nome='Tapioca', iguais=[dict(sai=3, fica=2)], nao_sao_informacao=[4, 99]); arrumacao._as_vizinhas('a segunda receita de tapioca', None, lambda t: None); g = ficha('tapioca')
caso('a mesma coisa vira uma pasta só, com o nome da coisa e a prateleira; a igual fica uma vez, a diferente fica, e o pedido sai (dono 02/01)', sorted(g['contou']) == ['tapioca com coco', 'tapioca com queijo'] and g['grupo'] == 'receitas' and len(g['sairam']) == 2 and not ficha('as receitas de tapioca')['contou'], g)
informacao.poe('suco de uva', 'o suco de uva leva uva', estante=('saber geral', 'receitas')); caso('a prateleira mora numa estante só', ficha('suco de uva')['categoria'] == 'dia a dia', ficha('suco de uva'))
DIZ['duas-fichas', 'o senhor adorou o doce de amendoim'] = dict(JUNTAR, sao='a mesma coisa', nome='o dono', brigam='sim', linha_da_1=1, linha_da_2=1); informacao.poe('o dono', 'o senhor não come amendoim', 'quem fala'); n = ficha('o dono')['contou'].index('o senhor não come amendoim') + 1
DIZ['duas-fichas', 'o senhor adorou o doce de amendoim']['linha_da_2'] = min(n, 20) + 1; disse('adorei o doce de amendoim', 'conta', fato='o senhor adorou o doce de amendoim', **DO_SENHOR); arruma(); t = ficha_da_pessoa.leva('stella', 'oi')
caso('duas linhas que não podem ser verdade juntas ficam as duas, e quem pensa sabe que tem de perguntar a ele', 'pergunte a ele: "o senhor adorou o doce de amendoim" ou "o senhor não come amendoim"' in t and {'o senhor não come amendoim', 'o senhor adorou o doce de amendoim'} <= set(ficha('o dono')['contou']), t)
informacao.tira('o dono', ['o senhor não come amendoim'], 'ele disse'); caso('ele disse qual vale: a briga acaba', 'pergunte a ele' not in ficha_da_pessoa.leva('stella', 'oi'))

informacao.poe('encomenda', 'o senhor quer fazer uma encomenda'); DIZ['duas-fichas', '1 "encomenda"'] = dict(JUNTAR, nao_sao_informacao=[1]); arrumacao.arruma(lambda t: None)
caso('a biblioteca inteira se arruma sem ele falar; a pasta que só tem um pedido, sem vizinha, também é lida; e a volta acaba', not arrumacao.mexidas() and not ficha('encomenda')['contou'], (arrumacao.mexidas(), ficha('encomenda')))

# ── O QUE FOI DITO ─────────────────────────────────────────────────────────────────────────────────
em = lambda n: '2026-12-30T10:%02d:00.000Z' % n
for n, (q, f, r, quem) in enumerate((('stella', 'onde guardei o serrote azul?', 'No galpão, senhor.', 'dono'), ('stella', 'onde guardei o serrote azul?', 'Não sei, senhor.', 'dono'), ('argus', None, 'O gerador da oficina foi trocado.', 'dono'), ('argus', None, 'A bomba do poço parou.', 'dono'), ('argus', 'tem armação de titânio?', 'Tem sim.', 'cliente'))): conversa.lembra(q, 'sala', em(n), f, r, {'quem': quem})
import o_que_foi_dito; D = lambda t: ' '.join(o_que_foi_dito.acha(t, n=1)); a = D('o serrote azul'), D('gerador da oficina'), D('armação de titânio')
caso('um “não sei” de depois não esconde a resposta certa; o que um robô disse sozinho se acha; e o que um cliente disse não vira fala do senhor (P60)', 'galpão' in a[0] and 'gerador' in a[1] and 'um cliente disse' in a[2] and 'o senhor disse' not in a[2], a)

import datetime; o_que_foi_dito._hoje = lambda: datetime.date(2027, 1, 1); H = o_que_foi_dito._hora(em(0)).strftime('%H:%M'); D = lambda t, f='': ' '.join(o_que_foi_dito.acha(t, f)); dia = lambda t: o_que_foi_dito.o_dia(t)
caso('o dia e a hora que a fala diz: com o ano, sem ele, só o dia, ontem; e a conta que parece data não é', [dia(t) for t in ('o que eu disse em 30/12/2026 às 13:05?', 'e no 30/12?', 'no dia 30 eu falei', 'anteontem às 9h', 'leva 1/2 xícara')] == [(datetime.date(2026, 12, 30), 785), (datetime.date(2026, 12, 30), None), (datetime.date(2026, 12, 30), None), (datetime.date(2026, 12, 30), 540), (None, None)], [dia(t) for t in ('o que eu disse em 30/12/2026 às 13:05?', 'e no 30/12?', 'no dia 30 eu falei', 'anteontem às 9h', 'leva 1/2 xícara')])
caso('o que foi dito se acha pelo dia e pela hora, e sem palavra em comum (01/01)', 'serrote' in D('', 'o que eu disse em 30/12 às %s?' % H) and 'disse' in D('a conversa de 30/12') and 'serrote' in D('o serrote do dia 30'), D('', 'o que eu disse em 30/12 às %s?' % H))
caso('de um dia antes do começo do histórico, ela sabe que não tem, e desde quando tem', 'começa em 30/12' in D('', 'o que eu disse em 29/12 às 13:05?') and 'serrote' not in D('a conversa de 29/12'), D('a conversa de 29/12'))

# ── COM O DONO NÃO É ATENDIMENTO ───────────────────────────────────────────────────────────────────
atendimento.colhe([dict(area='todos', lingua='pt', para='dono', situacao='dono-elogia', categoria='x', grupo='y', resolve={'por': 'conversa', 'de': 'dono'}, colhido={'jeitos': ['sim', 'show'], 'respostas': ['Obrigado, senhor.']}), dict(area='lulinet', lingua='pt', para='cliente', situacao='pergunta-do-jogo', colhido={'jeitos': ['tem jogo da fazenda'], 'respostas': ['Jogo não, mas óculos sim!']})])
bibliotecaria.proximas = lambda *a, **k: [x['assunto'] for x in fichas.todas()]
caso('à mesa dele não vai ficha de situação nenhuma, nem com a marca dele (P1); à da escola e à do cliente, sim', atendimento.mesa('Sim', 'stella', 'dono') == [] and len(atendimento.mesa('Sim', 'stella', 'dono', None, False)) == 1 and len(atendimento.mesa('tem jogo?', 'lulinet', 'cliente')) == 1)
caso('o que ele contou nunca se acha pelo atendimento: nem um cliente, nem a reserva', all(x.get('de') != fichas.VIVEU for x in fichas.mapa()['A']) and not atendimento.do_assunto('furadeira') and fichas.acha(fichas.todas(), 'furadeira') is None)
pessoa = ficha_da_pessoa.leva('argus', '', eu=False); caso('a ficha dele, escrita para quem pensa por um robô (P75)', pessoa.startswith('COM QUEM VOCÊ FALA:\n- o senhor é alérgico a mel') and ficha_da_pessoa.leva('stella').startswith('COM QUEM EU FALO:'), pessoa)
print('\n'.join(casos)); print('prova_fichas: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
