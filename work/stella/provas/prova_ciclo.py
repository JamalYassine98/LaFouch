# PROVA · O CICLO DO CÉREBRO (08/12): a lista nasce dos casos, o Titan confere e pergunta a sobra, o estudo só com a sobra liberada e nunca com o
# dono ou a placa ocupados; o período não deixa repetir. Sem rede: tudo de mentira.
import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
import os, sys, time, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella/cerebro', L + '/work/stella/memoria']; import cotas, estudo, guarda, aprende, ciclo
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
class NuvemMentira:
    def __init__(s): s.d = {}
    def le(s, col, doc): return s.d.get((col, doc), guarda.NAO_EXISTE)
    def grava(s, col, doc, linhas): s.d[(col, doc)] = list(linhas); return True
guarda.NUVEM = NuvemMentira(); estudo.PASTA = tempfile.mkdtemp(); aprende.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado')
# O MAPA VIVO: o passeio de verdade (um navegador, ~30 min) nunca roda na prova — a prova troca o programa e a versão do Teste
os.environ['STELLA_TRABALHO'] = tempfile.mkdtemp(); PASSEIOS = []; V_TESTE = ['900']
class _R:
    def __init__(s, rc, t): s.returncode, s.stdout, s.stderr = rc, t, t
def _passeio_de_mentira(rc=0):
    def roda():
        PASSEIOS.append(V_TESTE[0])
        if not rc: ciclo.caminhos.grava_vivo(V_TESTE[0], {'Ajustes': {'passos': [['aba', 4]], 'tocaveis': []}}, 'agora')
        return _R(rc, 'mapa vivo: 1 lugares' if not rc else 'o navegador não abriu')
    return roda
