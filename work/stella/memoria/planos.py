import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A MEMÓRIA DOS PLANOS — a 3ª parte da memória da Stella (dono 11/12 12:53: "Falta então uma terceira parte: a memória dos PLANOS: e a que
# vocês podem usar"; 13:05: "Proponho primeiro fazer a 3ª parte de planos, assim você já pode guardar lá"). As outras duas: o que ela
# APRENDE (memoria/aprende.py) e o que ela LEMBRA (memoria/conversa.py). Aqui fica o que o dono PLANEJOU, PROPÔS, CORRIGIU e DECIDIU, com
# AS PALAVRAS DELE — nunca o resumo de quem ouviu (11/12 11:41: "perdemos todas as informações que passei, e agora tenho que explicar de
# novo, e além disso vocês estão interpretando completamente errado").
# A DIVISÃO (dono 11/12 13:02, "Excelente isso resolve tudo") é a mesma dos três andares das lições, mais o estado:
#   OFÍCIO   de quem é o trabalho: da loja = o robô que faz aquilo (semp, titan, lulinet, laulinet, elia); do app e da manutenção = argus;
#            'todos' = vale para os seis. `toca` = os outros ofícios que o plano também mexe (uma proposta só, dois ofícios).
#   ASSUNTO  o nome da coisa ("a régua das frases", "fornecedores").
#   ESTADO   em que ponto da vida o plano está — ESTADOS, abaixo. O plano da loja: ideia → decidida → vale. O do app: ideia → elaborada →
#            esboço → aprovada → implementada → publicada. Mudou de estado = a MESMA linha muda (regra 7: só a última versão).
#   TIPO     o que a fala é: proposta · correção · decisão · princípio.
# ONDE MORA: work/stella/memoria/planos/<ofício>.md — no projeto, porque é a parte que as SESSÕES usam (leem e gravam pelo git) e a
# Stella lê pelo ÍNDICE da memória (indice.py busca(..., onde='planos')). Um plano por linha, debaixo do título do assunto:
#   ## <assunto>
#   - [estado] tipo (quando · origem[ · toca: a, b]) “as palavras do dono” · fonte: <arquivo e fala>
# Quando os planos passarem a nascer no app (dono 11/12 12:59: "o Argus teria 8 sessões… então os planos ficariam no app"), quem grava
# é a Stella, por esta mesma porta; o caminho dela até aqui (a nuvem) ainda não existe.
# Uso (sessões):  python3 work/stella/memoria/planos.py busca "voz pendentes"  ·  lista [ofício] [estado]  ·  mapa [ofício]  ·
#                 cartao [ofício] ["assunto"]  (o que a sessão lê ao nascer)  ·  falas "assunto"  (as palavras exatas do dono)
import os, re
PASTA = casa.memoria('planos')
OFICIOS = casa.oficios()   # os seis robôs e 'todos': a lista é a da casa, uma só
ESTADOS = ('ideia', 'elaborada', 'esboço', 'aprovada', 'implementada', 'publicada', 'decidida', 'vale', 'espera', 'recusada', 'superada')
TIPOS = ('proposta', 'correção', 'decisão', 'princípio', 'interpretação', 'como-fazer')
# As quatro primeiras são AS PALAVRAS DO DONO. As duas últimas (dono 11/12 18:34 e 19:15–19:41) são o que a sessão lê ao nascer, no lugar
# da conversa inteira:  interpretação = o que foi entendido do assunto, curto — [vale] = o dono confirmou · [espera] = A CONFIRMAR com ele
# ("sou eu quem decide se essa interpretação esta correta, e é decidido com o argus antes da implementação");
# como-fazer = o ENDEREÇO do esboço com o "como fazer" (regra 11), nunca a cópia dele. As falas exatas ficam por trás, na fonte.
DO_DONO = TIPOS[:4]
FECHADO = ('implementada', 'publicada', 'recusada', 'superada')
LINHA = re.compile(r'^- \[(?P<estado>[^\]]+)\] (?P<tipo>\S+) \((?P<quando>[^·)]*)(?: · (?P<origem>[^·)]*))?(?: · toca: (?P<toca>[^)]*))?\) “(?P<texto>.*)”(?: · fonte: (?P<fonte>.*))?$')


def _arq(oficio):
    if oficio not in OFICIOS: raise ValueError('ofício: %s' % ', '.join(OFICIOS))
    return os.path.join(PASTA, oficio + '.md')


def _le(oficio):
    try: return open(_arq(oficio), encoding='utf-8').read().split('\n')
    except OSError: return ['# OS PLANOS DO DONO · ofício: %s (a memória dos planos — work/stella/memoria/planos.py)' % oficio, '']


def _grava(oficio, L):
    os.makedirs(PASTA, exist_ok=True)
    open(_arq(oficio), 'w', encoding='utf-8').write('\n'.join(L).rstrip('\n') + '\n')


def _uma_linha(t): return re.sub(r'\s*\n\s*', ' / ', (t or '').strip()).replace('“', '"').replace('”', '"')   # a fala numa linha; a quebra vira " / "


def guarda(oficio, assunto, texto, tipo='proposta', estado='ideia', quando='', origem='', fonte='', toca=()):
    """um plano novo, com as palavras do dono, no ofício e no assunto dele. A mesma fala no mesmo assunto não entra duas vezes."""
    if estado not in ESTADOS: raise ValueError('estado: %s' % ', '.join(ESTADOS))
    if tipo not in TIPOS: raise ValueError('tipo: %s' % ', '.join(TIPOS))
    toca = [t for t in toca if t in OFICIOS and t != oficio]
    texto = _uma_linha(texto); assunto = assunto.strip()
    if not texto or not assunto: raise ValueError('falta o texto ou o assunto')
    linha = '- [%s] %s (%s%s%s) “%s”%s' % (estado, tipo, quando.strip(), (' · ' + origem.strip()) if origem else '',
                                           (' · toca: ' + ', '.join(toca)) if toca else '', texto, (' · fonte: ' + fonte.strip()) if fonte else '')
    L = _le(oficio); titulo = '## ' + assunto
    if titulo not in L: L = [x for x in L] + ([''] if L and L[-1] != '' else []) + [titulo]
    i = L.index(titulo); j = i + 1
    while j < len(L) and not L[j].startswith('## '): j += 1   # o fim do assunto
    if any('“%s”' % texto in x for x in L[i:j]): return None
    while j > i + 1 and L[j - 1] == '': j -= 1
    L.insert(j, linha); _grava(oficio, L); return linha


def lista(oficio=None, estado=None, assunto=None):
    """os planos guardados: [{oficio, assunto, estado, tipo, quando, origem, toca, texto, fonte}]"""
    out = []
    for o in ([oficio] if oficio else OFICIOS):
        a = ''
        for l in _le(o):
            if l.startswith('## '): a = l[3:].strip(); continue
            m = LINHA.match(l)
            if not m: continue
            d = dict(m.groupdict(), oficio=o, assunto=a); d['toca'] = [t.strip() for t in (d['toca'] or '').split(',') if t.strip()]
            if (not estado or d['estado'] == estado) and (not assunto or a == assunto): out.append(d)
    return out


def muda(oficio, assunto, trecho, estado):
    """o plano mudou de estado: a MESMA linha muda (a que tem o trecho, dentro do assunto). Volta a linha nova; erro se não achar UMA só."""
    if estado not in ESTADOS: raise ValueError('estado: %s' % ', '.join(ESTADOS))
    L = _le(oficio); a = ''; achadas = []
    for k, l in enumerate(L):
        if l.startswith('## '): a = l[3:].strip()
        elif a == assunto and LINHA.match(l) and trecho in l: achadas.append(k)
    if len(achadas) != 1: raise ValueError('achei %d planos com esse trecho em "%s" (precisa ser um só)' % (len(achadas), assunto))
    L[achadas[0]] = re.sub(r'^- \[[^\]]+\]', '- [%s]' % estado, L[achadas[0]]); _grava(oficio, L); return L[achadas[0]]


def mapa(oficio=None):
    """O MAPA DOS PLANOS: um por assunto — as falas do dono, o estado, se já tem interpretação (confirmada ou a confirmar) e o como fazer."""
    out = {}
    for d in lista(oficio):
        m = out.setdefault((d['oficio'], d['assunto']), {'oficio': d['oficio'], 'assunto': d['assunto'], 'falas': 0, 'estados': {}, 'aberto': False,
                                                         'confirmada': 0, 'a_confirmar': 0, 'como_fazer': 0, 'de': d['quando'], 'ate': d['quando']})
        if d['tipo'] in ('interpretação', 'como-fazer') and d['estado'] in FECHADO: continue   # a leitura superada ou recusada não conta nem aparece
        if d['tipo'] == 'interpretação': m['confirmada' if d['estado'] == 'vale' else 'a_confirmar'] += 1
        elif d['tipo'] == 'como-fazer': m['como_fazer'] += 1
        else:
            m['falas'] += 1; m['estados'][d['estado']] = m['estados'].get(d['estado'], 0) + 1; m['ate'] = d['quando']
            if d['estado'] not in FECHADO: m['aberto'] = True
    return list(out.values())


def cartao(oficio=None, assunto=None):
    """O QUE A SESSÃO LÊ AO NASCER (no lugar da conversa): por assunto ABERTO, a interpretação e o endereço do como fazer; o que ainda
    não tem interpretação aparece como falta — ali a sessão lê as falas exatas (planos.py falas "assunto"), nunca adivinha."""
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
    a = sys.argv[1:]
    if a[:1] == ['busca'] and len(a) > 1:
        sys.path.insert(0, casa.memoria()); import indice
        for r in indice.busca(' '.join(a[1:]), 8, onde='planos'): print('%s:%s\n   %s\n' % (r['arq'], r['linha'], r['texto'][:700]))
    elif a[:1] == ['lista']:
        of = next((x for x in a[1:] if x in OFICIOS), None); es = next((x for x in a[1:] if x in ESTADOS), None)
        for d in lista(of, es): print('%s · %s · [%s] %s (%s) “%s”' % (d['oficio'], d['assunto'], d['estado'], d['tipo'], d['quando'], d['texto'][:160]))
    elif a[:1] == ['mapa']:
        for m in mapa(next((x for x in a[1:] if x in OFICIOS), None)):
            print('%s · %s — %d falas (%s) · %s · interpretação: %s · como fazer: %s' % (
                m['oficio'], m['assunto'], m['falas'], ', '.join('%d %s' % (n, e) for e, n in m['estados'].items()), 'ABERTO' if m['aberto'] else 'fechado',
                ('%d confirmada(s)' % m['confirmada'] if m['confirmada'] else '') + (' %d a confirmar' % m['a_confirmar'] if m['a_confirmar'] else '') or 'FALTA',
                'tem' if m['como_fazer'] else 'FALTA'))
    elif a[:1] == ['cartao']:
        print(cartao(next((x for x in a[1:] if x in OFICIOS), None), next((x for x in a[1:] if x not in OFICIOS), None)))
    elif a[:1] == ['falas'] and len(a) > 1:
        for d in lista(assunto=a[1]):
            if d['tipo'] in DO_DONO: print('[%s] %s (%s) “%s”%s\n' % (d['estado'], d['tipo'], d['quando'], d['texto'], (' · ' + d['fonte']) if d['fonte'] else ''))
    else: print('uso: planos.py busca "palavras"  ·  lista [ofício] [estado]  ·  mapa [ofício]  ·  cartao [ofício] ["assunto"]  ·  falas "assunto"')
