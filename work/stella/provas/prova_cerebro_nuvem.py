# PROVA · O CÉREBRO DA STELLA MORA NA NUVEM (dono 07/12 04:47–05:04; cerebro/guarda.py). Uma nuvem de mentira, dois corpos (o PC e a
# nuvem, cada um com a sua cópia): o que um aprende e lembra o outro sabe; sem internet nada se perde; a primeira vez o arquivo antigo
# sobe; o que o dono apagou não volta; a nuvem que recusa (403) fica escrita no registro e nada se perde; uma caixa de prova nunca
# fala com a nuvem de verdade.
import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
import os, sys, tempfile, importlib, itertools
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella', L + '/work/stella/cerebro', L + '/work/stella/central']
import guarda, conversa as memoria, guarda_nuvem, cadernos, ordens_do_dono, fichas, atendimento, licoes, fatos_da_loja, conversa
ok = 0; casos = []


def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' — ' + str(d) if d and not c else ''))


class NuvemFalsa:   # como a de verdade: cada página guarda a HORA em que mudou (o carimbo) e diz as horas sem o conteúdo
    HORA = itertools.count(1)
    def __init__(s): s.docs = {}; s.h = {}; s.fora = False; s.escritas = 0; s.lidas = 0
    def le(s, col, doc):
        if s.fora: raise OSError('sem internet')
        s.lidas += 1; return list(s.docs[(col, doc)]) if (col, doc) in s.docs else guarda.NAO_EXISTE
    def grava(s, col, doc, linhas, se=None):
        if s.fora: raise OSError('sem internet')
        if se and s.h.get((col, doc)) != se: raise guarda.OutroGravou('%s/%s' % (col, doc))   # como a de verdade: só aceita se a página ainda for a que foi lida
        s.docs[(col, doc)] = list(linhas); s.escritas += 1; s.h[(col, doc)] = 'hora-%d' % next(s.HORA); return s.h[(col, doc)]
    def horas(s, col, docs):
        if s.fora: raise OSError('sem internet')
        return [s.h.get((col, d)) for d in docs]


N = NuvemFalsa(); guarda.NUVEM = N
PC, NV = tempfile.mkdtemp(), tempfile.mkdtemp()
def _grava(nome, linhas): guarda.grava('stellaAprendizado', nome[:-6], cadernos.pasta(nome), linhas)   # o caderno inteiro de uma vez, como quem é o único a gravar um (a conversa, a escada): os cadernos do aprendizado só mudam pela vez (_muda)


def corpo(cx):   # o corpo que está trabalhando agora (cada um com a sua cópia, como o PC e a máquina da nuvem)
    cadernos.PASTA = os.path.join(cx, 'aprendizado'); memoria.PASTA = os.path.join(cx, 'memoria'); guarda._VISTO.clear(); guarda_nuvem.NA_NUVEM.clear()   # um corpo não vê a memória do outro


# 1 · o que o PC aprende, a nuvem sabe
corpo(PC); r = ordens_do_dono.cumpre('argus', 'Argus, aprende: a Stella é uma só')
corpo(NV); caso('a lição dada no PC vale na nuvem', 'a Stella é uma só' in (licoes.da_pergunta('argus', 'stella', quem='dono') or ''), licoes.da_pergunta('argus', 'stella', quem='dono'))
corpo(PC); memoria.lembra('argus', 'reuniao', '2026-12-07T05:00:00Z', 'oi Argus', 'Boa noite, senhor.')
corpo(NV); caso('a memória do PC está na nuvem (marcada de onde veio)', any('oi Argus' in x['texto'] for x in conversa.todas('argus')), conversa.todas('argus'))
# 2 · sem internet: nada se perde
N.fora = True; corpo(NV); memoria.lembra('argus', 'sala', '2026-12-07T05:01:00Z', 'sem internet', 'Anotado.')
caso('sem internet a Stella continua (lê a cópia)', any('sem internet' in x['texto'] for x in conversa.todas('argus')))
N.fora = False; corpo(NV); conversa.todas('argus')
corpo(PC); caso('quando a internet volta, o que ficou "por mandar" sobe e o PC sabe', any('sem internet' in x['texto'] for x in conversa.todas('argus')))
# 3 · a primeira vez: o arquivo antigo sobe
VE = tempfile.mkdtemp(); os.makedirs(os.path.join(VE, 'aprendizado'))
open(os.path.join(VE, 'aprendizado', 'casos.jsonl'), 'w').write('{"robo": "argus", "pedido": "caso antigo"}\n')
N2 = NuvemFalsa(); guarda.NUVEM = N2; corpo(VE); cadernos.le('casos.jsonl')
caso('a primeira vez, o que estava no disco do PC sobe para a nuvem', N2.docs.get(('stellaAprendizado', 'casos')) == [{'robo': 'argus', 'pedido': 'caso antigo'}], N2.docs)
# 4 · o que o dono apagou não volta
_grava('casos.jsonl', []); guarda._VISTO.clear()
caso('o que foi apagado não volta da cópia velha', cadernos.le('casos.jsonl') == [] and N2.docs[('stellaAprendizado', 'casos')] == [])
# 6 · a nuvem RECUSA (403): o erro fica no registro e nada se perde (dono 07/12 11:23: "o cérebro não pode falhar calado")
import io, json, urllib.error
class NuvemRecusa:
    def _nao(s): return urllib.error.HTTPError('https://firestore', 403, 'Forbidden', {}, io.BytesIO(json.dumps({'error': {'message': 'Missing or insufficient permissions.'}}).encode()))
    def le(s, col, doc): raise s._nao()
    def grava(s, col, doc, linhas): raise s._nao()
