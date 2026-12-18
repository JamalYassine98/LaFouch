import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# MEDIDA · O JUIZ À PARTE (dono 17/12 21:43–21:47: "a saída é uma só, ver alternativas para lora" · "vamos com esse juiz, tira o lora"; a
# pesquisa e o porquê: memoria/planos/argus.md, "alternativas ao LoRA para o Intelecto maior"). O JUIZ é um leitor pequeno, SEPARADO do
# Intelecto maior, que lê a frase do cliente e UMA ficha juntas e diz quanto a ficha responde à frase — a peça que aprende no lugar do LoRA,
# sem tocar na cabeça do maior. PASSO 1 (este): o juiz PRONTO, sem treino nenhum (BAAI/bge-reranker-v2-m3 — aberto, Apache 2.0, várias
# línguas, 0,6 bi de parâmetros), nas MESMAS 1.000 perguntas da prova da lista em que ela pura fez 860 (a situação estava na lista: 626
# de 666 · não estava: 234 de 334 — o erro dela é FORÇAR). Três leituras:
#   ela pura · ela pura + o juiz CONFERE (a ficha que ela escolheu tem nota abaixo da régua → "nenhuma") · o juiz SOZINHO (a de maior nota,
#   se passa da régua; senão "nenhuma").
# A RÉGUA (a nota mínima) é escolhida na PRIMEIRA metade das perguntas e a nota contada na SEGUNDA (escolher e contar nas mesmas seria enganar).
# SÓ MEDE: não grava nada no cérebro, não muda a conversa. Baixa o juiz uma vez para a escola do PC (candidatos\). Pedido "estuda" (intelecto).
import os, re, json, glob

JUIZ = ('bge-reranker-v2-m3', 'BAAI/bge-reranker-v2-m3')   # a pasta dele na escola do PC (candidatos\) · de onde vem


def carrega(diz=print):
    pasta = casa.pc_escola('candidatos', JUIZ[0], materia='intelecto')
    if not os.path.isfile(os.path.join(pasta, 'config.json')):
        from huggingface_hub import snapshot_download
        diz('baixando o juiz %s para %s (uma vez só, ~2,3 GB)' % (JUIZ[1], pasta)); snapshot_download(JUIZ[1], local_dir=pasta, allow_patterns=['*.json', '*.safetensors', '*.model', '*.txt'])
    from sentence_transformers import CrossEncoder
    return CrossEncoder(pasta, max_length=256)


def main():
    diz = lambda *a: print(*a, flush=True); m = carrega(diz)
    arq = sorted(a for a in glob.glob(os.path.join(casa.pc_escola('lora', 'situacao', 'treino', materia='intelecto'), 'nota-treino-*.json')) if 'fechado' not in a)[-1]
    N = json.load(open(arq, encoding='utf-8')); diz('as perguntas: %s (%d)' % (os.path.basename(arq), len(N)))
    P = []
    for q in N:
        fala = re.search(r'cliente: (.*)', q['frase']).group(1); C = re.findall(r'\[(\d)\] (\S+) — ([^\n]+)', q['frase'])
        P.append((fala, C)); assert len(C) == 6, q['frase']
    S = m.predict([(fala, '%s. %s' % (n.replace('-', ' '), a)) for fala, C in P for _k, n, a in C], batch_size=64, show_progress_bar=False)
    S = [[float(x) for x in S[6 * i:6 * i + 6]] for i in range(len(N))]
    g = [q['gabarito']['numero'] for q in N]; f = [q['sem']['resposta'] for q in N]
    ela = [str(x.get('mais_proxima')) if x.get('bate') == 'sim' else '0' for x in f]
    def confere(i, t): return ela[i] if ela[i] == '0' or S[i][int(ela[i]) - 1] >= t else '0'
    def sozinho(i, t): k = max(range(6), key=lambda j: S[i][j]); return str(k + 1) if S[i][k] >= t else '0'
    meio = len(N) // 2; A, B = range(meio), range(meio, len(N)); T = sorted({round(x, 4) for s in S for x in s})[::max(1, len({round(x, 4) for s in S for x in s}) // 400)]
    certas = lambda d, I, t=None, tipo=None: sum((d(i, t) if t is not None else d[i]) == g[i] for i in I if tipo is None or (g[i] == '0') == tipo)
    def linha(nome, d, t=None):
        diz('   %-34s %3d de %d · a situação estava na lista: %3d de %d · não estava: %3d de %d%s' % (nome, certas(d, B, t), len(B), certas(d, B, t, False), sum(g[i] != '0' for i in B),
            certas(d, B, t, True), sum(g[i] == '0' for i in B), '' if t is None else ' · régua %.4f' % t))
    diz('NA SEGUNDA METADE (%d perguntas; a régua escolhida na primeira):' % len(B))
    linha('ela pura', ela)
    for nome, d in (('ela pura + o juiz confere', confere), ('o juiz sozinho', sozinho)):
        t = max(T, key=lambda t: certas(d, A, t)); linha(nome, d, t)
    nen = [S[i][int(ela[i]) - 1] for i in range(len(N)) if ela[i] != '0' and g[i] == '0']; boa = [S[i][int(ela[i]) - 1] for i in range(len(N)) if ela[i] != '0' and ela[i] == g[i]]
    med = lambda L: sorted(L)[len(L) // 2] if L else float('nan')
    diz('a nota que o juiz dá à ficha que ELA escolheu — quando ela acertou (%d): mediana %.3f · quando ela FORÇOU (%d): mediana %.3f' % (len(boa), med(boa), len(nen), med(nen)))


if __name__ == '__main__': main()
