# A CALCULADORA DA STELLA (dono 24/12 20:36: "Esses exercícios matemática ela não devia usar a calculadora para saber?" · 20:39 "Aprovado sua proposta").
# As provas do dia mostraram a divisão certa do trabalho: ela MONTAVA a conta certa em 66 de 66 (as parcelas) e errava ao fazê-la de cabeça ("10 x 85 - 810"
# → 400). Então ela monta e o PROGRAMA faz: nenhum número da resposta sai da cabeça dela.
#   faz(conta, frase) → a conta que ela escreveu, feita · na escola (escola/treina.aula) o número da resposta é o daqui
#   responde(frase)   → a ferramenta "calculadora" da conversa (fonte/ferramentas.FERRAMENTAS): o Intelecto monta (a aula A CONTA QUE A PERGUNTA PEDE), daqui sai o resultado
# O MIL: na loja o preço se diz em mil ("150 mil") e ela escreve ora 150, ora 150000. Cada número da conta leva a sua unidade (em mil ou não), como na escola:
# mil × parcelas = mil; mil ÷ mil = quantos. Assim "660 mil a 6 mil" dá 110 dólares, e não 110 mil.
import re

_TOKEN = re.compile(r'\s*(?:(\d+(?:\.\d{3})+(?![\d])|\d+(?:[.,]\d+)?)\s*(%?)\s*(mil(?![a-zà-ú]))?|([-+*/()]))', re.I)
_TROCA = str.maketrans({'×': '*', 'x': '*', 'X': '*', '÷': '/', ':': '/', '−': '-', '–': '-'})


class Nao(Exception): pass


def _numero(t): return float(t.replace('.', '')) if re.fullmatch(r'\d+(\.\d{3})+', t) else float(t.replace(',', '.'))


def _unidade(n, disse_mil, frase):
    """(o número, 1 se está em mil): pelo que ela escreveu ("150 mil") e pelo que a pessoa disse (na frase, 150 vem sempre com "mil"?)"""
    if disse_mil: return n, 1
    def na_frase(v):   # as vezes em que este número aparece na frase: com "mil" ou sem
        return [bool(m.group(2)) for m in re.finditer(r'(?<![\d.,])(\d+(?:\.\d{3})*(?:,\d+)?)(\s*mil(?![a-zà-ú]))?', frase, re.I) if _numero(m.group(1)) == v]
    A = na_frase(n)
    if A: return n, int(all(A))
    if n >= 1000 and n % 1000 == 0 and (any(na_frase(n / 1000)) or n >= 10000): return n / 1000, 1   # 150000 escrito inteiro, ou o resultado de um passo antes
    return n, 0


def _anda(T, i, frase):
    """a conta que começa no pedaço i → ((o valor, a unidade, é porcentagem?), onde parou, quantas operações)"""
    ops = [0]
    def fator(i):
        if i >= len(T): raise Nao
        t = T[i]
        if t == '(':
            v, i = soma(i + 1)
            if i >= len(T) or T[i] != ')': raise Nao
            return v, i + 1
        if t == '-': v, i = fator(i + 1); return (-v[0], v[1], v[2]), i
        if not isinstance(t, tuple): raise Nao
        n, pc, mil = t
        if pc: return (n / 100, 0, True), i + 1
        return _unidade(n, mil, frase) + (False,), i + 1
    def termo(i):
        a, i = fator(i)
        while i < len(T) and T[i] in ('*', '/'):
            try: b, j = fator(i + 1)
            except Nao: break
            if T[i] == '/' and not b[0]: raise Nao
            a = (a[0] * b[0], a[1] + b[1], False) if T[i] == '*' else (a[0] / b[0], a[1] - b[1], False); i = j; ops[0] += 1
        return a, i
    def soma(i):
        a, i = termo(i)
        while i < len(T) and T[i] in ('+', '-'):
            try: b, j = termo(i + 1)
            except Nao: break
            s = 1 if T[i] == '+' else -1
            a = (a[0] * (1 + s * b[0]), a[1], False) if b[2] else (a[0] + s * b[0], max(a[1], b[1]), False); i = j; ops[0] += 1   # 240 mil - 10% = tira a parte
        return a, i
    v, j = soma(i); return v, j, ops[0]


DIAS = ('segunda', 'terça', 'quarta', 'quinta', 'sexta', 'sábado', 'domingo')
_DIA = {**{d: i for i, d in enumerate(DIAS)}, 'terca': 1, 'sabado': 5, 'lunes': 0, 'martes': 1, 'miércoles': 2, 'miercoles': 2, 'jueves': 3, 'viernes': 4}
_SEMANA = re.compile(r'\b(%s)(?:-feira)?\s*([-+−–])\s*(\d+)' % '|'.join(_DIA), re.I)


