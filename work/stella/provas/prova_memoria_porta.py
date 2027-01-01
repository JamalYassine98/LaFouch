# PROVA · A MEMÓRIA COM UMA PORTA SÓ (dono 08/12, cerebro-final parte 4): uma lição que vale, gravada na casa da Stella (a nuvem — aqui
# uma de mentira), aparece na MESMA busca que os olhos usam (indice.busca) e que a ferramenta "memoria" dos robôs usa; a pendente não.
import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
import os, sys, tempfile, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path[:0] = [os.path.join(R, 'memoria'), os.path.join(R, 'cerebro')]
import guarda, indice, cadernos
from fonte import ferramentas
ok_ = tot = 0
def ok(n, c, d=''):
    global ok_, tot
    tot += 1; ok_ += bool(c); print(('ok   ' if c else 'FALHA'), n, ('· %s' % d) if d and not c else '')
class NuvemMentira:
    def __init__(s): s.d = {}
    def le(s, col, doc): return s.d.get((col, doc), guarda.NAO_EXISTE)
    def grava(s, col, doc, linhas): s.d[(col, doc)] = list(linhas); return True
guarda.NUVEM = NuvemMentira(); cadernos.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado'); guarda._VISTO.clear()
T = tempfile.mkdtemp(); indice.ONDE = T; indice.ARQ = os.path.join(T, 'indice.json'); indice.CASA_MD = os.path.join(T, 'casa-licoes.md'); indice._I = None
guarda.NUVEM.grava('stellaAprendizado', 'licoes', [
    {'robo': 'titan', 'toca': ['conferencia'], 'texto': 'O câmbio do dia vem da Lamoneda às 9h; antes disso vale o de ontem (zorbatex).', 'de': 'dono', 'estado': 'aprovada', 'fonte': 'dono 08/12'},
    {'robo': 'semp', 'texto': 'Ideia ainda pendente sobre o kwyjibo do Natal.', 'de': 'stella', 'estado': 'pendente'}])
indice._CASA[0] = 0
A = indice.busca('zorbatex câmbio Lamoneda', n=4)
ok('a lição que VALE, gravada na casa (nuvem), aparece na busca dos olhos', any('zorbatex' in x['texto'] for x in A), [x['arq'] for x in A])
ok('ela vem marcada como da casa da Stella, com o robô e a área que toca', any(x['arq'].startswith('casa da Stella') and '[titan · toca conferencia]' in x['texto'] for x in A))
ok('a lição PENDENTE não entra (só o que vale)', not any('kwyjibo' in x['texto'] for x in indice.busca('kwyjibo Natal', n=6)))
ok('a ferramenta "memoria" dos robôs acha a mesma lição (uma porta só)', 'zorbatex' in ferramentas.consulta({'onde': 'memoria', 'busca': 'zorbatex câmbio'}, 'titan'))
ok('os resumos do dia (a memória em camadas) também estão na porta', 'work/stella/memoria/camadas/*.md' in indice.FONTES)
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
