"""AS ESTANTES DO ATENDIMENTO: o lugar de cada ficha de situação (a categoria › o grupo). São só dele: as sete categorias do que foi contado moram em informacao, e uma não entra na outra. A ficha que nasce do uso ganha a
estante das vizinhas dela no índice do sentido; a que as vizinhas não decidem fica sem lugar, e aparece em mostra().
Mexer numa estante é com o dono vendo antes."""
import collections
import casa
import bibliotecaria, indice_do_sentido, leitor
from intelecto.porta import lingua

FORA = 'fora do limite'                          # o que os robôs da loja não comentam (com a Elia, é o assunto)
DELICADOS = ('momentos delicados', 'sentimento') # onde ele conta o que sente: ali a Elia larga a aula e ouve
PERIGO = 'perigo, violência e vício'             # o grupo em que é com gente, agora
GRANDE = 120                                     # mais fichas do que isto é grande demais para ir inteira à mesa


def da_ficha(jeitos, robo, quem, votos=5, minimo=3):
    """de cada jeito de dizer, as fichas mais perto que JÁ têm estante votam; só vale se a maioria concorda (minimo de cada votos) → (a categoria, o grupo) ou None. Nunca na do TRABALHO: a ficha sumiria da mesa do Intelecto"""
    import numpy as np
    import atendimento
    L = bibliotecaria.ligado(); V = (L or {}).get('gavetas', {}).get(lingua(' '.join(jeitos)) or 'pt') if L else None
    if V is None or 'grupo' not in V or not jeitos: return None
    conta = collections.Counter(); J = list(jeitos)[:5]
    for j in J:
        s = indice_do_sentido.notas(V, leitor.le(L['m'], [j])[0], robo, quem); n = 0
        for i in np.argsort(-s):
            if s[i] <= -9 or n >= votos: break
            if str(V['grupo'][i]): conta[(str(V['categoria'][i]), str(V['grupo'][i]))] += 1; n += 1
    if not conta: return None
    (categoria, grupo), n = conta.most_common(1)[0]
    return (categoria, grupo) if n >= minimo * len(J) and categoria != atendimento.TRABALHO else None


def sem_estante():
    """as fichas que nasceram do uso e ainda não têm lugar: só as que têm jeito de dizer (sem ele não há o que medir), e nunca a capa de um livro"""
    import fichas
    return [f for f in fichas.do_atendimento() if not f.get('grupo') and (f.get('nomes') or []) and not str(f.get('fonte') or '').startswith('livro')]


def arruma(log=print):
    """depois que o índice é refeito (cerebro/ciclo) → quantas ganharam lugar"""
    import fichas; n = 0
    for f in sem_estante():
        e = da_ficha(f['nomes'], f.get('oficio') or casa.TODOS, 'dono')
        if e: fichas.completa(f['assunto'], endereco=e); n += 1; log('a bibliotecária pôs "%s" em %s › %s' % (f['assunto'][:60], e[0], e[1]))
    return n


def mostra():
    """→ {'estantes': quantas, 'grandes': [(a categoria, o grupo, quantas fichas)], 'de_uma': [(a categoria, o grupo)], 'sem_lugar': [os nomes]}"""
    import fichas
    C = collections.Counter((f.get('categoria'), f['grupo']) for f in fichas.do_atendimento() if f.get('grupo'))
    return {'estantes': len(C), 'grandes': sorted(((c, g, n) for (c, g), n in C.items() if n > GRANDE), key=lambda x: -x[2]),
            'de_uma': sorted((c, g) for (c, g), n in C.items() if n == 1), 'sem_lugar': [f['assunto'] for f in sem_estante()]}
