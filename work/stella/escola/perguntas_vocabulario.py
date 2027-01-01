"""AS PALAVRAS DE QUE AS PERGUNTAS SÃO FEITAS, em português e em espanhol, e o que um cliente da loja diz. Só as listas: quem monta as frases é perguntas_palavras.py, perguntas_conversa.py e
perguntas_fala.py.

Os nomes andam em GRUPOS do que combina: cada grupo diz o que as coisas dele fazem, como elas são, e o que se faz com elas. A frase tira tudo do mesmo grupo: por isso sai uma que alguém diria. Um
grupo de coisas soltas dava "compré dos visitas" e "el recibo falló"."""

# ── OS NOMES, com o que combina com eles ───
#    nomes: (singular, plural, gênero) · m, f, ou mf (serve aos dois) · None no lugar de um: não se diz assim ("os óculos", "a saudade")
#    faz: o que eles fazem (um, vários) · como: como são (ele, ela, eles, elas) · fiz: o que eu fiz com eles · manda: o que se manda fazer com eles · quero: dá para pedir um?

_LETRA = lambda *L: [(x, x, y, y) for x, y in L]      # o adjetivo que é igual para ele e para ela
GRUPOS = {'pt': {
    'pessoa': {'nomes': [('cliente', 'clientes', 'mf'), ('vendedor', 'vendedores', 'm'), ('vendedora', 'vendedoras', 'f'), ('gerente', 'gerentes', 'mf'), ('técnico', 'técnicos', 'm'), ('motoboy', 'motoboys', 'm'), ('freguês', 'fregueses', 'm')],
               'faz': [('chegou', 'chegaram'), ('saiu', 'saíram'), ('voltou', 'voltaram'), ('ligou', 'ligaram')],
               'como': [('novo', 'nova', 'novos', 'novas'), ('simpático', 'simpática', 'simpáticos', 'simpáticas'), ('alto', 'alta', 'altos', 'altas')]},
    'objeto': {'nomes': [('lente', 'lentes', 'f'), ('armação', 'armações', 'f'), ('estojo', 'estojos', 'm'), ('caixa', 'caixas', 'f'), ('pacote', 'pacotes', 'm'), (None, 'óculos', 'm'), ('cartão', 'cartões', 'm')],
               'faz': [('chegou', 'chegaram'), ('sumiu', 'sumiram'), ('apareceu', 'apareceram')],
               'como': [('novo', 'nova', 'novos', 'novas'), ('bonito', 'bonita', 'bonitos', 'bonitas'), ('caro', 'cara', 'caros', 'caras'), *_LETRA(('leve', 'leves'), ('grande', 'grandes'), ('azul', 'azuis'))],
               'fiz': ['comprei', 'vendemos', 'guardei', 'separei'], 'manda': ['confere', 'mostra', 'guarda', 'separa'], 'quero': True},
    'papel': {'nomes': [('recibo', 'recibos', 'm'), ('relatório', 'relatórios', 'm'), ('contrato', 'contratos', 'm'), ('catálogo', 'catálogos', 'm'), ('nota', 'notas', 'f')],
              'faz': [('chegou', 'chegaram'), ('sumiu', 'sumiram'), ('apareceu', 'apareceram')],
              'como': [('novo', 'nova', 'novos', 'novas'), ('antigo', 'antiga', 'antigos', 'antigas'), ('completo', 'completa', 'completos', 'completas')],
              'fiz': ['guardei', 'conferi', 'imprimi', 'separei'], 'manda': ['confere', 'mostra', 'guarda', 'imprime'], 'quero': True},
    'lugar': {'nomes': [('loja', 'lojas', 'f'), ('sala', 'salas', 'f'), ('depósito', 'depósitos', 'm'), ('escritório', 'escritórios', 'm')],
              'faz': [('abriu', 'abriram'), ('fechou', 'fecharam'), ('encheu', 'encheram')],
              'como': [('novo', 'nova', 'novos', 'novas'), ('bonito', 'bonita', 'bonitos', 'bonitas'), ('limpo', 'limpa', 'limpos', 'limpas'), *_LETRA(('grande', 'grandes'))]},
    'servico': {'nomes': [('entrega', 'entregas', 'f'), ('venda', 'vendas', 'f'), ('troca', 'trocas', 'f'), ('conserto', 'consertos', 'm'), ('pedido', 'pedidos', 'm'), ('compra', 'compras', 'f'), ('visita', 'visitas', 'f'),
                          ('devolução', 'devoluções', 'f'), ('pagamento', 'pagamentos', 'm'), ('consulta', 'consultas', 'f'), ('ajuste', 'ajustes', 'm')],
                'faz': [('atrasou', 'atrasaram'), ('demorou', 'demoraram'), ('terminou', 'terminaram')],
                'como': [('novo', 'nova', 'novos', 'novas'), *_LETRA(('simples', 'simples'), ('urgente', 'urgentes'), ('especial', 'especiais'))],
                'fiz': ['cancelei', 'anotei', 'registrei', 'confirmei'], 'manda': ['confere', 'confirma', 'cancela', 'anota'], 'quero': True},
    'valor': {'nomes': [('preço', 'preços', 'm'), ('prazo', 'prazos', 'm'), ('desconto', 'descontos', 'm'), ('frete', 'fretes', 'm')],
              'faz': [('mudou', 'mudaram'), ('aumentou', 'aumentaram'), ('diminuiu', 'diminuíram')],
              'como': [('novo', 'nova', 'novos', 'novas'), ('justo', 'justa', 'justos', 'justas'), ('pequeno', 'pequena', 'pequenos', 'pequenas')],
              'fiz': ['anotei', 'conferi', 'mudei'], 'manda': ['confere', 'anota', 'muda', 'mostra']},
    'problema': {'nomes': [('problema', 'problemas', 'm'), ('dúvida', 'dúvidas', 'f'), ('erro', 'erros', 'm')],
                 'faz': [('apareceu', 'apareceram'), ('voltou', 'voltaram'), ('sumiu', 'sumiram')],
                 'como': [('novo', 'nova', 'novos', 'novas'), ('sério', 'séria', 'sérios', 'sérias'), ('antigo', 'antiga', 'antigos', 'antigas')],
                 'fiz': ['resolvi', 'anotei', 'achei'], 'manda': ['resolve', 'anota', 'explica']},
    'sentimento': {'nomes': [('alegria', None, 'f'), ('medo', None, 'm'), ('saudade', None, 'f'), ('raiva', None, 'f')], 'faz': [('voltou', 'voltaram'), ('passou', 'passaram'), ('aumentou', 'aumentaram')]},
    'tempo': {'nomes': [('chuva', None, 'f'), ('vento', None, 'm'), ('calor', None, 'm'), ('frio', None, 'm')], 'faz': [('voltou', 'voltaram'), ('passou', 'passaram'), ('aumentou', 'aumentaram')]},
}, 'es': {
    'pessoa': {'nomes': [('cliente', 'clientes', 'mf'), ('vendedor', 'vendedores', 'm'), ('vendedora', 'vendedoras', 'f'), ('gerente', 'gerentes', 'mf'), ('técnico', 'técnicos', 'm'), ('motoquero', 'motoqueros', 'm'), ('cajero', 'cajeros', 'm')],
               'faz': [('llegó', 'llegaron'), ('salió', 'salieron'), ('volvió', 'volvieron'), ('llamó', 'llamaron')],
               'como': [('nuevo', 'nueva', 'nuevos', 'nuevas'), ('simpático', 'simpática', 'simpáticos', 'simpáticas'), ('alto', 'alta', 'altos', 'altas')]},
    'objeto': {'nomes': [('lente', 'lentes', 'f'), ('armazón', 'armazones', 'm'), ('estuche', 'estuches', 'm'), ('caja', 'cajas', 'f'), ('paquete', 'paquetes', 'm'), (None, 'anteojos', 'm'), ('tarjeta', 'tarjetas', 'f')],
               'faz': [('llegó', 'llegaron'), ('desapareció', 'desaparecieron'), ('apareció', 'aparecieron')],
               'como': [('nuevo', 'nueva', 'nuevos', 'nuevas'), ('lindo', 'linda', 'lindos', 'lindas'), ('caro', 'cara', 'caros', 'caras'), ('liviano', 'liviana', 'livianos', 'livianas'), *_LETRA(('grande', 'grandes'), ('azul', 'azules'))],
               'fiz': ['compré', 'vendimos', 'guardé', 'separé'], 'manda': ['revisá', 'mostrame', 'guardá', 'separá'], 'quero': True},
    'papel': {'nomes': [('recibo', 'recibos', 'm'), ('informe', 'informes', 'm'), ('contrato', 'contratos', 'm'), ('catálogo', 'catálogos', 'm'), ('factura', 'facturas', 'f')],
              'faz': [('llegó', 'llegaron'), ('desapareció', 'desaparecieron'), ('apareció', 'aparecieron')],
              'como': [('nuevo', 'nueva', 'nuevos', 'nuevas'), ('viejo', 'vieja', 'viejos', 'viejas'), ('completo', 'completa', 'completos', 'completas')],
              'fiz': ['guardé', 'revisé', 'imprimí', 'separé'], 'manda': ['revisá', 'mostrame', 'guardá', 'imprimí'], 'quero': True},
    'lugar': {'nomes': [('tienda', 'tiendas', 'f'), ('sala', 'salas', 'f'), ('depósito', 'depósitos', 'm'), ('oficina', 'oficinas', 'f')],
              'faz': [('abrió', 'abrieron'), ('cerró', 'cerraron')],
              'como': [('nuevo', 'nueva', 'nuevos', 'nuevas'), ('lindo', 'linda', 'lindos', 'lindas'), ('limpio', 'limpia', 'limpios', 'limpias'), *_LETRA(('grande', 'grandes'))]},
    'servico': {'nomes': [('entrega', 'entregas', 'f'), ('venta', 'ventas', 'f'), ('cambio', 'cambios', 'm'), ('arreglo', 'arreglos', 'm'), ('pedido', 'pedidos', 'm'), ('compra', 'compras', 'f'), ('visita', 'visitas', 'f'),
                          ('devolución', 'devoluciones', 'f'), ('pago', 'pagos', 'm'), ('consulta', 'consultas', 'f'), ('ajuste', 'ajustes', 'm')],
                'faz': [('tardó', 'tardaron'), ('empezó', 'empezaron'), ('terminó', 'terminaron')],
                'como': [('nuevo', 'nueva', 'nuevos', 'nuevas'), *_LETRA(('simple', 'simples'), ('urgente', 'urgentes'), ('especial', 'especiales'))],
                'fiz': ['cancelé', 'anoté', 'registré', 'confirmé'], 'manda': ['revisá', 'confirmá', 'cancelá', 'anotá'], 'quero': True},
    'valor': {'nomes': [('precio', 'precios', 'm'), ('plazo', 'plazos', 'm'), ('descuento', 'descuentos', 'm'), ('costo', 'costos', 'm')],
              'faz': [('cambió', 'cambiaron'), ('aumentó', 'aumentaron'), ('bajó', 'bajaron')],
              'como': [('nuevo', 'nueva', 'nuevos', 'nuevas'), ('justo', 'justa', 'justos', 'justas'), ('pequeño', 'pequeña', 'pequeños', 'pequeñas')],
              'fiz': ['anoté', 'revisé', 'cambié'], 'manda': ['revisá', 'anotá', 'cambiá', 'mostrame']},
    'problema': {'nomes': [('problema', 'problemas', 'm'), ('duda', 'dudas', 'f'), ('error', 'errores', 'm')],
                 'faz': [('apareció', 'aparecieron'), ('volvió', 'volvieron'), ('desapareció', 'desaparecieron')],
                 'como': [('nuevo', 'nueva', 'nuevos', 'nuevas'), ('serio', 'seria', 'serios', 'serias'), ('viejo', 'vieja', 'viejos', 'viejas')],
                 'fiz': ['resolví', 'anoté', 'encontré'], 'manda': ['resolvé', 'anotá', 'explicame']},
    'sentimento': {'nomes': [('alegría', None, 'f'), ('miedo', None, 'm'), ('nostalgia', None, 'f'), ('rabia', None, 'f')], 'faz': [('volvió', 'volvieron'), ('pasó', 'pasaron'), ('aumentó', 'aumentaron')]},
    'tempo': {'nomes': [('lluvia', None, 'f'), ('viento', None, 'm'), ('calor', None, 'm'), ('frío', None, 'm')], 'faz': [('volvió', 'volvieron'), ('pasó', 'pasaron'), ('aumentó', 'aumentaron')]},
}}
NOMES = ['Marta', 'Paulo', 'Lúcia', 'Diego', 'Carla', 'Hugo', 'Elisa', 'Bruno', 'Sara', 'Tomás', 'Nina', 'Caio']
SISTEMAS = ['Argus', 'Titan', 'Lulinet', 'Laulinet', 'Elia', 'Semp']
DO_SISTEMA = {'pt': ['respondeu', 'terminou', 'voltou'], 'es': ['respondió', 'terminó', 'volvió']}
DE = {'pt': {'armação': ['metal', 'acetato'], 'óculos': ['grau', 'sol'], 'estojo': ['couro'], 'caixa': ['papelão'], 'lente': ['contato'], 'pacote': ['papel']},
      'es': {'armazón': ['metal', 'acetato'], 'anteojos': ['sol', 'lectura'], 'estuche': ['cuero'], 'caja': ['cartón'], 'lente': ['contacto'], 'paquete': ['papel']}}      # "armação de metal": a coisa, e o nome que a completa


