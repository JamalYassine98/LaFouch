import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# PROVA · o espanhol do Paraguai no dicionário (dono 03/12 19:35): sem yeísmo — "ll" = ʎ, "y" = ɟʝ, nos dois jeitos que o eSpeak escreve.
import sys, os; sys.path.insert(0, casa.cerebro('voz')); import lugares  # as divisões (03/12)
import como_se_diz
C = [('llave', 'ʝˈaβe', 'ʎˈaβe'), ('calló', 'kajjˈo', 'kaʎˈo'), ('cayó', 'kaʝˈo', 'kaɟʝˈo'), ('ayer', 'aʝˈeɾ', 'aɟʝˈeɾ'), ('hoy', 'ˈoɪ', 'ˈoɪ'),
     ('pantalla', 'pantˈajja', 'pantˈaʎa'), ('frente', 'fɾˈɛnte', 'fɾˈɛnte')]
ok = [(p, como_se_diz.dialeto(p, i, 'es') == e) for p, i, e in C] + [('português não muda', como_se_diz.dialeto('olha', 'ˈoʎɐ', 'pt') == 'ˈoʎɐ')]
for n, c in ok: print(('OK   ' if c else 'FALHA ') + n)
print('%d/%d' % (sum(c for _, c in ok), len(ok))); sys.exit(0 if all(c for _, c in ok) else 1)
