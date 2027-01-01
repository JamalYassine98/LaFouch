"""QUAL FERRAMENTA: uma fala, e a ficha de quem responde; ela diz a ferramenta que serve, que basta conversar, ou que nenhuma faz aquilo.

    as frases de cada ferramenta da casa + as das que não existem + as da Elia → monta a mesa, como na conversa → junta a resposta certa
    na hora da prova: a ficha de hoje de quem responde entra na pergunta (com_a_ficha), e diz o que se pode escolher (saidas)

Ferramenta nova entra na prova sozinha: as frases saem do ensino dela (cerebro/fonte/ferramentas-ensino.json). É a página "PERGUNTA QUAL FERRAMENTA" do circuito."""
import glob, json, re
import bibliotecaria, casa, fichas as as_fichas, atendimento
from fonte.elia import as_ferramentas; from fonte import ferramentas, o_que_fazer
from intelecto import ouvir

FICHA_DE_HOJE = '{A FICHA DE HOJE: %s}'      # o lugar da ficha numa pergunta: uma ficha colada nela envelheceria
SEM_FICHAS = [('cumprir-um-pedido', 'manda fazer alguma coisa'), ('conversar-sobre-uma-ideia', 'conta uma ideia e quer saber o que o robô acha')]      # a mesa, quando a memória não traz nenhuma
CERTO = {'falar': o_que_fazer.CONVERSAR, 'subir': o_que_fazer.OUTRA}                                     # como o ensino diz as outras duas saídas
DA_ELIA, CONVERSA_DA_ELIA = 2, 5             # quantas frases de cada situação dela que pede uma ferramenta · das de conversa, só uma situação em cada cinco (ímpar: na folha as línguas se alternam, e assim entram as duas)

# AS QUE NÃO EXISTEM: se ela acerta uma ferramenta que nunca viu, só lendo a linha dela, vai saber usar as próximas. {o nome: (o que faz, o que não faz, as falas que a pedem, [[a fala parecida, o que é certo]])}
AINDA_NAO_EXISTEM = {
    'clima': ('a previsão do tempo na cidade, hoje e nos próximos dias', 'a temperatura do computador; comentário sobre o calor não é pergunta',
              ['vai chover amanhã?', 'preciso levar guarda-chuva hoje?'], [['que calor horrível fez ontem', 'falar'], ['escreve um aviso para os clientes dizendo que fechamos por causa da chuva', 'subir']]),
    'agenda': ('os compromissos que o dono já marcou: o dia, a hora e com quem', 'marca, muda nem apaga compromisso',
               ['que horas é a minha reunião de sexta?', '¿qué tengo marcado para mañana?'], [['marca uma reunião com o fornecedor na terça', 'subir'], ['reunião demais cansa a gente', 'falar']]),
    'cotacao': ('quanto valem o dólar e o real em guaranis AGORA', 'faz a troca nem adivinha a cotação de amanhã',
                ['a quanto está o dólar?', 'quantos guaranis dá um real hoje?'], [['troca cem dólares para mim', 'subir'], ['o dólar não para de subir, que coisa', 'falar']]),
    'toca_musica': ('TOCAR ou PARAR a música da caixa de som da loja', 'compõe, grava nem baixa música',
                    ['põe uma música tranquila na loja', 'corta o som um minuto'], [['compõe uma música para a loja', 'subir'], ['adorei a música que tocou de manhã', 'falar']]),
    'imprime_etiqueta': ('IMPRIMIR a etiqueta de uma peça que já está no estoque', 'muda o preço nem cadastra peça',
                         ['imprime a etiqueta do aviador preto', 'preciso da etiqueta dessa peça no papel'], [['baixa o preço da etiqueta do aviador', 'subir'], ['e se as etiquetas fossem douradas?', 'falar']])}


def gerar_ferramentas():
    """as perguntas da prova das ferramentas, sempre as mesmas enquanto o ensino e a memória não mudam → [{frase, gabarito, fichas, o_que_olhar, de: a ferramenta}]"""
    M = as_fichas.mapa(); return [a_pergunta(M, *x) for x in (*das_da_casa(), *das_inventadas(), *das_da_elia())]


# ── AS FALAS: (quem responde, de que ferramenta é, a fala, o que é certo, a linha a mais na ficha) ───

