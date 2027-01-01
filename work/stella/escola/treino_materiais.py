"""OS MATERIAIS DA ESCOLA: o que o leitor estuda além das fichas. Cada um vira aulas do mesmo jeito: a frase · o que ela quer dizer · o que parece, mas não é.

    nomes da casa · pontos e acentos · interpretação · contexto · o que o Ouvido ouviu · as aulas do Claude · os antônimos → todos, nesta ordem

Moram em escola/intelecto/<nome>.jsonl (e, o que nasce no PC, na escola de lá). Material novo = uma função aqui, e o nome dela em todos. É a página "treino_materiais" do circuito."""
import collections, json, random, re, zlib
import casa
from leitor import frase as cl

POR_PAR = 200      # quantas frases cada par de antônimos ensina: um par comum não engole o treino


def todos(tr, lingua):
    """as aulas de todos os materiais. tr = as fichas do estudo (treino_fichas.le). A ordem e a sorte são sempre as mesmas: o mesmo material dá as mesmas aulas"""
    rnd = random.Random(7)
    return nomes_da_casa(lingua, rnd) + pontos_e_acentos(lingua, rnd) + interpretacao(lingua) + contexto(lingua, rnd) + do_ouvido(lingua, rnd) + do_claude(tr, lingua, rnd) + antonimos(tr, lingua, rnd)


def da_prova(A): return [x for x in A if _cai_na_prova(x[0])]            # um quinto: ele nunca os estuda
def do_estudo(A): return [x for x in A if not _cai_na_prova(x[0])]
def _cai_na_prova(frase): return zlib.crc32(frase.encode()) % 5 == 0     # pela frase: a mesma cai sempre do mesmo lado


def _le(nome, lingua=None):
    """as linhas de um material: as do projeto, e as que nascem no PC (o que o Ouvido ouviu de gente de verdade)"""
    L = []
    for arq in (casa.escola('intelecto', nome + '.jsonl'), casa.pc_escola(nome + '.jsonl', materia='intelecto')):
        try: L += [x for x in (json.loads(l) for l in open(arq, encoding='utf-8')) if '_sobre' not in x]
        except OSError: pass
    return [x for x in L if x.get('lingua') == lingua] if lingua else L


def _outro(L, x, rnd): return rnd.choice([y for y in L if y is not x] or [x])


# ── UM POR UM ─────────────────────────────────────────────────────────────────────────────────

def nomes_da_casa(lingua, rnd):
    """os jeitos de chamar a mesma tela dizem o mesmo; o de outra tela parece, mas não é"""
    N, A = [x for x in _le('nomes-da-casa') if (x.get('jeitos') or {}).get(lingua)], []
    for x in N:
        J = x['jeitos'][lingua] + [x['nome']]
        for j in J:
            outro = rnd.choice([y for y in N if y is not x]); A.append((cl(j), cl(rnd.choice([k for k in J if k != j] or [x['nome']])), cl(rnd.choice(outro['jeitos'][lingua]))))
    return A


def pontos_e_acentos(lingua, rnd):
    """a mesma frase com outra pontuação, ou outro acento: quando o sentido muda, uma é o "parece, mas não é" da outra"""
    A = []
    for x in _le('pontuacao', lingua) + _le('acentos', lingua):
        if x.get('mesmo'): A.append((cl(x['a']), cl(x['b']), cl(rnd.choice(['ainda não sei', 'outra coisa']))))
        else: A += [(cl(x['a']), cl(x['sentido_a']), cl(x['b'])), (cl(x['b']), cl(x['sentido_b']), cl(x['a']))]
    return A


def interpretacao(lingua): return [(cl(x['frase']), cl(x['quer_dizer']), cl(x['nao_quer_dizer'])) for x in _le('interpretacao', lingua)]      # o que ela quer dizer, e a leitura ao pé da letra


def contexto(lingua, rnd):
    """a frase curta com a conversa de antes: o que ela quer dizer ali, e o que a mesma frase diria noutra conversa"""
    C = _le('contexto', lingua); return [(cl(_com_a_conversa(x['conversa'], x['ultima'])), cl(x['quer_dizer']), cl(_outro(C, x, rnd)['quer_dizer'])) for x in C]


def do_ouvido(lingua, rnd):
    """o que o Ouvido ouviu quer dizer o que estava escrito (escola/intelecto/ouvir.py e a aula de voz)"""
    O = [x for x in _le('ouvido', lingua) if x.get('ouvido')]; return [(cl(x['ouvido']), cl(x['escrito']), cl(_outro(O, x, rnd)['escrito'])) for x in O]


def do_claude(tr, lingua, rnd):
    """a frase nova que o Claude escreveu, sozinha ou com a conversa de antes: um jeito da ficha certa, e um da que engana"""
    A = []
    for x in _le('claude', lingua):
        g, nao = ('%s|%s' % (x[k], lingua) for k in ('gaveta', 'nao_e'))
        if not tr.get(g, (0, []))[1]: continue
        engana = tr[nao][1] if tr.get(nao, (0, []))[1] else tr[rnd.choice(list(tr))][1] or [nao]
        A.append((cl(_com_a_conversa(x['conversa'], x['frase']) if x.get('conversa') else x['frase']), cl(rnd.choice(tr[g][1])), cl(rnd.choice(engana))))
    return A


def antonimos(tr, lingua, rnd):
    """a frase de uma ficha com a palavra trocada pelo contrário parece, mas não é"""
    P, conta, F, A = [x[lingua] for x in _le('antonimos') if x.get(lingua)], collections.Counter(), list(tr.items()), []; rnd.shuffle(F)
    for _, (_, J) in F:
        for j in J:
            for k_, (a, b) in enumerate(P):
                for de, para in ((a, b), (b, a)):
                    if conta[k_] < POR_PAR and re.search(r'\b%s\b' % re.escape(de), j, re.I):
                        conta[k_] += 1; A.append((cl(j), cl(rnd.choice([k for k in J if k != j] or [j])), cl(re.sub(r'\b%s\b' % re.escape(de), para, j, flags=re.I)))); break
    return A


def _com_a_conversa(conversa, frase):
    """a frase com as últimas falas de antes, num texto só"""
    return ' · '.join('%s: %s' % ('dono' if m.get('de') == 'dono' else 'robô', m.get('texto', '')) for m in (conversa or [])[-4:]) + ' · agora: ' + frase