RE = tempfile.mkdtemp(); guarda.NUVEM = NuvemRecusa(); corpo(RE)
_grava('licoes.jsonl', [{'robo': 'argus', 'licao': 'segredo da lição'}])
arq = os.path.join(RE, 'aprendizado', 'licoes.jsonl'); reg = os.path.join(RE, 'sala', 'vigia.log')
txt = open(reg, encoding='utf-8').read() if os.path.exists(reg) else ''
caso('a recusa ao mandar fica no registro, com a coleção, o documento e o motivo da nuvem',
     'não mandou stellaAprendizado/licoes' in txt and 'HTTP 403' in txt and 'insufficient permissions' in txt, txt)
caso('o registro nunca leva o conteúdo', 'segredo' not in txt, txt)
caso('e a cópia fica "por mandar" (nada se perde)', os.path.exists(arq + '.por-mandar') and 'segredo' in open(arq, encoding='utf-8').read())
os.remove(arq + '.por-mandar'); guarda._VISTO.clear(); cadernos.le('licoes.jsonl')
txt = open(reg, encoding='utf-8').read()
caso('a recusa ao ler também fica no registro (e a Stella segue com a cópia)', 'não leu stellaAprendizado/licoes' in txt and 'HTTP 403' in txt, txt)
# 7 · O CADERNO NÃO TEM TETO (dono 10/12): enche uma página, segue na próxima; nada cai, e só a página que mudou é mandada
guarda_nuvem.PAGINA = 2000; N3 = NuvemFalsa(); guarda.NUVEM = N3; A, B = tempfile.mkdtemp(), tempfile.mkdtemp()
MUITAS = [{'robo': 'argus', 'licao': 'lição número %d, com acento e ção' % i} for i in range(5000)]
corpo(A); _grava('licoes.jsonl', MUITAS)
pags = sorted(d for (c, d) in N3.docs if d.startswith('licoes'))
caso('5.000 lições (mais que o teto antigo de 1.500) ficam todas na nuvem, em páginas', len(pags) > 3 and sum(len(N3.docs[('stellaAprendizado', d)]) for d in pags) == 5000, len(pags))
caso('nenhuma página passa do que um documento da nuvem aceita', all(guarda_nuvem.tamanho(N3.docs[('stellaAprendizado', d)]) < guarda_nuvem.PAGINA + 200 for d in pags))
corpo(B); caso('o outro corpo lê as 5.000, na mesma ordem', cadernos.le('licoes.jsonl') == MUITAS)
antes = N3.escritas; cadernos.soma('licoes.jsonl', {'robo': 'argus', 'licao': 'mais uma'})
caso('uma lição nova manda só a última página (não o caderno inteiro)', N3.escritas - antes == 1, N3.escritas - antes)
corpo(A); caso('e o primeiro corpo vê a lição nova no fim', cadernos.le('licoes.jsonl') == MUITAS + [{'robo': 'argus', 'licao': 'mais uma'}])
_grava('licoes.jsonl', MUITAS[:3]); corpo(B)
caso('o caderno que encolheu não traz de volta as páginas velhas', cadernos.le('licoes.jsonl') == MUITAS[:3])
_grava('licoes.jsonl', MUITAS[:3] + MUITAS[100:160]); corpo(A)
caso('e volta a crescer por cima delas sem misturar', cadernos.le('licoes.jsonl') == MUITAS[:3] + MUITAS[100:160])
N3.fora = True; _grava('licoes.jsonl', MUITAS); N3.fora = False; corpo(A); cadernos.le('licoes.jsonl'); corpo(B)
caso('sem internet, o caderno grande fica por mandar e sobe inteiro depois', cadernos.le('licoes.jsonl') == MUITAS)
guarda_nuvem.PAGINA = 400000
# 8 · A CÓPIA ESTRAGADA (10/12: no PC, licoes.jsonl virou só zeros numa queda e o Argus do PC não pensava mais): não é cópia — a nuvem refaz
N4 = NuvemFalsa(); guarda.NUVEM = N4; Z = tempfile.mkdtemp(); corpo(Z)
_grava('licoes.jsonl', [{'robo': 'argus', 'licao': 'a lição boa'}]); arqz = os.path.join(Z, 'aprendizado', 'licoes.jsonl')
open(arqz, 'wb').write(b'\x00' * 5005); guarda._VISTO.clear(); guarda_nuvem.NA_NUVEM.clear()   # o corpo religou
caso('a cópia de zeros não derruba a leitura: vale a nuvem', cadernos.le('licoes.jsonl') == [{'robo': 'argus', 'licao': 'a lição boa'}])
caso('e a cópia é refeita, inteira', 'a lição boa' in open(arqz, encoding='utf-8').read())
regz = open(os.path.join(Z, 'sala', 'vigia.log'), encoding='utf-8').read()
caso('fica escrito no registro que a cópia estava estragada', 'a cópia licoes.jsonl desta máquina estava estragada' in regz, regz)
open(arqz, 'wb').write(b'\x00' * 5005); guarda._VISTO.clear(); guarda_nuvem.NA_NUVEM.clear(); N4.fora = True
caso('estragada E sem internet: segue sem as lições, sem estourar', cadernos.le('licoes.jsonl') == [])
N4.fora = False
# 9 · O CARIMBO (dono 12/12, a colheita valendo — parte 1, o peso): caderno que não mudou não é baixado de novo; mudou uma página,
# só ela desce; o corpo que religa pergunta só as horas; e o sinal do caderno (versao) só muda quando o caderno muda
guarda_nuvem.PAGINA = 2000; guarda_nuvem.FRESCO = 0; N5 = NuvemFalsa(); guarda.NUVEM = N5; A, B = tempfile.mkdtemp(), tempfile.mkdtemp()
corpo(A); _grava('licoes.jsonl', MUITAS); corpo(B); cadernos.le('licoes.jsonl'); arqb = cadernos.pasta('licoes.jsonl')
v1 = guarda.versao('stellaAprendizado', 'licoes', arqb); antes = N5.lidas
caso('o outro corpo lê de novo sem baixar nenhuma página (só as horas)', cadernos.le('licoes.jsonl') == MUITAS and N5.lidas == antes, N5.lidas - antes)
caso('e o sinal do caderno não muda', guarda.versao('stellaAprendizado', 'licoes', arqb) == v1)
corpo(A); cadernos.soma('licoes.jsonl', {'robo': 'argus', 'licao': 'mais uma'}); corpo(B); antes = N5.lidas
caso('mudou a última página: só ela desce', cadernos.le('licoes.jsonl') == MUITAS + [{'robo': 'argus', 'licao': 'mais uma'}] and N5.lidas - antes == 1, N5.lidas - antes)
caso('e o sinal do caderno muda', guarda.versao('stellaAprendizado', 'licoes', arqb) != v1)
corpo(A); X = cadernos.le('licoes.jsonl'); n = len(guarda_nuvem.reparte(X)[0]); i = 0
while len(guarda_nuvem.reparte(X)[0]) == n: X = X + [{'robo': 'argus', 'licao': 'enchendo %d' % i}]; i += 1
_grava('licoes.jsonl', X); corpo(B)
caso('a página nova no fim (a de antes, cheia, não mudou) também desce', cadernos.le('licoes.jsonl') == X)
guarda_nuvem.NA_NUVEM.clear(); guarda._VISTO.clear(); antes = N5.lidas
caso('o corpo que religa não baixa o caderno inteiro: pergunta as horas e usa a cópia', cadernos.le('licoes.jsonl') == X and N5.lidas == antes, N5.lidas - antes)
open(arqb, 'a', encoding='utf-8').write('{"robo": "argus", "licao": "mexida na cópia"}\n'); guarda_nuvem.NA_NUVEM.clear(); guarda._VISTO.clear()
caso('cópia mexida por fora: a hora da página não vale, a página desce da nuvem', cadernos.le('licoes.jsonl') == X)
guarda_nuvem.PAGINA = 400000; guarda_nuvem.FRESCO = 3
# 4b · DOIS GRAVANDO A MESMA MEMÓRIA, PELA VEZ (dono 18/12: "é só uma não brigar com a outra"; guarda.muda): quem muda diz a MUDANÇA; se outro
# gravou no meio, lê de novo e refaz em cima do que está lá — nada some
guarda_nuvem.FRESCO = 0; N6 = NuvemFalsa(); guarda.NUVEM = N6; A, B = tempfile.mkdtemp(), tempfile.mkdtemp()
corpo(A); _grava('estudo.jsonl', [{'id': i, 'estado': 'fila'} for i in range(6)])
corpo(B); velha = cadernos.le('estudo.jsonl')                                  # o corpo B leu a fila e segura (o Estuda no meio de um item)
corpo(A); cadernos.muda('estudo.jsonl', lambda F: [x for x in F if x['id'] not in (1, 2)])   # enquanto isso A tira dois itens (a limpeza)
corpo(B); cadernos.muda('estudo.jsonl', lambda F: [dict(x, estado='feito') if x['id'] == 4 else x for x in F])   # B devolve SÓ o item que estudou
corpo(A); F6 = cadernos.le('estudo.jsonl')
caso('4b a limpeza de A fica e o item que B estudou também (antes: B gravava a fila velha inteira por cima)', [x['id'] for x in F6] == [0, 3, 4, 5] and F6[2]['estado'] == 'feito' and len(velha) == 6, F6)
corpo(B); _ja = cadernos.le('estudo.jsonl'); _h = N6.h[('stellaAprendizado', 'estudo')]; _vez = []
def _no_meio(F):   # outro corpo grava ENTRE a leitura e a gravação de B, uma vez: B tem de refazer em cima do novo
    if not _vez: _vez.append(1); N6.grava('stellaAprendizado', 'estudo', [x for x in N6.docs[('stellaAprendizado', 'estudo')] if x['id'] != 0])
    return F + [{'id': 9, 'estado': 'fila'}]
