# PROVA: texto longo na mesa vai INTEIRO (dono 06/12 23:12: o PC teve o texto cortado na letra 500)
import os, sys
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'robos/argus/setor_app')]
import ao_vivo as A
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
t = 'O PC achou a causa. ' * 60
P = A.partes(t)
v(all(len(p) <= 500 for p in P), 'cada balão cabe na regra da sala (até 500)')
v(' '.join(P) == t.strip(), 'nada se perde: juntos, os balões são o texto inteiro')
v(all(p.endswith('.') for p in P), 'o corte cai no fim de uma frase')
v(A.partes('curto') == ['curto'], 'texto curto: um balão só, igual')
v([len(p) for p in A.partes('x' * 1200)] == [500, 500, 200], 'uma palavra gigante ainda cabe (corte seco só nesse caso)')
cod = 'APP: a linha do workflow fica assim, depois do canal.js teste, e o resto do recado vem antes dela. ' * 4 + '\n```\npython3 _oficial/tools/esbocos_mesa.py --raiz . --saida _site/teste/esbocos\n```\nE conferir a faixa.'
v(all(p.count('```') % 2 == 0 for p in A.partes(cod)) and ' '.join(A.partes(cod)).replace('\n', ' ').split() == cod.replace('\n', ' ').split(), 'um bloco ``` nunca é cortado no meio (o Copiar continua inteiro)')
class S(A.SalaNuvem):
    def __init__(s): s.sessao, s.codigo, s.base, s.ditos = 'CLAUDINHO', '123456', 'b', []
    def _pede(s, m, u, c=None, auth=True): s.ditos.append(c['fields'])
x = S(); x.fala(t)
em = [d['em']['stringValue'] for d in x.ditos]
v(len(x.ditos) == len(P) and em == sorted(em) and len(set(em)) == len(em), 'os balões chegam em ordem (hora em ms, sem empate)')
print('RESULTADO: %d/%d' % (ok, tot)); sys.exit(ok != tot)
