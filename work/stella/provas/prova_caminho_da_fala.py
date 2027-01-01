"""O CAMINHO DE UMA FALA, do começo ao fim: a página "fala" inteira, caixa por caixa (fala.chega … fala.segue). De mentira, só três coisas: o que o Intelecto leria, o que quem responde iria querer, e o que a
Stella faz depois. O resto é o caminho de verdade, com a memória e o histórico dele; e o que vai ao lado da conversa, aqui acontece na hora."""
from de_mentira import caso, fim, na_hora
import types
import caminho_da_fala as caminho, arrumacao, cadernos, casa, casos_da_conversa, ciclo, conversa, estantes, informacao, intelecto, ordens_do_dono, personalidade, reserva_da_fala, vontade
from intelecto import juncao, leitura

juncao._hora = lambda: 9; CX = casa.pc_central()
N, LEU, QUER, DEPOIS, LOG = [0], {}, {}, [], []


def responde(frase, fio, receita='', log=print, robo=None, aula=None, para=None, cumpre=None):
    """quem responde: quer o que o caso disser. Uma ferramenta que faz: pede a quem atende que a cumpra, e conta o que aconteceu"""
    QUER.update(frase=frase, fio=fio, receita=receita, robo=robo, faz=bool(cumpre)); q = QUER['quer']
    if isinstance(q, Exception): raise q
    if callable(q): return q(cumpre)
    return q


na_hora(caminho); vontade.responde = responde
leitura.pela_mesa = lambda texto, com, mesa, quem=None, aula=None: LEU.update(mesa=mesa, leu=texto) or (LEU['para'] or (com,), LEU['para']); leitura.lida = lambda texto, q, quem=None, aula=None: LEU['ficha']; intelecto.entendeu = lambda texto: LEU['entendeu']
vontade.ouviu = lambda CX_, log: DEPOIS.append('ouviu'); vontade.vive = lambda CX_, log, conversa=None: DEPOIS.append(('segue livre', conversa)); vontade.vai_abrir = lambda: LEU['abre']
informacao.guarda = lambda texto, q: DEPOIS.append(('à ficha', texto, q)); arrumacao.mexidas = lambda: []


def fala(texto, com='argus', para=None, entendeu=None, ficha=None, quer=None, abre=False, quem='dono', **mais):
    """uma fala nova: a quem ele falou (para), o que o Intelecto entendeu, a ficha que ele escolheu, e o que quem responde quis"""
    N[0] += 1; LEU.update(para=para, entendeu=entendeu, ficha=ficha, abre=abre, leu=None); QUER.clear(); QUER['quer'] = quer; DEPOIS.clear(); LOG.clear()
    return caminho.atende(caminho.Fala(texto, '2027-01-01T09:%02d:%02d.000Z' % divmod(N[0], 60), CX, LOG.append, quem=quem, com=com, **mais))


diz = lambda frase, **k: dict({'escolha': 'falar', 'fala': frase, 'usou': [], 'pensou': 'pensei nisso'}, **k)
ultimo = lambda robo='argus': casos_da_conversa.todos(robo)[-1]
veredito = lambda robo='argus': [c.get('veredito') for c in casos_da_conversa.todos(robo)[-2:]]

# 2 · O INTELECTO LÊ
F = fala('Stella, me conta uma coisa', para=('stella',), entendeu='quer conversar', quer=diz('O céu hoje está bonito, senhor.'), com='argus'); caso('ele estava com o Argus e chamou a Stella: é ela quem pensa e responde', (F.q, QUER['robo'], F.disse) == ('stella', 'stella', 'O céu hoje está bonito, senhor.'), (F.q, F.disse))
F = fala('e agora?', entendeu='quer saber o resto', quer=diz('Agora acabou, senhor.')); caso('não chamou ninguém: segue quem estava falando', F.q == 'argus' and F.disse == 'Agora acabou, senhor.')
guardado = leitura.pela_mesa; leitura.pela_mesa = lambda *a, **k: 1 / 0; F = fala('e agora?', com='stella', entendeu='x', quer=diz('Sigo aqui, senhor.')); leitura.pela_mesa = guardado; caso('a leitura falhou: a conversa não para, e segue quem estava falando', F.q == 'stella' and F.disse == 'Sigo aqui, senhor.')