F7 = cadernos.muda('estudo.jsonl', _no_meio)
caso('4b outro gravou no meio da vez: a mudança é refeita em cima do que ele gravou (o item 0 saiu E o 9 entrou)', [x['id'] for x in F7] == [3, 4, 5, 9] and N6.docs[('stellaAprendizado', 'estudo')] == F7, F7)
caso('4b mudança que não muda nada (None) não grava', cadernos.muda('estudo.jsonl', lambda F: None) == F7 and N6.h[('stellaAprendizado', 'estudo')] != _h)
N6.fora = True; F8 = cadernos.muda('estudo.jsonl', lambda F: F + [{'id': 10, 'estado': 'fila'}])
caso('4b sem a nuvem a mudança fica na cópia, por mandar (como sempre)', F8[-1]['id'] == 10 and os.path.exists(cadernos.pasta('estudo.jsonl') + '.por-mandar'))
# 4c · A MEMÓRIA NÃO PERDE O QUE ENTROU (26/12: quatro fichas da Elia sumiram quando a ponte religou): a ficha mudada NO LUGAR chega à nuvem, e quem mexe numa ficha não desfaz o que a escola pôs no meio
class NuvemComOutro(NuvemFalsa):   # outro corpo grava logo depois de este ler as horas (deste caderno), uma vez
    outro = quando = None
    def horas(s, col, docs):
        h = super().horas(col, docs)
        if s.outro and (not s.quando or s.quando in docs): f, s.outro = s.outro, None; f()
        return h


