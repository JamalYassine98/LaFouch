# O INTELECTO E O OUVIDO APRENDEM JUNTOS (dono 14/12 16:33: "o intelecto vai funcionar com áudios também pro ouvido treinar E o intelecto treinar
# usando o ouvido"): a MESMA lição, escrita e falada. A frase do material é falada pela Voz (o estúdio, na placa do PC) e escutada pelo
# Ouvido (o Whisper, no mesmo pedido: o "ouviu" do resultado); o par (o que estava escrito · o que o Ouvido ouviu) vira aula do Intelecto —
# a frase ouvida (sem os acentos, a pontuação e as maiúsculas do dono, com as trocas do Whisper) quer dizer o mesmo que a escrita. O que o
# Ouvido errou (nota baixa) fica marcado: é a lição dele. Para começar, a voz é a dos robôs; a do dono entra quando o app guardar o áudio do
# microfone (hoje só o texto).
#   python3 ouvir.py pedidos <pasta de saída> [n_pt n_es]   → os pedidos 'fala' (um arquivo cada) para a caixa do PC (central/pedidos)
#   python3 ouvir.py colhe <pasta dos resultados>            → escola/intelecto/ouvido.jsonl (escrito · ouvido · nota)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
import os, json, glob, zlib
sys.path.insert(0, casa.escola()); import medir
PREFIXO = 'intelecto-ouvir-'
SAI = casa.escola('intelecto', 'ouvido.jsonl')


def frases(lingua, n):
    """as frases a falar: o material do Intelecto (inteiro) + jeitos da colheita do TREINO (nunca os 20% guardados: a prova continua justa)"""
    F = []
    for nome in ('interpretacao', 'pontuacao', 'acentos', 'contexto'):
        for x in (json.loads(l) for l in open(casa.escola('intelecto', nome + '.jsonl'), encoding='utf-8')):
            if x.get('lingua') == lingua: F += [x[k] for k in ('frase', 'a', 'b', 'ultima') if isinstance(x.get(k), str)]
    S, _ = medir.separa(lingua=lingua)
    J = sorted({j.replace('{robo}', 'Argus') for x, J_, _ in S for j in J_ if 4 <= len(j) <= 90}, key=lambda j: zlib.crc32(j.encode()))
    vistos = set(); out = []
    for f in F + J:
        k = f.strip().lower()
        if k and k not in vistos: vistos.add(k); out.append(f.strip())
        if len(out) >= n: break
    return out


def pedidos(saida, n_pt=100, n_es=60):
    os.makedirs(saida, exist_ok=True); n = 0
    for lg, k in (('pt', n_pt), ('es', n_es)):
        for f in frases(lg, k):
            i = PREFIXO + '%s-%08x' % (lg, zlib.crc32(f.encode()))
            json.dump({'id': i, 'setor': 'voz', 'fala': {'frase': f, 'lingua': lg, 'robo': 'argus', 'tentativas': 1, 'semente': 1}},
                      open(os.path.join(saida, i + '.json'), 'w', encoding='utf-8'), ensure_ascii=False); n += 1
    return n


def colhe(resultados):
    L = []
    for r in sorted(glob.glob(os.path.join(resultados, PREFIXO + '*', 'resultado.json'))):
        try: d = json.load(open(r, encoding='utf-8'))
        except (OSError, ValueError): continue
        p = (d.get('pedido') or {}).get('fala') or {}; F = ((d.get('voz') or {}).get('falas') or [{}])
        f = next((x for x in F if x.get('ouviu')), None)
        if f and p.get('frase'): L.append({'lingua': p.get('lingua'), 'escrito': p['frase'], 'ouvido': f['ouviu'], 'nota': f.get('nota_texto')})
    with open(SAI, 'w', encoding='utf-8') as o:
        o.write(json.dumps({'_sobre': 'O Intelecto e o Ouvido aprendem juntos (dono 14/12 16:33): o que estava escrito e o que o Ouvido ouviu da mesma frase falada pela Voz. Nota baixa = a lição do Ouvido; o par inteiro = a lição do Intelecto (o ouvido quer dizer o escrito). Gerado por escola/intelecto/ouvir.py.'}, ensure_ascii=False) + '\n')
        for x in L: o.write(json.dumps(x, ensure_ascii=False) + '\n')
    return len(L)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'pedidos': print(pedidos(a[1], *(int(x) for x in a[2:4])))
    elif a and a[0] == 'colhe': print(colhe(a[1]))
    else: print(__doc__ or 'uso: ouvir.py pedidos <saída> [n_pt n_es] | colhe <resultados>')
