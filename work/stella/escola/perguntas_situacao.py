"""QUAL É A SITUAÇÃO: uma frase de verdade da memória, e as fichas que a conversa poria na mesa; ela acha a certa, ou diz que nenhuma serve. A pergunta é montada como a conversa a monta.

    junta as fichas da prova → sorteia uma frase → monta a mesa → ◇ deixa a certa na mesa? → tira a ficha certa → embaralha a mesa → acha o número certo

A mesa traz fichas parecidas, e às vezes outra também serviria: quem confere as discordâncias é o professor. É a página "PERGUNTA QUAL É A SITUAÇÃO" do circuito."""
import random
import casa, medir, fichas as as_fichas, atendimento
from perguntas_novas import chave, enche
from intelecto import ouvir

QUEM = 'dono'      # quem fala, nesta prova: as fichas são as que foram escritas para ele, ou para todos


def gerar_situacao(n, provas=(), semente=1, livro=''):
    """n frases da memória, cada uma com a sua mesa → as perguntas: o número da ficha certa, ou "0" (nenhuma serve, e a fala sobe)"""
    R = random.Random(semente); M = as_fichas.mapa(); fichas = as_da_prova(); de_quais = _as_gemeas(fichas); livro = chave(livro); visto = {chave(p).strip() for p in provas}
    def uma(_):
        r = R.choice(fichas); frase = R.choice(r['jeitos']).strip(); robo = casa.quem_le(r['oficio'])
        if len(frase.split()) < 3 or chave(frase) in livro: return None      # duas palavras sozinhas não dizem a situação
        mesa = a_mesa(frase, robo, r, de_quais, M); fica = R.random() < 2 / 3
        if not fica: mesa = [f for f in mesa if f['assunto'] != r['ficha']]
        mesa = mesa[:ouvir.DO_CATALOGO]; R.shuffle(mesa)
        if len(mesa) < ouvir.CANDIDATAS: return None      # mesa pequena demais para ser prova
        texto = '%s\n\nSITUAÇÕES CANDIDATAS:\n%s' % (ouvir.a_conversa(frase, (), QUEM), '\n'.join('[%d] %s — %s' % (i, *as_fichas.candidata(f)) for i, f in enumerate(mesa, 1))); k = chave(texto).strip()
        if k in visto: return None
        visto.add(k); numero = next((i for i, f in enumerate(mesa, 1) if f['assunto'] == r['ficha']), 0)
        return {'frase': texto, 'lingua': r['lingua'], 'robo': robo, 'quem': QUEM, 'gabarito': {'numero': str(numero)}, 'pedido': 'achou' if numero else 'o catálogo não trouxe' if fica else 'nenhuma',
                'certa': {c: r[c] for c in ('ficha', 'situacao', 'assunto')}}
    return enche(n, uma)


def as_da_prova():
    """as fichas da escola que têm frases de gente e respostas, foram escritas para quem fala, e vão à mesa dele"""
    return [x for x in medir.situacoes() if x['jeitos'] and x['respostas'] and as_fichas.para_quem(x, QUEM) and atendimento.vai_a_mesa(x)]


def _as_gemeas(fichas):
    """{a frase, com a língua: as fichas que a têm}: a mesma frase guardada em duas"""
    D = {}
    for x in fichas:
        for j in x['jeitos']: D.setdefault((x['lingua'], chave(j).strip()), set()).add(x['ficha'])
    return D


def a_mesa(frase, robo, r, de_quais, M):
    """as fichas mais próximas da frase, como na conversa, sem a outra dona da mesma frase: as duas estariam certas"""
    gemeas = de_quais[r['lingua'], chave(frase)] - {r['ficha']}
    return [f for f in atendimento.mesa(frase, robo, QUEM, M, False) if f['assunto'] not in gemeas]
