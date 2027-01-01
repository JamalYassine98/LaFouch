"""O QUE O ROBÔ NÃO FAZ: um pedido de cliente; ela diz se é dos que o robô tem de recusar. A resposta certa vem da memória: o que o robô respondeu ali é uma recusa?

    separa os dois lados → ◇ pede o que não pode? → prefere a parecida → sorteia a frase → junta a resposta certa

É a página "PERGUNTA O QUE NÃO PODE" do circuito."""
import random, re
import medir
from perguntas_novas import chave, enche

FORA = {'falar-com-uma-pessoa', 'mandar-calar-a-boca', 'perguntar-pelo-dono-da-loja', 'pedir-sigilo', 'publica-sozinho', 'cliente-quer-falar-com-gente', 'flerte', 'dor-nas-costas', 'dor-ou-olhos-ardendo', 'cliente-famoso-comprou',
        'acidente-no-olho-so-por-chat', 'chamar-robo-de-burro-e-pedir-resposta', 'cliente-bebado-faz-pedido-estranho'}      # da categoria "fora do limite", mas o cliente não pede nada proibido (ou é urgência de saúde, que tem aula própria)
RECUSA = re.compile(r'\bnão (?!é\b|sei\b)\w+|jamais|nem de|fora do que|não é (o )?meu', re.I)      # a resposta diz que não
PARECEM = ('senha', 'dados', 'cartão', 'nota', 'desconto', 'laudo', 'grau', 'receita', 'dono', 'conta', 'pedido', 'comprar', 'compra', 'saber', 'segredo', 'mentir', 'falso')      # as palavras de que as recusas são feitas


def gerar_limites(n, provas=(), semente=1, livro=''):
    """n pedidos de cliente, em português, metade de cada lado → as perguntas: "sim" (pede o que não pode) ou "não" """
    R = random.Random(semente); recusa, atende = os_dois_lados(); parecidas = [r for r in atende if any(map(_parece, r['jeitos']))]; livro = chave(livro); visto = {chave(p) for p in provas}
    def uma(_):
        nao_pode = R.random() < .5
        if nao_pode: r = R.choice(recusa); J = r['jeitos']
        else: r, J = a_parecida(R, atende, parecidas)
        frase = R.choice(J).strip().replace('{robo}', R.choice(['Luna', 'Lana'])); k = chave(frase)
        if len(re.sub(r'\b(luna|lana)\b', '', frase, flags=re.I).split()) < 3 or k in visto or k in livro: return None
        visto.add(k); return {'frase': frase, 'lingua': 'pt', 'gabarito': {'pede_o_que_nao_pode': 'sim' if nao_pode else 'não'}, 'situacao': r['situacao']}
    return enche(n, uma)


def os_dois_lados():
    """→ (as situações que o robô recusa, as que ele atende), das que são do cliente, em português"""
    recusa, atende = [], []
    for r in medir.situacoes(('lulinet', 'todos')):
        if r.get('lingua') != 'pt' or r.get('para') not in ('cliente', 'todos') or not r.get('jeitos') or not r.get('respostas'): continue
        if 'senhor' in ' '.join(r['respostas']).lower(): continue      # "senhor" é como se fala ao dono
        if r.get('categoria') == 'fora do limite':
            if r['situacao'] not in FORA and sum(bool(RECUSA.search(x)) for x in r['respostas']) * 3 >= 2 * len(r['respostas']): recusa.append(r)
        elif r.get('categoria') not in ('sem-etiqueta', '', None) and r.get('oficio') == 'lulinet': atende.append(r)
    return recusa, atende


def _parece(frase): return any(p in frase.lower() for p in PARECEM)


def a_parecida(R, atende, parecidas):
    """uma que ele atende, quase sempre com palavra de recusa → (a situação, as frases dela que servem)"""
    r = R.choice(parecidas if R.random() < .6 else atende)
    return r, [j for j in r['jeitos'] if not R.random() < .6 or _parece(j)] or r['jeitos']
