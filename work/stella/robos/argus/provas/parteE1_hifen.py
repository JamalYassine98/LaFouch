# ARGUS · prova do HÍFEN na escola (dono 16/12 19:48: o corretor sem emenda — "tratar email=e-mail" é remendo).
# A regra mora num lugar só (escola/treina.py: _texto/palavras): o hífen DENTRO da palavra não a separa nem a muda; vale para a nota de todas
# as aulas (igual) e para o corretor da língua real (triagem). Falha com o código antigo (que cortava "e-mail" em "e" + "mail").
# Uso: python3 parteE1_hifen.py [raiz do projeto]   (sem argumento: este projeto)
import sys, os
RAIZ = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'work/stella/escola')); import treina
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
# o corretor: a mesma palavra com e sem o hífen = CERTO (nos dois sentidos: o gabarito com hífen e a resposta sem, e o contrário)
for fala, gab, resp in (('esse email nao uso mais', 'esse email não uso mais', 'Esse e-mail não uso mais.'),            # o caso real p5-sem-044
                        ('esqueci o guardachuva ai', 'esqueci o guarda-chuva aí', 'Esqueci o guardachuva aí.'),
                        ('como e o posvenda', 'como é o pós-venda', 'Como é o pósvenda?'),
                        ('bemvindo de volta', 'bemvindo de volta', 'Bem-vindo de volta!')):
    g = treina.triagem(fala, gab, resp); ok('corretor: "%s" × "%s" = CERTO' % (gab, resp), g[0] == 'CERTO', '%s · %s' % g)
# a nota de todas as aulas (igual): a mesma regra
for a, b in (('e-mail', 'email'), ('Guarda-chuva', 'guardachuva'), ('pós-venda', 'posvenda'), ('bem-vindo', 'Bemvindo.')):
    ok('igual("%s", "%s")' % (a, b), treina.igual(a, b))
# o que NÃO muda: a palavra com hífen conta como uma; o travessão entre espaços segue pontuação; palavra trocada segue ERRADO
pal = getattr(treina, 'palavras', lambda s: None)   # o código antigo não tinha a função das palavras (cada aula cortava do seu jeito)
ok('"e-mail" é uma palavra', pal('meu e-mail novo') == ['meu', 'email', 'novo'], str(pal('meu e-mail novo')))
ok('travessão entre espaços separa', pal('oi - tudo bem') == ['oi', 'tudo', 'bem'], str(pal('oi - tudo bem')))
g = treina.triagem('meu email mudou', 'meu e-mail mudou', 'meu telefone mudou'); ok('palavra trocada com hífen segue ERRADO', g[0] == 'ERRADO', '%s · %s' % g)
ok('igual("guarda-chuva", "guarda-sol") segue diferente', not treina.igual('guarda-chuva', 'guarda-sol'))
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
