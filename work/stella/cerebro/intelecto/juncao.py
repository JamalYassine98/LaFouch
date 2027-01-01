import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O SISTEMA DE COMUNICAÇÃO — A SAÍDA (dono 12/12, fala 326: "o sistema de comunicação é um só"; fala 344: a junção mora com o intelecto): o
# o intelecto (porta.py) entende a frase na entrada; a junção monta a resposta na saída. Os dois aprendem na mesma escola.
import re, time
from .porta import lingua


# A JUNÇÃO (dono 12/12, falas 324–328; esboço: work/esbocos/stella-estudo/ESBOCO.md "A JUNÇÃO"): entre a memória (ou o motor) e a resposta,
# monta a fala dos pedaços como gente fala — medido na colheita: 76% das respostas ao dono têm "senhor" e 934 que não são cumprimento
# começam com um; coladas, saía "senhor" duas vezes e o bom-dia repetido. UM lugar só, para a memória e para o motor:
#   1 um tratamento (o "senhor" que chama fica no 1º pedaço que o tem) · 2 um cumprimento · 3 a mesma língua (pedaço com marca de outra
#   língua = a memória não responde; a do motor não se recusa) · 4 a ordem e o "nada sobrando" são da pronta() · 5 cada pedaço uma frase
#   inteira · e as frases de conferência saem da conversa (antes vigia.sem_conferencia; morou em memoria/aprende.py até 12/12 — a PERSONALIDADE-ARGUS, 02/12: "Nunca diz
#   'Conferi' sem uma conferência que rodou agora"; 10/12: "Bom dia, senhor. Presente, senhor. Conferido."). Ligações mais naturais e o
#   tom do sentimento: quando a escola tiver aprendido (o caso guarda os pedaços, `juntou`, e o veredito do dono é o gabarito).
_TRATA = r'(?:senhor|senhora|se[ñn]or|se[ñn]ora)'
_VOCATIVO = re.compile(r'(?:^\s*|,\s*)%s\s*(?=[,.!?…]|$)' % _TRATA, re.I)
_SAUDA = re.compile(r'^\s*¡?\s*(?:bom dia|boa tarde|boa noite|ol[aá]|oi[eê]?|hola|buen[oa]s?(?:\s+(?:d[ií]as|tardes|noches))?|buen d[ií]a)\b[\s,!.]*(?:%s\b[\s,!.]*)?' % _TRATA, re.I)
_DE_CONFERENCIA = ('conferido', 'selo dado', 'sem selo', 'confiro de novo')


def _inteira(t, ponto=True):
    t = t.strip(' ,')
    return (t[0].upper() + t[1:] + ('' if not ponto or re.search(r'[.!?…}:]$', t) else '.')) if t else ''   # ponto = a frase solta ganha o ponto final; a linha de uma lista ou o nome de uma parte ("Ingredientes"), não   # (} = termina numa marca da Elia: VERSICULO{…})


def _frases(t): return [f for f in re.split(r'(?<=[.!?])\s+', (t or '').strip()) if f]
def _de_conferencia(f): return _VOCATIVO.sub('', f).strip(' .!,').lower() in _DE_CONFERENCIA or f.lower().startswith('encontrei isto')   # "Conferido, senhor." também (15/12: o vocativo a escondia)
def sem_o_dito(fala, antes):
    """UMA FRASE NÃO SE DIZ DUAS VEZES NA MESMA RESPOSTA (28/12 20:59: avisou "Vou usar a calculadora…", a calculadora respondeu, e ela começou a segunda parte pelo mesmo aviso): da fala de agora saem as frases que
    ela já disse antes nesta resposta (antes = as partes já ditas), sem contar o vocativo e a pontuação → o que sobra"""
    if not antes: return fala   # sem nada dito antes não há o que tirar, e a fala sai como ela a escreveu, com os parágrafos (dono 29/12 05:42: "ela ia fazer o parágrafo certinho e no final juntou tudo" — toda fala passava por aqui e voltava numa linha só)
    n = lambda f: re.sub(r'\W+', ' ', _VOCATIVO.sub('', f).lower()).strip()
    ja = {n(f) for a in antes for f in _frases(a)} - {''}
    L = [' '.join(f for f in _frases(l) if n(f) not in ja) if l.strip() else '' for l in fala.split('\n')]   # LINHA POR LINHA (29/12): o que ela separou continua separado — o parágrafo e também o item da lista, um por linha
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(l for l, o in zip(L, fala.split('\n')) if l or not o.strip())).strip()   # (a linha que saiu inteira não deixa um buraco)


def so_conferencia(t):
    """a fala é SÓ uma expressão de conferência ("Conferido, senhor.")? — sem conferência rodada, quem a disse não fez nada (pede_stella)"""
    F = _frases(t); return bool(F) and all(_de_conferencia(f) for f in F)


