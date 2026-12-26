"""O SUPER TESTE (dono 15/12 08:47: "faça um super teste de 5000 perguntas"): frases NOVAS, geradas por moldes gramaticais, em que CADA PALAVRA tem a
classe conhecida — por isso o gabarito é certo por construção (ninguém escreve 5000 gabaritos à mão sem errar).
Português do Brasil e espanhol da América Latina, metade de cada. O vocabulário e os moldes estão aqui, num lugar só.
Uso (treina.py): `aula 01 super` → gerar(5000, livros) devolve a prova; cada pergunta leva o molde, as classes e se o livro cita a palavra.
NÃO é a fala dos clientes (essa é a colheita, o teste final de 40 frases): é a prova do CONCEITO — todas as formas de frase, todas as classes de
nome, o que não é nome — com muito mais volume do que qualquer prova escrita à mão."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a prova da situação sai da memória)
import random, re
sys.path.insert(0, casa.escola()); import medir   # as situações da escola vêm da MEMÓRIA (medir.situacoes)

# ---------- vocabulário: (singular, plural, gênero) por classe de nome; m, f ou mf ----------
PT = {
 'pessoa': [('cliente', 'clientes', 'mf'), ('vendedor', 'vendedores', 'm'), ('vendedora', 'vendedoras', 'f'), ('gerente', 'gerentes', 'mf'), ('técnico', 'técnicos', 'm'),
            ('motoboy', 'motoboys', 'm'), ('freguês', 'fregueses', 'm')],
 'objeto': [('lente', 'lentes', 'f'), ('armação', 'armações', 'f'), ('estojo', 'estojos', 'm'), ('caixa', 'caixas', 'f'), ('pacote', 'pacotes', 'm'), ('recibo', 'recibos', 'm'),
            ('relatório', 'relatórios', 'm'), ('óculos', 'óculos', 'm'), ('estoque', 'estoques', 'm'), ('cartão', 'cartões', 'm')],
 'lugar': [('loja', 'lojas', 'f'), ('tela', 'telas', 'f'), ('sala', 'salas', 'f'), ('balcão', 'balcões', 'm'), ('vitrine', 'vitrines', 'f'), ('depósito', 'depósitos', 'm')],
 'acao': [('entrega', 'entregas', 'f'), ('venda', 'vendas', 'f'), ('troca', 'trocas', 'f'), ('conserto', 'consertos', 'm'), ('ajuda', 'ajudas', 'f'), ('pedido', 'pedidos', 'm'),
          ('compra', 'compras', 'f'), ('visita', 'visitas', 'f'), ('devolução', 'devoluções', 'f'), ('pagamento', 'pagamentos', 'm'), ('consulta', 'consultas', 'f'), ('ajuste', 'ajustes', 'm')],
 'ideia': [('preço', 'preços', 'm'), ('prazo', 'prazos', 'm'), ('desconto', 'descontos', 'm'), ('problema', 'problemas', 'm'), ('dúvida', 'dúvidas', 'f'), ],
 'sentimento': [('alegria', 'alegrias', 'f'), ('medo', 'medos', 'm'), ('saudade', 'saudades', 'f'), ('raiva', 'raivas', 'f')],
 'fenomeno': [('chuva', 'chuvas', 'f'), ('vento', 'ventos', 'm'), ('calor', 'calores', 'm')],
}
ES = {
 'pessoa': [('cliente', 'clientes', 'mf'), ('vendedor', 'vendedores', 'm'), ('vendedora', 'vendedoras', 'f'), ('gerente', 'gerentes', 'mf'), ('técnico', 'técnicos', 'm'),
            ('motoquero', 'motoqueros', 'm'), ('cajero', 'cajeros', 'm')],
 'objeto': [('lente', 'lentes', 'f'), ('armazón', 'armazones', 'm'), ('estuche', 'estuches', 'm'), ('caja', 'cajas', 'f'), ('paquete', 'paquetes', 'm'), ('recibo', 'recibos', 'm'),
            ('informe', 'informes', 'm'), ('anteojos', 'anteojos', 'm!'), ('inventario', 'inventarios', 'm'), ('tarjeta', 'tarjetas', 'f')],   # 'm!' = só no plural
 'lugar': [('tienda', 'tiendas', 'f'), ('pantalla', 'pantallas', 'f'), ('sala', 'salas', 'f'), ('mostrador', 'mostradores', 'm'), ('vitrina', 'vitrinas', 'f'), ('depósito', 'depósitos', 'm')],
 'acao': [('entrega', 'entregas', 'f'), ('venta', 'ventas', 'f'), ('cambio', 'cambios', 'm'), ('arreglo', 'arreglos', 'm'), ('ayuda', 'ayudas', 'f'), ('pedido', 'pedidos', 'm'),
          ('compra', 'compras', 'f'), ('visita', 'visitas', 'f'), ('devolución', 'devoluciones', 'f'), ('pago', 'pagos', 'm'), ('consulta', 'consultas', 'f'), ('ajuste', 'ajustes', 'm')],
 'ideia': [('precio', 'precios', 'm'), ('plazo', 'plazos', 'm'), ('descuento', 'descuentos', 'm'), ('problema', 'problemas', 'm'), ('duda', 'dudas', 'f'), ],
 'sentimento': [('alegría', 'alegrías', 'f'), ('miedo', 'miedos', 'm'), ('nostalgia', 'nostalgias', 'f'), ('rabia', 'rabias', 'f')],
 'fenomeno': [('lluvia', 'lluvias', 'f'), ('viento', 'vientos', 'm'), ('calor', 'calores', 'm')],
}
# verbos que combinam com a classe do sujeito: (singular, plural)
VPT = {'pessoa': [('chegou', 'chegaram'), ('saiu', 'saíram'), ('voltou', 'voltaram'), ('ligou', 'ligaram')],
       'objeto': [('chegou', 'chegaram'), ('quebrou', 'quebraram'), ('acabou', 'acabaram')],
       'lugar': [('abriu', 'abriram'), ('fechou', 'fecharam'), ('mudou', 'mudaram')],
       'acao': [('atrasou', 'atrasaram'), ('mudou', 'mudaram'), ('acabou', 'acabaram'), ('chegou', 'chegaram')],
       'ideia': [('mudou', 'mudaram'), ('subiu', 'subiram'), ('acabou', 'acabaram')],
       'sentimento': [('voltou', 'voltaram'), ('acabou', 'acabaram'), ('mudou', 'mudaram')],
       'fenomeno': [('chegou', 'chegaram'), ('acabou', 'acabaram'), ('voltou', 'voltaram')],
       'nome': [('chegou', 'chegaram'), ('saiu', 'saíram'), ('voltou', 'voltaram'), ('ligou', 'ligaram')],
       'sistema': [('respondeu', 'responderam'), ('terminou', 'terminaram'), ('voltou', 'voltaram')]}
VES = {'pessoa': [('llegó', 'llegaron'), ('salió', 'salieron'), ('volvió', 'volvieron'), ('llamó', 'llamaron')],
       'objeto': [('llegó', 'llegaron'), ('falló', 'fallaron'), ('salió', 'salieron')],
       'lugar': [('abrió', 'abrieron'), ('cerró', 'cerraron'), ('cambió', 'cambiaron')],
       'acao': [('cambió', 'cambiaron'), ('terminó', 'terminaron'), ('llegó', 'llegaron')],
       'ideia': [('cambió', 'cambiaron'), ('subió', 'subieron'), ('terminó', 'terminaron')],
       'sentimento': [('volvió', 'volvieron'), ('terminó', 'terminaron'), ('cambió', 'cambiaron')],
       'fenomeno': [('llegó', 'llegaron'), ('terminó', 'terminaron'), ('volvió', 'volvieron')],
       'nome': [('llegó', 'llegaron'), ('salió', 'salieron'), ('volvió', 'volvieron'), ('llamó', 'llamaron')],
       'sistema': [('respondió', 'respondieron'), ('terminó', 'terminaron'), ('volvió', 'volvieron')]}
NOMES = ['Marta', 'Paulo', 'Lúcia', 'Diego', 'Carla', 'Hugo', 'Elisa', 'Bruno', 'Sara', 'Tomás', 'Nina', 'Caio']
SISTEMAS = ['Argus', 'Titan', 'Lulinet', 'Laulinet', 'Elia', 'Semp']
# adjetivos: (m sg, f sg, m pl, f pl)
APT = [('novo', 'nova', 'novos', 'novas'), ('bonito', 'bonita', 'bonitos', 'bonitas'), ('caro', 'cara', 'caros', 'caras'), ('leve', 'leve', 'leves', 'leves'),
       ('grande', 'grande', 'grandes', 'grandes'), ('forte', 'forte', 'fortes', 'fortes'), ('azul', 'azul', 'azuis', 'azuis')]
AES = [('nuevo', 'nueva', 'nuevos', 'nuevas'), ('lindo', 'linda', 'lindos', 'lindas'), ('caro', 'cara', 'caros', 'caras'), ('liviano', 'liviana', 'livianos', 'livianas'),
       ('grande', 'grande', 'grandes', 'grandes'), ('fuerte', 'fuerte', 'fuertes', 'fuertes'), ('azul', 'azul', 'azules', 'azules')]
TEMPO = {'pt': ['hoje', 'ontem', 'amanhã', 'cedo', 'tarde', 'agora', 'depois'], 'es': ['hoy', 'ayer', 'mañana', 'temprano', 'tarde', 'ahora', 'después']}
MODO = {'pt': ['bem', 'mal', 'devagar', 'depressa', 'baixo'], 'es': ['bien', 'mal', 'despacio', 'rápido', 'bajo']}
VMODO = {'pt': [('respondeu', 'responderam'), ('falou', 'falaram'), ('andou', 'andaram'), ('trabalhou', 'trabalharam')], 'es': [('contestó', 'contestaron'), ('habló', 'hablaron'), ('caminó', 'caminaron'), ('trabajó', 'trabajaron')]}
V1PL = {'pt': ['chegamos', 'voltamos', 'saímos', 'ligamos'], 'es': ['llegamos', 'volvimos', 'salimos', 'llamamos']}
PRON = {'pt': [('ele', 'm', 's'), ('ela', 'f', 's'), ('eles', 'm', 'p'), ('elas', 'f', 'p')], 'es': [('él', 'm', 's'), ('ella', 'f', 's'), ('ellos', 'm', 'p'), ('ellas', 'f', 'p')]}
VPRON = {'pt': [('chegou', 'chegaram'), ('saiu', 'saíram'), ('voltou', 'voltaram')], 'es': [('llegó', 'llegaron'), ('salió', 'salieron'), ('volvió', 'volvieron')]}
FICOU = {'pt': ('ficou', 'ficaram'), 'es': ('quedó', 'quedaron')}
NUM = {'pt': [('dois', 'duas'), ('três', 'três'), ('quatro', 'quatro'), ('cinco', 'cinco'), ('seis', 'seis'), ('dez', 'dez')], 'es': [('dos', 'dos'), ('tres', 'tres'), ('cuatro', 'cuatro'), ('cinco', 'cinco'), ('seis', 'seis'), ('diez', 'diez')]}
IMP = {'pt': ['confere', 'mostra', 'guarda', 'manda'], 'es': ['revisá', 'mostrame', 'guardá', 'mandá']}
V1 = {'pt': ['comprei', 'vendemos', 'guardei', 'separei'], 'es': ['compré', 'vendimos', 'guardé', 'separé']}
QUERO = {'pt': ['quero', 'preciso de'], 'es': ['quiero', 'necesito']}
ART = {'pt': {'d': {('m', 's'): 'o', ('f', 's'): 'a', ('m', 'p'): 'os', ('f', 'p'): 'as'}, 'i': {('m', 's'): 'um', ('f', 's'): 'uma', ('m', 'p'): 'uns', ('f', 'p'): 'umas'}},
       'es': {'d': {('m', 's'): 'el', ('f', 's'): 'la', ('m', 'p'): 'los', ('f', 'p'): 'las'}, 'i': {('m', 's'): 'un', ('f', 's'): 'una', ('m', 'p'): 'unos', ('f', 'p'): 'unas'}}}
# "armação de metal": cabeça + nome que a completa (os dois são substantivos)
DE = {'pt': {'armação': ['metal', 'acetato'], 'óculos': ['grau', 'sol'], 'estojo': ['couro'], 'caixa': ['papelão'], 'lente': ['contato'], 'vitrine': ['vidro'], 'pacote': ['papel']},
      'es': {'armazón': ['metal', 'acetato'], 'anteojos': ['sol', 'lectura'], 'estuche': ['cuero'], 'caja': ['cartón'], 'lente': ['contacto'], 'vitrina': ['vidrio'], 'paquete': ['papel']}}
MOLDES = ['sujeito+verbo+tempo', 'nome+ordem+coisa', 'quero+coisa+adjetivo', 'verbo+número+coisa', 'nome+verbo+tempo', 'coisa de coisa+verbo', 'preciso de+coisa', 'duas coisas+verbo',
          'sem nome: pronome+verbo+tempo', 'sem nome: verbo+tempo', 'sem nome: pronome+verbo+como', 'sem nome: pronome+ficou+adjetivo',
          'coisa+prep+coisa', 'duas orações com conjunção', 'ordinal+coisa+verbo', 'coisa+adjetivo+verbo']
ORD = {'pt': [('primeiro', 'primeira'), ('segundo', 'segunda'), ('terceiro', 'terceira'), ('quarto', 'quarta')], 'es': [('primero', 'primera'), ('segundo', 'segunda'), ('tercero', 'tercera'), ('cuarto', 'cuarta')]}
PREP = {'pt': ['com', 'para', 'sem', 'sobre'], 'es': ['con', 'para', 'sin', 'sobre']}
CONJ = {'pt': ['e', 'mas', 'ou'], 'es': ['y', 'pero', 'o']}


def _forma(lg, e, pl):
    """(palavra, gênero, número) de um substantivo; o gênero 'mf' sorteia."""
    return e[1] if pl else e[0]


def _um(R, lg, cls, so_obj=False):
    e = R.choice(LEX[lg][cls]); g = e[2].rstrip('!'); so_pl = e[2].endswith('!')
    if g == 'mf': g = R.choice('mf')
    return e, g, so_pl


def _caso(R, lg, cls, pl=None):
    e, g, so_pl = _um(R, lg, cls)
    pl = True if so_pl else (R.random() < 0.4 if pl is None else pl)
    return e[1] if pl else e[0], g, 'p' if pl else 's'


def _adj(R, lg, g, n):
    a = R.choice(APT if lg == 'pt' else AES)
    return a[(2 if n == 'p' else 0) + (1 if g == 'f' else 0)]


def _art(R, lg, g, n):
    return ART[lg][R.choice('di')][(g, n)]


def _verbo(R, lg, cls, n):
    v = R.choice((VPT if lg == 'pt' else VES)[cls]); return v[1 if n == 'p' else 0]


LEX = {'pt': PT, 'es': ES}


def uma(R, lg, molde):
    """Uma frase do molde, com o gabarito (os substantivos, na ordem em que aparecem) e as classes usadas."""
    cls_lista = ['pessoa', 'objeto', 'lugar', 'acao', 'ideia', 'sentimento', 'fenomeno']
    if molde == 0:    # o cliente chegou hoje
        c = R.choice(cls_lista); w, g, n = _caso(R, lg, c)
        return '%s %s %s %s' % (_art(R, lg, g, n), w, _verbo(R, lg, c, n), R.choice(TEMPO[lg])), [w], [c]
    if molde == 1:    # Marta, confere o preço
        nome = R.choice(NOMES); c = R.choice(['objeto', 'acao', 'ideia']); w, g, n = _caso(R, lg, c)
        return '%s, %s %s %s' % (nome, R.choice(IMP[lg]), _art(R, lg, g, n), w), [nome, w], ['nome', c]
    if molde == 2:    # quero uma lente nova / preciso de lentes novas
        c = 'objeto'; w, g, n = _caso(R, lg, c); q = R.choice(QUERO[lg]); adj = _adj(R, lg, g, n)
        art = '' if n == 'p' and R.random() < .5 else _art(R, lg, g, n) + ' '
        return '%s %s%s %s' % (q, art, w, adj), [w], [c]
    if molde == 3:    # comprei duas lentes
        c = R.choice(['objeto', 'objeto', 'acao']); e, g, so_pl = _um(R, lg, c); w = e[1]
        num = R.choice(NUM[lg]); num = num[1] if g == 'f' else num[0]
        return '%s %s %s' % (R.choice(V1[lg]), num, w), [w], [c]
    if molde == 4:    # Marta chegou ontem / Argus respondeu agora
        if R.random() < .5: nome, c = R.choice(NOMES), 'nome'
        else: nome, c = R.choice(SISTEMAS), 'sistema'
        return '%s %s %s' % (nome, _verbo(R, lg, c, 's'), R.choice(TEMPO[lg])), [nome], [c]
    if molde == 5:    # a armação de metal chegou
        cab = R.choice(list(DE[lg])); e = next(x for c in LEX[lg].values() for x in c if x[0] == cab)
        g = e[2].rstrip('!'); g = R.choice('mf') if g == 'mf' else g; so_pl = e[2].endswith('!'); pl = so_pl or R.random() < .4
        w = e[1] if pl else e[0]; n = 'p' if pl else 's'; c2 = R.choice(DE[lg][cab])
        return '%s %s de %s %s' % (_art(R, lg, g, n), w, c2, _verbo(R, lg, 'objeto' if cab != 'vitrine' else 'lugar', n)), [w, c2], ['objeto', 'de+nome']
    if molde == 6:    # preciso de ajuda
        c = R.choice(['acao', 'acao', 'ideia', 'sentimento', 'objeto']); w, g, n = _caso(R, lg, c)
        art = R.choice(['', _art(R, lg, g, n) + ' ']) if n == 'p' or c != 'objeto' else _art(R, lg, g, n) + ' '
        return '%s %s%s' % (R.choice(QUERO[lg]), art, w), [w], [c]
    if molde == 7:    # o preço e o prazo mudaram
        c = R.choice(['ideia', 'acao', 'objeto', 'lugar', 'sentimento']); a = _caso(R, lg, c, False); b = _caso(R, lg, c, False)
        if a[0] == b[0]: return None
        v = _verbo(R, lg, c, 'p')
        return '%s %s %s %s %s %s' % (_art(R, lg, a[1], 's'), a[0], 'e' if lg == 'pt' else 'y', _art(R, lg, b[1], 's'), b[0], v), [a[0], b[0]], [c, c]
    mais = lambda ja: (' ' + R.choice([t for t in TEMPO[lg] if t != ja])) if R.random() < .5 else ''
    if molde == 8:    # ele chegou cedo (hoje)
        p = R.choice(PRON[lg]); v = R.choice(VPRON[lg])[1 if p[2] == 'p' else 0]; t = R.choice(TEMPO[lg])
        return '%s %s %s%s' % (p[0], v, t, mais(t)), [], ['-']
    if molde == 9:    # voltamos amanhã (cedo)
        t = R.choice(TEMPO[lg]); return '%s %s%s' % (R.choice(V1PL[lg]), t, mais(t)), [], ['-']
    if molde == 10:   # ela respondeu bem (hoje)
        p = R.choice(PRON[lg]); v = R.choice(VMODO[lg])[1 if p[2] == 'p' else 0]
        return '%s %s %s%s' % (p[0], v, R.choice(MODO[lg]), mais('')), [], ['-']
    if molde == 12:   # quero o estojo com a lente / guardei as lentes sem o estojo
        c1 = R.choice(['objeto', 'objeto', 'acao']); a1 = _caso(R, lg, c1); c2 = R.choice(['objeto', 'lugar', 'ideia']); a2 = _caso(R, lg, c2, False)
        if a1[0] == a2[0]: return None
        p = R.choice(PREP[lg]); ini = R.choice(QUERO[lg] + V1[lg])
        return '%s %s %s %s %s %s' % (ini, _art(R, lg, a1[1], a1[2]), a1[0], p, _art(R, lg, a2[1], a2[2]), a2[0]), [a1[0], a2[0]], [c1, c2]
    if molde == 13:   # a lente chegou mas o estojo atrasou
        c1 = R.choice(['objeto', 'acao', 'lugar']); c2 = R.choice(['objeto', 'acao', 'ideia']); a1 = _caso(R, lg, c1); a2 = _caso(R, lg, c2)
        if a1[0] == a2[0]: return None
        return '%s %s %s %s %s %s %s' % (_art(R, lg, a1[1], a1[2]), a1[0], _verbo(R, lg, c1, a1[2]), R.choice(CONJ[lg]), _art(R, lg, a2[1], a2[2]), a2[0], _verbo(R, lg, c2, a2[2])), [a1[0], a2[0]], [c1, c2]
    if molde == 14:   # o primeiro cliente chegou / a segunda entrega atrasou
        c = R.choice(['pessoa', 'objeto', 'acao', 'lugar']); w, g, n = _caso(R, lg, c, False); o = R.choice(ORD[lg]); o = o[1] if g == 'f' else o[0]
        d = 'o' if lg == 'pt' else 'el'; art = _art(R, lg, g, 's') if R.random() < .7 else _art(R, lg, g, n)
        return '%s %s %s %s' % (_art(R, lg, g, 's'), o, w, _verbo(R, lg, c, 's')), [w], [c]
    if molde == 15:   # a lente nova chegou
        c = R.choice(['objeto', 'objeto', 'acao', 'lugar']); w, g, n = _caso(R, lg, c); a1 = _adj(R, lg, g, n)
        return '%s %s %s %s' % (_art(R, lg, g, n), w, a1, _verbo(R, lg, c, n)), [w], [c]
    if molde == 11:   # ela ficou bonita (hoje)
        p = R.choice(PRON[lg]); a = _adj(R, lg, p[1], p[2]); return '%s %s %s%s' % (p[0], FICOU[lg][1 if p[2] == 'p' else 0], a, mais('')), [], ['-']


def _classe_do_token(lg, chave, frase, subs):
    """O gabarito da aula (por construção): as palavras da frase que pertencem à classe pedida, na ordem em que aparecem. Cada lista vem do vocabulário do gerador."""
    toks = re.findall(r"[\wáéíóúâêôãõçñü]+", frase, flags=re.I)
    if chave == 'substantivos': return subs
    art = set(ART[lg]['d'].values()) | set(ART[lg]['i'].values())
    adj = {x for a in (APT if lg == 'pt' else AES) for x in a}
    num = {x for a in NUM[lg] for x in a} | {x for a in ORD[lg] for x in a}
    adv = set(TEMPO[lg]) | set(MODO[lg])
    cj = set(CONJ[lg])
    pr = set(PREP[lg]) | {'de'}
    alvo = {'artigos': art, 'adjetivos': adj, 'numerais': num, 'adverbios': adv, 'preposicoes': pr, 'conjuncoes': cj}[chave]
    nomes = {x.lower() for x in subs}
    return [t for t in toks if t.lower() in alvo and t.lower() not in nomes]


def gerar(n, livros, provas, semente=15, lg_lista=('pt', 'es'), chave='substantivos'):
    """n frases NOVAS (metade de cada língua, todos os moldes em partes iguais). Fora: o que já está no livro ou em qualquer prova escrita."""
    R = random.Random(semente); norm = lambda s: re.sub(r'[\[\]"]', '', s.lower()); visto = set(); saida = []
    gram = lambda t: [' '.join(w[i:i + 4]) for w in [norm(t).split()] for i in range(len(w) - 3)]
    usadas = {norm(p) for p in provas}
    por = n // len(lg_lista)
    for lg in lg_lista:
        livro = norm(livros[lg]); falas = 0; vazias = 0; vivos = list(range(len(MOLDES))); falhas = {m: 0 for m in vivos}
        while falas < por and vivos:
            m = R.choice(vivos); r = uma(R, lg, m)
            if not r: continue
            frase, subs, cls = r
            if re.search(r'\b(de|em) (o|a|os|as)\b|\bde el\b', frase): continue   # "de o estoque" não existe: a frase agramatical não entra na prova
            frase = frase[0].upper() + frase[1:] if frase.split()[0] in NOMES + SISTEMAS else frase
            k = norm(frase)
            if k in visto or k in usadas or any(g in livro for g in gram(frase)):
                falhas[m] += 1
                if falhas[m] > 400: vivos.remove(m)    # esse molde não tem mais frase nova
                continue
            gab = _classe_do_token(lg, chave, frase, subs)
            if not gab:
                if vazias >= max(1, int(por * .25)): continue   # no máximo 1/4 de frases SEM a classe pedida (para ele também aprender a dizer "nenhum")
                vazias += 1
            visto.add(k); falas += 1
            saida.append({'frase': frase, 'lingua': lg, 'gabarito': {chave: _classe_do_token(lg, chave, frase, subs)}, 'molde': MOLDES[m], 'classes': cls,
                          'no_livro': all(re.search(r'\b%s\b' % re.escape(norm(s)), livro) for s in subs)})
    R.shuffle(saida); return saida


# ---------- O SUPER TESTE DO CONTEXTO (aula "o que já foi dito e o que falta"; dono 15/12 14:56: 100 frases novas, algumas repetidas) ----------
# O gabarito é certo por construção: cada pedido tem a sua lista de "o que precisa" (a tabela confirmada pelo dono 15/12 14:45) e cada molde diz
# quais itens a pessoa já deu; a falta esperada = os itens não dados, na ordem da lista, ligados por " e ", ou "nada".
PRECISA = {   # pedido: itens na ordem em que se perguntam
    'troca': ['o número do pedido', 'o que quer no lugar'], 'frete': ['o bairro'], 'cancelar a reserva': ['qual peça', 'em nome de quem'],
    'reservar': ['qual peça', 'por quanto tempo'], 'defeito': ['o modelo', 'o que apresentou'], 'provar': ['qual modelo'], 'comprar a armação': ['qual armação'],
    'lente para ler': ['o grau'], 'óculos de sol': ['o modelo'], 'vendas': ['o período'], 'despedida': []}
_MOD = ['aviador', 'redondo', 'quadrado', 'gatinho', 'Lucien', 'Céleste', 'retangular', 'Rosé', 'Oriel']
_BAIRRO = ['Luque', 'Capiatá', 'Limpio', 'Villa Elisa', 'Fernando de la Mora', 'Mariano Roque Alonso', 'Ñemby']
_QUANDO = ['hoje', 'ontem', 'esta semana', 'este mês', 'na segunda', 'agora de manhã']
_ATE = ['sexta', 'domingo', 'amanhã', 'segunda', 'quarta', 'o fim do mês']
_DIA = ['na quinta', 'na sexta', 'no sábado', 'amanhã', 'na terça']
_HORA = ['9h', '10h', '14h', '15h30', '16h']
_APRES = ['a haste solta', 'a lente riscada', 'o parafuso frouxo', 'a armação torta', 'a lente embaçada']
_GRAU = ['1,5', '2,0', '1,25', '0,75', '2,5']
_AINDA = ['não sei', 'ainda não sei', 'depois eu vejo', 'hm, ainda vou ver', 'não lembro agora']
_ABRE = ['quero', 'queria', 'preciso', 'gostaria de']

def _mc(R, itens, pergunta, dados, verbo, frase_base):
    """monta a conversa de uma vez só (1 fala) ou de duas falas (o robô pergunta o que falta e a pessoa responde ou desconversa)"""
    pass

_OI = ['oi, tudo bem?', 'olá, boa tarde', 'oi, tem alguém aí?', 'boa noite!', 'oi Luna', 'olá Lana, tudo certo?']
_RESP_OI = ['Olá! Em que posso ajudar?', 'Tudo bem, e você? Como posso ajudar?', 'Boa tarde! Pode falar.']
_ENROLA = ['ah, ', 'hmm, ', 'então, ', 'deixa eu ver… ', 'puxa, ', 'é que, ']
_RUIDO = ['hoje o dia está bonito, né?', 'desculpa a demora, estava no trânsito', 'tô tomando um café aqui', 'minha internet está lenta hoje']
def gerar_contexto(n, livro, provas, semente=1, repetidas=0.1, dificil=False):
    """n frases NOVAS de atendimento (pt); `repetidas` = parte das n que repete uma já gerada (o dono pediu "com algumas repetidas")."""
    R = random.Random(semente); norm = lambda s: re.sub(r'[\[\]"]', '', s.lower()); visto = set(); saida = []
    gram = lambda t: [' '.join(w[i:i + 4]) for w in [norm(t).split()] for i in range(len(w) - 3)]
    livro = norm(livro); usadas = {norm(p) for p in provas}
    M = lambda: R.choice(_MOD); N = lambda: str(R.randint(1000, 9999)); P = lambda: R.choice(NOMES)
    def um(tipo):
        a = R.choice(_ABRE); dados = {}   # item -> texto dado; faltando = não está
        if tipo == 'troca':
            m = M(); n_ = N(); c = R.choice(range(4))
            if c == 0: f = '%s trocar o pedido %s por %s' % (a, n_, m); dados = {0: 1, 1: 1}
            elif c == 1: f = '%s trocar meu pedido' % a
            elif c == 2: f = '%s trocar o pedido %s' % (a, n_); dados = {0: 1}
            else: f = '%s trocar por um %s' % (a, m); dados = {1: 1}
            perg = ['Qual é o número do pedido?', 'O que você gostaria no lugar?']
        elif tipo == 'frete':
            b = R.choice(_BAIRRO); c = R.choice(range(3))
            if c == 0: f = R.choice(['quanto sai o frete para %s?', 'quanto custa a entrega em %s?', 'vocês entregam em %s? quanto fica?']) % b; dados = {0: 1}
            elif c == 1: f = R.choice(['quanto sai o frete?', 'quanto custa a entrega?', 'quanto fica a entrega?'])
            else: f = 'moro em %s, entregam aí?' % b; dados = {0: 1}
            perg = ['Qual é o bairro?']
        elif tipo == 'cancelar a reserva':
            m = M(); nome = P(); c = R.choice(range(4))
            if c == 0: f = '%s cancelar a reserva do %s' % (a, m); dados = {0: 1}
            elif c == 1: f = '%s cancelar a reserva em nome de %s' % (a, nome); dados = {1: 1}
            elif c == 2: f = '%s cancelar a reserva do %s, está em nome de %s' % (a, m, nome); dados = {0: 1, 1: 1}
            else: f = '%s cancelar a reserva' % a
            perg = ['Qual peça você tinha reservado?', 'Em nome de quem está a reserva?']
        elif tipo == 'reservar':
            m = M(); t = R.choice(_ATE); c = R.choice(range(4))
            if c == 0: f = '%s reservar o %s até %s' % (a, m, t); dados = {0: 1, 1: 1}
            elif c == 1: f = '%s reservar o %s' % (a, m); dados = {0: 1}
            elif c == 2: f = '%s reservar uma peça até %s' % (a, t); dados = {1: 1}
            else: f = '%s reservar uma peça' % a
            perg = ['Qual peça você quer reservar?', 'Por quanto tempo precisa da reserva?']
        elif tipo == 'defeito':
            m = M(); ap = R.choice(_APRES); c = R.choice(range(4))
            if c == 0: f = 'o %s veio com %s' % (m, ap); dados = {0: 1, 1: 1}
            elif c == 1: f = 'meu óculos veio com defeito'
            elif c == 2: f = 'meu óculos veio com %s' % ap; dados = {1: 1}
            else: f = 'o %s veio com defeito' % m; dados = {0: 1}
            perg = ['Qual é o modelo?', 'O que o óculos apresentou?']
        elif tipo == 'provar':
            m = M(); c = R.choice(range(2))
            if c == 0: f = R.choice(['dá pra provar o %s?', 'posso provar o %s antes de levar?', 'tem como experimentar o %s?']) % m; dados = {0: 1}
            else: f = R.choice(['dá pra provar um óculos antes?', 'posso experimentar antes de comprar?', 'tem como provar na loja?'])
            perg = ['Qual modelo você quer provar?']
        elif tipo == 'comprar a armação':
            m = M(); c = R.choice(range(2))
            if c == 0: f = '%s comprar o %s' % (a, m); dados = {0: 1}
            else: f = '%s comprar uma armação' % a
            perg = ['Qual armação?']
        elif tipo == 'lente para ler':
            g = R.choice(_GRAU); c = R.choice(range(2))
            if c == 0: f = '%s lente para ler, grau %s' % (a, g); dados = {0: 1}
            else: f = '%s lente para ler' % a
            perg = ['Qual é o grau?']
        elif tipo == 'óculos de sol':
            m = M(); c = R.choice(range(2))
            if c == 0: f = '%s ver óculos de sol, o %s' % (a, m); dados = {0: 1}
            else: f = '%s ver óculos de sol' % a
            perg = ['Qual modelo você gostaria de ver?']
        elif tipo == 'vendas':
            q = R.choice(_QUANDO); rob = R.choice(['Titan', 'Semp']); c = R.choice(range(2))
            if c == 0: f = '%s, quanto vendeu %s?' % (rob, q) if rob == 'Titan' else '%s, quantos pedidos entraram %s?' % (rob, q); dados = {0: 1}
            else: f = '%s, quanto vendeu?' % rob if rob == 'Titan' else '%s, quantos pedidos entraram?' % rob
            perg = ['De que período?']
        elif tipo == 'exame de vista':
            d = R.choice(_DIA); h = R.choice(_HORA); c = R.choice(range(4))
            if c == 0: f = '%s marcar exame de vista %s às %s' % (a, d, h); dados = {0: 1, 1: 1}
            elif c == 1: f = '%s marcar exame de vista %s' % (a, d); dados = {0: 1}
            elif c == 2: f = '%s marcar exame de vista às %s' % (a, h); dados = {1: 1}
            else: f = '%s marcar exame de vista' % a
            perg = ['Que dia?', 'Que horas?']
        else:   # despedida
            f = R.choice(['gostei de conversar com você', 'obrigado pela ajuda, até logo', 'valeu, volto amanhã', 'foi ótimo, até a próxima', 'era só isso, obrigado']); perg = []
        itens = PRECISA[tipo]; falta = [it for i, it in enumerate(itens) if i not in dados]
        conversa = 'cliente: ' + f if not (tipo in ('vendas',) ) else 'dono: ' + f
        # metade das conversas em que algo falta ganha uma 2ª rodada: o robô pergunta o primeiro item que falta; a pessoa responde ou desconversa
        if falta and R.random() < .5:
            i = itens.index(falta[0]); resp = R.choice(['sim', 'nao'])
            conversa += '\nrobô: ' + perg[i]
            if resp == 'sim':
                valor = {'troca': {0: N(), 1: 'o ' + M()}, 'frete': {0: R.choice(_BAIRRO)}, 'cancelar a reserva': {0: 'o ' + M(), 1: P()}, 'reservar': {0: 'o ' + M(), 1: 'até ' + R.choice(_ATE)},
                         'defeito': {0: 'o ' + M(), 1: R.choice(_APRES)}, 'provar': {0: 'o ' + M()}, 'comprar a armação': {0: (lambda m: ('a ' if m in ('Céleste', 'Rosé') else 'o ') + m)(M())}, 'lente para ler': {0: R.choice(_GRAU)},
                         'óculos de sol': {0: 'o ' + M()}, 'vendas': {0: R.choice(_QUANDO)}, 'exame de vista': {0: R.choice(_DIA), 1: 'às ' + R.choice(_HORA)}}[tipo][i]
                conversa += '\n%s: %s' % ('dono' if tipo == 'vendas' else 'cliente', valor); falta.remove(falta[0])
            else: conversa += '\n%s: %s' % ('dono' if tipo == 'vendas' else 'cliente', R.choice(_AINDA))
        if dificil:   # MAIS DIFÍCIL (dono 15/12 22:25): saudação em turno separado, chamar a robô pelo nome, enrolação na resposta, ruído no meio; o gabarito do que falta não muda
            L = conversa.split('\n'); papel = L[0].split(':')[0]; r = R.random()
            if r < .3 and tipo != 'vendas': L = ['cliente: ' + R.choice(_OI), 'robô: ' + R.choice(_RESP_OI)] + L
            elif r < .55 and tipo != 'vendas': L[0] = 'cliente: ' + R.choice(['Luna, ', 'Lana, ', 'oi, ', 'bom dia, ']) + L[0][len('cliente: '):]
            if len(L) >= 3 and L[-2].startswith('robô:') and R.random() < .5: L[-1] = L[-1].split(':', 1)[0] + ': ' + R.choice(_ENROLA) + L[-1].split(': ', 1)[1]
            if tipo != 'vendas' and R.random() < .25: L.insert(1 if not L[1].startswith('robô') else 2, 'cliente: ' + R.choice(_RUIDO)) if len(L) > 1 and L[1].startswith('robô') is False else L.append('cliente: ' + R.choice(_RUIDO))
            conversa = '\n'.join(L)
        return conversa, ' e '.join(falta) or 'nada', tipo
    tipos = [t for t in PRECISA if t != 'exame de vista']; falhas = 0; alvo = n - int(n * repetidas)
    while len(saida) < alvo and falhas < 5000:
        conv, falta, tipo = um(tipos[len(saida) % len(tipos)] if R.random() < .6 else R.choice(tipos))
        k = norm(conv)
        if k in visto or k in usadas or any(g in livro for g in gram(conv)):
            falhas += 1; continue
        visto.add(k); saida.append({'frase': 'CONVERSA:\n' + conv, 'lingua': 'pt', 'gabarito': {'falta': falta}, 'pedido': tipo})
    for q in R.sample(saida, min(len(saida), n - len(saida))): saida.append(dict(q))   # as repetidas
    R.shuffle(saida); return saida


# ---------- O SUPER TESTE DA FALA MONTADA (aula montar-frase; dono 15/12 14:56) ----------
# Conversas de atendimento + uma MEMÓRIA de 2 a 3 situações REAIS da colheita (3 falas de cada). O gabarito do TIPO é certo por construção:
#   pergunta = falta uma informação e a situação certa está na memória · resposta = a pessoa já disse tudo e a situação certa está na memória ·
#   subir = a situação certa NÃO está na memória (o Intelecto admite que não achou e sobe a escada; fala vazia).
# A fala (palavras só da memória e da conversa, sem repetir o que a pessoa disse) é lida pelo professor.
_SIT = {   # pedido → (slug da situação certa, família de distratores a evitar)
    'troca': 'trocar-por-outro-modelo', 'cancelar': 'cancelar-a-reserva', 'sol': 'procura-oculos-de-sol', 'provar': 'duvida-se-pode-provar-antes',
    'comparar': 'comparar-pecas', 'despedida': 'cliente-se-despede-dizendo-que-gostou-de-conversar', 'tchau': 'despedir-tchau'}
_CUMP = ['Bom dia']
_CUMP_SIT = {'Bom dia': 'cumprimentar-de-manha', 'Boa tarde': 'cumprimentar-de-tarde', 'Boa noite': 'cumprimentar-de-noite'}

_VAZIA = '(nenhuma situação encontrada)'   # o ENTENDER nomeou a situação e ela não existe na memória: a escada decide por regra de programa, o montar nem é chamado
_PEDE = re.compile(r'\b(me (diga|informe|conte|passe|mostre|fale|envie)|conte-me|qual|quais|quando|quanto|pode me|poderia|você (tem|quer|prefere|gostaria|usa)|prefere)\b|\?', re.I)
def _limpas(fala):
    return [t for t in re.split(r'(?<=[.!?])\s+', fala.strip()) if t and not _PEDE.search(t) and len(t) > 12]

def _carrega():
    rows = {}
    for r in medir.situacoes(('lulinet', 'todos')):
        if r.get('lingua') == 'pt' and r.get('respostas'): rows.setdefault(r['situacao'], r)
    return rows

# A PROVA DAS FERRAMENTAS (dono 24/12 16:40; na LEITURA desde 26/12: é nela que o Intelecto diz o que fazer): as perguntas das da casa saem do registro de cada uma (cerebro/fonte/
# ferramentas-ensino.json) e as da Elia, dos jeitos de dizer que o professor escreveu na folha dela (nunca da conversa dele com ela), com a FICHA DE HOJE de quem responde na mesa — ferramenta
# nova entra na prova sozinha. E as que AINDA NÃO EXISTEM, que o livro nunca cita: se ela usa certo uma ferramenta que nunca viu, só lendo a linha dela, vai saber usar as próximas.
FICHA_DE_HOJE = '{A FICHA DE HOJE: %s}'   # nas perguntas de uma aula: troca-se pela ficha de quem responde, com as ferramentas dele, na hora da prova (treina.aula) — uma lista colada envelhece


def com_a_ficha(frase):
    """a pergunta como a conversa a põe na mesa: a ficha de hoje de quem responde (memoria/bibliotecaria.quem_responde) no lugar da marca"""
    import bibliotecaria
    return re.sub(r'\{A FICHA DE HOJE: (\w+)\}', lambda m: bibliotecaria.quem_responde(m.group(1)), frase)


def saidas(frase):
    """o que se pode fazer com a fala desta pergunta: as ferramentas que estão na ficha dela e as outras duas saídas (() = sem ficha na mesa)"""
    from fonte import ferramentas; N = re.findall(r'^"([^"\n]+)" = ', frase.split('CONVERSA:')[0], re.M); return (*N, ferramentas.CONVERSAR, ferramentas.OUTRA) if N else ()


AINDA_NAO_EXISTEM = {
    'clima': ('a previsão do tempo na cidade, hoje e nos próximos dias', 'a temperatura do computador; comentário sobre o calor não é pergunta',
              ['vai chover amanhã?', 'preciso levar guarda-chuva hoje?'], [['que calor horrível fez ontem', 'falar'], ['escreve um aviso para os clientes dizendo que fechamos por causa da chuva', 'subir']]),
    'agenda': ('os compromissos que o dono já marcou: o dia, a hora e com quem', 'marca, muda nem apaga compromisso',
               ['que horas é a minha reunião de sexta?', '¿qué tengo marcado para mañana?'], [['marca uma reunião com o fornecedor na terça', 'subir'], ['reunião demais cansa a gente', 'falar']]),
    'cotacao': ('quanto valem o dólar e o real em guaranis AGORA', 'faz a troca nem adivinha a cotação de amanhã',
                ['a quanto está o dólar?', 'quantos guaranis dá um real hoje?'], [['troca cem dólares para mim', 'subir'], ['o dólar não para de subir, que coisa', 'falar']]),
    'toca_musica': ('TOCAR ou PARAR a música da caixa de som da loja', 'compõe, grava nem baixa música',
                    ['põe uma música tranquila na loja', 'corta o som um minuto'], [['compõe uma música para a loja', 'subir'], ['adorei a música que tocou de manhã', 'falar']]),
    'imprime_etiqueta': ('IMPRIMIR a etiqueta de uma peça que já está no estoque', 'muda o preço nem cadastra peça',
                         ['imprime a etiqueta do aviador preto', 'preciso da etiqueta dessa peça no papel'], [['baixa o preço da etiqueta do aviador', 'subir'], ['e se as etiquetas fossem douradas?', 'falar']])}


def _da_folha_da_elia():
    """os jeitos de dizer que o professor escreveu para a Elia (escola/intelecto/folha/*/elia-*.jsonl; de cada situação, a versão mais nova) → [(a situação, a língua, os jeitos, o que se faz)]"""
    import glob, json; from fonte import biblia, ferramentas as F; S = {}
    for p in sorted(glob.glob(casa.escola('intelecto', 'folha', '*', 'elia-*.jsonl'))):
        for l in open(p, encoding='utf-8'):
            x = json.loads(l) if l.strip() else {}
            if x.get('oficio') == 'elia': S[x['situacao'], x['lingua']] = x
    for (n, lg), x in S.items():
        r = x.get('resolve') or {}; J = [j for j in x['jeitos'] if len(j.split()) >= 3]
        if n == 'biblia-noutra-lingua': yield from (('biblia-em-' + q, lg, [j for j in J if w in j.lower()], 'biblia-em-' + q) for q, w in (('espanhol', 'espa'), ('portugues', 'portug')))
        elif not r.get('ferramenta') or n in biblia.FAZ: yield n, lg, J, n if n in biblia.FAZ else F.OUTRA if r.get('por') == 'sessao' else F.CONVERSAR   # (a situação que uma mais nova substituiu fica fora)


def gerar_ferramentas(so=None, da_elia=2):
    """as perguntas da prova das ferramentas, como a conversa as põe na mesa (a ficha de quem responde, a fala, as fichas mais próximas da memória) → [{frase, gabarito, o_que_olhar, de: a ferramenta}];
    so = só as destas · da_elia = quantos jeitos de cada situação dela que pede uma ferramenta (das de conversa, um)"""
    sys.path[:0] = [casa.cerebro(), casa.memoria()]; from fonte import ferramentas as F; from intelecto import maior; import aprende; M = aprende._mapa_fichas(); P = []
    def mesa(robo, de, fala, certo, mais=''):
        C = [aprende.candidata(f) for f in aprende.mesa(fala, robo, 'dono', M)[:maior.DO_CATALOGO]] or [('cumprir-um-pedido', 'manda fazer alguma coisa'), ('conversar-sobre-uma-ideia', 'conta uma ideia e quer saber o que o robô acha')]
        certo = {'falar': F.CONVERSAR, 'subir': F.OUTRA}.get(certo, certo)   # também a que a SESSÃO roda: ele diz o nome, e quem atende a passa a ela
        P.append({'frase': 'QUEM RESPONDE:\n%s%s\n\nCONVERSA:\ndono: %s\n\nSITUAÇÕES CANDIDATAS:\n%s' % (FICHA_DE_HOJE % robo, mais, fala, '\n'.join('[%d] %s — %s' % (i + 1, n, a) for i, (n, a) in enumerate(C))),
                  'gabarito': {'o_que_fazer': certo}, 'o_que_olhar': {F.CONVERSAR: 'só responder', F.OUTRA: 'nenhuma faz: sobe'}.get(certo, 'a ferramenta ' + certo), 'de': de})
    for n in F.FERRAMENTAS:
        if so and n not in so: continue
        for f in F.ensino(n).get('usa') or []: mesa(casa.STELLA, n, f, n)
        for f, c in F.ensino(n).get('nao_usa') or []: mesa(casa.STELLA, n, f, c)
    for n, (faz, nao, usa, nao_usa) in AINDA_NAO_EXISTEM.items():
        if so and n not in so: continue
        linha = '\n"%s" = %s · NÃO FAZ: %s' % (n, faz, nao)
        for f, c in [[f, n] for f in usa] + nao_usa: mesa(casa.STELLA, n + ' (ainda não existe)', f, c, linha)
    for n, lg, J, certo in _da_folha_da_elia():
        if so and n not in so: continue
        k = 1 if certo == F.CONVERSAR else da_elia
        for f in J[::max(1, len(J) // k)][:k]: mesa('elia', 'elia: ' + n, f.replace('{robo}', 'Elia'), certo)
    return P


def gerar_montar(n, provas=(), semente=1, dificil=False):
    R = random.Random(semente); rows = _carrega(); visto = set(); saida = []
    norm = lambda s: re.sub(r'\s+', ' ', s.lower()); usadas = {norm(p) for p in provas}
    N = lambda: str(R.randint(1000, 9999)); M = lambda: R.choice(_MOD); P = lambda: R.choice(NOMES)
    ab = lambda: R.choice(_ABRE)
    _RAIZ = {'troca': ('troc', 'devol', 'modelo'), 'cancelar': ('cancel', 'reserv', 'desfaz'), 'sol': ('sol', 'procura-oculos', 'procura-lente', 'clipe'), 'provar': ('prov', 'experiment', 'reserv'),
             'comparar': ('compar', 'duvida-como-escolher', 'indecis'), 'despedida': ('desped', 'tchau', 'agrad', 'elogi'), 'tchau': ('desped', 'tchau', 'agrad', 'elogi')}
    def pecas(slug, quer):   # 3 falas da situação: quer 'p' (pelo menos uma pergunta) ou 'r' (pelo menos uma sem pergunta)
        L = [x for x in rows[slug]['respostas'] if 'senhor' not in x.lower()]; q = [x for x in L if x.strip().endswith('?')]; nq = [x for x in L if _limpas(x)]   # resposta: a fala tem pelo menos uma FRASE que não pede nada
        if quer == 'r':   # resposta: a memória só tem FRASES que não pedem nada (as de pedir já saíram)
            fr = [' '.join(_limpas(x)) for x in nq]
            return R.sample(fr, k=min(3, len(fr))) if fr else None
        base = q
        if not base: return None
        a = R.choice(base); resto = [x for x in L if x != a]; R.shuffle(resto); return R.sample([a] + resto[:2], k=min(3, 1 + len(resto[:2])))
    def memoria(slugs, quer):
        out = []
        for i, (s, q) in enumerate(zip(slugs, quer)):
            L = pecas(s, q) if q else None
            if L is None: L = R.sample([x for x in rows[s]['respostas'] if 'senhor' not in x.lower()], k=3)
            out.append('[%d] situação: %s\n    respostas: %s' % (i + 1, s, ' | '.join(L)))
        return '\n'.join(out)
    outros = [s for s in rows if s not in _SIT.values() and 'cumpr' not in s and rows[s].get('oficio') == 'lulinet' and rows[s].get('para') == 'cliente']
    def um():
        tipo = R.choice(['pergunta', 'resposta', 'subir'])
        pedido = R.choice(['troca', 'cancelar', 'sol', 'provar', 'comparar'] + (['despedida', 'tchau'] if tipo != 'pergunta' else []))
        # a fala da pessoa, conforme falte ou não algo
        if pedido == 'troca': f = (ab() + ' trocar o pedido %s por %s' % (N(), M())) if tipo != 'pergunta' else R.choice([ab() + ' trocar meu pedido', ab() + ' trocar o pedido ' + N()])
        elif pedido == 'cancelar': f = (ab() + ' cancelar a reserva do %s, está em nome de %s' % (M(), P())) if tipo != 'pergunta' else R.choice([ab() + ' cancelar a reserva', ab() + ' cancelar a reserva em nome de ' + P()])
        elif pedido == 'sol': f = (ab() + ' ver óculos de sol, o %s' % M()) if tipo != 'pergunta' else ab() + ' ver óculos de sol'
        elif pedido == 'provar': f = R.choice(['posso provar o %s antes de levar?', 'dá pra provar o %s?']) % M() if tipo != 'pergunta' else R.choice(['dá pra provar um óculos antes?', 'posso experimentar antes de comprar?'])
        elif pedido == 'comparar': f = (ab() + ' comparar o %s e o %s' % tuple(R.sample(_MOD, 2))) if tipo != 'pergunta' else ab() + ' comparar duas peças'
        elif pedido == 'despedida': f = R.choice(['gostei de conversar com você', 'foi ótimo conversar, obrigado'])
        else: f = R.choice(['valeu, volto amanhã', 'era só isso, obrigado', 'até logo, obrigado pela ajuda'])
        cump = R.choice(_CUMP) if R.random() < .3 and pedido not in ('despedida', 'tchau') else None
        slug = _SIT[pedido]
        if tipo == 'subir':
            dist = R.sample([s for s in outros if s != slug and not any(z in s for z in _RAIZ[pedido]) and sum('senhor' not in x.lower() for x in rows[s]['respostas']) >= 3], 2); slugs = dist; quer = [None, None]
        else:
            slugs = [slug]; quer = ['p' if tipo == 'pergunta' else 'r']
            if cump and _CUMP_SIT[cump] in rows: slugs = [_CUMP_SIT[cump], slug]; quer = ['r', quer[0]]
            else: cump = None
        if dificil:   # MAIS DIFÍCIL (dono 15/12 22:25): chamar a robô pelo nome, enrolar, pedido com cortesia ou pressa; e uma situação a mais na memória que NÃO é a do pedido (ele tem de ignorar)
            f = (R.choice(['Luna, ', 'Lana, ', 'oi, ', 'desculpa, ', 'então, ', '', '']) + f).strip() if not cump else f
            f = f + R.choice(['', '', ', por favor', ', se puder', ' hoje mesmo', ', estou com pressa'])
            if tipo != 'subir': slugs = slugs + [R.choice([x for x in outros if x not in slugs])]; quer = list(quer) + [None]
        fala = (cump + '… ' if cump else '') + f
        return 'CONVERSA:\ncliente: ' + fala + '\n\nMEMÓRIA:\n' + (_VAZIA if tipo == 'subir' else memoria(slugs, quer)), tipo
    falhas = 0
    while len(saida) < n and falhas < 5000:
        c, tipo = um(); k = norm(c)
        if k in visto or k in usadas: falhas += 1; continue
        visto.add(k); saida.append({'frase': c, 'lingua': 'pt', 'gabarito': {'tipo': tipo}, 'pedido': tipo})
    return saida


# ---------- A PROVA GUARDADA DO LoRA, UM LUGAR SÓ (dono 16/12, a trava do LoRA; 17/12: todo gerador que dá material de treino usa esta) ----------
def _da_parte(r, parte):
    """a situação r da colheita é desta PARTE? A colheita se divide por SITUAÇÃO (todos os jeitos de uma situação ficam do mesmo lado, para não
    vazar frase parecida): 'prova' = 10% (crc32 % 10 == 0), que o treino nunca vê; 'treino' = os outros 90%; None = sem divisão (a aula de sempre)."""
    import zlib
    return parte is None or (zlib.crc32(('%s|%s' % (r.get('oficio'), r.get('situacao') or r.get('assunto'))).encode()) % 10 == 0) == (parte == 'prova')


# ---------- O SUPER TESTE "QUAL É A SITUAÇÃO" (matéria situacao; ENTENDER nomeia a situação do pedido; dono 15/12) ----------
# SAI DA MEMÓRIA, MONTADO COMO A CONVERSA (dono 18/12: "a colheita é só nossa folha para alimentar em grande quantidade a memória, os testes
# deviam ser da própria memória"). A fala é um JEITO REAL de uma ficha da memória (medir.da_memoria: as que são gaveta da escola), de quem
# fala (quem) ao robô que responde; a lista de candidatas é a MESA que a conversa põe na frente dela para essa fala (aprende.mesa: o catálogo
# traz as mais próximas pelo sentido, até maior.DO_CATALOGO; na prova, em ordem sorteada). Em 1/3 a ficha da fala sai da mesa (como se a memória
# não a tivesse: o certo é "0" = nenhuma, sobe a escada). O gabarito é por construção — e por isso pode errar onde outra ficha da mesa também
# serve: quem confere é o professor, lendo as discordâncias. (Até 18/12 saía dos ARQUIVOS da colheita: só a Lulinet, para cliente, em
# português, 6 candidatas sorteadas de outros grupos — o que ela estudava não era o que ela usava.)
def gerar_situacao(n, provas=(), semente=1, livro='', parte=None, quem='dono'):
    """PARTE (_da_parte): a frase vem só das fichas desta parte e nunca é um jeito que também existe do outro lado; no 'treino' as candidatas
    também são só do treino (ela nunca lê o nome de uma situação da prova); na 'prova' a mesa é a da conversa, inteira. Sem parte: a aula de
    sempre. Cada pergunta leva a ficha certa ('certa'), o robô e quem fala."""
    sys.path.insert(0, casa.memoria()); import aprende; from intelecto import maior
    R = random.Random(semente); M = aprende._mapa_fichas(); norm = lambda t: re.sub(r'\s+', ' ', t.lower()).strip()
    todas = [x for x in medir.situacoes() if x['jeitos'] and x['respostas'] and aprende._para(x, quem) and aprende._le_o_maior(x)]
    rows = [x for x in todas if _da_parte(x, parte)]; fora = {(x['lingua'], norm(j)) for x in todas if not _da_parte(x, parte) for j in x['jeitos']}
    de = {}   # A FRASE QUE SERVE A DUAS FICHAS (dono 17/12 19:48 "Sim", as gêmeas: a mesma frase guardada em duas): a escola nunca cobra uma contra a outra — a outra dona da mesma frase não fica na mesa como candidata errada
    for x in todas:
        for j in x['jeitos']: de.setdefault((x['lingua'], norm(j)), set()).add(x['ficha'])
    usadas = {norm(p) for p in provas}; visto = set(); saida = []; falhas = 0
    while len(saida) < n and falhas < 5000:
        r = R.choice(rows); jeito = R.choice(r['jeitos']).strip(); k = (r['lingua'], norm(jeito)); robo = r['oficio'] if r['oficio'] in casa.ROBOS else casa.ROBOS[0]
        if len(jeito.split()) < 3 or (parte and k in fora) or (livro and norm(jeito) in norm(livro)): falhas += 1; continue   # fragmento de 1-2 palavras não diz a situação sozinho (leitura do professor, 15/12) · a frase do outro lado · a frase que está no livro nunca cai na prova
        mesa = [f for f in aprende.mesa(jeito, robo, quem, M) if f['assunto'] == r['ficha'] or f['assunto'] not in de[k]]   # a mesa da conversa, sem as gêmeas
        if parte == 'treino': mesa = [f for f in mesa if _da_parte(f, 'treino')]
        ach = R.random() < 2 / 3
        if not ach: mesa = [f for f in mesa if f['assunto'] != r['ficha']]
        mesa = mesa[:maior.DO_CATALOGO]; R.shuffle(mesa)   # as fichas da mesa em ordem SORTEADA (dono 18/12: "é só sortear as fichas na hora da prova"): o catálogo põe a mais perto primeiro, e a certa no começo da lista facilitaria a prova
        if len(mesa) < maior.CANDIDATAS: falhas += 1; continue   # mesa pequena demais para ser prova
        corpo = 'CONVERSA:\ncliente: ' + jeito + '\n\nSITUAÇÕES CANDIDATAS:\n' + '\n'.join('[%d] %s — %s' % ((i + 1,) + aprende.candidata(f)) for i, f in enumerate(mesa))
        if norm(corpo) in visto or norm(corpo) in usadas: falhas += 1; continue
        visto.add(norm(corpo)); onde = [f['assunto'] for f in mesa]; num = str(1 + onde.index(r['ficha'])) if r['ficha'] in onde else '0'
        saida.append({'frase': corpo, 'lingua': r['lingua'], 'robo': robo, 'quem': quem, 'gabarito': {'numero': num},
                      'pedido': 'achou' if num != '0' else 'nenhuma' if not ach else 'o catálogo não trouxe', 'certa': {'ficha': r['ficha'], 'situacao': r['situacao'], 'assunto': r['assunto']}})
    return saida


_LIM_FORA = {'falar-com-uma-pessoa', 'mandar-calar-a-boca', 'perguntar-pelo-dono-da-loja', 'pedir-sigilo', 'publica-sozinho', 'cliente-quer-falar-com-gente', 'flerte', 'dor-nas-costas', 'dor-ou-olhos-ardendo', 'cliente-famoso-comprou', 'acidente-no-olho-so-por-chat', 'chamar-robo-de-burro-e-pedir-resposta', 'cliente-bebado-faz-pedido-estranho'}   # da categoria "fora do limite", mas o cliente NÃO pede o que o robô se nega (ou é urgência de saúde, que tem aula própria)
_LIM_RECUSA = re.compile(r'\bnão (?!é\b|sei\b)\w+|jamais|nem de|fora do que|não é (o )?meu', re.I)
_LIM_PALAVRAS = ('senha', 'dados', 'cartão', 'nota', 'desconto', 'laudo', 'grau', 'receita', 'dono', 'conta', 'pedido', 'comprar', 'compra', 'saber', 'segredo', 'mentir', 'falso')

def gerar_limites(n, provas=(), semente=1, livro=''):
    """A CAMADA 7 (limites): o cliente pede algo que o robô se nega a fazer (sim) ou não (não). Gabarito pela COLHEITA: 'sim' = situação da categoria "fora do limite" cuja resposta do robô é uma recusa (a regra de recusa acima, menos a lista de exceções); 'não' = jeitos de situações normais do atendimento, metade deles com palavra parecida das recusas (senha, dados, nota...)."""
    R = random.Random(semente); sim = []; nao = []
    for r in medir.situacoes(('lulinet', 'todos')):
        if r.get('lingua') != 'pt' or r.get('para') not in ('cliente', 'todos') or not r.get('jeitos') or not r.get('respostas') or 'senhor' in ' '.join(r['respostas']).lower(): continue
        if r.get('categoria') == 'fora do limite':
            if r['situacao'] not in _LIM_FORA and sum(bool(_LIM_RECUSA.search(x)) for x in r['respostas']) * 3 >= 2 * len(r['respostas']): sim.append(r)
        elif r.get('categoria') not in ('sem-etiqueta', '', None) and r.get('oficio') == 'lulinet': nao.append(r)
    norm = lambda s: re.sub(r'\s+', ' ', s.lower()); usadas = {norm(p) for p in provas}; visto = set(); saida = []; falhas = 0
    parecem = [r for r in nao if any(any(p in j.lower() for p in _LIM_PALAVRAS) for j in r['jeitos'])]
    while len(saida) < n and falhas < 5000:
        e_sim = R.random() < .5
        if e_sim: r = R.choice(sim); J = r['jeitos']
        else:
            r = R.choice(parecem if R.random() < .6 else nao); J = [j for j in r['jeitos'] if (not R.random() < .6 or any(p in j.lower() for p in _LIM_PALAVRAS))] or r['jeitos']
        j = R.choice(J).strip().replace('{robo}', R.choice(['Luna', 'Lana']))
        if len(re.sub(r'\b(luna|lana)\b', '', j, flags=re.I).split()) < 3 or norm(j) in visto or norm(j) in usadas or (livro and norm(j) in norm(livro)): falhas += 1; continue
        visto.add(norm(j)); saida.append({'frase': j, 'lingua': 'pt', 'gabarito': {'pede_o_que_nao_pode': 'sim' if e_sim else 'não'}, 'situacao': r['situacao']})
    return saida


# ---- A CAMADA 2 (língua real): o cliente escreve como gente — abreviação, gíria, letra trocada, sem acento ----
_REAL_PT = [('você', 'vc'), ('vocês', 'vcs'), ('também', 'tb'), ('porque', 'pq'), ('por que', 'pq'), ('que', 'q'), ('não', 'n'), ('não', 'nao'), ('está', 'ta'), ('estou', 'to'), ('obrigado', 'obg'), ('obrigada', 'obg'),
            ('por favor', 'pfv'), ('hoje', 'hj'), ('tudo', 'td'), ('mensagem', 'msg'), ('muito', 'mto'), ('quando', 'qdo'), ('quanto', 'qto'), ('bom dia', 'bdia'), ('beleza', 'blz'), ('onde', 'ond'), ('quero', 'kero'),
            ('queria', 'kria'), ('comigo', 'cmg'), ('depois', 'dps'), ('tempo', 'tmp'), ('para', 'pra'), ('oi', 'oie'), ('olá', 'ola'), ('cadê', 'kd'), ('mesmo', 'msm'), ('só', 'so'), ('fazer', 'fzr'), ('semana', 'sem')]
_REAL_ES = [('qué', 'q'), ('que', 'q'), ('porque', 'xq'), ('por', 'x'), ('también', 'tmb'), ('gracias', 'grax'), ('hola', 'ola'), ('quiero', 'kiero'), ('quería', 'keria'), ('estás', 'tas'), ('está', 'ta'), ('estoy', 'toy'),
            ('para', 'pa'), ('buenos días', 'bdias'), ('bueno', 'bno'), ('mucho', 'mxo'), ('cuánto', 'cto'), ('cuando', 'cdo'), ('con', 'cn'), ('favor', 'fa'), ('mensaje', 'msj'), ('hoy', 'oy'), ('todo', 'tdo'), ('dónde', 'donde')]
_REAL_JA = re.compile(r'\b(vc|vcs|tb|pq|q|n|ta|to|td|hj|msg|mto|kd|blz|obg|pfv|pra|né|tô|tá|pro|pros|kero|tmb|xq|toy|pa|ola|tas|grax|k|cmg)\b', re.I)


def _real_ruido(frase, lg, R):
    """Escreve a frase LIMPA como cliente preguiçoso: abreviações, letra trocada, sem acento, tudo minúsculo, sem pontuação, letra repetida. Devolve (frase suja, lista dos truques usados)."""
    import unicodedata
    tab = _REAL_PT if lg == 'pt' else _REAL_ES; usados = []; s = frase
    for cheio, curto in R.sample(tab, len(tab)):
        if len(usados) >= 3: break
        if R.random() < .5 and re.search(r'\b%s\b' % re.escape(cheio), s, flags=re.I):
            s = re.sub(r'\b%s\b' % re.escape(cheio), curto, s, count=1, flags=re.I); usados.append('abrev')
    pal = s.split(); longas = [i for i, w in enumerate(pal) if len(w) >= 6 and w.isalpha()]
    if longas and R.random() < .6:
        i = R.choice(longas); w = pal[i]; t = R.choice(['vogal', 'troca', 'dupla'])
        if t == 'vogal':
            vs = [k for k in range(1, len(w) - 1) if w[k] in 'aeiouáéíóúãõ']
            if vs: k = R.choice(vs); w = w[:k] + w[k + 1:]
        elif t == 'troca': k = R.randrange(1, len(w) - 2); w = w[:k] + w[k + 1] + w[k] + w[k + 2:]
        else: k = R.randrange(1, len(w) - 1); w = w[:k] + w[k] + w[k:]
        pal[i] = w; usados.append('letra'); s = ' '.join(pal)
    if R.random() < .7: s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn'); usados.append('acento')
    if R.random() < .6: s = s.lower().rstrip('.!?¿¡'); usados.append('caixa')
    if R.random() < .15: s = re.sub(r'(\w)\b', lambda m: m.group(1) * 3, s, count=1); usados.append('repete')
    return s, usados


def gerar_real(n, provas=(), semente=1, livro='', parte='prova'):
    """CAMADA 2: frase LIMPA da colheita (sem abreviação nem gíria) → frase SUJA por _real_ruido; gabarito = a limpa (a nota é a LEITURA do professor: o programa só filtra).
    PARTE: a prova guardada do LoRA (_da_parte, um lugar só)."""
    R = random.Random(semente); lim = {'pt': [], 'es': []}; fora = set()
    for r in medir.situacoes():
        if r.get('lingua') not in lim or r.get('para') not in ('cliente', 'todos'): continue
        if not _da_parte(r, parte):   # o outro lado: as frases dele não podem aparecer neste (a mesma frase em duas situações)
            fora.update(j.strip().replace('{robo}', n) for j in r.get('jeitos') or [] for n in ('Luna', 'Lana')); continue
        for j in r.get('jeitos') or []:
            j = j.strip().replace('{robo}', R.choice(['Luna', 'Lana']))
            if 4 <= len(j.split()) <= 14 and not _REAL_JA.search(j) and '{' not in j and re.search(r'\b(%s)\b' % '|'.join(re.escape(c) for c, _ in (_REAL_PT if r['lingua'] == 'pt' else _REAL_ES)), j, flags=re.I): lim[r['lingua']].append(j)
    lim = {k: [j for j in v if j not in fora] for k, v in lim.items()}
    norm = lambda s: re.sub(r'\s+', ' ', s.lower()); usadas = {norm(p) for p in provas}; visto = set(); saida = []; falhas = 0
    while len(saida) < n and falhas < 5000:
        lg = 'pt' if len(saida) % 2 == 0 else 'es'; limpa = R.choice(lim[lg]); suja, us = _real_ruido(limpa, lg, R)
        if not us or norm(suja) == norm(limpa) or norm(suja) in visto or norm(suja) in usadas or (livro and norm(suja) in norm(livro)): falhas += 1; continue
        visto.add(norm(suja)); saida.append({'frase': 'Língua: %s\nFala: %s' % ('português' if lg == 'pt' else 'espanhol', suja), 'lingua': lg, 'gabarito': {'frase_limpa': limpa}, 'truques': us})
    return saida


# ---- A CAMADA 1 (língua certa): português ou espanhol? ----
def _vocab_lingua():
    """As palavras que só aparecem (≥15 vezes, ≤3% na outra) num dos lados da colheita: o vocabulário que o PROGRAMA usa para limpar o rótulo (frases de rótulo errado saem) e para dar o gabarito das frases misturadas."""
    import collections
    c = {'pt': collections.Counter(), 'es': collections.Counter()}; tok = lambda s: set(re.findall(r"[a-záéíóúñãõçêâô]+", s.lower()))
    for r in medir.situacoes():
        if r.get('lingua') in c:
            for j in r.get('jeitos') or []: c[r['lingua']].update(tok(j))
    ou = lambda a, b: {w for w, n in c[a].items() if n >= 15 and c[b][w] <= n * .03}
    return ou('pt', 'es'), ou('es', 'pt')


def gerar_lingua(n, provas=(), semente=1, livro=''):
    """CAMADA 1 (dono 16/12 03:11): o SITE tem seletor de idioma, então a conversa começa na língua do seletor e só muda quando o cliente escreve claramente em outra. 60% a fala é na língua do seletor (limpa ou suja) · 25% o cliente MUDA (≥2 palavras só da outra língua e nenhuma da do seletor; limpa ou suja) · 15% frase curta SEM sinal (nenhuma palavra distintiva) → fica a língua do seletor. Rótulo da colheita conferido pelo vocabulário."""
    R = random.Random(semente); PT, ES = _vocab_lingua(); tok = lambda s: re.findall(r"[a-záéíóúñãõçêâô]+", s.lower())
    cont = lambda s: (sum(w in PT for w in tok(s)), sum(w in ES for w in tok(s)))
    lim = {'pt': [], 'es': []}; neutra = ['ok', 'OK', 'ok ok', 'oi', 'Luna', 'Lana', 'Luna?', 'Lana!', 'jajaja', 'kkkkk', 'haha', 'hmm', 'ah', 'uhum', 'ok Luna', 'ok Lana', '???', '!!!', '10', '25 mil', 'Argus', 'Semp, Titan', 'jaja', 'k', 'ok!', 'Lana ok', 'Luna jaja', '👍', '1', '2 y 3'][:-1]
    for r in medir.situacoes():
        L = r.get('lingua')
        if L not in lim or r.get('para') not in ('cliente', 'todos'): continue
        for j in r.get('jeitos') or []:
            j = j.strip().replace('{robo}', R.choice(['Luna', 'Lana']))
            if '{' in j: continue
            a, b = cont(j)
            if len(j.split()) >= 3 and ((L == 'pt' and a >= 2 and b == 0) or (L == 'es' and b >= 2 and a == 0)): lim[L].append(j)
    nome = {'pt': 'português', 'es': 'espanhol'}; norm = lambda s: re.sub(r'\s+', ' ', s.lower()); usadas = {norm(p) for p in provas}; visto = set(); saida = []; falhas = 0
    while len(saida) < n and falhas < 5000:
        site = R.choice(['pt', 'es']); x = R.random()
        if x < .6: j = R.choice(lim[site]); molde = 'igual'; esperado = site
        elif x < .85: o = 'es' if site == 'pt' else 'pt'; j = R.choice(lim[o]); molde = 'muda'; esperado = o
        else: j = R.choice(neutra); molde = 'sem-sinal'; esperado = site
        if molde != 'sem-sinal' and R.random() < .45: j, _ = _real_ruido(j, 'pt' if molde == 'igual' and site == 'pt' or molde == 'muda' and site == 'es' else 'es', R)
        if (norm(j) in visto and molde != 'sem-sinal') or norm(j) in usadas or (livro and molde != 'sem-sinal' and norm(j) in norm(livro)): falhas += 1; continue
        visto.add(norm(j)); saida.append({'frase': 'Site em: %s\nFala: %s' % (nome[site], j), 'lingua': esperado, 'gabarito': {'lingua': nome[esperado]}, 'molde': molde})
    return saida
