import sys, json, re, unicodedata, subprocess
sys.path.insert(0, 'work/esbocos/stella-estudo/colheita/volta-4/_fonte')
import pt3, es3
PT, ES = pt3.PT, es3.ES
OUT = 'work/esbocos/stella-estudo/colheita/volta-4/'

def low(s): return s[0].lower() + s[1:]
def strip(s): return s.rstrip('.?!¿¡ ').lstrip('¿¡')
def plain(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = re.sub(r'[¿¡?!.,;]', '', s)
    return s.lower().strip()

def jeitos(b, lang):
    b = list(b)
    if lang == 'es':
        b[7] = plain(b[0])
        if b[8] in BAD8: b[8] = plain(b[5])
    if lang == 'pt':
        a = ['{robo}, ', ', {robo}', 'oi {robo}, ', '{robo} ', ' {robo}', 'ei {robo}! ']
    else:
        a = ['{robo}, ', ', {robo}', 'oye {robo}, ', '{robo} ', ' {robo}', 'hola {robo}, ']
    w = [a[0] + low(b[0]), strip(b[1]) + a[1], a[2] + low(b[2]), a[3] + plain(b[3]),
         plain(b[4]) + a[4], a[5] + low(b[5])]
    out = []
    for x in b + w:
        if x not in out: out.append(x)
    return out

BAD8 = {"a letra está muito pequena, ¿puedes aumentar?"}
BAD8 |= {"quando começamos con a prueba?","posso voltar na letra anterior?", "volver una pls", "pausa pls que estoy cansado"}

def build(lang):
    rows = []
    for i, (k, a, g, bp, rp) in enumerate(PT):
        if lang == 'pt':
            asu, b, r = a, bp, rp
        else:
            asu, b, r = ES[i]
        rows.append({"oficio": "laulinet", "categoria": "trabalho", "grupo": g, "lingua": lang,
                     "para": "cliente", "situacao": k, "assunto": asu,
                     "jeitos": jeitos(b, lang), "respostas": r, "gerou": "claude-sonnet-5-5"})
    return rows

def check(rows, lang):
    ex = subprocess.check_output(['git', 'show', 'origin/pc/esboco/esboco-1211-170617:work/esbocos/stella-estudo/colheita/separacao/chaves.txt']).decode()
    exk = {l.split('\t')[0] for l in ex.splitlines() if l.strip()}
    seen = set(); bad = 0
    for r in rows:
        if r['situacao'] in exk or r['situacao'] in seen: print('CHAVE', r['situacao']); bad += 1
        seen.add(r['situacao'])
        if len(r['jeitos']) != 15 or len(set(r['jeitos'])) != 15: print('JEITOS', r['situacao'], len(r['jeitos'])); bad += 1
        if len(r['respostas']) != 10 or len(set(r['respostas'])) != 10: print('RESP', r['situacao']); bad += 1
        for x in r['respostas']:
            if re.search(r'\d', x): print('DIG', x); bad += 1
            if len(x.split()) > 25: print('LONGA', len(x.split()), x); bad += 1
            if re.search(r'senhor|señor', x, re.I): print('SENHOR', x)
    print(lang, len(rows), 'situações', 'problemas', bad)

if __name__ == '__main__':
    lang = sys.argv[1]
    rows = build(lang)
    check(rows, lang)
    with open(OUT + f'laulinet-trabalho-{lang}.jsonl', 'w', encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
