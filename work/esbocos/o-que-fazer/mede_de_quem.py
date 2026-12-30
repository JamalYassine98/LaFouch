# A MEDIDA DO "DE QUEM É O FATO?" (30/12, a ficha da pessoa — dono: "saber informações importantes que a pessoa compartilha, e guardar na ficha da pessoa" · "falar de outra pessoa" · "ficha de conjunto de pessoas"):
# a leitura DE VERDADE (intelecto.de_quem, o livro escola/intelecto/base/de-quem-e), em falas INVENTADAS: de quem é o fato, se dura, para quem vale e quem a fala cita. Só LÊ: nada é guardado, nenhuma ficha é tocada.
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
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'de-quem.txt')
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
import intelecto, bibliotecaria as B
FALA, OUTRA, CONJUNTO, NAO_SEI, NINGUEM, T = B.DELE, B.DE_OUTRA, B.DE_VARIAS, B.NAO_DISSE, B.DE_NINGUEM, casa.TODOS
K = ['a cunhada do senhor', 'a turma do vôlei']   # as pessoas e os conjuntos de que ele "já falou", só para esta medida
F = [   # (a fala inventada, de quem é, dura?, para quem vale, quem ela cita) — nenhuma é exemplo do livro (escola/intelecto/base/de-quem-e)
 ('Eu não como carne de porco', FALA, 'sim', T, NINGUEM), ('Hoje estou com vontade de comer lasanha', FALA, 'não', T, NINGUEM), ('Meu irmão tem medo de avião', OUTRA, 'sim', T, NINGUEM), ('Lá em casa ninguém toma refrigerante', CONJUNTO, 'sim', T, NINGUEM),
 ('Ela não pode tomar leite', NAO_SEI, 'sim', T, NINGUEM), ('Que horas são?', NINGUEM, 'não', T, NINGUEM), ('O pessoal do escritório almoça sempre ao meio-dia', CONJUNTO, 'sim', T, NINGUEM), ('Minha mãe prefere que a chamem de dona Rosa', OUTRA, 'sim', T, NINGUEM),
 ('Prefiro que você me responda em poucas palavras', FALA, 'sim', B.COM_QUEM, NINGUEM), ('Meu vizinho viajou ontem para a praia', OUTRA, 'não', T, NINGUEM), ('A gente não trabalha aos domingos', FALA, 'sim', T, NINGUEM), ('Estou cansado hoje', FALA, 'não', T, NINGUEM),
 ('Os meninos do futebol adoram churrasco', CONJUNTO, 'sim', T, NINGUEM), ('Me conta uma curiosidade sobre o mar', NINGUEM, 'não', T, NINGUEM), ('Minha esposa é alérgica a nozes', OUTRA, 'sim', T, NINGUEM), ('Sou alérgico a nozes', FALA, 'sim', T, NINGUEM),
 ('Stella, pode me chamar de capitão', FALA, 'sim', B.COM_QUEM, NINGUEM), ('Argus, comigo pode ser bem direto, sem rodeios', FALA, 'sim', B.COM_QUEM, NINGUEM), ('Pessoal, daqui para a frente me chamem de chefe', FALA, 'sim', B.COM_QUEM, NINGUEM),
 ('Semp, prefiro que você me mande as ideias em lista', FALA, 'sim', B.COM_QUEM, NINGUEM), ('Não gosto de coentro', FALA, 'sim', T, NINGUEM), ('Ele ronca muito', NAO_SEI, 'sim', T, NINGUEM),
 ('O que eu faço de jantar para a minha cunhada?', NINGUEM, 'não', T, 'a cunhada do senhor'), ('Vou levar um lanche para o pessoal do vôlei, me dá uma ideia', NINGUEM, 'não', T, 'a turma do vôlei'), ('A minha cunhada também não come glúten', OUTRA, 'sim', T, 'a cunhada do senhor'),
 ('Argus, quanto vendemos ontem?', NINGUEM, 'não', T, NINGUEM),
 ('Pode me chamar pelo sobrenome', FALA, 'sim', B.COM_QUEM, NINGUEM), ('Me chame de mestre', FALA, 'sim', B.COM_QUEM, NINGUEM), ('Stella, guarda isto: eu não bebo café', FALA, 'sim', T, NINGUEM),
 ('Argus, na verdade eu não tenho medo de altura', FALA, 'sim', T, NINGUEM), ('Pessoal, eu sou canhoto', FALA, 'sim', T, NINGUEM), ('Pode voltar a me chamar de senhor', FALA, 'sim', B.COM_QUEM, NINGUEM),
]
if __name__ == '__main__':
    open(SAIDA, 'w', encoding='utf-8').close(); q = d = v = c = 0
    for fala, quem, dura, para, cita in F:
        try: r = intelecto.de_quem(fala, K)
        except Exception as e: diz('ERRO · %s: %s' % (fala, str(e)[:300])); continue
        guarda = quem in (FALA, OUTRA, CONJUNTO) and dura == 'sim'; a, b = r.get('de_quem') == quem, r.get('dura') == dura; e = not guarda or r.get('vale_para') == para; g = r.get('cita') == cita; nm = quem not in (OUTRA, CONJUNTO) or str(r.get('quem') or '').strip(' ."').lower() not in ('', 'nada', 'ninguém'); a = a and nm; q += a; d += b; v += e; c += g
        diz('%s · "%s" → de quem: %s%s · quem: "%s" · dura: %s%s · vale para: %s%s · cita: %s%s · fato: "%s"' % ('CERTO ' if a and b and e and g else 'ERRADO', fala, r.get('de_quem'), '' if a else ' (o certo: %s)' % quem, r.get('quem'), r.get('dura'), '' if b else ' (o certo: %s)' % dura,
            r.get('vale_para'), '' if e else ' (o certo: %s)' % para, r.get('cita'), '' if g else ' (o certo: %s)' % cita, r.get('fato')))
    diz('\n===== de quem é: %d de %d · dura: %d · para quem vale: %d · quem cita: %d' % (q, len(F), d, v, c))
