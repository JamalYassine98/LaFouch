import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O SISTEMA DE COMUNICAÇÃO — A SAÍDA (dono 12/12, fala 326: "o sistema de comunicação é um só"; fala 344: a junção mora com o intelecto): o
# o intelecto (porta.py) entende a frase na entrada; a junção monta a resposta na saída. Os dois aprendem na mesma escola.
import re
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


def _inteira(t):
    t = t.strip(' ,')
    return (t[0].upper() + t[1:] + ('' if re.search(r'[.!?…]$', t) else '.')) if t else ''


def _frases(t): return [f for f in re.split(r'(?<=[.!?])\s+', (t or '').strip()) if f]
def _de_conferencia(f): return _VOCATIVO.sub('', f).strip(' .!,').lower() in _DE_CONFERENCIA or f.lower().startswith('encontrei isto')   # "Conferido, senhor." também (15/12: o vocativo a escondia)
def so_conferencia(t):
    """a fala é SÓ uma expressão de conferência ("Conferido, senhor.")? — sem conferência rodada, quem a disse não fez nada (pede_stella)"""
    F = _frases(t); return bool(F) and all(_de_conferencia(f) for f in F)


def junta(pedacos, ficha=None):
    """→ a fala. pedacos = as respostas de cada pedaço do pedido, na ordem (a memória: ficha = {'lingua'}; volta None se os pedaços são de
    línguas diferentes) ou o TEXTO do motor (ficha None: as frases dele são os pedaços, e nada se recusa)."""
    if ficha is None:
        P = [f for f in _frases(pedacos) if not _de_conferencia(f)]
        if not P: return pedacos   # a fala era SÓ a expressão: fica como veio (melhor que mudo)
    else:
        P = [str(p) for p in pedacos if str(p).strip()]
        L = {x for x in [ficha.get('lingua')] + [lingua(p) for p in P] if x}
        if len(L) > 1: return None
    out, tratou, saudou = [], False, False
    for p in P:
        t = p.strip(); m = _SAUDA.match(t)
        if m and saudou: t = t[m.end():]
        elif m: saudou = True
        if tratou: t = _VOCATIVO.sub('', t)
        elif _VOCATIVO.search(t): tratou = True
        t = _inteira(t)
        if t: out.append(t)
    return ' '.join(out)
