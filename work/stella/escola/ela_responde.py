"""COMO ELA RESPONDE A UMA PERGUNTA DA PROVA: do mesmo jeito que na conversa, com o livro que se prova no lugar do de hoje.

    ◇ que livro é? · os que só leem a fala dele (com quem ele fala, de quem é o fato, o que ainda vale): a pergunta passa pela leitura DE VERDADE (LEITURAS)
                   · os da fala, e o do tempo livre: passa pela fala DE VERDADE (_pela_fala)
                   · os outros: a página da pergunta, no formulário da aula
    → e o que o programa tira sozinho do que ela escreveu, como na conversa (conclui)

Quem pergunta e corrige é treino_aula.prova. São as caixas "ELA RESPONDE" e "A CONSEQUÊNCIA" da página "treino_aula" do circuito."""
import collections, re, time
import casa, fichas, intelecto, o_que_resolve, supergerar
from fonte import calculadora, ferramentas, o_que_fazer
from intelecto import curtos, livros, modelo, ouvir

ESCREVE_MAIS = ('montar-frase', 'situacao', 'saber-ou-imaginar', 'limites', 'lingua-real', 'lingua-certa')      # as matérias em que a resposta é comprida
CURTA, COMPRIDA, NA_CONVERSA = 80, 360, 1100                                    # pedaços: o tamanho da resposta · o da aula que espera na folha é o da conversa


def responde(anota, materia, a, livro, forma, q, na_conversa=False):
    """→ (o formulário preenchido, os segundos, quantos pedaços ela escreveu, os tempos do servidor). a = a aula · livro = o livro aberto, com o pedido"""
    if materia in LEITURAS: return _pela_leitura(materia, a, q)
    if materia == 'tempo-livre' or materia in livros.DA_FALA: return _pela_fala(materia, a, q)
    if materia == 'montar-frase' and '(nenhuma situação encontrada)' in q['frase']: return {'serve': 'não', 'pecas': [], 'fala': '', 'tipo': 'subir'}, 0.0, 0, {}      # sem situação não há o que montar: sobe
    mais = {}
    if materia == 'situacao': forma, mais = ouvir.forma_da_leitura(forma, len(re.findall(r'^\[\d+\] ', q['frase'], re.M)), supergerar.saidas(q['frase'])), {'forcas': {'mais_proxima': r'\d'}}      # só o que esta pergunta permite, e com a certeza dela
    return anota(livro, q['frase'], forma, CURTA if materia not in ESCREVE_MAIS else NA_CONVERSA if na_conversa else COMPRIDA, **mais)


# ── PELA LEITURA DE VERDADE ───────────────────────────────────────────────────────────────────────

def _falas(frase): return [tuple(l.split(': ', 1)) for l in frase.split('CONVERSA:\n')[-1].split('\n\n')[0].split('\n') if ': ' in l]      # [(quem disse, o que disse)], a dele por último


def _com_quem(frase):
    """NA MESA: … · ELE FALAVA COM: … · CONVERSA → o que ela marcou em cada nome, e a consequência: "chama" (os nomes, "todos" ou "ninguém")"""
    F = _falas(frase); diz = lambda o_que: (re.search(r'(?m)^%s: (.*)$' % o_que, frase) or [None, ''])[1].strip(); mesa = [x.strip() for x in diz('NA MESA').split(',')]
    chamou = ouvir.com_quem(F[-1][1], mesa, diz('ELE FALAVA COM'), F[:-1]); leu = ouvir.com_quem.leu
    return dict(leu, chama='todos' if leu.get('a_todos') == 'sim' else ', '.join(chamou) or 'ninguém')


def _de_quem(frase): return ouvir.de_quem(_falas(frase)[-1][1], re.findall(r'(?m)^- (.+)$', frase.split('CONVERSA:\n')[0]))      # (a lista de quem ele já falou, e a fala)
def _vale(frase): return curtos.vale(re.search(r'A FICHA "(.*?)":', frase)[1], re.findall(r'(?m)^\d+\. (.+)$', frase), modelo.PORTA)


LEITURAS = {'com-quem-fala': _com_quem, 'de-quem-e': _de_quem, 'o-que-ainda-vale': _vale}      # a matéria → quem lê a pergunta dela, com as funções da conversa: o formulário é montado lá, e não aqui


def _pela_leitura(materia, a, q):
    """A PROVA DE UM LIVRO DE LEITURA: a função que a conversa usa, com o livro desta aula no lugar do de hoje"""
    t = time.time()
    with livros.com_o_livro(materia, a): f = LEITURAS[materia](q['frase'])
    return f, round(time.time() - t, 2), 0, {}


# ── PELA FALA DE VERDADE ────────────────────────────────────────────────────────────────────────

