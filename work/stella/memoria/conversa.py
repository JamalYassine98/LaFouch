"""▤ O HISTÓRICO: o que foi dito, palavra por palavra. Um caderno para cada robô, e uma linha para cada fala: {em, robo, lugar, de, texto}; a do dono leva o fuso dele, e a do robô leva O CASO: o
que foi feito naquele pedido ({id, tela, acao, resultado, degrau, veredito, porque, estudar, juntou}).

    LEMBRA   o que foi dito → ◇ este momento já está lá? troca as falas, e o que foi feito fica → no caderno de quem respondeu (guarda.py: na nuvem, e a cópia nesta máquina)
    JULGOU   o dono elogiou ou reclamou → o veredito vai à linha daquela resposta

O que o dono disse a um robô num lugar, ele sabe em todos. Quem procura o que foi dito é a bibliotecária. São as páginas "GUARDA O QUE FOI DITO" e "O QUE O HISTÓRICO RESPONDE" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, time
import guarda, valores

PASTA = None                     # None = a deste PC; a caixa de quem atende, ou a de mentira de uma prova (cadernos.na_caixa)


def arquivo(robo):
    p = PASTA or casa.pc_central('memoria'); os.makedirs(p, exist_ok=True); return os.path.join(p, robo + '.jsonl')


# ── guardar ───────────────────────────────────────────────────────────────────────────────────

def lembra(robo, lugar, em, texto, fala, caso=None):
    """a fala do dono (texto) e a do robô (fala) naquele momento (em). Lembrar de novo o MESMO momento troca as duas linhas, e o caso que já estava fica: quem atende lembra quando o caso fica
    pronto e, no fim, com tudo o que ele disse. texto None = o robô falou sem o dono ter perguntado"""
    este = lambda x: x.get('em') == em and x.get('lugar') == lugar
    dono = {'em': em, 'robo': robo, 'lugar': lugar, 'de': 'dono', 'texto': texto, **({'fuso': casa.fuso()} if casa.fuso() else {})}      # o fuso: onde ele estava quando falou
    def poe(L):
        antes = next((x.get('caso') for x in L if este(x) and x.get('de') == robo and x.get('caso')), None); i = next((i for i, x in enumerate(L) if este(x)), len(L))
        ele = {'em': em, 'robo': robo, 'lugar': lugar, 'de': robo, 'texto': fala or '', **({'caso': {**(antes or {}), **(caso or {})}} if caso or antes else {})}
        return L[:i] + ([dono] if texto is not None else []) + ([ele] if fala or ele.get('caso') else []) + [x for x in L[i:] if not este(x)]      # no lugar em que estava; a nova, no fim
    _muda(robo, poe)


def _muda(robo, mudanca): return guarda.muda('stellaMemoria', robo, arquivo(robo), mudanca)      # pela vez: o que outra máquina gravou no meio fica


def julgou(robo, id_, veredito, porque):
    """o veredito do dono vai ao caso dele (pelo id), dentro da fala do robô → ◇ achou?"""
    return no_caso(robo, lambda x: x['caso'].get('id') == id_, veredito=veredito, porque=porque)


def no_caso(robo, este, **mais):
    """o que se ficou sabendo depois vai ao caso que já está guardado → ◇ achou? este(a fala do robô) = é dela o caso?"""
    achou = []
    def poe(L):
        achou[:] = [x for x in L if x.get('de') == robo and x.get('caso') and este(x)][:1]
        for x in achou: x['caso'] = dict(x['caso'], **mais)
        return L if achou else None
    _muda(robo, poe); return bool(achou)


def recomeca(robo):
    """O HISTÓRICO RECOMEÇA: o caderno inteiro é copiado ao lado (backup-<robô>-<a hora>.jsonl, só nesta máquina) e fica vazio. Nada se apaga → (quantas linhas tinha, a cópia)"""
    c = os.path.join(os.path.dirname(arquivo(robo)), 'backup-%s-%s.jsonl' % (robo, time.strftime('%Y-%m-%d-%H%M%S'))); n = [0]
    def esvazia(L):      # a cópia é do que sai, e não do que se leu antes
        n[0] = len(L); open(c, 'wb').writelines(map(valores.linha, L)); return [] if L else None
    _muda(robo, esvazia); return n[0], c


# ── ler ───────────────────────────────────────────────────────────────────────────────────────

def todas(robo):
    """TODAS AS CONVERSAS dele, na ordem em que foram ditas: a que esperou a internet entra no fim do caderno, e volta à hora dela"""
    return sorted(guarda.le('stellaMemoria', robo, arquivo(robo)), key=lambda x: str(x.get('em')))


def dita(robo, ate, de):
    """A FALA COMO FOI DITA, achada pela hora: a mais nova de <de> ('dono' ou o robô) no caderno deste robô, até aquela hora → a linha, ou None. É a fala que o dono marca no app para responder,
    e a que a linha de uma ficha aponta"""
    return max((x for x in todas(robo) if x.get('de') == de and (x.get('texto') or '').strip() and str(x.get('em'))[:23] <= str(ate)[:23]), key=lambda x: str(x['em']), default=None)


def casos(robo):
    """OS CASOS dele, na ordem: o que foi feito em cada pedido, com o pedido (a fala do dono no mesmo momento) e a resposta (o que ele disse)"""
    L = todas(robo); out = []
    for i, x in enumerate(L):
        if x.get('de') != robo or not isinstance(x.get('caso'), dict): continue
        dono = next((y for y in reversed(L[:i]) if y.get('em') == x.get('em') and y.get('de') == 'dono'), {})
        out.append(dict(x['caso'], robo=robo, em=x.get('em'), lugar=x.get('lugar'), pedido=dono.get('texto', ''), resposta=x.get('texto', '')))
    return out


def fuso():
    """O ÚLTIMO FUSO DO DONO: o da fala mais nova dele que o diz, entre os robôs que conversam. Esta máquina passa a falar nele (casa.fuso): o que o corpo mostra antes da primeira conversa já sai na
    hora do dono"""
    em, z = '', ''
    for robo in casa.CONVERSAM:
        try: L = todas(robo)
        except Exception: continue
        x = next((x for x in reversed(L) if x.get('de') == 'dono' and x.get('fuso')), {})
        if x.get('em', '') > em: em, z = x['em'], x['fuso']
    return casa.fuso(z)
