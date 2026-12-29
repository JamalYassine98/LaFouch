# PROVA (dono 21/12 01:00: "o Argus às vezes repete o pronome de tratamento 'senhor' nas frases"): a CAUSA era a fala montada pelo
# vigia.fala_do_olho, que punha "Senhor, " na frente da resposta da sessão que já dizia "senhor" ("Senhor, montei…, senhor."). Trava:
# o "senhor" uma vez por fala (vigia.ao_dono).
import os, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(R, 'central')); import vigia

ok_ = tot = 0
def ok(nome, cond):
    global ok_, tot
    tot += 1; ok_ += bool(cond); print(('ok   ' if cond else 'FALHA'), nome)

def n(t): return len(re.findall(r'\bsenhor\b', t, re.I))

pronto = lambda fala: {'estado': 'pronto', 'resumo': 'PEDIDO x: PARA O DONO: ' + fala + ' — TÉCNICO: nada'}
f = vigia.fala_do_olho('ARGUS', pronto('Montei uma proposta de ícone para a Stella, senhor. É uma estrela.'))
ok('a resposta que já diz "senhor" não ganha outro (o caso de 20/12)', n(f) == 1 and f.startswith('Montei'))
f = vigia.fala_do_olho('ARGUS', pronto('Estou aqui. Pode falar.'))
ok('a resposta sem "senhor" ganha um na frente', f == 'Senhor, estou aqui. Pode falar.')
f = vigia.fala_do_olho('ARGUS', pronto('Esboço pronto, senhor.'))
ok('a fala que já diz "senhor" não ganha outro', n(f) == 1)
f = vigia.fala_do_olho('ARGUS', pronto('Esboço pronto.'))
ok('a fala é de quem recebeu o pedido, inteira: nunca "o olho tal terminou" (os olhos não têm nome)', n(f) == 1 and f == 'Senhor, esboço pronto.')
f = vigia.fala_do_olho('ARGUS', {'estado': 'erro', 'motivo': 'o PC caiu'})
ok('a falha diz "senhor" uma vez', n(f) == 1 and f.startswith('Senhor, não consegui terminar'))
ok('"senhora"/"senhorio" não contam como o pronome', vigia.ao_dono('A senhorita chegou.').startswith('Senhor, '))
print('%d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
