X = {
    'natal-longe-da-familia': ['Navidad sin los míos, qué difícil, {robo}', 'la familia lejos en Navidad me duele'],
    'pascoa-familia-reunida': ['Hoy se junta toda la familia para el almuerzo de Pascua', 'Almuerzo de Pascua en familia, {robo}', 'la Pascua es para estar todos juntos'],
    'aniversario-mais-um-ano': ['Otro año de vida, gracias a Dios', '{robo}, cumplí un año más, ¿puedes creerlo?'],
    'aniversario-esquecido': ['Me olvidé de un cumpleaños, qué vergüenza', 'Olvidé una fecha de cumpleaños, {robo}'],
    'aniversario-surpresa': ['Se viene una fiesta sorpresa, {robo}', 'estoy preparando una sorpresa de cumpleaños'],
    'aniversario-de-neto': ['Mi nieto cumple años, {robo}', 'cumpleaños de mi nieto, estoy feliz'],
    'aniversario-de-socio': ['Hay que saludar al socio hoy', 'cumpleaños de mi socio, hay que felicitarlo'],
    'cantar-parabens': ['Vamos a cantar el cumpleaños feliz, {robo}', 'canta conmigo el cumpleaños feliz'],
    'aniversario-quinze-anos': ['Mi hija va a cumplir quince años', 'Fiesta de debutante en casa, {robo}', 'Mi hija se prepara para su fiesta de quince, {robo}'],
    'saudade-da-terra-natal': ['Extraño mi tierra natal', 'nostalgia de casa, {robo}', '{robo}, a veces me da nostalgia el lugar de donde vengo'],
    'ferias-escolares': ['Vacaciones escolares, los chicos en casa', 'vacaciones escolares, los niños en casa'],
    'cliente-proposito-ano': ['Quiero empezar el año arreglando la casa', 'quiero empezar el año renovando mi casa', 'año nuevo, casa nueva, {robo}'],
}
for f in 'abc':
    p = '.tmpw/%s.txt' % f
    L = open(p, encoding='utf8').read().split('\n')
    out = []
    cur = None
    for ln in L:
        out.append(ln)
        if ln.startswith('S '):
            cur = ln[2:].split('|')[0]
        if ln.startswith('ER ') and cur in X:
            out.append('EX ' + ' // '.join(X[cur]))
    open(p, 'w', encoding='utf8').write('\n'.join(out))