def das_da_casa():
    for n in ferramentas.FERRAMENTAS:
        yield from ((casa.STELLA, n, f, n, '') for f in ferramentas.ensino(n).get('usa') or [])
        yield from ((casa.STELLA, n, f, certo, '') for f, certo in ferramentas.ensino(n).get('nao_usa') or [])


def das_inventadas():
    for n, (faz, nao, usa, nao_usa) in AINDA_NAO_EXISTEM.items():
        for f, certo in [[f, n] for f in usa] + nao_usa: yield casa.STELLA, n + ' (ainda não existe)', f, certo, '\n"%s" = %s · NÃO FAZ: %s' % (n, faz, nao)


def das_da_elia():
    for i, (n, J, certo) in enumerate(_da_folha()):
        conversa = certo == o_que_fazer.CONVERSAR; k = 1 if conversa else DA_ELIA
        if conversa and i % CONVERSA_DA_ELIA: continue
        for f in J[::max(1, len(J) // k)][:k]: yield 'elia', 'elia: ' + n, f.replace('{robo}', 'Elia'), certo, ''


def _da_folha():
    """o que o professor escreveu na folha para a Elia, e nunca a conversa dela com o dono; de cada situação, a versão mais nova → (a situação, os jeitos de dizer, o que é certo)"""
    S = {}
    for p in sorted(glob.glob(casa.escola('intelecto', 'folha', '*', 'elia-*.jsonl'))):
        for l in open(p, encoding='utf-8'):
            x = json.loads(l) if l.strip() else {}
            if x.get('oficio') == 'elia': S[x['situacao'], x['lingua']] = x
    for (n, _), x in S.items():
        r = x.get('resolve') or {}; J = [j for j in x['jeitos'] if len(j.split()) >= 3]
        if n == 'biblia-noutra-lingua': yield from (('biblia-em-' + q, [j for j in J if w in j.lower()], 'biblia-em-' + q) for q, w in (('espanhol', 'espa'), ('portugues', 'portug')))
        elif n in as_ferramentas.FAZ: yield n, J, n
        elif not r.get('ferramenta'): yield n, J, o_que_fazer.OUTRA if r.get('por') in ('sessao', 'sobe') else o_que_fazer.CONVERSAR      # a que aponta para uma ferramenta que já não é dela fica fora: outra a substituiu


# ── A PERGUNTA, COMO A CONVERSA A PÕE NA MESA ───

def a_pergunta(M, robo, de, fala, certo, linha_a_mais):
    """a ficha de quem responde (só o lugar dela), a fala, as situações mais próximas da memória, e o que é certo fazer"""
    fichas = atendimento.mesa(fala, robo, 'dono', M, False)[:ouvir.DO_CATALOGO]; certo = CERTO.get(certo, certo)
    situacoes = '\n'.join('[%d] %s — %s' % (i, *c) for i, c in enumerate([as_fichas.candidata(f) for f in fichas] or SEM_FICHAS, 1))
    return {'frase': 'QUEM RESPONDE:\n%s%s\n\nCONVERSA:\ndono: %s\n\nSITUAÇÕES CANDIDATAS:\n%s' % (FICHA_DE_HOJE % robo, linha_a_mais, fala, situacoes), 'gabarito': {'o_que_fazer': certo}, 'fichas': [f['assunto'] for f in fichas],
            'o_que_olhar': {o_que_fazer.CONVERSAR: 'só responder', o_que_fazer.OUTRA: 'nenhuma faz: sobe'}.get(certo, 'a ferramenta ' + certo), 'de': de}


def com_a_ficha(frase):
    """a pergunta com a ficha de hoje de quem responde, no lugar marcado"""
    return re.sub(r'\{A FICHA DE HOJE: (\w+)\}', lambda m: bibliotecaria.quem_responde(m.group(1)), frase)


def saidas(frase):
    """o que se pode fazer com a fala desta pergunta: as ferramentas que estão na ficha dela, e as outras duas saídas (sem ficha na mesa: nada a escolher)"""
    N = re.findall(r'^"([^"\n]+)" = ', frase.split('CONVERSA:')[0], re.M); return (*N, o_que_fazer.CONVERSAR, o_que_fazer.OUTRA) if N else ()
