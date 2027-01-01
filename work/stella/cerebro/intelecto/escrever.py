"""✎ ESCREVER A FALA: quem pensou já escolheu falar, e agora escreve. Primeiro a FORMA (em conversa, ou em linhas: uma lista, uma receita), depois o livro curto dessa forma, no formulário dele.

    fala() → a forma, a fala pronta, e O QUE ELA DISSE, CONTADO ("disse que…, e perguntei…"): é isto que volta à mesa dela na próxima fala, e não as palavras prontas
    cola: os pedaços da fala, lidos em seguida, com as linhas dela · ao_escrever: A FALA APARECE ENQUANTO ELE ESCREVE, letra a letra, no balão

O livro ensina o que dizer; o traço, o número e a linha em branco são do programa. São as caixas ESCREVER A FALA e A FALA APARECE ENQUANTO ELE ESCREVE das páginas do Intelecto e do Pensar."""
import json, re
import quem_ouve
from . import livros, modelo


def forma(T, a_fala):
    """A FORMA DO QUE ELA VAI ESCREVER: a conversa, ou a de um dos livros curtos (T), pelos exemplos que cada um traz. É uma leitura, e firme: basta o que ele disse e o que ela vai dizer"""
    outras = [m for m in T if m != livros.CONVERSA]
    livro = ('## O que fazer\n\nVocê já escolheu falar. Leia O QUE ELE DISSE AGORA. Marque em "forma" o nome de UMA linha desta lista:\n- conversa — a resposta é uma coisa só, um comentário, um agradecimento ou uma pergunta\n'
             + '\n'.join('- %s — %s' % (m, T[m]['quando']) for m in outras) + '\n\n## Exemplos\n\n' + '\n'.join('Ele disse: "%s"\nforma: %s\n' % (x['pedido'], x['forma']) for a in T.values() for x in a.get('formas') or []))
    return modelo.usa(prazo=modelo.da_conversa())(livro, a_fala + '\n\nAGORA, A FORMA: marque "forma".', {'type': 'object', 'required': ['forma'], 'additionalProperties': False, 'properties': {'forma': {'type': 'string', 'enum': ['conversa', *outras]}}}, 30)[0].get('forma')


def fala(mesa, a_fala, solta, antes=''):
    """→ {'forma', 'fala', 'disse'}, pelo livro curto da forma. mesa = o que serve para escrever, e só isso · a_fala = o que ele disse e o que ela vai dizer · antes = o que já disse nesta mesma resposta"""
    T = livros.da_fala(); qual = forma(T, a_fala); qual = qual if qual in T else livros.CONVERSA; livro, formulario = livros.aula(qual); monta = _em_frases if qual == livros.CONVERSA else _em_linhas
    x = modelo.usa(prazo=modelo.da_conversa())(livro, mesa + '\n\nAGORA, ENTREGAR: preencha o formulário, até o último item.', formulario, 1700, ve=ao_escrever('Vontade', antes=antes, monta=lambda f: cola(monta(f))),
                                               solta=T[qual].get('solta', solta))[0]; x = livros.inteiro(x, formulario)      # quanto ela varia é da aula: uma lista tem forma certa, e pede menos sorteio que uma conversa
    return {'forma': qual, 'fala': cola(monta(x)), 'disse': _limpo(x.get('disse'))}


def _limpo(t): return ' '.join(str(t or '').split())
def _nada(t): return 'nada'.startswith(t.strip(' ."').lower())       # vazio, "nada", ou "nada" ainda a meio (a fala que aparece enquanto se escreve)


def _em_frases(x): return [t for t in (_limpo(x.get('resposta')), *map(_limpo, x.get('apoio') or []), _limpo(x.get('fecho'))) if not _nada(t)]       # um parágrafo: a resposta · o que a sustenta · o que fecha


def _em_linhas(x):
    """uma lista só: a frase que abre, o nome de cada grupo sozinho (quando ele muda), cada linha com o seu traço ou o seu número (só os passos contam), e a nota. O que ela escrever na frente do
    texto ("1. ", "- ") sai"""
    P, antes, k = [_limpo(x.get('abre'))], None, 0
    for l in x.get('linhas') or []:
        t, g = re.sub(r'^(?:[-•–]\s*|\d+[.)]\s+)', '', _limpo(l.get('texto'))), _limpo(l.get('grupo')).rstrip(':')
        if not t: continue
        if g.lower() != antes: antes, k = g.lower(), 0; P += [g] * bool(g)
        k += l.get('passo') == 'sim'; P.append('%d. %s' % (k, t) if l.get('passo') == 'sim' else '- ' + t)
    nota = _limpo(x.get('nota')); return P + [nota] * (not _nada(nota))


