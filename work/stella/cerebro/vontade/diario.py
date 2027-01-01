"""▤ O CADERNO DELA (<caixa>/caderno.jsonl): uma página por coisa que ela fez ou viveu, com as palavras dela. Só cresce: o que muda numa página depois de escrita (chamou, leu, resposta) é outra linha,
{marca: a hora da página, …}. Não entra na memória nem na escola.

    uma página: {em, motivo, escolha, importa, quero, porque, sobre, lapis: o que viu, tinta: o que ficou para ela, s: os segundos que levou} · o que vai ao senhor leva o recado · o estudo leva
    {aula, materia, perguntas, certas, total} · o que aprendeu com quem pensa mais fundo leva o que lhe explicaram · o aviso leva a hora marcada · a ferramenta nova que ela usou leva o nome dela"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import collections, json, os, re, time
import personalidade

SEGUIU = 'a conversa seguiu'    # a resposta de um recado que já não espera: ele falou antes, e o assunto andou


def quando(): return time.strftime('%Y-%m-%dT%H:%M:%S')
def hora(p): return time.mktime(time.strptime(p['em'], '%Y-%m-%dT%H:%M:%S'))
def inteira(t): return re.sub(r'(?<=[.!?])[^.!?]*$', '', ' '.join(str(t or '').split()))      # até a última frase inteira
def com_ponto(t): t = ' '.join(str(t or '').split()); return t + '.' * (t[-1:] not in '.!?…')


def paginas(CX=None):
    """da mais velha para a mais nova, cada uma com as marcas que ganhou depois"""
    try: L = [json.loads(l) for l in open(os.path.join(CX or casa.pc_central(), 'caderno.jsonl'), encoding='utf-8') if l.strip()]
    except (OSError, ValueError): return []
    P = [x for x in L if 'marca' not in x]; onde = {p['em']: p for p in P if p.get('recado') or p.get('escolha') == 'esperar'}
    for x in L:
        if x.get('marca') in onde: onde[x['marca']].update({k: v for k, v in x.items() if k != 'marca'})
    return P


def escreve(CX, x, log=print):
    """uma página, ou a marca de uma; a página aparece na hora na Central"""
    with open(os.path.join(CX, 'caderno.jsonl'), 'a', encoding='utf-8') as a: a.write(json.dumps(x, ensure_ascii=False) + '\n')
    if 'marca' in x: return
    try: import central_stella; central_stella.conta_a_escola(CX, log)
    except Exception as e: log('o caderno na tela (segue): %s' % str(e)[:120])


def marca(CX, p, **m): p.update(m); escreve(CX, {'marca': p['em'], **m})


def aberto(P, e='pedir'):
    """O PEDIDO FICA ABERTO (e = 'perguntar': a pergunta): a página do último, enquanto o senhor não responde ("ainda não" também é esperar) e ela não o risca; ou None"""
    p = next((p for p in reversed(P) if p['escolha'] == e or (e, p['escolha']) == ('pedir', 'riscar')), {})
    return p if p.get('escolha') == e and p.get('tinta') and p.get('resposta') in (None, 'ainda não') else None


def deixou(P):
    """ELE DEIXOU, E AINDA NÃO FOI FEITO: a página do último pedido a que ele disse sim, até ela o mandar fazer; ou None"""
    p = next((p for p in reversed(P) if p['escolha'] == 'pedir' and p.get('resposta') == 'sim'), {}); return p if p.get('tinta') and not p.get('feito') else None


def esperam(P):
    """o que só acontece com o senhor (mostrar, contar, saber dele) espera aqui, sem chamar o celular dele, até ele falar com ela → as 3 últimas"""
    return [p for p in P if p.get('escolha') == 'esperar' and p.get('tinta') and not p.get('hora') and not p.get('resposta')][-3:]


def marcados(P):
    """OS AVISOS COM HORA MARCADA que ainda não foram, o mais perto primeiro: ele pediu que ela escrevesse numa hora (com_o_senhor.arma)"""
    return sorted((p for p in P if p.get('hora') and not p.get('chamou')), key=lambda p: p['hora'])


FEZ = {'escrever': 'escrevi no diário:', 'falar': 'disse ao senhor:', 'reler': 'reli a conversa:', 'anotar': 'anotei:', 'rever': 'revi um erro', 'estudar': 'estudei', 'perguntar': 'perguntei ao senhor:', 'pedir': 'pedi ao senhor:', 'riscar': 'risquei:', 'esperar': 'guardei, para quando o senhor falasse comigo:', 'usar': 'usei'}


def ficou(P):
    """o que ACONTECEU em cada página, em uma frase → [(a hora, a frase)]. O que fez dez vezes é uma lembrança só, a mais nova, e diz quantas. O "porquê" não vem: lendo as próprias frases, ela as
    repetia"""
    R, n = {}, collections.Counter()
    for p in P:
        if p['escolha'] not in FEZ: continue
        t = inteira(p.get('tinta'))
        if p.get('aula'): que = 'a aula "%s", e acertei %s de %s%s' % (p['aula'], p.get('certas'), p.get('total'), ': ' + t if t else '')
        elif p.get('ferramenta'): que = 'a ferramenta "%s"%s' % (p['ferramenta'].replace('_', ' '), ': ' + t if t else '')
        elif t: que = t + (' (o senhor respondeu: %s)' % p['resposta'] if p.get('resposta') not in (None, SEGUIU) else '')
        else: continue
        k = (FEZ[p['escolha']], p.get('aula') or t); n[k] += 1; R.pop(k, None); R[k] = (p['em'], que)
    return [(em, 'em %s/%s às %s %s%s %s' % (em[8:10], em[5:7], em[11:16], k[0], ' (%d vezes)' % n[k] if n[k] > 1 else '', que)) for k, (em, que) in R.items()]


def lembra(t, CX=None, n=2, ultimas=120):
    """O DIÁRIO VOLTA quando ela quer lembrar: o que fez, e do que gostou, pelo sentido. (O que aprendeu volta inteiro, por aprendido)"""
    import bibliotecaria; T = [x for _, x in ficou([p for p in paginas(CX) if not p.get('explicaram')])][-ultimas:]; return [T[i] for i in bibliotecaria.perto(T, t, n)]


# ── O QUE ELA APRENDEU COM QUEM PENSA MAIS FUNDO ─────────────────────────────────────────────────────

def guarda(frase, explicou, CX=None, log=print):
    """GUARDA: o que lhe explicaram, como foi explicado, e o que ficou para ela, escrito por ela"""
    import intelecto
    CX = CX or casa.pc_central(); P = paginas(CX); t = time.time()
    c = intelecto.caderno(personalidade.para_falar(casa.STELLA), 'escrever: não sabia, pedi ajuda, e aprendi isto', 'O SENHOR DISSE: %s\nO QUE ME EXPLICARAM: %s' % (frase, explicou[:3000]))
    escreve(CX, {'em': quando(), 'motivo': P[-1].get('motivo') if P else None, 'escolha': 'escrever', 'quero': 'guardar o que aprendi', 'porque': 'eu não sabia, e pedi ajuda', 'sobre': 'aprendi: ' + frase[:120],
                 'explicaram': ' '.join(explicou.split())[:900], 'lapis': c.get('lapis'), 'tinta': c.get('tinta'), 's': round(time.time() - t, 1)})
    log('ela guardou o que aprendeu: "%s"' % c.get('tinta'))


def aprendido(t, CX=None):
    """E VOLTA AO LEMBRAR → as páginas do que aprendeu que servem a t, uma frase por página, a mais perto primeiro"""
    P = [p for p in paginas(CX) if p.get('explicaram')]
    if not (P and t): return []
    import bibliotecaria; sobre = lambda p: str(p.get('sobre') or '')[9:]
    return ['eu não sabia, subi ao motor e aprendi, em %s/%s (o senhor tinha dito: "%s"): %s' % (p['em'][8:10], p['em'][5:7], sobre(p), p['explicaram']) for p in (P[i] for i in bibliotecaria.perto(['%s %s' % (sobre(p), p['explicaram']) for p in P], t, 2))]


DITO = {'rever': 'rever um erro da prova', 'perguntar': 'deixar uma pergunta para o dono', 'pedir': 'fazer um pedido ao dono', 'riscar': 'riscar um pedido que não quer mais', 'escrever': 'escrever no diário', 'falar': 'dizer mais uma coisa ao dono',
        'esperar': 'guardar uma coisa para quando o dono falar com ela'}


def conta(CX=None):
    """o que ela fez no último tempo livre, para quem o dono pergunta → [uma frase por coisa]"""
    P = paginas(CX); P = [p for p in P if p.get('motivo') == P[-1].get('motivo')] if P else []
    def frase(p):
        as_ = p['em'][11:16]
        if p['escolha'] == 'anotar': return 'às %s, a Stella anotou no caderno o que o dono respondeu: "%s"' % (as_, p.get('tinta'))
        quis = 'estudar a aula "%s" (refez %s perguntas, acertou %s)' % (p.get('aula'), p.get('total'), p.get('certas')) if p['escolha'] == 'estudar' else 'usar a ferramenta nova "%s"' % p['ferramenta'].replace('_', ' ') if p.get('ferramenta') else DITO.get(p['escolha'], p['escolha'])
        return 'no tempo livre, às %s, a Stella quis %s porque "%s"%s' % (as_, quis, p.get('porque'), ' e escreveu no caderno: "%s"' % p['tinta'] if p.get('tinta') else '')
    return [frase(p) for p in P]
