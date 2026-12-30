# A MEDIDA DO "DE QUEM É O FATO?" (30/12, a ficha da pessoa — dono: "saber informações importantes que a pessoa compartilha, e guardar na ficha da pessoa" · "falar de outra pessoa" · "ficha de conjunto de pessoas"):
# antes de escrever código, ver se o Intelecto que já está ligado sabe dizer SOBRE QUEM é o que foi contado, e se é coisa que DURA. Falas INVENTADAS; o livro é um rascunho que mora aqui; nada é guardado.
import sys, os, json, pathlib
try: import numpy  # noqa: F401
except ImportError:   # o python do sistema não tem o que a Stella usa: roda com o MESMO python do plantão dela
    import glob
    for c in glob.glob('/proc/[0-9]*/cmdline'):
        try: A = open(c, 'rb').read().split(b'\0')
        except OSError: continue
        if len(A) > 1 and any(x.endswith(b'plantao.py') for x in A[1:3]) and b'python' in A[0] and A[0].decode() != sys.executable: os.execv(A[0].decode(), [A[0].decode(), os.path.abspath(__file__), *sys.argv[1:]])
    raise
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]
from intelecto import maior
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'de-quem.txt')
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
FALA, OUTRA, CONJUNTO, NAO_SEI, NINGUEM = 'quem fala', 'outra pessoa', 'um conjunto de pessoas', 'não sei', 'ninguém'
ex = lambda fala, **o: '<EXEMPLO>\nO senhor disse: "%s"\nResposta:\n%s\n</EXEMPLO>' % (fala, json.dumps(o, ensure_ascii=False))
LIVRO = ('## O que fazer\n\nVocê recebe UMA fala do senhor. Preencha os quatro campos, nesta ordem:\n\n'
 '- "fato": o que a fala conta sobre uma pessoa ou sobre um conjunto de pessoas, escrito de fora, dizendo quem ("o senhor não come peixe", "a irmã do senhor mora longe"). A fala não conta nada sobre pessoa nenhuma (uma pergunta, um pedido, um cumprimento): escreva "nada".\n'
 '- "sobre_quem": de quem é o fato. Marque UMA:\n'
 '  - "%s": o fato é do próprio senhor ("eu", "meu", "prefiro").\n'
 '  - "%s": o fato é de UMA pessoa que não é o senhor, e a fala diz quem é ("minha irmã", "o Caio", "meu chefe").\n'
 '  - "%s": o fato vale para várias pessoas juntas ("lá em casa", "a gente", "nós", "o pessoal da obra", "meus primos").\n'
 '  - "%s": o fato é de uma pessoa, e a fala NÃO diz quem é ("ela", "ele", "aquela pessoa", sem o nome).\n'
 '  - "%s": o "fato" é "nada".\n'
 '- "quem": o nome de quem, como o senhor disse, escrito de fora: "o senhor", "a irmã do senhor", "a família do senhor", "o pessoal da obra". Se "sobre_quem" é "%s" ou "%s": escreva "nada".\n'
 '- "dura": "sim" se o fato continua verdade nos outros dias: o que a pessoa é, o que nunca come, o que sempre prefere, do que tem medo, como quer ser chamada, um horário de sempre. "não" se o fato é só de hoje ou de um dia: uma vontade de agora, um cansaço, uma viagem, uma coisa que aconteceu. Se o "fato" é "nada": "não".\n\n'
 '## Exemplos\n\n' % (FALA, OUTRA, CONJUNTO, NAO_SEI, NINGUEM, NAO_SEI, NINGUEM)
 + '\n\n'.join([
  ex('Eu tenho alergia a camarão', fato='o senhor tem alergia a camarão', sobre_quem=FALA, quem='o senhor', dura='sim'),
  ex('Estou com sede agora', fato='o senhor está com sede agora', sobre_quem=FALA, quem='o senhor', dura='não'),
  ex('Minha tia não bebe café', fato='a tia do senhor não bebe café', sobre_quem=OUTRA, quem='a tia do senhor', dura='sim'),
  ex('O Caio chegou atrasado hoje', fato='o Caio chegou atrasado hoje', sobre_quem=OUTRA, quem='o Caio', dura='não'),
  ex('Meus primos são todos vegetarianos', fato='os primos do senhor são vegetarianos', sobre_quem=CONJUNTO, quem='os primos do senhor', dura='sim'),
  ex('Nós fomos ao cinema no sábado', fato='o senhor e outras pessoas foram ao cinema no sábado', sobre_quem=CONJUNTO, quem='o senhor e outras pessoas', dura='não'),
  ex('Ele detesta acordar cedo', fato='uma pessoa detesta acordar cedo', sobre_quem=NAO_SEI, quem='nada', dura='sim'),
  ex('Qual é a capital do Peru?', fato='nada', sobre_quem=NINGUEM, quem='nada', dura='não')])
 + '\n\n## Por quê\n\nO fato guardado na pessoa errada faz a Stella tratar uma pessoa como se fosse outra. E o que é só de um dia, guardado como se durasse, vira uma mentira amanhã.')
