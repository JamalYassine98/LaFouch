R = [
    ('Sextou, senhor. Merece comemorar mais uma semana vencida.', 'Que bom, senhor. Merece comemorar mais uma semana vencida.'),
    ('Llegó el viernes, señor. Merece celebrar otra semana vencida.', 'Qué bueno, señor. Merece celebrar otra semana vencida.'),
    ('Hoje é dia de lembrar com carinho.', 'Dia de lembrar com carinho, senhor.'),
    ('Hoy es día de recordar con cariño.', 'Día de recordar con cariño, señor.'),
    ('O tempo passa rápido, senhor. Já está na metade do caminho.', 'O tempo passa rápido, senhor. O caminho já vai adiantado.'),
    ('El tiempo pasa rápido, señor. Ya está a medio camino.', 'El tiempo pasa rápido, señor. El camino ya va adelantado.'),
    ('Metade vencida, senhor. // Que o resto', 'Boa marcha, senhor. // Que o resto'),
    ('Mitad vencida, señor. // Que el resto', 'Buena marcha, señor. // Que el resto'),
]
for f in 'abc':
    p = '.tmpw/%s.txt' % f
    t = open(p, encoding='utf8').read()
    for a, b in R:
        t = t.replace(a, b)
    open(p, 'w', encoding='utf8').write(t)