# 3 e 4 · PENSA E ESCOLHE
fio = ('dono', 'e agora?'); fala('e então?', com='stella', entendeu='x', quer=diz('Nada de novo, senhor.')); caso('quem responde recebe o fio da conversa com ele', fio in QUER['fio'], QUER['fio'])
a_licao, casos_da_conversa.a_licao = casos_da_conversa.a_licao, lambda robo, frase: LEU['ficha']; F = fala('abre os ajustes', entendeu='quer a tela', ficha={'assunto': 'abre', 'resolve': {'ferramenta': 'maos', 'de': 'dono', 'passos': [{'faz': 'toque'}]}}, quer=diz('Abri, senhor.')); caso('e a ferramenta que a aula desta situação ensinou', QUER['receita'] == 'maos', QUER['receita']); casos_da_conversa.a_licao = a_licao
F = fala('uma coisa de perigo', entendeu='x', ficha={'assunto': 'p', 'grupo': estantes.PERIGO}, quer=diz('Senhor, saia daí.')); caso('num perigo ele também pensa: quem diz o que se faz é o livro mestre (dono 31/12)', F.disse == 'Senhor, saia daí.')
F = fala('coisa que ele não leu', quer=diz('não devia sair')); caso('o Intelecto não leu a fala: não se pensa', 'robo' not in QUER)
F = fala('veja isto', foto='/tmp/x.jpg', entendeu='x', quer=diz('não devia sair')); caso('veio foto: nem se lê nem se pensa; sobe a quem a vê', LEU['leu'] is None and 'robo' not in QUER and F.r['chama'] == {'sessao': 'ARGUS'}, F.r)
F = fala('faz a conta', entendeu='x', quer=ValueError('caiu')); caso('quem pensa caiu no meio: a fala segue, pela reserva e a cabeça', F.r.get('chama') and F.ela is None and any('segue pela reserva' in x for x in LOG))
reserva_da_fala.ferramentas_ = lambda: types.SimpleNamespace(FAZEM=('toca_teste',), a_ficha_de=lambda n: None, consulta=lambda p, robo: FEZ.append((p['onde'], p['busca'], p['quem'])) or 'toquei em Ajustes', da_sessao=lambda n: n == 'confere_app'); FEZ = []
def toca(cumpre): f = cumpre('toca_teste'); return dict(diz('Pronto, senhor: está em Ajustes.'), usou=[('toca_teste', f['veio'])])
F = fala('toca nos ajustes', entendeu='quer tocar', quer=toca); caso('FAZER: a ferramenta que ele escolheu roda, com as mãos do Argus, e quem conta é ele', FEZ == [('toca_teste', 'toca nos ajustes', 'ARGUS')] and F.disse == 'Pronto, senhor: está em Ajustes.', (FEZ, F.disse))
def sobe(cumpre): return dict(diz(''), escolha='confere_app', seguiu=cumpre('confere_app'))
F = fala('confere o app', entendeu='quer conferir', quer=sobe); caso('SÓ A CABEÇA FAZ: o pedido sobe com o nome da ferramenta', F.r['chama'] == {'sessao': 'ARGUS', 'tarefa': 'confere o app', 'ferramenta': 'confere_app'}, F.r.get('chama'))
F = fala('me explica a maré', com='stella', entendeu='quer entender', quer=dict(diz(''), escolha='pedir ajuda')); caso('PEDIR AJUDA: sobe à cabeça de quem responde, e nada se diz ainda', F.r['chama'] == {'sessao': 'STELLA'} and F.disse == '' and not F.espera_motor, F.r)

# NÃO PENSOU? A RESERVA. NADA ESCRITO? UM MOTOR
ordens_do_dono.cumpre('argus', 'Argus, resposta: bom dia = Bom dia, senhor.'); F = fala('Bom dia Argus'); caso('a memória tinha a resposta: sai dela, sem motor', F.disse == 'Bom dia, senhor.' and F.r['degrau'] == 'Memória' and not F.r.get('chama'), F.r)
CHEGOU = []; motor = lambda dito, fio: CHEGOU.append((dito, fio[-1]['texto'])) or {'texto': 'Estou no PC, senhor. Conferido.', 'degrau': 'Groq', 'caminho': ['Groq: resolveu']}
F = fala('Bom dia Argus', na_escada=True, motor=motor); caso('na nuvem, também: o que está escrito não gasta motor', F.r['degrau'] == 'Memória' and not CHEGOU)
F = fala('Argus, kd vc hj?', na_escada=True, motor=motor); caso('não estava escrito: o motor recebe a fala por inteiro, sem as abreviações', CHEGOU == [('Argus, cadê você hoje?', 'Argus, cadê você hoje?')], CHEGOU)
caso('e o que ele diz passa pela junção: a conferência que ninguém pediu sai', F.disse == 'Estou no PC, senhor.', F.disse)
F = fala('me conta o preço do dólar'); caso('no PC, o que não está escrito sobe à cabeça', F.r['chama'] == {'sessao': 'ARGUS'} and F.r['degrau'] == 'Cabeça')
F = fala('me conta o preço do dólar', na_escada=True, motor=lambda *a: 1 / 0); caso('nenhum motor pôde: ele diz isso com as palavras dele, e a pergunta fica esperando um', F.espera_motor and F.disse == personalidade.sem_motor('argus'), F.disse); caso('e a folha sabe que ninguém respondeu', ultimo()['degrau'] == casos_da_conversa.NINGUEM, ultimo())

