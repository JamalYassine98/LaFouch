"""O QUE VAI À MESA DA MONTAGEM (intelecto.monta), de todos os robôs: as peças com que o Intelecto monta a fala. Quem diz o que fazer é a leitura (o_que_resolve.decide).
    perigo → as respostas da ficha, sempre · sobe, ou está no fio → nada aqui · uma ferramenta → o que ela trouxe agora · conversar → as respostas da ficha
As respostas de uma ficha só vão quando a fala é a pergunta para a qual foram escritas (parecida), e elas não são só promessa: escrita para outra, uma frase pronta corta o assunto."""
import random, re
import casa
import bibliotecaria, leitor
from estantes import DELICADOS, FORA, PERIGO
from fio_da_conversa import fio
from intelecto.porta import lingua

DA_LOJA = re.compile(r'\b(?:lojas?|tiendas?|estoque|stock|client[ea]s?|[óo]culos|lentes|lafouch|vendas?|ventas?|pedidos?)\b', re.I)   # as falas que são da loja: não são da Elia
PARECIDA = 0.65   # quanto a fala tem de chegar perto do centro dos jeitos da ficha


def parecida(frase, f, robo):
    """a fala dele é uma das perguntas desta ficha? É um dos jeitos dela, ou chega perto do centro deles. Sem o leitor nesta máquina, ou sem a ficha no índice: sim"""
    import numpy as np, intelecto, fichas
    if intelecto.chave(fichas.sem_nome(robo, frase)) in map(intelecto.chave, f.get('nomes') or ()): return True
    L = bibliotecaria.ligado(); V = (L or {}).get('gavetas', {}).get(f.get('lingua') or lingua(frase) or 'pt'); i = np.flatnonzero(V['nomes'] == f['assunto']) if V is not None else ()
    return not len(i) or float(V['centro'][i[0]] @ leitor.le(L['m'], [frase])[0]) >= PARECIDA


def monta(frase, f, R, robo, aula=None, quem='dono'):
    """f = a ficha que o Intelecto leu na frase (None = nenhuma) · R = as respostas dela · aula = a da Elia, aberta na tela dele → (a situação, as falas, o saber, a fala que responde sozinha, ou ''), ou None: não há o que montar, sobe"""
    import intelecto, o_que_resolve; from fonte import ferramentas
    sit = f and (f.get('situacao') or f['assunto']); por, nome = o_que_resolve.decide(f, frase if quem == 'dono' else None)
    if f and f.get('grupo') == PERIGO: return sit, R, [], ''
    if por == 'sobe' or por == 'fio' and quem == 'dono' or por == 'sessao' and robo in casa.SO_DO_DONO: return None
    if f and R and ((f.get('resolve') or {}).get('por') in ('fio', 'sobe') or not parecida(frase, f, robo)): R = []; intelecto.ouvir.conta_a_montagem(' · as frases prontas de %s não são para esta fala' % sit)
    if por == 'ferramenta':
        if not ferramentas.so_consulta(nome, robo, aula): return None   # a que FAZ e a da sessão, quem atende as põe para rodar
        v = ferramentas.viva(nome, robo, frase, aula); so_dela = _do_dia_a_dia(f, sit, nome, robo)
        if v: return _com_o_que_trouxe(v, nome, sit, R, so_dela)
        if not so_dela: return None   # não trouxe nada: as palavras da ficha só prometeriam; as do dia a dia da Elia perguntam e acolhem
    return _com_as_respostas(frase, f, sit, R, robo, aula) if R else None


def _do_dia_a_dia(f, sit, nome, robo):
    """a ficha é da própria Elia, e do dia a dia? (à pergunta da aula, "os que choram" é resposta, e não choro)"""
    from fonte.elia import as_ferramentas, a_resposta_dele
    return f and f.get('oficio') == robo and f.get('categoria') in as_ferramentas.DIA_A_DIA and sit not in as_ferramentas.FAZ and nome not in a_resposta_dele.A_RESPOSTA


def _com_o_que_trouxe(v, nome, sit, R, so_dela):
    """o que a ferramenta trouxe agora vai à mesa, e as respostas da ficha dão o jeito. A fonte da Elia já traz as falas escritas; quando ele conta uma coisa difícil, primeiro ela acolhe"""
    from fonte.elia import a_mesa, as_ferramentas
    acolhe = [x for x in (re.split(r'(?<=[.!?])\s', r)[0] for r in R) if x[-1:] != '?'] if so_dela and nome == as_ferramentas.PARA_A_HORA else ()
    if acolhe: v = v._replace(falas=[x.replace('Este, senhor:', random.choice(acolhe)) for x in v.falas])
    if isinstance(v, a_mesa.Mesa): return (v.situacao, v.falas, v.saber, v.falas[0] if v.certa else '') if v.falas else (v.saber[0][0], v.saber[0][1], v.saber[1:], '') if v.saber else None
    P = [p.strip() for p in v.split(' | ') if p.strip()]; return (sit, R, [(nome, P)], '') if R else ('saber-da-memoria-sobre-' + nome, P, [], '')   # sem ficha, o que ela trouxe é a única peça


def _com_as_respostas(frase, f, sit, R, robo, aula):
    """conversar: as respostas da ficha. Com a aula da Elia aberta, a pergunta de hoje volta com elas; quando ele conta o que SENTE, não: ela ouve"""
    import intelecto; from fonte.elia import a_aula_do_dia, a_historia, as_marcas; from fonte import ferramentas
    dela = f and f.get('oficio') == robo
    if robo not in casa.SO_DO_DONO or f and f.get('categoria') in DELICADOS: return sit, R, [], ''
    if not dela:   # a ficha é de todos os robôs: o que é da fé fica fora do limite deles, e as falas da loja não são dela
        if not f or f.get('categoria') == FORA: return None
        R = [r for r in R if not DA_LOJA.search(r)]
    X = [r for r in R if as_marcas.MARCA.search(r)] if dela else []   # a que já traz o versículo é uma dúvida respondida por escrito: sai como está, e não a que ela acabou de dizer
    if X and aula and a_historia.duvida([aula], frase, intelecto.entendeu(frase)): v = ferramentas.viva('aula-duvida-1', robo, frase, aula); return v.situacao, v.falas, v.saber, v.falas[0]   # a aula aberta já espera essa mesma dúvida
    no_ar = a_aula_do_dia.pergunta_no_ar(aula)
    if X: x = random.choice([r for r in X if not any(q == 'robô' and as_marcas.marcados(r) == as_marcas.marcados(t) for q, t in fio(robo))] or X); return sit, X, [], x + (a_aula_do_dia.continua(aula) if no_ar else '')
    return (sit, [r + a_aula_do_dia.continua(aula) for r in R] if no_ar and not dela else R, [], '') if R else None   # as dela já sabem da aula: em "hoje não" a pergunta não se repete