# ── QUEM FALA, E DE QUEM: os verbos sem nome ───

PRONOMES = {'pt': [('ele', 'm', 's'), ('ela', 'f', 's'), ('eles', 'm', 'p'), ('elas', 'f', 'p')], 'es': [('él', 'm', 's'), ('ella', 'f', 's'), ('ellos', 'm', 'p'), ('ellas', 'f', 'p')]}
DO_MODO = {'pt': [('respondeu', 'responderam', ('bem', 'mal', 'devagar', 'depressa')), ('falou', 'falaram', ('bem', 'mal', 'devagar', 'baixo')), ('andou', 'andaram', ('devagar', 'depressa')), ('trabalhou', 'trabalharam', ('bem', 'mal', 'devagar', 'depressa'))],
           'es': [('contestó', 'contestaron', ('bien', 'mal', 'despacio', 'rápido')), ('habló', 'hablaron', ('bien', 'mal', 'despacio', 'bajo')), ('caminó', 'caminaron', ('despacio', 'rápido')), ('trabajó', 'trabajaron', ('bien', 'mal', 'despacio', 'rápido'))]}      # cada verbo, com os modos que se dizem com ele
FICOU = {'pt': ('ficou', 'ficaram'), 'es': ('quedó', 'quedaron')}
COMO_FICOU = {'pt': [('cansado', 'cansada', 'cansados', 'cansadas'), ('tranquilo', 'tranquila', 'tranquilos', 'tranquilas'), *_LETRA(('contente', 'contentes'), ('triste', 'tristes'))],
              'es': [('cansado', 'cansada', 'cansados', 'cansadas'), ('tranquilo', 'tranquila', 'tranquilos', 'tranquilas'), ('contento', 'contenta', 'contentos', 'contentas'), *_LETRA(('triste', 'tristes'))]}