def _item(x): return bool(re.match(r'\s*([-•–]|\d+[.)])\s', x))


def cola(pedacos):
    """OS PEDAÇOS DA FALA, LIDOS EM SEGUIDA: o item de uma lista vai na linha de baixo; o nome de uma parte (curto, sem ponto no fim, com um item depois) vai numa linha sua, com uma em branco antes;
    as frases de conversa seguem juntas. A linha que ela pulou dentro de um pedaço fica. Um lugar só: a fala pronta, e a que aparece enquanto ela escreve"""
    P = [d for d in (str(d or '').strip(' \t') for d in pedacos) if d.strip()]; t = ''
    def acaba(k):      # em quê acaba o pedaço k
        d = P[k]
        if _item(d.rsplit('\n', 1)[-1]): return 'item'
        return 'nome' if '\n' not in d and len(d) <= 48 and not re.search(r'[.!?…,;]$', d) and k + 1 < len(P) and _item(P[k + 1].lstrip('\n')) else 'frase'
    for k, d in enumerate(P):
        L = d.split('\n'); a = acaba(k - 1) if k else ''; e = 'item' if _item(L[0]) else acaba(k) if len(L) == 1 else 'nome' if _item(L[1]) and len(L[0]) <= 48 else 'frase'      # a = como acabou o de antes · e = como começa este
        t += ('' if not t or t.endswith('\n') or d.startswith('\n') else '\n' if (e == 'item' and a in ('item', 'nome')) or (a == 'nome' and e != 'nome') else '\n\n' if e in ('item', 'nome') or a == 'item' else ' ') + d
    return re.sub(r'\n{3,}', '\n\n', re.sub(r'[ \t]*\n[ \t]*', '\n', t)).strip()


# ── A FALA APARECE ENQUANTO ELE ESCREVE ──────────────────────────────────────────────────────────

def ao_escrever(degrau, cala='(?!)', antes='', monta=lambda f: f.get('fala')):
    """→ quem vê a resposta enquanto ela é escrita, e a mostra a quem ouve (quem_ouve). monta = do formulário à fala: é a mesma que faz a fala pronta, e por isso o que aparece é o começo dela ·
    cala = o que diz que esta fala não vai sair · antes = o que já foi dito nesta mesma resposta: fica no balão, e o de agora vem embaixo. Para na primeira {lacuna} ou marca: é preenchida depois"""
    ouve = quem_ouve.quem()
    def ve(t):
        if not ouve or re.search(cala, t): return
        dito = re.sub(r'\s*\b[A-ZÍ]{2,}$', '', str(monta(_ate_aqui(t)) or '').split('{')[0])
        if dito.strip(): ouve(degrau, antes + '\n\n' + dito if antes else dito)
    return ve


def _ate_aqui(t):
    """o formulário que ainda se escreve, lido como se acabasse aqui: o que ficou aberto se fecha, e o campo que ainda não tem nada dentro sai (sem isto, aparecia o nome dele)"""
    t = t[max(t.find('{'), 0):]; abertos, dentro, k = [], False, 0
    while k < len(t):
        c = t[k]; k += 1
        if dentro and c == '\\': k += 1
        elif c == '"': dentro = not dentro
        elif not dentro and c in '{[': abertos.append('}' if c == '{' else ']')
        elif not dentro and c in '}]' and abertos: abertos.pop()
    if dentro: t = re.sub(r'\\u[0-9a-fA-F]{0,3}$', '', t[:-1] if k > len(t) else t) + '"'      # a letra escrita com barra ainda não veio inteira
    if abertos[-1:] == ['}']: t = re.sub(r'(?:(?<=\{)|,)\s*(?:"(?:[^"\\]|\\.)*"\s*:?\s*)?$', '', t)
    try: return json.loads(re.sub(r',\s*$', '', t) + ''.join(reversed(abertos)), strict=False)
    except ValueError: return {}
