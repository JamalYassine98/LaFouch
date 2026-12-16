import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path[:0] = [casa.memoria(), casa.cerebro()]   # a memória mora em memoria/ (12/12, a casa arrumada); o cérebro ao lado
# A ATA DA REUNIÃO (ponto 3 da Stella, aprovado pelo dono 07/12; desenho work/esbocos/reuniao-atas): quando a mesa fecha, a Stella escreve
# o que foi DECIDIDO (com a hora), o que ficou PENDENTE (de quem) e o que cada um FEZ — e guarda no cérebro dela, na nuvem
# (stellaMemoria/atas, pela guarda), onde o app lê "Reuniões anteriores". Ela pensa a ata (trabalho de dentro: a escada diz o motor) e a conferência é a mesma do
# ponto 2: cada item tem de estar na conversa da mesa (palavras dela) — item sem fonte sai da ata. Nada inventado chega ao dono.
# Prova: work/stella/provas/prova_ata.py
import json, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_ATAS = 60          # as últimas 60 reuniões (a mais nova primeiro)
MAX_MSGS = 300         # a conversa inteira que vai junto (o "Ver a conversa inteira ⌄")


def _quem(m): return 'Senhor' if m.get('de') == 'dono' else ('Argus' if (m.get('sessao') or '').upper() == 'ARGUS' else (m.get('sessao') or 'Claude'))


def _pensa_padrao(p):
    sys.path.insert(0, casa.cerebro()); import escada
    ok = lambda j: isinstance(j.get('titulo'), str) and all(isinstance(j.get(k, []), list) for k in ('decidido', 'pendente', 'feito'))
    return escada.pensa(p, (), aceita=ok, uso='dentro', prazo=40)['resposta']


def _confere(itens, conversa, chave='t'):
    """só fica o item cujas palavras estão na conversa (a regra do ponto 2, cerebro/fonte/confere.py: sem fonte, não entra)"""
    from fonte import confere; fica = []
    for x in itens or []:
        if not isinstance(x, dict) or not str(x.get(chave) or '').strip(): continue
        if confere.palavras(x[chave]) and confere.tem_fonte(x[chave], conversa): fica.append({k: str(v)[:300] for k, v in x.items() if k in ('t', 'quem', 'hora')})
    return fica


def escreve(codigo, mensagens, pensa=None):
    """a ata de uma mesa a partir da conversa dela. Volta {cod, em, min, titulo, decidido, pendente, feito, msgs}."""
    M = sorted([m for m in mensagens if m.get('texto') and not m.get('pensando')], key=lambda m: m.get('em', ''))
    if not M: return None
    conversa = '\n'.join('%s %s: %s' % (m.get('em', '')[11:16], _quem(m), (m.get('texto') or '')[:400]) for m in M[-200:])
    p = ('Você é a STELLA, a secretária da mesa de reunião do dono da loja LaFouch. Escreva a ATA desta reunião, só com o que está na '
         'conversa abaixo — nada inventado. Responda SÓ com JSON: {"titulo": "<até 6 palavras: o assunto principal>", '
         '"decidido": [{"t": "<o que o dono aprovou ou decidiu, curto>", "hora": "HH:MM"}], '
         '"pendente": [{"quem": "<OBRA|COFRE|VITRINE|OFICINA|TRACO|Argus|Senhor>", "t": "<o que ficou para fazer>"}], '
         '"feito": [{"quem": "<quem>", "t": "<o que essa pessoa fez na reunião>"}]}. Use as palavras da conversa.\n\nA CONVERSA:\n' + conversa)
    try: j = (pensa or _pensa_padrao)(p) or {}
    except Exception: j = {}
    t0, t1 = M[0].get('em', ''), M[-1].get('em', '')
    try:
        import datetime as D; f = lambda s: D.datetime.fromisoformat(s.replace('Z', '+00:00')); minutos = max(1, round((f(t1) - f(t0)).total_seconds() / 60))
    except Exception: minutos = None
    titulo = str(j.get('titulo') or '').strip()[:60]
    if not _confere([{'t': titulo}], conversa): titulo = 'Reunião'   # o título também tem de sair da conversa
    return {'cod': str(codigo), 'em': t0, 'min': minutos, 'titulo': titulo,
            'decidido': _confere(j.get('decidido'), conversa), 'pendente': _confere(j.get('pendente'), conversa), 'feito': _confere(j.get('feito'), conversa),
            'msgs': [{'de': m.get('de'), 'sessao': m.get('sessao'), 'texto': (m.get('texto') or '')[:500], 'em': m.get('em')} for m in M[-MAX_MSGS:]]}


def _arq(CX=None):
    return os.path.join(CX or os.environ.get('STELLA_TRABALHO') or casa.pc_central(), 'memoria', 'atas.jsonl')


def guarda_ata(ata, CX=None):
    """a ata vai para o cérebro da Stella (a nuvem; a cópia na máquina): a mais nova primeiro; a mesma mesa substitui a anterior"""
    if not ata: return
    sys.path.insert(0, casa.memoria()); import guarda
    L = [a for a in guarda.le('stellaMemoria', 'atas', _arq(CX)) if a.get('cod') != ata['cod']]
    guarda.grava('stellaMemoria', 'atas', _arq(CX), ([ata] + L)[:MAX_ATAS])