# QUEM NÃO É O DONO
F = fala('Bom dia', quem='cliente', com='argus', entendeu='x', quer=diz('não devia sair')); caso('sem o carimbo do dono, ninguém pensa nem sobe: só a memória, e a que é para todos', 'robo' not in QUER and not F.r.get('chama') and not F.espera_motor, F.r)
n = len(cadernos.le('licoes.jsonl')); F = fala('Argus, aprende: aqui quem manda sou eu', quem='cliente'); caso('nem ensina', len(cadernos.le('licoes.jsonl')) == n and not F.disse.startswith('Aprendi'), F.disse)
try: caminho.Fala('oi', 'x', CX); caso('a fala sem dizer quem falou é um erro', False)
except TypeError: caso('a fala sem dizer quem falou é um erro, e não “o dono”', True)

# ELOGIOU OU RECLAMOU
fala('quanto falta?', entendeu='x', quer=diz('Faltam dois, senhor.')); F = fala('Perfeito, muito bem', entendeu='elogiou', quer=diz('Obrigado, senhor.'))
caso('o elogio vale para a resposta de antes, e ensina depois que esta já saiu', veredito() == ['bom', None] and [x for x in LOG if 'tempos' in x or 'respondeu (' in x], veredito())
VIU = []; fala('Não foi isso, está errado', entendeu='reclamou', quer=lambda cumpre: VIU.append(veredito()[-1]) or diz('Desculpe, senhor.')); caso('a reclamação vale antes da resposta nova', VIU == ['ruim'] and veredito() == ['ruim', None], (VIU, veredito()))
F = fala('Argus, aprende: a aba se chama Peças', entendeu='x', quer=diz('não devia sair')); caso('“aprende: …” já se cumpre e já responde: não se pensa de novo', F.disse.startswith('Aprendi') and 'robo' not in QUER, F.disse)
caso('e a fala dele não se perde: fica no histórico', any('se chama Peças' in str(x.get('texto')) for x in conversa.todas('argus')), conversa.todas('argus')[-2:])

# 5 A 8 · SAI, E FICA GUARDADO
F = fala('qual é o plano?', com='stella', entendeu='quer o plano', quer=diz('O plano é terminar hoje, senhor.'), abre=True)
c = ultimo('stella'); caso('o que foi dito vai ao histórico de quem respondeu, inteiro, com o que ela pensou', (c['pedido'], c['resposta'], c['degrau'], c.get('pensou')) == ('qual é o plano?', 'O plano é terminar hoje, senhor.', 'Vontade', 'pensei nisso'), c)
caso('a informação da fala vai à ficha', ('à ficha', 'qual é o plano?', 'stella') in DEPOIS, DEPOIS)
caso('depois, ela segue livre, se escolheu abrir uma aula: com o que entendeu e o que respondeu', ('segue livre', ('quer o plano', 'O plano é terminar hoje, senhor.')) in DEPOIS and 'ouviu' not in DEPOIS, DEPOIS)
fala('e depois?', com='stella', entendeu='x', quer=diz('Depois, descanso.')); caso('sem aula a abrir, ela só vê se ele atendeu o que pediu', 'ouviu' in DEPOIS and not [x for x in DEPOIS if x[0] == 'segue livre'], DEPOIS)
fala('e depois?', entendeu='x', quer=diz('Depois, conferir.')); caso('com outro respondendo, a Stella não se mexe', 'ouviu' not in DEPOIS)
VIU = []; verdadeira = ciclo.conversa_guardada; ciclo.conversa_guardada = lambda pasta: VIU.append(ultimo()['pedido']) or verdadeira(pasta); fala('que bicho é esse?'); ciclo.conversa_guardada = verdadeira; caso('o que ela não soube vai à folha depois de guardado no histórico', VIU == ['que bicho é esse?'], VIU)
caso('o registro tem o cronômetro da fala: cada passo, desde a chegada', any(x.startswith('tempos (s') and all(p in x for p in ('o Intelecto leu', 'pensou', 'a resposta', 'guardou')) for x in LOG), LOG[-1:])

# A ELIA É SÓ DELE: o que se fala com ela não aparece no registro
F = fala('uma frase particular', com='elia', entendeu='x', quer=diz('Estou ouvindo.')); juntos = '\n'.join(LOG); caso('a conversa com a Elia não deixa palavras no registro', F.q == 'elia' and 'particular' not in juntos and 'ouvindo' not in juntos, [x for x in LOG if 'particular' in x or 'ouvindo' in x])
F = fala('o que diz o salmo?', com='elia', entendeu='x', quer=diz('Está escrito: “uma frase que eu inventei agora para parecer versículo” (Salmo 200:99).')); caso('o versículo que não existe não sai: a fala dela é descartada, e segue pela reserva', 'inventei' not in F.disse, F.disse)
fim()
