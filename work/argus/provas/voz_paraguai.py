# PROVA · o espanhol do Paraguai no dicionário (dono 03/12 19:35): sem yeísmo — "ll" = ʎ, "y" = ɟʝ, nos dois jeitos que o eSpeak escreve.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'setor_voz')); import lugares  # as divisões (03/12)
import fonemas as F
C = [('llave', 'ʝˈaβe', 'ʎˈaβe'), ('calló', 'kajjˈo', 'kaʎˈo'), ('cayó', 'kaʝˈo', 'kaɟʝˈo'), ('ayer', 'aʝˈeɾ', 'aɟʝˈeɾ'), ('hoy', 'ˈoɪ', 'ˈoɪ'),
     ('pantalla', 'pantˈajja', 'pantˈaʎa'), ('frente', 'fɾˈɛnte', 'fɾˈɛnte')]
ok = [(p, F.dialeto(p, i, 'es') == e) for p, i, e in C] + [('português não muda', F.dialeto('olha', 'ˈoʎɐ', 'pt') == 'ˈoʎɐ')]
for n, c in ok: print(('OK   ' if c else 'FALHA ') + n)
print('%d/%d' % (sum(c for _, c in ok), len(ok))); sys.exit(0 if all(c for _, c in ok) else 1)
