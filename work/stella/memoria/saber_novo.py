"""O SABER NOVO: a folha passou na escola e entra na memória (entra_na_memoria.da_folha); aqui se diz ONDE e COMO, pelas 4 regras do dono:
    1 diz o mesmo → não entra · 2 é outra ideia → entra separada · 3 a mesma com um detalhe novo → uma só, limpa · 4 corrige ou contradiz → fica a certa, nunca as duas
Aqui nada se lê nem se reescreve: dizer qual das quatro é LER, e quem lê é o professor (folha.leu). A regra do dono e a de livro nunca são trocadas por aqui."""
import estantes

DO_DONO = ('dono', 'livro')
SEM_ETIQUETA = 'sem-etiqueta'    # o que a colheita escreve na conversa a que ninguém deu categoria: quem a põe numa estante são as vizinhas


def vizinha(L, area, texto):
    """a regra VALENDO da mesma área que fala da mesma coisa (palavras em comum), ou None"""
    from intelecto import MESMA, semelhanca
    C = [(semelhanca(texto, l.get('texto')), l) for l in L if l.get('robo') == area and not l.get('resposta') and l.get('estado') in ('aprovada', 'provada', 'pendente')]
    C = [c for c in C if c[0] >= MESMA]
    return max(C, key=lambda c: c[0])[1] if C else None


def regra(L, area, texto, decisao=None):
    """→ (o que fazer, a vizinha, o texto que entra, por quê): 'entra' · 'troca' (no lugar da vizinha) · 'fica' (não entra) · 'professor' (precisa de leitura: volta à folha) · 'dono' (mexeria no que é dele: ele decide).
    decisao = o que o professor disse: {'regra': 1 | 2 | 3 | 4, 'texto': a regra única (na 3), 'vale': 'nova' | 'velha' (na 4), 'do_dono': ele já disse que sim (folha.o_dono_disse)}"""
    v = vizinha(L, area, texto); d = decisao or {}; r = d.get('regra')
    if not v or r == 2: return 'entra', None, texto, 'é outra ideia: entra separada'
    ela = '"%s" (%s)' % (v['texto'][:80], 'do dono' if v.get('de') == 'dono' else 'de livro' if v.get('de') == 'livro' else 'de %s' % (v.get('de') or '?'))
    if r == 1: return 'fica', v, None, 'diz o mesmo que %s: não entra' % ela
    if r in (3, 4) and v.get('de') in DO_DONO and not d.get('do_dono'):
        return ('dono', v, None, 'completa %s, que nunca é reescrita por aqui: o dono decide' % ela) if r == 3 else ('fica', v, None, 'contradiz %s: a dele vale; a nova não entra' % ela)
    unica = (d.get('texto') or '').strip()
    if r == 3 and unica: return 'troca', v, unica, 'a mesma ideia com o detalhe novo: uma regra só, no lugar de %s' % ela
    if r == 4 and d.get('vale') == 'nova': return 'troca', v, texto, 'corrige %s: fica a nova' % ela
    if r == 4 and d.get('vale') == 'velha': return 'fica', v, None, 'contradiz %s: fica a que já valia' % ela
    return 'professor', v, None, 'parece com %s: o professor diz se é o mesmo (1), outra ideia (2), a mesma com um detalhe (3, com a regra única) ou se corrige (4, e qual vale)' % ela


def frase(x, decisao=None):
    """x = a situação de conversa nova, a caminho da memória (atendimento.colhe) → x com o lugar dela: o da ficha que o professor disse (decisao = {'ficha': o nome}), e a ficha CRESCE; ou ficha nova, já com a estante das vizinhas"""
    import fichas
    f = fichas.acha(fichas.todas(), (decisao or {}).get('ficha') or '') if (decisao or {}).get('ficha') else None
    if f and f.get('situacao'): return dict(x, area=f.get('oficio') or x.get('area'), **{c: f[c] for c in ('lingua', 'para', 'situacao', 'categoria', 'grupo') if f.get(c)})
    if x.get('categoria') == SEM_ETIQUETA: x = dict(x, categoria=None, grupo=None)
    e = None if x.get('grupo') else _estante(x, x.get('area'))
    return dict(x, categoria=e[0], grupo=e[1]) if e else x


def lugar(item):
    """o que o professor vê ao ler a folha: onde este item entraria → {'tipo', 'vizinha' (a regra parecida e de quem é) | 'estante'}"""
    import cadernos
    novo = item.get('novo') or {}; tipo = novo.get('tipo')
    if tipo == 'frase': return {'tipo': tipo, 'estante': _estante(novo, item.get('area'))}
    if tipo != 'regra': return {'tipo': tipo}
    v = vizinha(cadernos.le('licoes.jsonl'), item.get('area'), novo.get('texto') or ''); return {'tipo': tipo, 'vizinha': {'texto': v['texto'], 'de': v.get('de'), 'fonte': v.get('fonte')} if v else None}


def _estante(x, area): return estantes.da_ficha((x.get('colhido') or {}).get('jeitos') or [], area, 'dono')   # arrumar a casa é com os olhos do dono: as fichas dele e as de todos votam
