"""MONTAR A FALA: um pedido de cliente, e o que a memória tem para responder; ela responde, pergunta o que falta, ou diz que não achou. As falas são as de verdade, da memória.

    sorteia o que é certo, entre o que a memória tem → escreve a fala do cliente → complica a fala → ◇ a memória sabe disto? → põe três falas da situação, ou deixa-a vazia → junta a pergunta

É a página "MONTA A PROVA DA FALA" do circuito."""
import random, re
import medir
from perguntas_novas import chave, enche
from perguntas_vocabulario import ABRE, MODELOS, NOMES

SITUACAO = {'troca': 'trocar-por-outro-modelo', 'cancelar': 'cancelar-a-reserva', 'sol': 'procura-oculos-de-sol', 'provar': 'duvida-se-pode-provar-antes', 'comparar': 'comparar-pecas',
            'despedida': 'cliente-diz-que-foi-bom-conversar', 'tchau': 'despedir-tchau'}      # de cada pedido, a situação certa
VIZINHAS = {'troca': ('troc', 'devol', 'modelo'), 'cancelar': ('cancel', 'reserv', 'desfaz'), 'sol': ('sol', 'procura-oculos', 'procura-lente', 'clipe'), 'provar': ('prov', 'experiment', 'reserv'),
            'comparar': ('compar', 'duvida-como-escolher', 'indecis'), 'despedida': ('desped', 'tchau', 'agrad', 'elogi'), 'tchau': ('desped', 'tchau', 'agrad', 'elogi')}      # o nome das que também lhe serviriam: não vão à mesa como a que engana
DESPEDE = ('despedida', 'tchau')      # nestes não há o que perguntar
CUMPRIMENTO = {'Bom dia': 'cumprimentar-de-manha'}      # o que se diz, e a situação dele
VAZIA = '(nenhuma situação encontrada)'                 # o que a memória mostra quando não tem a situação: a fala sobe
# a fala pede alguma coisa à pessoa? (a aula também mede com isto)
_PEDE = re.compile(r'\b(me (diga|informe|conte|passe|mostre|fale|envie)|conte-me|qual|quais|quando|quanto|pode me|poderia|você (tem|quer|prefere|gostaria|usa)|prefere)\b|\?', re.I)


def gerar_montar(n, provas=(), semente=1, dificil=False):
    """n pedidos de cliente, em português → as perguntas: o certo é "pergunta", "resposta" ou "subir". Só entra o pedido de que a memória tem a situação, com fala que sirva ao que é certo; não tem
    nenhum: [] (sobraria só o "subir", e uma prova de uma resposta só não mede nada)"""
    R = random.Random(semente); M = _a_memoria(); visto = {chave(p) for p in provas}
    outras = [s for s, r in M.items() if s not in SITUACAO.values() and 'cumpr' not in s and r.get('oficio') == 'lulinet' and r.get('para') == 'cliente']
    serve = lambda s, faz: any(map(faz, _ao_cliente(M[s]))) if s in M else False
    tem = {'pergunta': [p for p, s in SITUACAO.items() if p not in DESPEDE and serve(s, _pergunta)], 'resposta': [p for p, s in SITUACAO.items() if serve(s, _sem_pedir)]}; tem = {k: P for k, P in tem.items() if P}
    if not tem: return []
    def uma(_):
        certo = R.choice([*tem, 'subir']); pedido = R.choice(tem.get(certo) or list(SITUACAO)); fala = a_fala_do_cliente(R, pedido, certo != 'pergunta')
        oi = next((o for o, s in CUMPRIMENTO.items() if s in M), None) if pedido not in DESPEDE and R.random() < .3 else None
        mostra = ([(CUMPRIMENTO[oi], 'resposta')] if oi else []) + [(SITUACAO[pedido], certo)]
        if dificil:
            fala = complica(R, fala, oi); engana = [s for s in outras if certo != 'subir' and not any(v in s for v in VIZINHAS[pedido])]
            if engana: mostra.append((R.choice(engana), None))      # e uma que não é a dele: ela tem de ignorar
        na_mesa = VAZIA if certo == 'subir' else '\n'.join('[%d] situação: %s\n    respostas: %s' % (i, s, ' | '.join(as_falas_da_memoria(R, M[s], quer))) for i, (s, quer) in enumerate(mostra, 1))
        frase = 'CONVERSA:\ncliente: %s%s\n\nMEMÓRIA:\n%s' % (oi + '… ' if oi else '', fala, na_mesa)
        if chave(frase) in visto: return None
        visto.add(chave(frase)); return {'frase': frase, 'lingua': 'pt', 'gabarito': {'tipo': certo}, 'pedido': certo}
    return enche(n, uma)