NOS = {'pt': {'foi': ['chegamos', 'voltamos', 'saímos', 'ligamos'], 'vai': ['chegamos', 'voltamos', 'saímos', 'ligamos']}, 'es': {'foi': ['llegamos', 'volvimos', 'salimos', 'llamamos'], 'vai': ['llegamos', 'volvemos', 'salimos', 'llamamos']}}
QUERO = {'pt': ['quero', 'preciso de'], 'es': ['quiero', 'necesito']}


# ── O RESTO DA FRASE ───

ARTIGOS = {'pt': {'d': {('m', 's'): 'o', ('f', 's'): 'a', ('m', 'p'): 'os', ('f', 'p'): 'as'}, 'i': {('m', 's'): 'um', ('f', 's'): 'uma', ('m', 'p'): 'uns', ('f', 'p'): 'umas'}},
           'es': {'d': {('m', 's'): 'el', ('f', 's'): 'la', ('m', 'p'): 'los', ('f', 'p'): 'las'}, 'i': {('m', 's'): 'un', ('f', 's'): 'una', ('m', 'p'): 'unos', ('f', 'p'): 'unas'}}}
NUMEROS = {'pt': [('dois', 'duas'), ('três', 'três'), ('quatro', 'quatro'), ('cinco', 'cinco'), ('seis', 'seis'), ('dez', 'dez')], 'es': [('dos', 'dos'), ('tres', 'tres'), ('cuatro', 'cuatro'), ('cinco', 'cinco'), ('seis', 'seis'), ('diez', 'diez')]}
ORDINAIS = {'pt': [('primeiro', 'primeira'), ('segundo', 'segunda'), ('terceiro', 'terceira'), ('quarto', 'quarta')], 'es': [('primer', 'primera'), ('segundo', 'segunda'), ('tercer', 'tercera'), ('cuarto', 'cuarta')]}      # antes do nome, em espanhol, "primero" e "tercero" perdem o fim
DIA = {'pt': {'foi': ['hoje', 'ontem'], 'vai': ['amanhã', 'hoje']}, 'es': {'foi': ['hoy', 'ayer'], 'vai': ['mañana', 'hoy']}}      # o dia, no tempo do verbo: ninguém "voltou amanhã"
HORA = {'pt': ['cedo', 'tarde', 'depois'], 'es': ['temprano', 'tarde', 'después']}
PREPOSICOES = {'pt': ['com', 'para', 'sem', 'sobre'], 'es': ['con', 'para', 'sin', 'sobre']}
LIGA = [('objeto', 0, 'objeto'), ('objeto', 1, 'pessoa'), ('objeto', 2, 'objeto'), ('papel', 1, 'pessoa'), ('papel', 3, 'servico'), ('papel', 3, 'valor')]      # o que se liga com o quê, e por qual preposição: "a caixa sem a lente", "o relatório sobre a entrega"
CONJUNCOES = {'pt': ['e', 'mas', 'ou'], 'es': ['y', 'pero', 'o']}


# ── O QUE UM CLIENTE DIZ ───

MODELOS = ['aviador', 'redondo', 'quadrado', 'gatinho', 'Lucien', 'Céleste', 'retangular', 'Rosé', 'Oriel']
ABRE = ['quero', 'queria', 'preciso', 'gostaria de']