ciclo._versao_teste = lambda agora=None: V_TESTE[0]; ciclo._passeia = _passeio_de_mentira()
sys.path.insert(0, L + '/work/stella/memoria'); import camadas; camadas.PASTA = tempfile.mkdtemp()   # a camada do dia vai para uma pasta de mentira
C = cotas.CadernoMemoria(); cotas.usar(C); cotas.poe_plano('max', 12, 10)
_c = aprende.caso('argus', 'Quero lhe apresentar a minha mãe', None, 'Não possuo dados sobre sua mãe.'); aprende._conversa().julgou('argus', _c, 'ruim', 'Você não entendeu')   # o caso mora na conversa (14/12)
NOITE = time.mktime((2026, 12, 9, 2, 0, 0, 0, 0, -1)); DIA = time.mktime((2026, 12, 9, 15, 0, 0, 0, 0, -1))
FEZ = []; SIM = lambda: ('sim', None, 0)   # o dono liberou a sobra (sem o sim dele a sessão de estudo não roda: é do Claude)
fazer = lambda it: FEZ.append((it['area'], estudo.uso(it))) or {'estado': 'feito'}
# POR MOTIVO, NÃO POR TEMPO (dono 10/12 12:20): a lista nasce quando há caso novo; os livros, quando um livro muda
LV = tempfile.mkdtemp(); ciclo.LIVROS = LV
c1 = ciclo.conversa_guardada(aprende.PASTA)
caso('QUEM ATENDEU ANOTA: a conversa foi guardada → a lista do que ela não sabe nasce NA HORA (sem esperar período nenhum)', c1['novos'] >= 1 and len(estudo.le()) >= 1 and estudo.PASTA == aprende.PASTA, c1)
caso('a mesma conversa não entra duas vezes na fila', ciclo.conversa_guardada(aprende.PASTA)['novos'] == 0)
m0 = ciclo.motivos(NOITE)
caso('o corpo nasceu: o Titan deixa a conferência da semana (a semana "virou" para ele)', any(k.startswith('titan-confere-') for k in C.pend), list(C.pend))
caso('e o resumo de ONTEM é feito porque o dia virou', os.listdir(camadas.PASTA) == ['dia-2026-12-08.md'] or 'dia' in m0, (m0, os.listdir(camadas.PASTA)))
caso('nada mudou: a batida seguinte não faz nada', ciclo.motivos(NOITE + 3) == {})
open(os.path.join(LV, '11-gente.md'), 'w', encoding='utf-8').write('# CONVERSAR COM GENTE\n_Ofício: todos — livro._\n\n- Quem reclama quer ser ouvido antes de ser corrigido.  _(fonte: professor)_\n')
m2 = ciclo.motivos(NOITE + 6)
caso('um livro novo chegou: é lido NA HORA e a linha vira lição', (m2.get('livros') or {}).get('novas') == 1 and any(l.get('de') == 'livro' for l in aprende._le('licoes.jsonl')), m2)
caso('o livro não mudou: não lê de novo', 'livros' not in ciclo.motivos(NOITE + 9))
VIROU = []; q = (('dia', lambda a: time.strftime('%Y-%m-%d', time.localtime(a)), lambda a: VIROU.append(a) or {'ok': 1}),)
ciclo.motivos(NOITE, quais=q); ciclo.motivos(NOITE + 3600, quais=q); ciclo.motivos(NOITE + 86400, quais=q)
caso('o que é do DIA roda quando o dia vira — nem antes, nem a cada volta', len(VIROU) <= 2 and VIROU[-1] == NOITE + 86400, VIROU)
def _quebra(a): raise IOError('sem internet')
T0 = time.time(); qx = (('x', lambda a: 1, _quebra),); r_e = ciclo.motivos(T0, quais=qx); r_e2 = ciclo.motivos(T0 + 5, quais=qx); r_e2b = ciclo.motivos(T0 + 61, quais=qx); r_e2c = ciclo.motivos(T0 + 61 + 90, quais=qx)
r_e3 = ciclo.motivos(T0 + 61 + 121, quais=(('x', lambda a: 1, lambda a: {'ok': 1}),))
caso('a reação falhou (sem internet): avisa, não martela a cada batida, a espera DOBRA e depois se recupera', 'erro' in str(r_e.get('x')) and r_e2 == {} and 'erro' in str(r_e2b.get('x')) and r_e2c == {} and r_e3 == {'x': {'ok': 1}}, (r_e, r_e2, r_e2b, r_e2c, r_e3))
r = ciclo.passo(NOITE, fazer=fazer, resposta_sobra=SIM)
caso('com item na fila, a sobra liberada, o dono parado e a placa livre: ela estuda (sem forçar, sem período)', r['agiu'] and FEZ and FEZ[0][0] == 'argus', (r, FEZ))
FEZ.clear(); r = ciclo.passo(NOITE + 60, fazer=fazer, resposta_sobra=SIM)
caso('a fila acabou: a volta seguinte não estuda e diz por quê UMA vez', not FEZ and r['agiu'] and 'vazia' in r['estudo'], r)
r = ciclo.passo(NOITE + 120, fazer=fazer, resposta_sobra=SIM)
caso('o mesmo motivo de espera não vai ao registro de novo a cada minuto', not r['agiu'] and not FEZ, r)
F = estudo.le(); estudo.poe(F, 'argus', 'mais uma', 'medio'); estudo.poe(F, 'argus', 'e outra', 'medio'); estudo.grava(F)
r = ciclo.passo(NOITE + 180, fazer=fazer, resposta_sobra=SIM); r2 = ciclo.passo(NOITE + 240, fazer=fazer, resposta_sobra=SIM)
caso('chegou item novo: estuda na volta seguinte (não espera 30 min)', r['agiu'] and len(FEZ) >= 2, (r, FEZ))
estudo.grava([]); F = []; estudo.poe(F, 'argus', 'outra pergunta', 'medio'); estudo.grava(F); FEZ.clear()
r = ciclo.passo(DIA, fazer=fazer, forca=True)
caso('sem a sobra liberada (o sim do dono): não estuda, de dia', not FEZ and r['estudo'] == estudo.SEM_SIM, r)
r = ciclo.passo(NOITE, fazer=fazer, forca=True, resposta_sobra=SIM, dono_ocupado=lambda: True)
caso('o dono usando: espera (a placa e a voz dele primeiro)', not FEZ and 'ocupados' in r['estudo'], r)
r = ciclo.passo(NOITE, fazer=fazer, forca=True, resposta_sobra=SIM, placa_ocupada=lambda: True)
caso('a placa ocupada (a voz gerando): espera', not FEZ and 'ocupados' in r['estudo'], r)
estudo.grava([]); F = []; estudo.poe(F, 'argus', 'uma difícil', 'dificil'); estudo.grava(F); FEZ.clear()
r = ciclo.passo(NOITE, fazer=fazer, forca=True)
caso('de noite SEM o sim do dono: também não estuda (a sessão de estudo é do Claude; o Groq é da conversa)', not FEZ and r['estudo'] == estudo.SEM_SIM, (r, FEZ))
caso('o motivo de não estudar é o sim do dono', estudo.aberto(NOITE, pagos=0) == (False, estudo.SEM_SIM))
QUINTA = time.mktime((2026, 12, 10, 15, 0, 0, 0, 0, -1))   # o Max renova no sábado 12/12
C2 = cotas.CadernoMemoria(); cotas.usar(C2); cotas.poe_plano('max', 12, 10); cotas.gastou_claude(28.0, 'mes', QUINTA)
F = estudo.le(); estudo.poe(F, 'argus', 'uma para a sobra', 'medio'); estudo.grava(F); FEZ.clear()
r = ciclo.passo(QUINTA, fazer=fazer, forca=True, resposta_sobra=lambda: ('sim', None, 0))
caso('de dia, perto da renovação e o dono disse SIM à sobra: estuda', FEZ and r['sobra']['pode'] > 0, (r, FEZ))
caso('com o sim, o estudo abre só até o que o dono liberou', estudo.aberto(QUINTA, pagos=r['sobra']['pode'])[0], estudo.aberto(QUINTA, pagos=r['sobra']['pode']))
caso('a resposta da sobra: sem a página no caderno = não respondeu e nunca libera sozinho', cotas.resposta_sobra(QUINTA) == (None, None, 0))
C2.poe('sobra-' + cotas.periodo('claude_mes_usd', QUINTA), 'dono', 'sim'); C2.poe('sobra-' + cotas.periodo('claude_mes_usd', QUINTA), 'perguntou', QUINTA - 7200)
caso('a resposta da sobra: o sim do dono e as horas desde a pergunta, lidos do caderno', cotas.resposta_sobra(QUINTA) == ('sim', None, 2.0), cotas.resposta_sobra(QUINTA))
caso('as pendências do dono: contadas no caderno; sem conseguir ler = 1 (não libera sozinho)', cotas.pendencias_do_dono() == len(C2.pend) and (setattr(C2, 'fora', True) or cotas.pendencias_do_dono() == 1))
C2.fora = False
# O MAPA VIVO (dono 16/12 02:05: "o Argus neste caso não precisa pensar, só roda o programa")
def _fim(): ciclo._PASSEIO['linha'] and ciclo._PASSEIO['linha'].join(5)
_fim(); ciclo.caminhos.grava_vivo('899', {'Ajustes': {'passos': [['aba', 4]], 'tocaveis': []}}, 'antes')   # o mapa guardado é de uma versão anterior
qm = (('mapa vivo', ciclo._marca_mapa, ciclo._mapa_vivo),); PASSEIOS.clear(); ciclo._VISTO.pop('mapa vivo', None)
ciclo._passeia = _passeio_de_mentira(rc=1); T1 = time.time(); f1 = ciclo.motivos(T1, quais=qm); _fim()
caso('mapa de outra versão: o passeio RODA como programa (sem pedido em texto a ninguém)', 'começou' in str(f1.get('mapa vivo')) and PASSEIOS == ['900'] and not hasattr(ciclo, 'MAPA_PEDIDO'), (f1, PASSEIOS))
f2 = ciclo.motivos(T1 + 5, quais=qm); _fim()
caso('o passeio falhou: não martela a cada batida — espera antes de tentar de novo', f2 == {} and PASSEIOS == ['900'] and ciclo.caminhos.versao_viva() == '899', (f2, PASSEIOS, ciclo.caminhos.versao_viva()))
ciclo._passeia = _passeio_de_mentira(); f3 = ciclo.motivos(time.time() + 61, quais=qm); _fim()
caso('passada a espera, tenta de novo; deu certo: o mapa é o da versão do Teste', 'começou' in str(f3.get('mapa vivo')) and PASSEIOS == ['900', '900'] and ciclo.caminhos.versao_viva() == '900', (f3, PASSEIOS, ciclo.caminhos.versao_viva()))
f4 = ciclo.motivos(time.time() + 120, quais=qm); _fim(); f5 = ciclo.motivos(time.time() + 180, quais=qm)
caso('o mapa já é o da versão: nada roda de novo', f4 == {} and f5 == {} and PASSEIOS == ['900', '900'], (f4, f5, PASSEIOS))
V_TESTE[0] = '901'; f6 = ciclo.motivos(time.time() + 240, quais=qm); _fim()
caso('saiu versão nova no Teste: passeia nela (por motivo, não por tempo)', 'começou' in str(f6.get('mapa vivo')) and PASSEIOS[-1] == '901' and ciclo.caminhos.versao_viva() == '901', (f6, PASSEIOS))
print('\n'.join(casos)); print('prova_ciclo: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