def a_fala_do_cliente(R, pedido, diz_tudo):
    """o pedido, como o cliente o diz: com tudo o que é preciso, ou com alguma coisa por dizer"""
    abre, modelo, nome, numero = (lambda: R.choice(ABRE)), (lambda: R.choice(MODELOS)), (lambda: R.choice(NOMES)), (lambda: R.randint(1000, 9999))
    if pedido == 'troca': return '%s trocar o pedido %s por %s' % (abre(), numero(), modelo()) if diz_tudo else R.choice(['%s trocar meu pedido' % abre(), '%s trocar o pedido %s' % (abre(), numero())])
    if pedido == 'cancelar':
        if diz_tudo: return '%s cancelar a reserva do %s, está em nome de %s' % (abre(), modelo(), nome())
        return R.choice(['%s cancelar a reserva' % abre(), '%s cancelar a reserva em nome de %s' % (abre(), nome())])
    if pedido == 'sol': return '%s ver óculos de sol' % abre() + (', o %s' % modelo() if diz_tudo else '')
    if pedido == 'provar': return R.choice(['posso provar o %s antes de levar?', 'dá pra provar o %s?']) % modelo() if diz_tudo else R.choice(['dá pra provar um óculos antes?', 'posso experimentar antes de comprar?'])
    if pedido == 'comparar': return '%s comparar %s' % (abre(), 'o %s e o %s' % tuple(R.sample(MODELOS, 2)) if diz_tudo else 'duas peças')
    return R.choice(['gostei de conversar com você', 'foi ótimo conversar, obrigado'] if pedido == 'despedida' else ['valeu, volto amanhã', 'era só isso, obrigado', 'até logo, obrigado pela ajuda'])


def complica(R, fala, oi):
    """a fala com mais coisas em volta: o nome da robô (se ela não começa pelo cumprimento), a cortesia, a pressa"""
    if not oi: fala = (R.choice(['Luna, ', 'Lana, ', 'oi, ', 'desculpa, ', 'então, ', '', '']) + fala).strip()
    return fala + R.choice(['', '', ', por favor', ', se puder', ' hoje mesmo', ', estou com pressa'])


# ── AS FALAS DA MEMÓRIA ───

def _a_memoria():
    """{a situação: a ficha dela}, das que o cliente pode ouvir, em português"""
    M = {}
    for r in medir.situacoes(('lulinet', 'todos')):
        if r.get('lingua') == 'pt' and r.get('respostas'): M.setdefault(r['situacao'], r)
    return M


def _ao_cliente(r): return [f for f in r['respostas'] if 'senhor' not in f.lower()]      # "senhor" é como se fala ao dono
def _sem_pedir(fala): return ' '.join(t for t in re.split(r'(?<=[.!?])\s+', fala.strip()) if len(t) > 12 and not _PEDE.search(t))      # só as frases dela que não pedem nada
def _pergunta(fala): return fala.strip().endswith('?')


def as_falas_da_memoria(R, r, quer):
    """até três falas desta situação. quer = 'pergunta': uma delas, pelo menos, pergunta · 'resposta': só as frases que não pedem nada · None: quaisquer"""
    F = _ao_cliente(r)
    if quer == 'resposta': F = list(filter(None, map(_sem_pedir, F))) or F
    uma = [R.choice(list(filter(_pergunta, F)))] if quer == 'pergunta' else []; resto = [f for f in F if f not in uma]; R.shuffle(resto); F = uma + resto[:3 - len(uma)]
    R.shuffle(F); return F
