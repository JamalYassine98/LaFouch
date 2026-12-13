# PROVA · A CONFERÊNCIA DO ARGUS MEDE OS NÚMEROS (dono 12/12 14:57: "nem do Haiku precisava para determinar que no menu de início são
# 11 telas"; o estudo da conferência, achados B e I). A autoprova da conferência do TEXTO, como a das telas: o certo passa pelo que o
# código CONTA (sem chamar sessão), e o errado colocado de propósito TEM de ser pego — inclusive o número que existe em outro lugar da
# fonte (o "26 telas" do teste 4, que passava por haver um 26 qualquer no mapa). Sem rede, sem sessão: só o código.
import os, sys, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella', L + '/work/stella/cerebro']
import escada
from fonte import confere
escada.anota_olho = lambda *a, **k: None   # a prova não ensina a escada
ok = 0; casos = []


def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' — ' + str(d) if d and not c else ''))


d = tempfile.mkdtemp(); os.chdir(d)
mapa = os.path.join(d, 'mapa.md')
open(mapa, 'w', encoding='utf-8').write('# Mapa\n## 2. Telas\n### Início\n| tela | o quê |\n|---|---|\n' + ''.join('| T%d | x |\n' % i for i in range(11)) +
                                        '### Preços\n| tela | o quê |\n|---|---|\n' + ''.join('| P%d | x |\n' % i for i in range(10)) +
                                        '## 6. Retratos\n| r | d |\n|---|---|\n' + ''.join('| R%d | D |\n' % i for i in range(26)) + 'O total é 99.\n')
pasta = os.path.join(d, 'fichas'); os.makedirs(pasta)
for n in ('app', 'site', 'pc'): open(os.path.join(pasta, n + '.md'), 'w').write('x')
P = lambda r, f: confere.parte('p', 'ESBOCO', 'haiku', 'simples', r, f)

r = P('A seção 2 lista 21 telas: Início 11 e Preços 10.', [mapa])
caso('o certo passa pelo que o código conta (sem subir)', r['passou'] and not r['fazer'], r['motivo'])
r = P('A seção 2 lista 26 telas.', [mapa])
caso('o "26 telas" de outra seção NÃO confirma (sobe)', not r['passou'] and r['fazer'] == 'subir', r['motivo'])
r = P('Início tem 12 telas.', [mapa])
caso('a contagem errada sobe', not r['passou'] and r['fazer'] == 'subir', r['motivo'])
r = P('O mapa diz que o total é 99.', [mapa])
caso('o número ESCRITO na fonte continua valendo', r['passou'], r['motivo'])
r = P('Há 3 fichas: app, site e pc.', [pasta])
caso('a pasta é contada', r['passou'], r['motivo'])
r = P('Há 4 fichas: app, site e pc.', [pasta])
caso('a pasta com a conta errada sobe', not r['passou'] and r['fazer'] == 'subir', r['motivo'])
r = confere.parte('p', 'ESBOCO', 'haiku', 'simples', 'A seção 2 lista 26 telas.', [mapa], compara='A seção 2 lista 21 telas.', modelo_cima='sonnet')
caso('o degrau de cima que discorda manda usar a resposta dele', not r['passou'] and r['fazer'] == 'usar a resposta do degrau de cima', r['motivo'])

print('\n'.join(casos)); print('prova_confere_parte: %d/%d' % (ok, len(casos)))
sys.exit(0 if ok == len(casos) else 1)
