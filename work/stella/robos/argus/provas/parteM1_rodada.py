# ARGUS · prova das MELHORIAS PARTE 1a (dono 05/12 14:20): a rodada NUNCA CAI NO MEIO, ANOTA NA HORA e O ENFEITE NÃO DERRUBA.
# Os casos de verdade do PC (02 e 03/12): a autoprova quebrou e derrubou a rodada; o vídeo do relatório (sem ffmpeg) derrubou o fim
# e levou junto a lista de 26 minutos. Cada caso coloca o defeito de propósito e confere que a rodada segue e guarda tudo.
import os, sys, json, time, tempfile, subprocess
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import rodada
ok = []
def caso(nome, cond): ok.append(bool(cond)); print(('ok    ' if cond else 'FALHA ') + nome, flush=True)
def le(arq): return json.load(open(arq, encoding='utf-8'))

# 1 · anota na hora: cada etapa já está no disco antes da próxima
T = tempfile.mkdtemp(); RD = rodada.Rodada('prova', 'rapida', pasta=T)
RD.etapa('primeira', 'ok'); r1 = le(RD.arq)
RD.etapa('segunda', 'FALHA', ['um achado com o motivo']); r2 = le(RD.arq)
caso('1 cada etapa vai para o disco na hora (parcial)', r1['parcial'] and [e['etapa'] for e in r1['etapas']] == ['primeira']
     and [e['etapa'] for e in r2['etapas']] == ['primeira', 'segunda'] and r2['etapas'][1]['itens'] == ['um achado com o motivo'])
caso('1 cada etapa anota os minutos', all(isinstance(e['min'], float) for e in r2['etapas']))

# 2 · nunca cai no meio: o bloco que quebra vira FALHA com o motivo, e o que vem depois roda
depois = []
with RD.bloco('autoprova (o Argus ainda enxerga)'):
    next(iter({}))   # o defeito de 02/12: StopIteration dentro da autoprova
depois.append('rodou')
f = RD.E[-1]
caso('2 o bloco que quebra vira FALHA com o tipo do erro e onde', f['estado'] == 'FALHA' and 'StopIteration' in f['itens'][0]
     and 'depois de "segunda"' in f['itens'][0] and f['itens'][1].startswith('onde: parteM1_rodada.py'))
caso('2 a rodada segue depois do bloco que quebrou', depois == ['rodou'] and le(RD.arq)['etapas'][-1]['estado'] == 'FALHA')

# 3 · o enfeite não derruba: o vídeo sem ffmpeg vira "não feito" (aviso) e a rodada termina
def video_sem_ffmpeg(*a, **k): raise FileNotFoundError(2, "No such file or directory: 'ffmpeg'")
v = RD.enfeite('vídeo Caixa', video_sem_ffmpeg, 'pw', 'pl', navegador=None)
foto = RD.enfeite('foto Caixa (escuro)', video_sem_ffmpeg, padrao=(None, None))
RD.fecha_enfeites(); av = RD.E[-1]
caso('3 sem ffmpeg o vídeo não sai, mas a rodada não cai', v is None and foto == (None, None))
caso('3 o que não foi feito aparece como aviso, com o motivo', av['estado'] == 'aviso' and 'não feito' in av['itens'][0] and 'ffmpeg' in av['itens'][0]
     and len(av['itens']) == 2)

# 4 · o processo morto no meio (faltou luz, matou a janela): o que já foi visto está salvo
T2 = tempfile.mkdtemp()
cod = ('import sys, os; sys.path.insert(0, %r); import rodada; R = rodada.Rodada("app", "rapida", pasta=%r)\n'
       'R.etapa("autoprova", "ok"); R.etapa("comparador (app × retrato)", "FALHA", ["Caixa (escuro): botão fora do lugar"])\n'
       'os._exit(9)\n') % (os.path.join(A, 'motor'), T2)
rc = subprocess.run([sys.executable, '-c', cod]).returncode
r = le(os.path.join(T2, 'porta_app.json'))
caso('4 morreu no meio: o resultado tem as etapas vistas até ali, com a lista', rc == 9 and r['parcial']
     and [e['etapa'] for e in r['etapas']] == ['autoprova', 'comparador (app × retrato)'] and r['etapas'][1]['itens'])
caso('4 rodada nova apaga o resultado velho (nunca conta como desta)', not os.path.exists(rodada.Rodada('app', 'rapida', pasta=T2).arq))

# 5 · o fim grava o resultado final no lugar do parcial
RD.grava({'setor': 'prova', 'etapas': RD.E, 'selo': False})
caso('5 o resultado final substitui o parcial', 'parcial' not in le(RD.arq) and le(RD.arq)['selo'] is False)

# 6 · as duas portas usam a rodada (um lugar só) e o plantão lê o mesmo arquivo
for setor in ('app', 'site'):
    P = open(os.path.join(A, 'setor_%s' % setor, 'porta.py'), encoding='utf-8').read()
    caso('6 %s: sem _etapa próprio, tudo pela rodada' % setor, 'def _etapa' not in P and '_etapa(E' not in P and "rodada.Rodada('%s', modo)" % setor in P)
    caso('6 %s: a autoprova e o navegador em blocos que não derrubam' % setor, P.count('with RD.bloco(') >= 2
         and P.find("with RD.bloco('a rodada no navegador')") < P.find('autoprova.roda('))
    caso('6 %s: foto e vídeo do relatório só como enfeite' % setor, 'relatorio.tela, pw' in P and 'relatorio.video, pw' in P
         and ' relatorio.tela(' not in P and ' relatorio.video(' not in P)
    caso('6 %s: o resultado final é o da rodada (nada escrito só no fim)' % setor, 'RD.grava(res)' in P and "json.dump(res, open('/tmp/argus/porta_" not in P)
M = open(os.path.join(A, 'motor', 'montagem.py'), encoding='utf-8').read()
caso('6 o plantão lê o mesmo arquivo da rodada (também o parcial)', "'/tmp/argus/porta_%s.json' % setor" in M
     and rodada.Rodada.__init__.__defaults__[0] == '/tmp/argus')   # sem criar uma rodada aqui: ela apagaria o resultado de uma de verdade

print('%d/%d' % (sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