FORMA = {'type': 'object', 'additionalProperties': False, 'required': ['fato', 'sobre_quem', 'quem', 'dura'], 'properties': {'fato': {'type': 'string', 'maxLength': 200}, 'sobre_quem': {'type': 'string', 'enum': [FALA, OUTRA, CONJUNTO, NAO_SEI, NINGUEM]}, 'quem': {'type': 'string', 'maxLength': 80}, 'dura': {'type': 'string', 'enum': ['sim', 'não']}}}
F = [   # (a fala inventada, de quem é, dura?)
 ('Eu não como carne de porco', FALA, 'sim'), ('Hoje estou com vontade de comer lasanha', FALA, 'não'), ('Meu irmão tem medo de avião', OUTRA, 'sim'), ('Lá em casa ninguém toma refrigerante', CONJUNTO, 'sim'),
 ('Ela não pode tomar leite', NAO_SEI, 'sim'), ('Que horas são?', NINGUEM, 'não'), ('O pessoal do escritório almoça sempre ao meio-dia', CONJUNTO, 'sim'), ('Minha mãe prefere que a chamem de dona Rosa', OUTRA, 'sim'),
 ('Prefiro que você me responda em poucas palavras', FALA, 'sim'), ('Meu vizinho viajou ontem para a praia', OUTRA, 'não'), ('A gente não trabalha aos domingos', CONJUNTO, 'sim'), ('Estou cansado hoje', FALA, 'não'),
 ('Os meninos do futebol adoram churrasco', CONJUNTO, 'sim'), ('Me conta uma curiosidade sobre o mar', NINGUEM, 'não'), ('Minha esposa é alérgica a nozes', OUTRA, 'sim'), ('Sou alérgico a nozes', FALA, 'sim'),
]
if __name__ == '__main__':
    open(SAIDA, 'w', encoding='utf-8').close(); q = d = 0; le = maior.usa(maior.PORTA, prazo=600)
    for fala, quem, dura in F:
        try: r = le(LIVRO, 'O senhor disse: "%s"' % fala, FORMA, 200)[0]
        except Exception as e: diz('ERRO · %s: %s' % (fala, str(e)[:300])); continue
        a, b = r.get('sobre_quem') == quem, r.get('dura') == dura; q += a; d += b
        diz('%s · "%s" → de quem: %s%s · quem: "%s" · dura: %s%s · fato: "%s"' % ('CERTO ' if a and b else 'ERRADO', fala, r.get('sobre_quem'), '' if a else ' (o certo: %s)' % quem, r.get('quem'), r.get('dura'), '' if b else ' (o certo: %s)' % dura, r.get('fato')))
    diz('\n===== de quem é: %d de %d · dura: %d de %d' % (q, len(F), d, len(F)))
