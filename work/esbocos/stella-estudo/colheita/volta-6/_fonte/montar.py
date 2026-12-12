#!/usr/bin/env python3
"""Monta os dois jsonl da volta 6 a partir de _fonte/sit-*.txt + pools.py."""
import json, random, glob, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pools import POOLS

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.dirname(AQUI)
JUNTADO = os.path.join(SAIDA, "..", "juntado", "todos", "nao-entendi.jsonl")

OUTRA_FAMILIA = {"palavrao-de-raiva": "EMOC", "so-numeros": "ACIDENTE", "so-simbolos": "ACIDENTE"}
DROPAR = {"so-um-oi"}
MIX_PT = {
 "passou-sirene": "No oí nada por la sirena, repete",
 "chuva-forte": "Llueve mucho aquí, não ouvi, repete",
 "obra-do-lado": "Hay obra aquí, repete por favor",
 "porta-bateu": "Se cerró la puerta, repete",
 "queria-saber-uma-coisa": "Quería saber uma coisa",
 "tem-um-problema": "Hay um problema aqui",
 "nao-pedi-isso-agora": "No pedí eso, calma",
 "o-que-significa-isso": "Qué significa isso?",
 "qual-botao": "Qual botón aprieto?",
 "espera-vou-pensar": "Espera, voy a pensar um segundo",
}

def corta(x):
    return x.rstrip(" .?!…¿¡") or x

def lc(x):
    if not x or x.isupper() or x[0] in "{¿¡(":
        return x
    return x[0].lower() + x[1:]

def sem_pont(x):
    t = "".join(c for c in x if c not in ".,?!¿¡;:…")
    return t.lower() if "{" not in t else t

def embrulhos(x, lang):
    b = corta(x)
    if lang == "pt":
        pre = ["oi", "ei", "então", "olha", "pô", "ó"]
        mid = "por favor"
    else:
        pre = ["hola", "oye", "entonces", "mira", "bueno", "ey"]
        mid = "por favor"
    r = [
        "{robo}, " + lc(x),
        x + " {robo}" if False else b + ", {robo}",
        pre[0] + " {robo}, " + lc(b),
        pre[1] + " {robo} " + sem_pont(x),
        sem_pont(x),
        pre[3] + ", " + lc(b),
        "{robo} " + sem_pont(x),
        pre[2] + " {robo}, " + lc(b),
        pre[4] + " {robo}, " + lc(x),
        b + " {robo}",
        pre[5] + ", " + lc(x),
        b + "?",
        b + "...",
        pre[0] + ", " + lc(b),
        "{robo}: " + lc(b),
        b + "!",
    ]
    return r

def jeitos(cores, lang, seed):
    rng = random.Random(seed)
    out = []
    for c in cores:
        if c not in out:
            out.append(c)
    ws = []
    for c in cores:
        ws.append(embrulhos(c, lang))
    # intercala: um embrulho de cada núcleo por vez, ordem rotacionada
    k = 0
    rot = rng.randrange(len(cores))
    while len(out) < 15 and k < 16:
        for i in range(len(cores)):
            c = (i + rot) % len(cores)
            j = (k + i) % 16
            w = ws[c][j].strip()
            if w and w not in out:
                out.append(w)
            if len(out) >= 15:
                break
        k += 1
    return out[:15]

def main():
    ja = set()
    for l in open(JUNTADO, encoding="utf-8"):
        ja.add(json.loads(l)["situacao"])
    linhas = {"pt": [], "es": []}
    chaves = set()
    for f in sorted(glob.glob(os.path.join(AQUI, "sit-*.txt"))):
        for l in open(f, encoding="utf-8"):
            l = l.rstrip("\n")
            if not l.strip():
                continue
            p = l.split("|")
            fam, key, assunto = p[0], p[1], p[2]
            if key in DROPAR:
                continue
            fam = OUTRA_FAMILIA.get(key, fam)
            c = p[3:]
            assert len(c) == 10, (key, len(c))
            assert key not in ja and key not in chaves, key
            chaves.add(key)
            pt_c, es_c = c[:5], c[5:]
            if key in MIX_PT:
                pt_c = pt_c[:4] + [MIX_PT[key]]
            rng = random.Random(key)
            idx = rng.sample(range(16), 10)
            for lang, cores in (("pt", pt_c), ("es", es_c)):
                pool = POOLS[fam][0 if lang == "pt" else 1]
                linhas[lang].append({
                    "oficio": "todos", "categoria": "nao entendi", "grupo": "",
                    "lingua": lang, "para": "cliente", "situacao": key,
                    "assunto": assunto,
                    "jeitos": jeitos(cores, lang, key + lang),
                    "respostas": [pool[i] for i in idx],
                    "gerou": "claude-sonnet-5-5",
                })
    for lang in ("pt", "es"):
        if len(sys.argv) > 1 and sys.argv[1] != lang:
            continue
        with open(os.path.join(SAIDA, f"todos-nao-entendi-{lang}.jsonl"), "w", encoding="utf-8") as o:
            for d in linhas[lang]:
                o.write(json.dumps(d, ensure_ascii=False) + "\n")
        print(lang, len(linhas[lang]))

main()
