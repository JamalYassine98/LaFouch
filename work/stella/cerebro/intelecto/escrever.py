"""✎ ESCREVER A FALA: quem pensou já escolheu falar, e agora escreve. Primeiro a FORMA (em conversa, ou em linhas: uma lista, uma receita), depois o livro curto dessa forma, no formulário dele.

    fala() → a forma e a fala pronta · cola: os pedaços da fala, lidos em seguida, com as linhas dela · ao_escrever: A FALA APARECE ENQUANTO ELE ESCREVE, letra a letra, no balão

O livro ensina o que dizer; o traço, o número e a linha em branco são do programa. É a caixa ESCREVER A FALA das páginas do Intelecto e do Pensar."""
import re, sys
from . import livros

def forma(pensa, T, pagina):
    """A FORMA DO QUE ELA VAI ESCREVER: a conversa, ou a de um dos livros curtos (T), pelos exemplos que cada um traz. Uma leitura só, e firme"""
    outras = [m for m in T if m != livros.CONVERSA]
    if not outras: return 'conversa'
    livro = ('## O que fazer\n\nVocê já escolheu falar. Leia a última fala dele na CONVERSA. Marque em "forma" o nome de UMA linha desta lista:\n- conversa — a resposta é uma coisa só, um comentário, um agradecimento ou uma pergunta\n'
             + '\n'.join('- %s — %s' % (m, T[m]['quando']) for m in outras) + '\n\n## Exemplos\n\n' + '\n'.join('Ele disse: "%s"\nforma: %s\n' % (x['pedido'], x['forma']) for a in T.values() for x in a.get('formas') or []))
    return pensa(livro, pagina + 'AGORA, A FORMA: marque "forma".', {'type': 'object', 'required': ['forma'], 'additionalProperties': False, 'properties': {'forma': {'type': 'string', 'enum': ['conversa', *outras]}}}, 30)[0].get('forma')


def fala(pensa, pagina, solta):
    """→ {'forma', 'fala', 'promete'}, pelo livro curto da forma; ou None: nenhum serve, e vale o livro grande. pensa = o Intelecto, com o livro mestre na frente"""
    T = livros.da_fala(); qual = forma(pensa, T, pagina)
    if qual == 'conversa' and livros.CONVERSA in T: qual = livros.CONVERSA
    if not isinstance(qual, str) or qual not in T: return None
    a = T[qual]; x = pensa(a['livro'] + '\n\n' + a['pedido'], pagina + 'AGORA, ENTREGAR: preencha o formulário, até o último item.', a['formulario'], 1700, solta=a.get('solta', solta))[0]      # quanto ela varia é da aula: uma lista tem forma certa, e pede menos sorteio que uma conversa
    return {'forma': qual, 'promete': 'nada', 'fala': cola((_em_frases if qual == livros.CONVERSA else _em_linhas)(x))}


def _limpo(t): return ' '.join(str(t or '').split())
def _nada(t): return t.strip(' ."').lower() in ('', 'nada')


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


def ao_escrever(degrau, cala='(?!)', antes=''):
    """→ quem vê a resposta enquanto ela é escrita, e a mostra a quem ouve (escada.escrevendo). cala = o que diz que esta fala não vai sair · antes = o que já foi dito nesta mesma resposta: fica no
    balão, e o de agora vem embaixo. Para na primeira {lacuna} ou marca: é preenchida depois"""
    e = sys.modules.get('escada'); ouve = e.ouvinte() if e else None
    def ve(t):
        if not ouve or re.search(cala, t): return
        dito = cola(e._parcial('"digo"' + x, 'digo') for x in t.split('"digo"')[1:]) or e._parcial(t, 'fala')      # pensando e falando, ela vem aos pedaços (a trama); montada, inteira
        dito = re.sub(r'\s*\b[A-ZÍ]{2,}$', '', dito.split('{')[0])
        if dito.strip(): ouve(degrau, antes + '\n\n' + dito if antes else dito)
    return ve
