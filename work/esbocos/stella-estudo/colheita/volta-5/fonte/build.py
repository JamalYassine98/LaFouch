import json, re, sys, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = []
def S(key, assunto, para, pt5, es6, ptr, esr):
    ROWS.append((key, assunto, para, pt5.split('|'), es6.split('|'), ptr.split('|'), esr.split('|')))
for f in sorted(glob.glob(HERE + '/d*.py')):
    exec(open(f).read())

def low(s):
    s = re.sub(r'[¿?¡!.,;:]', '', s).lower()
    return re.sub(r'\s+', ' ', s).strip()

def jeitos(c, mix):
    c = [x.strip() for x in c]
    mix = mix.strip()
    return [c[0], '{robo}, ' + c[0], c[0].rstrip('.!?') + ', {robo}', c[1], low(c[1]),
            '{robo} ' + low(c[1]), c[2], c[2].rstrip('.!?') + ', {robo}', '{robo}, ' + c[3], low(c[3]),
            c[4], '{robo} ' + low(c[4]), '{robo}, ' + mix, mix.rstrip('.!?') + ', {robo}', low(mix)]

PP = ['Pois não. ', 'Tudo bem. ', 'Perfeito. ', 'Está certo. ']
EP = ['Claro. ', 'Muy bien. ', 'Perfecto. ', 'De acuerdo. ']
def resp(r, pref):
    r = [x.strip() for x in r]
    return r + [p + r[i] for i, p in enumerate(pref)]

def build(lang):
    out = []
    for key, ass, para, pt5, es6, ptr, esr in ROWS:
        if lang == 'pt':
            j = jeitos(pt5, es6[5]); r = resp(ptr, PP)
        else:
            j = jeitos(es6[:5], es6[5]); r = resp(esr, EP)
        out.append({"oficio": "todos", "categoria": "jeito de responder", "lingua": lang, "para": para,
                    "situacao": key, "assunto": ass, "jeitos": j, "respostas": r, "gerou": "claude-sonnet-5-5"})
    return out

if __name__ == '__main__':
    base = os.path.dirname(HERE) + '/'
    for lang in sys.argv[1:] or ['pt', 'es']:
        with open(base + 'todos-jeito-de-responder-%s.jsonl' % lang, 'w') as f:
            for o in build(lang):
                f.write(json.dumps(o, ensure_ascii=False) + '\n')
    print(len(ROWS))