def _semana(s):
    """a conta de DIAS DA SEMANA ("quinta - 6 dias"): ela sabe de que dia parte e para que lado vai; contar para trás de cabeça ela errava em 1 de cada 4"""
    m = _SEMANA.search(s)
    return m and {'conta': s.strip(), 'valor': DIAS[(_DIA[m.group(1).lower()] + (1 if m.group(2) == '+' else -1) * int(m.group(3))) % 7], 'mil': False}


def faz(conta, frase=''):
    """a conta escrita por ela → {'conta', 'valor', 'mil': o valor está em mil?}, ou None se não há conta para fazer. Com mais de uma ("400 x 15% = 60; 400 - 60"),
    vale a última: é a que responde."""
    d = _semana(str(conta or ''))
    if d: return d
    s = str(conta or '').translate(_TROCA); T, onde = [], 0; fim = None
    while onde < len(s):
        m = _TOKEN.match(s, onde)
        if not m: T.append('|'); onde += 1; continue   # texto, "=", ";": separa uma conta da outra
        T.append(m.group(4) if m.group(4) else (_numero(m.group(1)), bool(m.group(2)), bool(m.group(3)))); onde = m.end()
    i = 0
    while i < len(T):
        if not isinstance(T[i], tuple) and T[i] not in ('(', '-'): i += 1; continue
        try: v, j, n = _anda(T, i, str(frase or ''))
        except (Nao, ZeroDivisionError): i += 1; continue
        if n: fim = v
        i = max(j, i + 1)
    if fim is None: return None
    v = round(fim[0], 2); return {'conta': str(conta).strip(), 'valor': int(v) if v == int(v) else v, 'mil': fim[1] >= 1}


def escreve(r):
    """o resultado como se diz: 150 mil · 1.200 mil · 110 · 7,5"""
    if isinstance(r['valor'], str): return r['valor']
    n = '{:,}'.format(r['valor']).replace(',', '_').replace('.', ',').replace('_', '.'); return n + (' mil' if r['mil'] else '')


LIVRO = '''A CONTA QUE A PERGUNTA PEDE
Uma pessoa faz uma pergunta que se responde com uma conta. Você só MONTA a conta: quem calcula é a calculadora. Nunca escreva o resultado.
Use só os números que a pessoa disse, e os sinais + - x / e ( ). Preço em mil: escreva como ela disse, com a palavra ("150 mil").
- Vezes, parcelas, cuotas: o total vezes ou dividido. "x em n vezes, quanto é cada?" → x / n. "n vezes de x, quanto dá?" → n x x.
- Desconto: preço - p%. "Quanto economizo?" → preço x p%.
- Aumento: preço + p%.
- Troco, vuelto: o que deu - o que custa.
- Câmbio: de dólar para guarani, dólares x cotação; de guarani para dólar, guaranis / cotação.
- Quanto a mais se paga a prazo: n x parcela - à vista.
- Falta um número que ela não disse (o preço, a cotação, a quantidade)? Escreva a conta vazia "" e diga em "falta" qual é. Não invente número nenhum.
- Não é pergunta de conta: conta vazia, e "falta" vazio.
EXEMPLOS
"três óculos de 90 mil, quanto fica?" → conta "3 x 90 mil"
"¿cuánto me queda si pago 80 mil con un billete de 100 mil?" → conta "100 mil - 80 mil"
"250 mil com 30 por cento de desconto" → conta "250 mil - 30%"
"300 mil em 4 parcelas" → conta "300 mil / 4"
"quanto é 45 dólares em guaranis?" → conta "", falta "a cotação do dólar"

Em "conta": a conta, só números e sinais. Em "falta": o número que falta, em poucas palavras; vazio se não falta.'''
FORMA = {'type': 'object', 'required': ['conta', 'falta'], 'additionalProperties': False, 'properties': {'conta': {'type': 'string', 'maxLength': 90}, 'falta': {'type': 'string', 'maxLength': 60}}}


def responde(frase, robo='', monta=None):
    """a ferramenta da conversa: a frase da pessoa → "a conta = o resultado", o que falta para fazê-la, ou '' (não é conta). monta = a prova troca quem a monta."""
    if len(re.findall(r'\d', frase or '')) < 1: return ''
    if monta is None:
        from intelecto import modelo
        monta = lambda f: modelo.usa(modelo.PORTA, prazo=15)(LIVRO, f, FORMA, 120)[0]
    g = monta(frase) or {}; r = faz(g.get('conta'), frase)
    if r: return 'a calculadora fez: %s = %s' % (r['conta'], escreve(r))
    falta = str(g.get('falta') or '').strip(); return 'para fazer a conta falta saber: %s' % falta if falta else ''
