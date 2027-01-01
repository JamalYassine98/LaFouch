"""O QUE O INTELECTO LEU NA FALA, e o que se faz com a dúvida dele (intelecto.livro · intelecto.leu · intelecto.cartao · intelecto.duvida · intelecto.segue · intelecto.comquem · mesa.le · mesa.chamado). O
modelo é de mentira: o que ele escreveria no formulário vai dito aqui, e se confere a consequência. Leu e escolheu, com certeza: é a ficha dele. Leu, e é nenhuma: as palavras não escolhem no lugar dele. Ficou
em dúvida: a memória cala, e as duas fichas vão ao estudo. Não leu: vale a reserva."""
from de_mentira import caso, fim
import atendimento, bibliotecaria, casa, fichas, intelecto, quem_ouve
from intelecto import leitura, modelo

LEU, PAGINAS, CONTOU = [{}], [], []; quem_ouve.poe(lambda o_que, valor: CONTOU.append((o_que, valor)))
modelo.vivo = lambda *a, **k: True


def usa(porta=None, prazo=None):
    """cada leitura dele, pelo formulário que pede: com quem ele fala · de quem é o fato · a da fala"""
    def anota(livro, pagina, forma, teto=120, **k):
        P = forma['properties']; PAGINAS.append((P, pagina)); f = LEU[0]
        if 'a_todos' in P: return f.get('com_quem', {'a_todos': 'não'}), 0.1, 1, {}
        if not {'mais_proxima', 'interpretacao', 'ele'} & set(P): return f.get('de_quem', {}), 0.1, 1, {}
        return {'interpretacao': 'o que ele quis dizer', 'assunto_do_pedido': 'café', 'continua': 'novo', **f.get('fala', {})}, 0.1, 1, {}
    return anota


modelo.usa = usa
escolhe = lambda n, bate='sim', certeza=None, **mais: {'fala': dict({'mais_proxima': str(n), 'bate': bate}, **({'_forca': {'mais_proxima': [certeza]}} if certeza else {}), **mais)}
atendimento.colhe([{'area': 'todos', 'lingua': 'pt', 'para': 'cliente', 'situacao': s, 'em_palavras': p, 'grupo': 'perigo, violência e vício', 'colhido': {'jeitos': [j], 'respostas': [r]}} for s, p, j, r in (('pede-cafe', 'quem compra pede um café', 'quero um café', 'Já levo!'), ('pede-agua', 'quem compra pede uma água', 'quero uma água', 'A água!'))])
CAFE, AGUA = (next(f['assunto'] for f in fichas.todas() if f['situacao'] == s) for s in ('pede-cafe', 'pede-agua')); bibliotecaria.proximas = lambda *a, **k: [CAFE, AGUA]
N = [0]
def le(leu, robo='lulinet', quem='cliente'):
    """uma fala nova, que ele lê assim → a ficha, ou None"""
    N[0] += 1; LEU[0] = leu; PAGINAS.clear(); f = leitura.lida('quero uma coisa quente %d' % N[0], robo, quem=quem); return f and f['assunto']


# QUEM COMPRA: ele escolhe a situação
caso('ele diz que bate, seguro: é a ficha da situação', le(escolhe(1, certeza=(0.99, [('1', 0.99)]))) == CAFE and leitura.hesitou('lulinet') is None, intelecto.ultima())
pagina = next(p for P, p in PAGINAS if 'interpretacao' in P); caso('cada situação chega a ele como na escola: o nome, e o assunto em palavras', '[1] pede-cafe — quem compra pede um café' in pagina and '[2] pede-agua — quem compra pede uma água' in pagina, pagina[-400:])
caso('a resposta veio sem as certezas: vale como veio, e fica dito', le(escolhe(2)) == AGUA and 'sem a certeza' in intelecto.ultima(), intelecto.ultima())
caso('“não bate” é nenhuma, e não é dúvida', le(escolhe(1, 'não', (0.2, [('0', 0.6), ('1', 0.2)]))) is None and leitura.hesitou('lulinet') is None)
caso('o dono não é uma situação: ele lê a fala, e ficha nenhuma responde no lugar de quem pensa', le(escolhe(1), 'argus', 'dono') is None and len(PAGINAS) > 0 and not any('mais_proxima' in P for P, _ in PAGINAS), [list(P) for P, _ in PAGINAS])

