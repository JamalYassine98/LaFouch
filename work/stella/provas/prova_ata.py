# PROVA · A ATA DA REUNIÃO (ponto 3 da Stella, aprovado 07/12; cerebro/ata.py): a Stella escreve o decidido, o pendente e o feito só com o
# que está na conversa (item inventado sai), guarda no cérebro dela (stellaMemoria/atas — aqui numa nuvem de mentira) com a mais nova
# primeiro, e o vigia escreve a ata quando a mesa FECHA.
import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
import os, sys, tempfile, time
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella', L + '/work/stella/cerebro', L + '/work/stella/central']
import ata, guarda
ok = 0; casos = []


def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' — ' + str(d) if d and not c else ''))


class NuvemFalsa:
    def __init__(s): s.docs = {}
    def le(s, col, doc): return list(s.docs[(col, doc)]) if (col, doc) in s.docs else guarda.NAO_EXISTE
    def grava(s, col, doc, linhas): s.docs[(col, doc)] = list(linhas); return True


M = [{'de': 'dono', 'texto': 'Esboço, tenho uma proposta: conversa de grupo como no WhatsApp', 'em': '2026-12-07T04:14:00Z'},
     {'de': 'claude', 'sessao': 'TRACO', 'texto': 'Concordo, senhor. Faço a regra e o esboço do arrastar para responder.', 'em': '2026-12-07T04:15:00Z'},
     {'de': 'dono', 'texto': 'Aprovado, chame a app também para trabalharem nisso', 'em': '2026-12-07T04:16:00Z'},
     {'de': 'claude', 'sessao': 'OBRA', 'texto': 'OBRA renascida, na mesa.', 'em': '2026-12-07T04:20:00Z'}]
def pensa(p): return {'titulo': 'Conversa de grupo', 'decidido': [{'t': 'conversa de grupo como no WhatsApp aprovada', 'hora': '04:16'},
                                                                    {'t': 'publicar o oficial amanhã cedo', 'hora': '04:17'}],
                      'pendente': [{'quem': 'OBRA', 't': 'implementar o arrastar para responder'}], 'feito': [{'quem': 'TRACO', 't': 'a regra e o esboço'}]}
a = ata.escreve('099747', M, pensa)
caso('a ata tem o decidido que está na conversa, com a hora', any('conversa de grupo' in d['t'] and d['hora'] == '04:16' for d in a['decidido']), a['decidido'])
caso('o decidido INVENTADO (não está na conversa) sai da ata', not any('oficial' in d['t'] for d in a['decidido']), a['decidido'])
caso('o pendente e o feito ficam, com quem', a['pendente'] == [{'quem': 'OBRA', 't': 'implementar o arrastar para responder'}] and a['feito'][0]['quem'] == 'TRACO', a)
caso('título, duração e a conversa inteira vão junto', a['titulo'] == 'Conversa de grupo' and a['min'] == 6 and len(a['msgs']) == 4, a)
b = ata.escreve('099747', M, lambda p: {'titulo': 'Lançamento do site novo', 'decidido': [], 'pendente': [], 'feito': []})
caso('título inventado vira "Reunião"', b['titulo'] == 'Reunião', b['titulo'])
caso('sem cérebro (a escada caiu) a ata sai mesmo assim, sem inventar nada', ata.escreve('1', M, lambda p: (_ for _ in ()).throw(OSError('fora')))['decidido'] == [])
N = NuvemFalsa(); guarda.NUVEM = N; CX = tempfile.mkdtemp()
ata.guarda_ata(dict(a, cod='111111'), CX); ata.guarda_ata(dict(a, cod='222222'), CX); ata.guarda_ata(dict(a, cod='111111', titulo='de novo'), CX)
A = N.docs.get(('stellaMemoria', 'atas')) or []
caso('guarda no cérebro da Stella: a mais nova primeiro, a mesma mesa substitui', [x['cod'] for x in A] == ['111111', '222222'] and A[0]['titulo'] == 'de novo', [x.get('cod') for x in A])
src = open(os.path.join(L, 'work/stella/central/vigia.py'), encoding='utf-8').read()
caso('o vigia escreve a ata quando a mesa FECHA (não quando só troca de corpo)', "fechou = True; break" in src and 'ata.escreve(' in src and 'if fechou:' in src)
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