N7 = NuvemComOutro(); guarda.NUVEM = N7; corpo(A := tempfile.mkdtemp()); da = ('stellaAprendizado', 'assuntos')
_grava('assuntos.jsonl', [{'assunto': 'entrega', 'oficio': 'todos', 'nomes': ['frete']}, {'assunto': 'troca', 'oficio': 'todos', 'nomes': []}])
_F = fichas.todas(); _F[0]['nomes'] = ['envio', 'frete']; _grava('assuntos.jsonl', _F)
caso('4c a ficha mudada no lugar chega à nuvem', json.dumps(N7.docs[da][0]['nomes']) == '["envio", "frete"]' and N7.escritas == 2, (N7.docs[da], N7.escritas))
def _a_escola(): N7.grava(*da, json.loads(json.dumps(N7.docs[da])) + [{'assunto': 'natal (elia)', 'oficio': 'elia', 'nomes': ['feliz natal, elia']}])
N7.outro = _a_escola; fichas.completa('troca', endereco=('a loja', 'trocas'))
caso('4c a escola pôs uma ficha enquanto a ponte dava estante a outra: ficam as duas mudanças', [(f['assunto'], f.get('grupo')) for f in N7.docs[da]] == [('entrega', None), ('troca', 'trocas'), ('natal (elia)', None)], N7.docs[da])
def _o_dono(): N7.grava(*da, [dict(f, nomes=['trocar']) if f['assunto'] == 'troca' else f for f in json.loads(json.dumps(N7.docs[da]))])
N7.outro = _o_dono; _R = atendimento.colhe([{'area': 'elia', 'lingua': 'pt', 'para': 'dono', 'situacao': 'pascoa', 'em_palavras': 'deseja feliz páscoa', 'colhido': {'jeitos': ['feliz páscoa, elia'], 'respostas': ['Feliz Páscoa, senhor.']}}])
caso('4c e a colheita não desfaz o que ele ensinou no meio', _R['fichas'] == _R['licoes'] == 1 and N7.docs[da][1]['nomes'] == ['trocar'] and N7.docs[da][1].get('grupo') == 'trocas' and len(N7.docs[da]) == 4 and [f['assunto'] for f in fichas.todas()] == [f['assunto'] for f in N7.docs[da]], N7.docs[da])
_F4 = []   # e o mesmo com todos os que gravam um caderno (26/12: ninguém mais o grava inteiro por cima): o que ele ensina, o fato, a regra, a resposta pronta, a conta dos usos, o esquecer
for _i, (_cad, _faz) in enumerate((('assuntos', lambda: fichas.ensina('quero trocar', 'troca', de='dono')), ('assuntos', lambda: fatos_da_loja.guarda('prazo', '3 dias')), ('licoes', lambda: licoes.ensina('argus', 'a regra nova', de='dono')),
        ('licoes', lambda: licoes.ensina_resposta('argus', 'tudo certo', 'Tudo certo, senhor.', de='dono')), ('licoes', lambda: (licoes.usou([{'robo': 'argus', 'texto': 'a regra nova', 'estado': 'aprovada'}]), licoes.guarda_usos())), ('licoes', lambda: ordens_do_dono.cumpre('argus', 'Argus, esquece: a regra nova')))):
    _d = ('stellaAprendizado', _cad); _l = {'assunto': 'no meio %d' % _i, 'oficio': 'elia', 'nomes': []} if _cad == 'assuntos' else {'robo': 'elia', 'texto': 'no meio %d' % _i, 'de': 'dono', 'estado': 'aprovada'}
    N7.quando = _cad; N7.outro = lambda: N7.grava(*_d, json.loads(json.dumps(N7.docs[_d])) + [_l]); _faz(); _F4.append(N7.outro is None and _l in N7.docs[_d])