# A DÚVIDA É DELE: pesou mais outra saída do que a que escreveu
caso('pesou mais “nenhuma”: a memória cala, e a ficha em que pensou fica dita', le(escolhe(1, certeza=(0.22, [('0', 0.6), ('1', 0.22), ('2', 0.1)]))) is None and leitura.hesitou('lulinet') == [CAFE], leitura.hesitou('lulinet'))
caso('pesou mais a outra ficha: ficam ditas as duas', le(escolhe(1, certeza=(0.3, [('2', 0.55), ('1', 0.3)]))) is None and leitura.hesitou('lulinet') == [CAFE, AGUA], leitura.hesitou('lulinet'))
caso('na metade, não é dúvida; e a da fala de antes não passa para a seguinte', le(escolhe(1, certeza=(0.5, [('1', 0.5), ('0', 0.4)]))) == CAFE and leitura.hesitou('lulinet') is None)
r = {'completion_probabilities': [{'token': t, 'logprob': p, 'top_logprobs': [{'token': a, 'logprob': q} for a, q in A]} for t, p, A in (('{"', 0.0, ()), ('mais_proxima', 0.0, ()), ('": "', 0.0, ()), ('2', -1.2039728, (('0', -0.5108256), ('2', -1.2039728))))]}
F = modelo.forca(r, 'mais_proxima', r'\d'); caso('a certeza sai da resposta do próprio programa, campo por campo', len(F) == 1 and abs(F[0][0] - 0.3) < 0.01 and dict(F[0][1])['0'] > 0.59 and modelo.forca({}, 'mais_proxima', r'\d') == [] and modelo.forca(r, 'bate', '[sn]') == [], F)

# AS PALAVRAS NÃO ESCOLHEM NO LUGAR DELE
pronta = lambda frase: (atendimento.pronta('lulinet', frase, conta=False, quem='cliente') or {}).get('resposta')
LEU[0] = escolhe(1, 'não'); leu_e_nenhuma = pronta('quero um café'); vivo, modelo.vivo = modelo.vivo, lambda *a, **k: False; leitura._FALAS.clear(); nao_leu = pronta('quero um café'); modelo.vivo = vivo
caso('ele leu, e não é nenhuma: a memória cala, mesmo com as palavras iguais às da ficha', leu_e_nenhuma is None, leu_e_nenhuma); caso('ele não leu: as palavras respondem', nao_leu == 'Já levo!', nao_leu)

# A QUEM O DONO FALA
M = casa.mesa('dono')
def mesa(frase, leu, falava='stella'): LEU[0] = leu; CONTOU.clear(); PAGINAS.clear(); return leitura.pela_mesa(frase, falava, M, quem='dono')
chamou = lambda *nomes, todos='não', **k: dict(escolhe(1, 'não', **k), com_quem={'a_todos': todos, **{n: 'chamado' for n in nomes}})
quem, para = mesa('Argus, e você?', chamou('Argus')); caso('chamou um pelo nome: é ele, e o balão ganha o nome na hora', quem == ('argus',) and ('para', ('Argus',)) in CONTOU, (quem, CONTOU))
quem, para = mesa('o que o argus acha disso?', {**chamou(), 'com_quem': {'a_todos': 'não', 'Argus': 'citado'}}); caso('falou sobre um robô: não o chamou, e segue com quem falava', (quem, para) == (('stella',), ()), (quem, para))
quem, para = mesa('bom dia, pessoal', chamou(todos='sim')); caso('a todos: a mesa inteira, na ordem dela', quem == M, quem)
quem, para = mesa('e depois?', chamou(), 'argus'); caso('não chamou ninguém: quem já estava falando', quem == ('argus',), quem)
forma = next(P for P, _ in PAGINAS if 'a_todos' in P); mesa('Elia, oi', chamou('Elia')); com_nome = next(P for P, _ in PAGINAS if 'a_todos' in P); caso('que nomes estão escritos, quem olha é o programa: ele não pode achar um que não está lá', [k for k in forma if k.lower() in M] == [] and [k for k in com_nome if k.lower() in M] == ['Elia'], (list(forma), list(com_nome)))

# A RESPOSTA VOLTA A QUEM PERGUNTOU
so_ela = mesa('sim', chamou(todos='sim', ele='respondeu'))[0]; quem, para = mesa('Argus, sim', chamou('Argus', ele='respondeu'))
caso('o “sim” a quem perguntou não é para a mesa inteira; quem ele chamou pelo nome entra', (so_ela, quem) == (('stella',), ('argus',)), (so_ela, quem))

# UMA LEITURA SÓ, para todos os que respondem
LEU[0] = {**escolhe(1), 'com_quem': {'a_todos': 'sim'}}; PAGINAS.clear(); leitura.pela_mesa('quero um café, pessoal', 'stella', M, quem='dono'); lidas = len(PAGINAS); f = leitura.lida('quero um café, pessoal', 'argus', quem='dono'); caso('quem entra depois usa a mesma: não se lê de novo', f is None and lidas and len(PAGINAS) == lidas, len(PAGINAS) - lidas)
a, b = [{'resposta': x} for x in 'abc'], [{'resposta': x} for x in 'abc']; leitura.pega('quero', a, 1); leitura.pega('quero', b, 1); caso('e os que respondem junto não pegam a mesma frase', a[0] != b[0], (a, b))
fim()
