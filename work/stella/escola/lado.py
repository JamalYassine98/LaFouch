import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella
# O LADO A LADO (dono 15/12 23:32: "quero ver o potencial lado a lado"): as MESMAS 100 frases de cliente (jeitos GUARDADOS da colheita, que nenhum dos
# dois viu), lidas pelo intelecto MENOR (as gavetas da base e5: só diz a situação) e pelo MAIOR (o gerador: entende a situação entre as 6 mais perto
# e monta a fala com as respostas da memória). Nada é nota automática: o professor LÊ cada linha. Uso: treina.py não — direto: python3 work/stella/escola/lado.py [N]
import os, json, random, re, time
import treina, supergerar, intelecto
from treina import _gerador_ligado

def main(n=100, log=print):
    R = random.Random(int(time.time()) % 100000)
    rows = {}
    for p in sorted(__import__('glob').glob(os.path.join(treina.COLHEITA, '*', '*.jsonl'))):
        if os.path.basename(os.path.dirname(p)) == 'estudo': continue
        for l in open(p, encoding='utf-8'):
            x = json.loads(l)
            if x.get('lingua') == 'pt' and x.get('respostas') and x.get('categoria') != 'sem-etiqueta' and x.get('para') in ('cliente', 'todos') and x.get('oficio') in ('lulinet', 'todos'):
                rows.setdefault(x['situacao'], x)
    # as frases guardadas (o crc da medida): nunca vistas no treino do menor; fora do livro do maior
    casos = []
    for s, x in rows.items():
        J = [j for j in (x.get('jeitos') or []) if __import__('zlib').crc32(j.encode()) % 100 < treina.GUARDA and len(j.split()) >= 4]
        for j in J: casos.append((s, re.sub(r'\{robo\}', 'Luna', j)))
    R.shuffle(casos); casos = casos[:n]
    pasta = casa.pc_cerebro('intelecto'); import numpy as np
    regua = json.load(open(os.path.join(pasta, 'regua.json'), encoding='utf-8')); _, m = intelecto.carrega(pasta, 'cpu')
    z = np.load(os.path.join(pasta, 'gavetas-pt.npz')); V = {k: z[k].astype(np.float32) if z[k].dtype.kind == 'f' else z[k] for k in z.files}
    nomes = [str(v).split('|')[0] for v in V['nomes']]
    from sentence_transformers import SentenceTransformer
    base = SentenceTransformer(os.environ.get('STELLA_BASE') or 'intfloat/multilingual-e5-base', device='cpu')
    rows_n = list(rows); E = base.encode(['passage: %s %s' % (k.replace('-', ' '), rows[k].get('assunto', '')) for k in rows_n], normalize_embeddings=True, show_progress_bar=False)
    # o livro do maior: situação (ENTENDER) e montar a fala (MONTAR)
    def carrega_aula(mat):
        a = json.load(open(sorted(__import__('glob').glob(casa.escola('intelecto', 'base', mat, '*.json')))[-1], encoding='utf-8'))
        return a['livro'] + '\n\n' + a['pedido'], a['formulario']
    livro_s, forma_s = carrega_aula('situacao'); livro_m, forma_m = carrega_aula('montar-frase')
    out = []
    with _gerador_ligado(log) as anota:
        for s, frase in casos:
            q = m.encode([intelecto.cl(frase)], normalize_embeddings=True, show_progress_bar=False)[0]
            # AS MESMAS 6 CANDIDATAS PARA OS DOIS (dono 15/12 23:51): fonte NEUTRA = a base e5 sem treino (5 vizinhas) + a certa sempre presente; cada um escolhe entre elas
            qb = base.encode(['query: ' + re.sub(r'\{robo\}', '', frase)], normalize_embeddings=True, show_progress_bar=False)[0]
            viz = [rows_n[i] for i in np.argsort(-(E @ qb)) if rows_n[i] != s][:5]; top = viz + [s]; R.shuffle(top)
            sc = intelecto.notas(V, q, 'lulinet', 'cliente'); pos = {}
            for i in np.argsort(-sc):
                if nomes[i] not in pos: pos[nomes[i]] = float(sc[i])
            menor_ord = sorted(top, key=lambda c: -pos.get(c, -9))
            menor = {'diz': menor_ord[0], 'nota': round(pos.get(menor_ord[0], -9), 3), 'segunda': menor_ord[1], 'certo': menor_ord[0] == s, 'entre_as_6': True}
            Lm = [x for x in rows[menor_ord[0]]['respostas'] if 'senhor' not in x.lower()] or rows[menor_ord[0]]['respostas']; menor['fala'] = R.choice(Lm)   # menor = LINHA PRONTA da situação que ele leu
            corpo = 'CONVERSA:\ncliente: ' + frase + '\n\nSITUAÇÕES CANDIDATAS:\n' + '\n'.join('[%d] %s — %s' % (i + 1, c, rows[c].get('assunto', '')) for i, c in enumerate(top))
            f, seg, _n, _t = anota(livro_s, corpo, forma_s, 300); num = '0'
            if isinstance(f, dict) and f.get('bate') == 'sim': num = str(f.get('mais_proxima'))
            esc = top[int(num) - 1] if num.isdigit() and 1 <= int(num) <= len(top) else None
            maior = {'interpretacao': f.get('interpretacao') if isinstance(f, dict) else None, 'escolheu': esc, 'certo': esc == s, 'sobe': esc is None}
            if esc:
                L = [x for x in rows[esc]['respostas'] if 'senhor' not in x.lower()]
                pecas = [' '.join(supergerar._limpas(x)) or x for x in L][:3]
                mem = '[1] situação: %s\n    respostas: %s' % (esc, ' | '.join(pecas))
                g, seg2, _n2, _t2 = anota(livro_m, 'CONVERSA:\ncliente: %s\n\nMEMÓRIA:\n%s' % (frase, mem), forma_m, 300)
                if isinstance(g, dict): maior.update(fala=g.get('fala'), serve=g.get('serve'), tipo='subir' if (g.get('serve') == 'não' or not g.get('pecas')) else ('pergunta' if supergerar._PEDE.search(str(g.get('fala', ''))) else 'resposta'))
            out.append({'frase': frase, 'situacao_certa': s, 'menor': menor, 'maior': maior})
            log('%s\n   MENOR (%s, pronta): %s\n   MAIOR (%s, montada): %s' % (frase, menor['diz'], menor['fala'], maior['escolheu'], maior.get('fala') or '(sobe para a escada)'))
    res = {'n': len(out), 'menor_certo': sum(o['menor']['certo'] for o in out), 'maior_certo': sum(o['maior']['certo'] for o in out), 'maior_subiu': sum(o['maior']['sobe'] for o in out), 'linhas': out}
    json.dump(res, open(casa.pc_escola('candidatos', treina.GERADOR[0], 'lado-a-lado-%s.json' % time.strftime('%d%H%M')), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log('LADO A LADO: ' + json.dumps({k: v for k, v in res.items() if k != 'linhas'}))

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 100)
