import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A PROVA DA CALCULADORA (dono 24/12 20:39; cerebro/fonte/calculadora.py): as contas como ELA as escreveu nas provas do dia, com o resultado certo.
#   python3 prova_calculadora.py          → só o programa (sem motor)
#   python3 prova_calculadora.py ao-vivo  → o Intelecto maior monta a conta de cada fala (no PC)
sys.path.insert(0, casa.cerebro())
from fonte import calculadora as C
erros = []
def ok(nome, v, viu=''):
    print('ok   ' if v else 'ERRO ', nome, '' if v else viu)
    if not v: erros.append(nome)

ESCRITAS = [('10 x 85 - 810', 'al contado 810 mil; en 10 cuotas de 85 mil', '40 mil'), ('4 * 50000', 'son 4 cuotas de 50 mil', '200 mil'), ('1000000 / 10', 'um óculos de 1000 mil em 10 vezes', '100 mil'),
            ('380000 * 0.15 = 57000; 380000 - 57000 = 323000', 'si cuesta 380 mil y tiene 15%', '323 mil'), ('580 x 40 : 100', '40% numa peça de 580 mil', '232 mil'), ('660.000 / 6.000', '660 mil guaranis; com o dólar a 6 mil', '110'),
            ('460 * 15 / 100 = 69.  460 - 69 = 391', '15% em 460 mil', '391 mil'), ('240 mil - 10%', '240 mil com 10%', '216 mil'), ('3000 / 3', '3 mil em 3 vezes', '1 mil'), ('1200 * 0,95', 'uma peça de 1200 mil com 5%', '1.140 mil'),
            ('180 / 6 * 14', '6 porções, 180 gramas; 14 porções', '420'), ('(125 mil + 90 mil) x 2', '', '430 mil'), ('quinta - 6 dias', '', 'sexta'), ('jueves - 5 = sábado', '', 'sábado'), ('segunda + 14', '', 'segunda'), ('sexta-feira + 3 dias', '', 'segunda'), ('5 / 0', '', None), ('não sei', '', None), ('7', '', None)]
for c, f, v in ESCRITAS: r = C.faz(c, f); ok('%s → %s' % (c, v), (C.escreve(r) if r else None) == v, r)
ok('falta um número: diz qual, não inventa', C.responde('quanto é 60 dólares em guaranis?', monta=lambda f: {'conta': '', 'falta': 'a cotação do dólar'}) == 'para fazer a conta falta saber: a cotação do dólar')
ok('fala sem número nenhum: não é conta (nem chama o Intelecto)', C.responde('bom dia', monta=lambda f: 1 / 0) == '')

if sys.argv[1:] == ['ao-vivo']:
    from intelecto import maior
    FALAS = [('quanto fica 480 mil em 6 vezes?', '80 mil'), ('de quanto é o desconto de 25% em 320 mil?', '80 mil'), ('si me da 100 mil y el estuche sale 35 mil, ¿cuánto es el vuelto?', '65 mil'), ('soma para mim 125 mil, 90 mil e 40 mil', '255 mil'),
             ('dólar a 7300, quanto dá 60 dólares em guaranis?', '438'), ('o de 390 mil com 20% de desconto fica por quanto?', '312 mil'), ('¿en cuántos dólares queda un lente de 560 mil si el dólar está a 7 mil?', '80'), ('em 5 vezes de 75 mil ou 350 mil à vista: quanto a mais eu pago?', '25 mil'),
             ('quanto é 80 dólares em guaranis?', 'falta'), ('três estojos de 35 mil e dois cordões de 20 mil', '145 mil'), ('a conta de luz veio 300 mil este mês, que susto', ''), ('metade de 750 mil', '375 mil')]
    with maior.ligado(print):
        for f, v in FALAS: r = C.responde(f); ok('%s → %s' % (f, r), (v in r and bool(r)) if v else not r, 'esperado ' + (v or 'nada'))
print('RESULTADO: %d erro(s)' % len(erros)); sys.exit(bool(erros))
