"""O SUPER TESTE (dono 15/12 08:47: "faça um super teste de 5000 perguntas"): frases NOVAS, geradas por moldes gramaticais, em que CADA PALAVRA tem a
classe conhecida — por isso o gabarito é certo por construção (ninguém escreve 5000 gabaritos à mão sem errar).
Português do Brasil e espanhol da América Latina, metade de cada. O vocabulário e os moldes estão aqui, num lugar só.
Uso (treina.py): `aula 01 super` → gerar(5000, livros) devolve a prova; cada pergunta leva o molde, as classes e se o livro cita a palavra.
NÃO é a fala dos clientes (essa é a colheita, o teste final de 40 frases): é a prova do CONCEITO — todas as formas de frase, todas as classes de
nome, o que não é nome — com muito mais volume do que qualquer prova escrita à mão."""
import random, re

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
          'sem nome: pronome+verbo+tempo', 'sem nome: verbo+tempo', 'sem nome: pronome+verbo+como', 'sem nome: pronome+ficou+adjetivo']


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
    if molde == 11:   # ela ficou bonita (hoje)
        p = R.choice(PRON[lg]); a = _adj(R, lg, p[1], p[2]); return '%s %s %s%s' % (p[0], FICOU[lg][1 if p[2] == 'p' else 0], a, mais('')), [], ['-']


def gerar(n, livros, provas, semente=15, lg_lista=('pt', 'es')):
    """n frases NOVAS (metade de cada língua, todos os moldes em partes iguais). Fora: o que já está no livro ou em qualquer prova escrita."""
    R = random.Random(semente); norm = lambda s: re.sub(r'[\[\]"]', '', s.lower()); visto = set(); saida = []
    gram = lambda t: [' '.join(w[i:i + 4]) for w in [norm(t).split()] for i in range(len(w) - 3)]
    usadas = {norm(p) for p in provas}
    por = n // len(lg_lista)
    for lg in lg_lista:
        livro = norm(livros[lg]); falas = 0; vivos = list(range(len(MOLDES))); falhas = {m: 0 for m in vivos}
        while falas < por and vivos:
            m = R.choice(vivos); r = uma(R, lg, m)
            if not r: continue
            frase, subs, cls = r; frase = frase[0].upper() + frase[1:] if frase.split()[0] in NOMES + SISTEMAS else frase
            k = norm(frase)
            if k in visto or k in usadas or any(g in livro for g in gram(frase)):
                falhas[m] += 1
                if falhas[m] > 400: vivos.remove(m)    # esse molde não tem mais frase nova
                continue
            visto.add(k); falas += 1
            saida.append({'frase': frase, 'lingua': lg, 'gabarito': {'substantivos': subs}, 'molde': MOLDES[m], 'classes': cls,
                          'no_livro': all(re.search(r'\b%s\b' % re.escape(norm(s)), livro) for s in subs)})
    R.shuffle(saida); return saida
