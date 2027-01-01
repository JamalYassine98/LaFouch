"""UMA PERGUNTA, NA PÁGINA DO CADERNO: a fala, as opções que ela tinha, o que ela entendeu, disse e fez, e a correção. A mesma página serve à prova ao vivo
(aula_ao_vivo) e à que já está guardada (biblioteca).

    {de: quem escreveu, ou p: o que a aula pergunta · f: a fala, com as opções · e: o que ela entendeu · r: a resposta · fez · g: a correção · c: acertou?}

Na múltipla escolha ela não escreve a resposta: marca a opção com um círculo, e por isso a resposta vai pelo número da opção na página."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import re

TETO = 400                      # letras por texto: a nuvem recusa mais
OPCOES = 4                      # quantas opções cabem na página


def texto(v):
    if isinstance(v, (list, tuple)): v = ', '.join(str(x) for x in v)
    return re.sub(r'\s+', ' ', str('' if v is None else v)).strip()[:TETO]


def fala(frase):
    """→ (quem escreveu: 'dono', 'cliente', ou '': é a frase de um exercício; a fala): a linha "Fala:"; senão a última da CONVERSA; sem elas, a pergunta inteira"""
    t = str(frase or ''); L = [l.strip() for l in t.split('\n') if l.strip()]
    for l in reversed(L):
        if l.startswith('Fala:'): return 'cliente', texto(l[5:])
    conversa = t.split('CONVERSA:\n')[-1].split('\n\n')[0] if 'CONVERSA:\n' in t else t
    for l in reversed(conversa.split('\n')):
        m = re.match(r'\s*(dono|cliente): (.*)', l)
        if m: return m.group(1), texto(m.group(2))
    return '', texto(' · '.join(L))


def pedido(aula):
    """o que a aula pergunta, numa linha: a primeira do pedido dela"""
    return texto(str((aula or {}).get('pedido') or '').strip().split('\n')[0])


def _fez(R):
    """o que ela fez com o pedido, em palavras simples ('' = esta matéria não pede que ela faça nada)"""
    if 'o_que_fazer' not in R: return ''
    from fonte import ferramentas, o_que_fazer; n = str(R.get('o_que_fazer') or '').strip()
    return {o_que_fazer.CONVERSAR: 'Só respondeu', o_que_fazer.OUTRA: 'Pediu ajuda ao motor'}.get(n) or ferramentas.ensino(n).get('fez') or 'Usou "%s"' % n


def opcoes(q, aula=None, R=None):
    """AS OPÇÕES QUE ELA TINHA: as situações que estavam na mesa, ou a lista do formulário da aula → (o campo que ela preenche, [(o valor, o que se lê)]). Vão até
    OPCOES, na ordem delas: a certa, a que ela marcou, e as primeiras das outras. Já vêm escritas na pergunta, ou a resposta é livre: (None, [])"""
    certo, t, campos = q.get('gabarito') or {}, str(q.get('frase') or ''), ((aula or {}).get('formulario') or {}).get('properties') or {}
    if 'numero' in certo and 'SITUAÇÕES CANDIDATAS:\n' in t: campo, L = 'numero', re.findall(r'(?m)^\[(\d+)\] .*? — (.+)$', t.split('SITUAÇÕES CANDIDATAS:\n')[1]) + [('0', 'nenhuma destas')]
    else:
        campo = None if re.search(r'(?m)^\s*(?:\[\d+\]|\d+\)) ', t) else next((k for k, v in certo.items() if isinstance(v, str) and v in (campos.get(k) or {}).get('enum', ())), None)
        L = [(v, v) for v in campos[campo]['enum'] if v] if campo else []
    fica = list(dict.fromkeys([str(certo.get(campo)), *([str(R[campo])] if R and R.get(campo) else []), *(v for v, _ in L)]))[:OPCOES]
    curta = lambda s: s if len(s) <= 64 else s[:63].rsplit(' ', 1)[0] + '…'
    return campo, [(v, curta(texto(s))) for v, s in L if v in fica]


def _do_gabarito(certo, de):
    """os campos que o gabarito corrige, lidos em `de` (a resposta dela, ou o próprio gabarito). O "*" (basta dizer algo) não é um certo a mostrar; a lista vazia é resposta: nenhuma"""
    T = [texto(de.get(k)) for k, v in (certo or {}).items() if v != '*' and isinstance(de, dict)]
    return texto(' · '.join(t for t in T if t)) or ('nenhuma' if any(isinstance(v, list) for v in (certo or {}).values()) else '')


def da_pergunta(q, aula=None, R=None):
    """antes de ela responder"""
    de, t = fala(q.get('frase')); O = ''.join(' · %d) %s' % (i, s) for i, (_, s) in enumerate(opcoes(q, aula, R)[1], 1)); p = pedido(aula)
    return dict({'f': t[:TETO - len(O)] + O}, **({'de': de} if de else {'p': p} if p else {}))


def da_resposta(q, resposta, certo, aula=None):
    """depois de corrigida"""
    R, g, r = resposta if isinstance(resposta, dict) else {}, q.get('gabarito'), resposta; falou = 'fala' in R; campo, O = opcoes(q, aula, R); numero = {v: str(i) for i, (v, _) in enumerate(O, 1)}
    if campo and R and not falou: g, r = (dict(x, **{campo: numero.get(str(x.get(campo)), x.get(campo))}) for x in (g, R))
    corrige = texto(q.get('o_que_olhar')) if falou and q.get('o_que_olhar') else _do_gabarito(g, g); conta = R.get('calculadora') and '%s = %s' % (R.get('conta') or R.get('contagem'), R['calculadora'])
    return {**da_pergunta(q, aula, R), 'e': texto(R.get('interpretacao') or conta), 'r': texto(R.get('fala')) if falou else _do_gabarito(g, r), 'fez': _fez(R), 'g': corrige[:1].upper() + corrige[1:], 'c': bool(certo)}