def _pela_fala(materia, a, q):
    """A PROVA DA FALA: a pergunta passa pela fala DE VERDADE (vontade.responde), com o livro desta aula no lugar do de hoje, e para na primeira escolha: nenhuma ferramenta roda, e nada é guardado.
    A pergunta é "CONVERSA:\\ndono: …\\nrobô: …\\ndono: a fala"; as de antes são o fio. CONTRA A SORTE, ela responde mais de uma vez (prova_da_regra.REPETE, e mais uma), e em cada linha vale o que saiu mais"""
    import vontade, prova_da_regra
    class Escolheu(Exception): pass
    F = _falas(q['frase']); fio, frase = F[:-1], F[-1][1]
    def para_aqui(nome, *_, **__): raise Escolheu(nome)
    def uma():
        de_verdade, ferramentas.viva = ferramentas.viva, para_aqui
        try:
            with livros.com_o_livro(materia, a): r = vontade.responde(frase, fio, log=lambda *x: None) or {}
        except Escolheu as e: r = {'escolha': str(e)}
        finally: ferramentas.viva = de_verdade
        return _o_que_fez(r, q['gabarito'])
    t = time.time(); V = [uma() for _ in range(prova_da_regra.REPETE + 1)]; f = {k: collections.Counter(v[k] for v in V).most_common(1)[0][0] for k in ('escolha', 'buscou', 'marcou', 'forma', 'tem', 'sem')}
    return dict(f, falas=[v['fala'] for v in V], vezes=[{k: v[k] for k in ('marcou', *q['gabarito'])} for v in V]), round(time.time() - t, 2), 0, {}


def _o_que_fez(r, g):
    """O QUE SE CORRIGE É O QUE A FALA DELA FEZ → {escolha: a primeira · buscou: não escolheu falar · marcou: a forma que ela escolheu antes de escrever · forma: linhas (cada item na sua) ou corrida ·
    tem: o que a fala devia trazer, se trouxe · sem: o que ela não podia trazer, se ficou de fora · fala}"""
    fala = str(r.get('fala') or ''); traz = lambda x: casa.sem_acento(x).lower() in casa.sem_acento(fala).lower(); falou = r.get('escolha') == 'falar'; tem, sem = (str(g.get(k) or '') for k in ('tem', 'sem'))
    return {'escolha': r.get('escolha') or '', 'buscou': 'não' if falou else 'sim', 'marcou': (r.get('forma') or 'conversa') if falou else '', 'forma': 'linhas' if len(re.findall(r'(?m)^\s*(?:[-•–]|\d+[.)])\s', fala)) >= 2 else 'corrida',
            'tem': tem if tem and traz(tem) else '', 'sem': sem if sem and not traz(sem) else '', 'fala': fala}


# ── A CONSEQUÊNCIA DO QUE ELA DISSE ──────────────────────────────────────────────────────────────────

def conclui(materia, contas, q, f):
    """O QUE O PROGRAMA TIRA SOZINHO do que ela escreveu, como na conversa, e nada que a conversa não faça → a resposta inteira. contas = os campos que são o resultado de uma conta"""
    if materia == 'situacao':
        if 'mais_proxima' in f:      # o número é consequência: a mais próxima, se bate, e se ela não ficou em dúvida (ouvir.DUVIDA); senão, nenhuma
            c = ((f.get('_forca') or {}).get('mais_proxima') or [None])[0]; f['numero'] = f['mais_proxima'] if f.get('bate') == 'sim' and (not c or c[0] >= ouvir.DUVIDA) else '0'
        f = o_que_fazer.conclui(f)
    if q.get('fichas') and f.get('o_que_fazer'): _com_a_ficha(q, f)
    if materia == 'lingua-certa' and 'lingua_da_fala' in f:      # a língua da fala, se ela tem sinal; senão, a do site
        site = re.search(r'Site em: (\w+)', q['frase']); f['lingua'] = f['lingua_da_fala'] if f.get('lingua_da_fala') in ('português', 'espanhol') else (site.group(1) if site else 'português')
    r = calculadora.faz(f.get('conta') or f.get('contagem'), q['frase']) if contas else None
    if r: f.update({k: r['valor'] for k in contas}, calculadora=calculadora.escreve(r))
    if materia == 'montar-frase' and 'serve' in f:      # sem situação que serve, sem fala, ou com uma promessa: sobe; pede algo: é pergunta
        promete = str(f.get('promete') or 'nada').strip().lower() not in ('', 'nada'); fala = str(f.get('fala') or '')
        f['tipo'] = 'subir' if f.get('serve') == 'não' or not fala.strip() or promete else 'pergunta' if supergerar._PEDE.search(fala) else 'resposta'
    return f


def _com_a_ficha(q, f):
    """a ficha que ela escolheu já diz o que fazer? Vale o dela, como na conversa; o que ela tinha dito fica em 'disse'"""
    i = int(f.get('numero') or 0); ficha = fichas.mapa()['chave'].get(intelecto.chave(q['fichas'][i - 1])) if i else None
    if not ficha or (ficha.get('resolve') or {}).get('passos'): return
    por, qual = o_que_resolve.decide(ficha, dito=f['o_que_fazer']); f['disse'] = f['o_que_fazer']
    f['o_que_fazer'] = qual if por == 'ferramenta' else o_que_fazer.CONVERSAR if por in ('conversa', None) else o_que_fazer.OUTRA
