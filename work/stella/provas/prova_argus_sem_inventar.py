# PROVA: o Argus não copia resultado de exemplo como se fosse fato (dono 06/12 23:04: "Conferi o app. 2 avisos, 0 erros…" sem conferência)
import os, re, sys
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'robos/argus/motor')]
import pede_stella as P
f = P._ficha() if hasattr(P, '_ficha') else open(os.path.join(R, 'robos/argus/identidade/PERSONALIDADE-ARGUS.md'), encoding='utf-8').read()
f = f if isinstance(f, str) else str(f)
ruins = [l for l in f.splitlines() if re.search(r'"[^"]*\b(Conferi|Conferido)[^"]*\d', l)]
ok = not ruins
print(('ok  ' if ok else 'FALHA ') + 'o que vai ao cérebro não traz exemplo de conferência com números (ele copiava como fato)' + ('' if ok else ': ' + ruins[0][:120]))
print('RESULTADO: %d/1' % ok); sys.exit(not ok)