# O CUMPRIMENTO É PELO RELÓGIO (dono 25/12: "os robôs usarem o relógio, para saber quando dar bom dia, boa tarde, e boa noite"): a hora do dono já
# chega — o celular manda o fuso em cada fala e a máquina inteira passa a falar nele (casa.fuso) —, mas nenhuma fala a lia: a peça sorteada na memória
# dizia "Bom dia" às dez da noite. Aqui, um lugar só, para todos os robôs: o que a memória e o motor dizem passa pela junta(). (A cabeça recebe a hora no
# pedido dela: trabalho.pedido_da_conversa.) As horas são as do app (chat-unico.js, rbSauda): 5 às 11 bom dia · 12 às 17 boa tarde · depois, boa noite.
_PERIODO = {'pt': ('bom dia', 'boa tarde', 'boa noite'), 'es': ('buenos días', 'buenas tardes', 'buenas noches')}
_CUMPRIMENTA = re.compile(r'(^\s*|[.!?…,;\n]\s*)(¡?\s*)(bom dia|boa tarde|boa noite|buenos d[ií]as|buen d[ií]a|buenas tardes|buenas noches)'
                          r'(?=\s*(?:[,.!?…;]|$)|\s+(?:%s|e|y|para|pra|a|ao|aos|também|tamb[ié]n|todos|pessoal|equipe|chefe)\b)' % _TRATA, re.I)
_DORMIR = re.compile(r'\b(?:d[ou]rm|duerm|descans|sonh|sue[ñn]|deit|acuest|at[eé] amanh|hasta ma[ñn]ana)', re.I)   # a despedida de quem vai dormir é "boa noite" a qualquer hora
def _hora(): return time.localtime().tm_hour   # (a prova troca por uma hora fixa)


def pela_hora(t, dele=''):
    """o cumprimento da fala acerta a hora do dono ("Bom dia, senhor." às 22 h → "Boa noite, senhor."); "tenha um bom dia" e "um bom dia de trabalho" são votos:
    ficam. dele = o que ele disse: quem se despede para dormir recebe "boa noite" a qualquer hora"""
    h = _hora(); i = 0 if 5 <= h < 12 else 1 if 12 <= h < 18 else 2; vai_dormir = _DORMIR.search('%s\n%s' % (t or '', dele or ''))
    def acerta(m):
        x = m.group(3); lg = 'es' if x.lower().startswith('buen') else 'pt'; era = 0 if x.lower().startswith(('bom', 'buenos', 'buen d')) else 1 if 'tarde' in x.lower() else 2
        return m.group() if era == i or era == 2 and vai_dormir else m.group(1) + m.group(2) + (_PERIODO[lg][i].capitalize() if x[0].isupper() else _PERIODO[lg][i])
    return _CUMPRIMENTA.sub(acerta, t) if t else t


def junta(pedacos, ficha=None, dele=''):
    """→ a fala, com o cumprimento da hora (pela_hora; dele = o que o dono disse). pedacos = as respostas de cada pedaço do pedido, na ordem (a memória:
    ficha = {'lingua'}; volta None se os pedaços são de línguas diferentes) ou o TEXTO do motor (ficha None: as frases dele são os pedaços, e nada se recusa)."""
    if ficha is None:
        linhas = str(pedacos or '').split('\n'); P = [(f, i) for i, l in enumerate(linhas) for f in _frases(l) if not _de_conferencia(f)]   # LINHA POR LINHA (29/12 09:09): o item da lista, um por linha, também fica — até aqui só o parágrafo ficava, e a lista dentro dele voltava grudada   # OS PARÁGRAFOS DELA FICAM (dono 29/12 02:18 e 05:42: "ela ia fazer o parágrafo certinho e no final juntou tudo"): cada frase leva o parágrafo de onde veio; até aqui tudo voltava numa linha só
        if not P: return pela_hora(pedacos, dele)   # a fala era SÓ a expressão: fica como veio (melhor que mudo)
    else:
        P = [(str(p), 0) for p in pedacos if str(p).strip()]
        L = {x for x in [ficha.get('lingua')] + [lingua(p) for p, _ in P] if x}
        if len(L) > 1: return None
    out, tratou, saudou = {}, False, False
    for p, par in P:
        t = p.strip(); m = _SAUDA.match(t)
        if m and saudou: t = t[m.end():]
        elif m: saudou = True
        if tratou: t = _VOCATIVO.sub('', t)
        elif _VOCATIVO.search(t): tratou = True
        t = _inteira(t, ficha is not None or len(linhas) == 1)
        if t: out.setdefault(par, []).append(t)
    if ficha is not None: return pela_hora(' '.join(x for v in out.values() for x in v), dele)
    return pela_hora(re.sub(r'\n{3,}', '\n\n', '\n'.join(' '.join(out[i]) if i in out else '' for i in range(len(linhas)) if i in out or not linhas[i].strip())).strip(), dele)   # cada linha no lugar dela, e a linha em branco que ela deixou entre as partes
