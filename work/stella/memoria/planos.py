"""▤ OS PLANOS: o que o dono planejou, propôs, corrigiu e decidiu, com AS PALAVRAS DELE, e nunca o resumo de quem ouviu.

    GUARDA   um plano → ◇ já está lá? → uma linha no assunto dele, na página do ofício
    MUDA     o plano andou: a MESMA linha muda de estado
    CARTÃO   ◇ o assunto ainda está aberto? → o que foi entendido, e onde está o como fazer: o que a sessão lê ao nascer, no lugar da conversa inteira

OFÍCIO   de quem é o trabalho: da loja = o robô que faz aquilo (semp, titan, lulinet, laulinet, elia); do app e da manutenção = argus; todos = vale para os seis. toca = os outros ofícios em
         que ele também mexe
ESTADO   em que ponto está: na loja, ideia → decidida → vale; no app, ideia → elaborada → esboço → aprovada → implementada → publicada
TIPO     proposta · correção · decisão · princípio são AS PALAVRAS DO DONO. interpretação = o que foi entendido do assunto, curto: [vale] = ele confirmou, [espera] = a confirmar com ele.
         como-fazer = o ENDEREÇO do esboço com o "como fazer", nunca a cópia dele

Mora no projeto, porque as sessões leem e gravam pelo git: work/stella/memoria/planos/<ofício>.md. Um plano por linha, debaixo do título do assunto:
    ## <assunto>
    - [estado] tipo (quando · origem[ · toca: a, b]) “as palavras do dono” · fonte: <arquivo e fala>

Uso:  python3 work/stella/memoria/planos.py busca "voz pendentes"  ·  lista [ofício] [estado]  ·  mapa [ofício]  ·  cartao [ofício] ["assunto"]  ·  falas "assunto"
É a página "GUARDA UM PLANO DO SENHOR" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, re

PASTA = casa.memoria('planos')
OFICIOS = casa.oficios()
ESTADOS = ('ideia', 'elaborada', 'esboço', 'aprovada', 'implementada', 'publicada', 'decidida', 'vale', 'espera', 'recusada', 'superada')
TIPOS = ('proposta', 'correção', 'decisão', 'princípio', 'interpretação', 'como-fazer')
DO_DONO, DA_LEITURA = TIPOS[:4], TIPOS[4:]
FECHADO = ('implementada', 'publicada', 'recusada', 'superada')
LINHA = re.compile(r'^- \[(?P<estado>[^\]]+)\] (?P<tipo>\S+) \((?P<quando>[^·)]*)(?: · (?P<origem>[^·)]*))?(?: · toca: (?P<toca>[^)]*))?\) “(?P<texto>.*)”(?: · fonte: (?P<fonte>.*))?$')


# ── a página de um ofício ─────────────────────────────────────────────────────────────────────────

def _existe(que, valor, estes):
    if valor not in estes: raise ValueError('%s: %s' % (que, ', '.join(estes)))


def _arq(oficio): _existe('ofício', oficio, OFICIOS); return os.path.join(PASTA, oficio + '.md')


def _le(oficio):
    try: return open(_arq(oficio), encoding='utf-8').read().split('\n')
    except OSError: return ['# OS PLANOS DO DONO · ofício: %s (a memória dos planos — work/stella/memoria/planos.py)' % oficio, '']


def _grava(oficio, L):
    os.makedirs(PASTA, exist_ok=True)
    open(_arq(oficio), 'w', encoding='utf-8').write('\n'.join(L).rstrip('\n') + '\n')


def _cada(L):
    """cada plano da página → (o número da linha, o assunto, a linha, o que ela diz)"""
    a = ''
    for k, l in enumerate(L):
        if l.startswith('## '): a = l[3:].strip(); continue
        m = LINHA.match(l)
        if m: yield k, a, l, m


def _uma_linha(t): return re.sub(r'\s*\n\s*', ' / ', (t or '').strip()).replace('“', '"').replace('”', '"')      # a fala numa linha; a quebra vira " / "


# ── guardar ───────────────────────────────────────────────────────────────────────────────────

def guarda(oficio, assunto, texto, tipo='proposta', estado='ideia', quando='', origem='', fonte='', toca=()):
    """um plano novo, com as palavras do dono, no ofício e no assunto dele → a linha; None = a mesma fala já estava naquele assunto"""
    _existe('estado', estado, ESTADOS); _existe('tipo', tipo, TIPOS)
    toca = [t for t in toca if t in OFICIOS and t != oficio]; texto = _uma_linha(texto); assunto = assunto.strip()
    if not texto or not assunto: raise ValueError('falta o texto ou o assunto')
    linha = '- [%s] %s (%s%s%s) “%s”%s' % (estado, tipo, quando.strip(), (' · ' + origem.strip()) if origem else '',
                                           (' · toca: ' + ', '.join(toca)) if toca else '', texto, (' · fonte: ' + fonte.strip()) if fonte else '')
    L = _le(oficio); titulo = '## ' + assunto
    if titulo not in L: L += ([''] if L and L[-1] != '' else []) + [titulo]
    i = L.index(titulo); fim = next((j for j in range(i + 1, len(L)) if L[j].startswith('## ')), len(L))
    if any('“%s”' % texto in x for x in L[i:fim]): return None
    while fim > i + 1 and L[fim - 1] == '': fim -= 1
    L.insert(fim, linha); _grava(oficio, L); return linha


def muda(oficio, assunto, trecho, estado):
    """o plano mudou de estado: a MESMA linha muda (a que tem o trecho, dentro do assunto) → a linha nova; erro, se não achar UMA só"""
    _existe('estado', estado, ESTADOS)
    L = _le(oficio); achei = [k for k, a, l, _ in _cada(L) if a == assunto and trecho in l]
    if len(achei) != 1: raise ValueError('achei %d planos com esse trecho em "%s" (precisa ser um só)' % (len(achei), assunto))
    k = achei[0]; L[k] = re.sub(r'^- \[[^\]]+\]', '- [%s]' % estado, L[k]); _grava(oficio, L); return L[k]


# ── ler ───────────────────────────────────────────────────────────────────────────────────────

def lista(oficio=None, estado=None, assunto=None):
    """os planos guardados → [{oficio, assunto, estado, tipo, quando, origem, toca, texto, fonte}]"""
    out = []
    for o in ([oficio] if oficio else OFICIOS):
        for _, a, _, m in _cada(_le(o)):
            d = dict(m.groupdict(), oficio=o, assunto=a); d['toca'] = [t.strip() for t in (d['toca'] or '').split(',') if t.strip()]
            if (not estado or d['estado'] == estado) and (not assunto or a == assunto): out.append(d)
    return out


def mapa(oficio=None):
    """O MAPA DOS PLANOS, um por assunto: as falas do dono, o estado, se ainda está aberto, se já tem interpretação (confirmada, ou a confirmar) e o como fazer"""
    out = {}
    for d in lista(oficio):
        m = out.setdefault((d['oficio'], d['assunto']), {'oficio': d['oficio'], 'assunto': d['assunto'], 'falas': 0, 'estados': {}, 'aberto': False,
                                                         'confirmada': 0, 'a_confirmar': 0, 'como_fazer': 0, 'de': d['quando'], 'ate': d['quando']})
        if d['tipo'] in DA_LEITURA and d['estado'] in FECHADO: continue      # a leitura superada ou recusada não conta nem aparece
        if d['tipo'] == 'interpretação': m['confirmada' if d['estado'] == 'vale' else 'a_confirmar'] += 1
        elif d['tipo'] == 'como-fazer': m['como_fazer'] += 1
        else:
            m['falas'] += 1; m['estados'][d['estado']] = m['estados'].get(d['estado'], 0) + 1; m['ate'] = d['quando']
            if d['estado'] not in FECHADO: m['aberto'] = True
    return list(out.values())


def cartao(oficio=None, assunto=None):
    """O QUE A SESSÃO LÊ AO NASCER, por assunto ABERTO: a interpretação, e o endereço do como fazer. O que ainda não tem interpretação aparece como falta: ali ela lê as falas exatas, e nunca
    adivinha"""
    L = []
    for m in mapa(oficio):
        if not m['aberto'] or (assunto and m['assunto'] != assunto): continue
        L.append('## %s · %s (%d falas do dono, %s → %s)' % (m['oficio'], m['assunto'], m['falas'], m['de'], m['ate']))
        for d in lista(m['oficio'], assunto=m['assunto']):
            if d['estado'] in FECHADO: continue
            if d['tipo'] == 'interpretação':
                L.append('- %s: %s%s' % ('ENTENDIDO (o dono confirmou)' if d['estado'] == 'vale' else 'A CONFIRMAR COM O DONO (não é decisão)', d['texto'],
                                         (' · ' + d['fonte']) if d['fonte'] else ''))
            elif d['tipo'] == 'como-fazer': L.append('- COMO FAZER: %s' % d['texto'])
        if not m['confirmada'] and not m['a_confirmar']: L.append('- SEM INTERPRETAÇÃO GUARDADA: leia as falas exatas — planos.py falas "%s"' % m['assunto'])
        if not m['como_fazer']: L.append('- sem como fazer guardado')
        L.append('')
    return '\n'.join(L)


if __name__ == '__main__':
    que, resto = (sys.argv[1:2] or [''])[0], sys.argv[2:]; diz = lambda estes: next((x for x in resto if x in estes), None); oficio = diz(OFICIOS)
    if que == 'busca' and resto:
        import indice
        for r in indice.busca(' '.join(resto), 8, onde='planos'): print('%s:%s\n   %s\n' % (r['arq'], r['linha'], r['texto'][:700]))
    elif que == 'lista':
        for d in lista(oficio, diz(ESTADOS)): print('%s · %s · [%s] %s (%s) “%s”' % (d['oficio'], d['assunto'], d['estado'], d['tipo'], d['quando'], d['texto'][:160]))
    elif que == 'mapa':
        for m in mapa(oficio):
            print('%s · %s — %d falas (%s) · %s · interpretação: %s · como fazer: %s' % (
                m['oficio'], m['assunto'], m['falas'], ', '.join('%d %s' % (n, e) for e, n in m['estados'].items()), 'ABERTO' if m['aberto'] else 'fechado',
                ('%d confirmada(s)' % m['confirmada'] if m['confirmada'] else '') + (' %d a confirmar' % m['a_confirmar'] if m['a_confirmar'] else '') or 'FALTA',
                'tem' if m['como_fazer'] else 'FALTA'))
    elif que == 'cartao': print(cartao(oficio, next((x for x in resto if x not in OFICIOS), None)))
    elif que == 'falas' and resto:
        for d in lista(assunto=resto[0]):
            if d['tipo'] in DO_DONO: print('[%s] %s (%s) “%s”%s\n' % (d['estado'], d['tipo'], d['quando'], d['texto'], (' · ' + d['fonte']) if d['fonte'] else ''))
    else: print('uso: planos.py busca "palavras"  ·  lista [ofício] [estado]  ·  mapa [ofício]  ·  cartao [ofício] ["assunto"]  ·  falas "assunto"')