N7.quando = None; caso('4c e com todos os que gravam: a linha que outro pôs no meio continua lá', all(_F4) and N7.docs[da][1]['nomes'] == ['quero trocar', 'trocar'] and any((f.get('fatos') or {}).get('prazo', {}).get('valor') == '3 dias' for f in N7.docs[da]) and not any(x.get('texto') == 'a regra nova' for x in N7.docs[('stellaAprendizado', 'licoes')]), (_F4, N7.docs))
cadernos.muda('assuntos.jsonl', lambda F: [f for f in F if not f['assunto'].startswith(('no meio', 'tudo'))]); cadernos.muda('licoes.jsonl', lambda X: [x for x in X if x.get('de') == 'colheita'])
_T = atendimento.tira_colhida([N7.docs[da][3]['assunto']]); caso('4c a ficha colhida que sai leva as respostas dela', _T['fichas'] == (5, 4) and _T['licoes'] == (1, 0) and len(N7.docs[da]) == 4, _T)
guarda_nuvem.FRESCO = 3
# 5 · prova nunca escreve na nuvem de verdade
guarda.NUVEM = None
caso('uma caixa de prova (fora do cérebro de verdade) não fala com a nuvem', isinstance(guarda._nuvem(os.path.join(PC, 'x.jsonl')), guarda.SoCopia))
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
