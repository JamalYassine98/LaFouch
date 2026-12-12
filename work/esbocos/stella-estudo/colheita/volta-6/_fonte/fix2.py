import sys
f = sys.argv[1]
s = open(f).read()
pares = [l.rstrip("\n").split(" => ") for l in open(sys.argv[2]) if " => " in l]
for k, v in pares:
    if k not in s:
        print("FALTA", k)
    s = s.replace(k, v)
open(f, "w").write(s)
