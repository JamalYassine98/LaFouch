# A CONFERÊNCIA DA STELLA (dono 07/12, ponto 2: "pensar e conferir antes de responder") — UM lugar só para a regra fixa "o que ela afirma
# tem de estar na fonte": usada na conversa (robos/argus/motor/pede_stella.py), na ata da reunião (ata.py) e — 12/12 — na CONFERÊNCIA DO
# ARGUS de cada parte que um olho devolve (parte, abaixo; o trabalho.py exige que ela rode para cada pedido).
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import re
sys.path.insert(0, casa.cerebro())   # a escada (anota_olho) mora em cerebro/, ao lado da fonte

VAZIAS = set('a o e é de do da dos das que em no na nos nas um uma uns umas para pra por com sem se ao aos à às ele ela isso esse essa este esta '
             'não nao sim mais muito já ja eu você voce senhor tela está esta estão tem há foi ser são sao como mas ou'.split())


def palavras(t):
    t = casa.sem_acento((t or '').lower())   # o sem-acento é um só, o da casa
    return [w for w in re.findall(r'[a-z0-9]+', t) if len(w) > 2 and w not in VAZIAS]


def tem_fonte(diz, fonte, minimo=0.6):
    """a frase 'diz' está apoiada no texto 'fonte'? (a maior parte das palavras dela aparece lá; os números podem ser novos — contas)"""
    base = set(palavras(fonte)); p = [w for w in palavras(diz) if not w.isdigit()]
    return bool(base) and (not p or sum(w in base for w in p) / len(p) >= minimo)


# ---------- A CONFERÊNCIA DE CADA PARTE (dono 12/12: "tem uma ferramenta de conferência do Argus" · "a escada existe para isso") ----------
# O Argus confere POR CÓDIGO o que cada olho devolveu, nunca de cabeça (teste 4, 12/12: o Haiku disse 26 telas, eram 59, e o Argus repassou):
#   · o olho mexeu no app → a porta do Argus (setor_app/porta.py rapida); no site → setor_site/porta.py rapida;
#   · a resposta → os NÚMEROS, MEDIDOS pelo código (as palavras só são anotadas: o resumo do olho não se reprova — 15/12) (dono 12/12 14:57: "nem do Haiku precisava para determinar
#     que no menu de início são 11 telas"): o código conta na fonte (as linhas de tabela e os itens de lista de cada título, os itens de
#     uma pasta — medidas). O número que é uma CONTAGEM ("59 telas") tem de bater com uma medida (estar escrito em outro lugar não basta:
#     o "26 telas" passava por haver um 26 qualquer no mapa); o número contado sem palavra ("Início 11") vale se bater com uma medida ou
#     estiver escrito. Só o que o código não consegue medir sobe ao degrau de cima (--compara: a mesma parte refeita no motor acima);
#   · o resultado volta à ESCADA (escada.anota_olho): é assim que ela aprende a pesar cada olho.
# Grava docs/status/pc/resultados/<pedido>.conferencia.json na pasta do trabalho — o trabalho.py não dá o pedido por pronto sem ela.
import json, os, subprocess
NUM = re.compile(r'(?<![\w./:#-])\d+(?:[.,]\d+)?(?![\w/:-])')   # o número solto (não o pedaço de um id, de um caminho ou de arquivo:linha)
CONTAGEM = re.compile(r'(?<![\w./:#-])(\d+)\s+(?:telas?|fichas?|linhas?|itens?|arquivos?|pastas?|se[cç][oõ]es|bot[oõ]es|aprovad[oa]s|olhos|regras|pedidos)\b', re.I)


def numeros(t): return set(n.replace(',', '.') for n in NUM.findall(t or ''))


def fonte(f):
    """o texto de uma fonte: o arquivo inteiro; a PASTA = os nomes do que tem dentro, com e sem a extensão (teste 5, 12/12: "7 fichas em
    .claude/agents/" estava certo e a conferência recusou, porque só sabia ler arquivo)."""
    if os.path.isdir(f): return ' '.join(n + ' ' + os.path.splitext(n)[0] for n in sorted(os.listdir(f)))
    if f.startswith('tela:'):   # A TELA É FONTE (15/12 03:12: a resposta boa tirada da tela era reprovada — a conferência só sabia ler arquivo):
        # tela:<OLHO> = o que está agora na tela do aparelho daquele olho (as mesmas mãos de todos: aparelho.pede)
        sys.path[:0] = [casa.robo('argus', 'maos'), casa.robo('argus', 'motor'), casa.kit()]; import aparelho
        o = aparelho.pede(f[5:].strip().upper(), {'faz': 'olha'})
        return ' '.join([str(o.get('tela') or '')] + list(o.get('textos') or [])) if isinstance(o, dict) else ''
    return open(f, encoding='utf-8', errors='ignore').read() if os.path.isfile(f) else ''


_SEPARA = re.compile(r'^\s*\|[\s:|-]+\|?\s*$')


def medidas(f):
    """o que o CÓDIGO conta numa fonte → {(onde, o quê): quantos}: a pasta = quantos itens tem; o texto = as linhas de tabela e os itens
    de lista de cada título (com as subseções dentro) e do arquivo inteiro. O cabeçalho e o separador da tabela não contam."""
    if os.path.isdir(f): return {(f, 'itens'): len(os.listdir(f))}
    if f.startswith('tela:'): return {}   # a tela não tem títulos nem tabelas a contar
    M, pilha, L = {}, [], fonte(f).split('\n')
    for i, l in enumerate(L):
        m = re.match(r'^(#{1,6})\s+(.+)', l)
        if m: n = len(m.group(1)); pilha = [p for p in pilha if p[0] < n] + [(n, m.group(2).strip())]; continue
        s_ = l.strip()
        if s_.startswith('|'):
            if _SEPARA.match(s_) or (i + 1 < len(L) and _SEPARA.match(L[i + 1])): continue
            o = 'linhas'
        elif re.match(r'^([-*+]|\d+[.)])\s+', s_): o = 'itens'
        else: continue
        for onde in [p[1] for p in pilha] + [os.path.basename(f)]: M[(onde, o)] = M.get((onde, o), 0) + 1
    return M


def _mudou(base):
    r = subprocess.run(['git', 'diff', '--name-only', base], capture_output=True, text=True)
    return [f for f in r.stdout.split() if f and not f.startswith('docs/status/pc/')]


def parte(pedido, olho, modelo, peso_, resposta, fontes=(), compara=None, modelo_cima=None, base='HEAD', porta=None):
    """confere a parte de um olho → {'passou', 'motivo', 'fazer'} (e anota na escada). porta(lado) = a conferência do app/site (a prova troca)."""
    mud = _mudou(base); motivo, passou, fazer = [], True, ''
    for lado, pref in (('app', ('src/', 'www/')), ('site', ('catalogo/', 'www/loja/'))):
        if any(f.startswith(pref) for f in mud):
            ok, diz = (porta or _porta)(lado)
            if not ok: passou = False; motivo.append('a conferência do %s não passou: %s' % (lado, diz[-300:]))
            else: motivo.append('a conferência do %s passou' % lado)
    texto = ' '.join(fonte(f) for f in fontes)
    # AS PALAVRAS DO OLHO NÃO SÃO O QUE SE MEDE (dono 15/12 03:13 e 04:22: a resposta boa era reprovada com "não está apoiada na fonte" —
    # o olho resume com as palavras DELE, e contar palavras em comum trata todo resumo como invenção). O código confere o que consegue
    # MEDIR — os números e as contagens, abaixo; o que ele não mede não reprova: fica dito no motivo.
    if fontes and not tem_fonte(resposta, texto): motivo.append('a resposta está nas palavras do olho (o código confere os números, não as palavras)')
    med = {}
    for f in fontes: med.update(medidas(f))
    fala = set(palavras(resposta)); num_secao = set(re.findall(r'\b(?:se[cç][aã]o|parte)\s+(\d+[a-z]?)\b', casa.sem_acento((resposta or '').lower())))
    def citada(onde):   # o título que a resposta nomeia (por palavra) ou pelo número ("seção 2" → "2. Tela por tela")
        m = re.match(r'^(\d+[a-z]?)[.)\s]', onde)
        return bool(set(palavras(onde)) & fala) or bool(m and m.group(1) in num_secao)
    if any(citada(k[0]) for k in med): med = {k: v for k, v in med.items() if citada(k[0])}   # a resposta diz ONDE contou: só ali vale (o 26 de outra seção não confirma)
    contado = {str(v): '%s: %d %s' % (k[0][:40], v, k[1]) for k, v in sorted(med.items(), key=lambda kv: kv[1])}
    medidos = sorted(n for n in numeros(resposta) if n in contado)
    if medidos: motivo.append('contado pelo código (%s)' % '; '.join(contado[n] for n in medidos))
    contagens = {m.group(1) for m in CONTAGEM.finditer(resposta or '')}
    soltos = sorted((numeros(resposta) - numeros(texto) - set(contado)) | ({n for n in contagens if n not in contado} if med else set()))
    if soltos and compara is None:
        passou = False; fazer = 'subir'
        motivo.append('número sem fonte (%s): confirme no degrau de cima e rode de novo com --compara' % ', '.join(soltos))
    elif soltos:
        igual = soltos == sorted(numeros(compara) - numeros(texto)) or set(soltos) <= numeros(compara)
        motivo.append('o %s %s os números (%s)' % (modelo_cima or 'degrau de cima', 'confirmou' if igual else 'NÃO confirmou', ', '.join(soltos)))
        if not igual: passou = False; fazer = 'usar a resposta do degrau de cima'
    r = {'pedido': pedido, 'olho': olho, 'modelo': modelo, 'peso': peso_, 'passou': passou, 'motivo': '; '.join(motivo) or 'nada a conferir além da fonte',
         'fazer': fazer, 'modelo_cima': modelo_cima}
    try:   # a escada aprende: com --compara, o degrau de baixo acertou se o de cima confirmou; sem, o resultado é dele mesmo
        import escada; escada.anota_olho(olho, peso_, modelo, passou or (compara is not None and not fazer))
    except Exception: pass
    d = os.path.join('docs', 'status', 'pc', 'resultados'); os.makedirs(d, exist_ok=True)
    json.dump(r, open(os.path.join(d, pedido + '.conferencia.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return r


def _porta(lado):
    p = subprocess.run(['python3', casa.stella('robos', 'argus', 'setor_%s' % lado, 'porta.py'), 'rapida'], capture_output=True, text=True, timeout=1500)
    return p.returncode == 0, (p.stdout + p.stderr)


if __name__ == '__main__':
    import argparse, sys
    a = argparse.ArgumentParser(description='a conferência do Argus para a parte de um olho')
    a.add_argument('acao', choices=['parte']); a.add_argument('pedido'); a.add_argument('olho'); a.add_argument('modelo'); a.add_argument('peso')
    a.add_argument('--resposta', required=True); a.add_argument('--fonte', nargs='*', default=[]); a.add_argument('--compara'); a.add_argument('--modelo-cima')
    a.add_argument('--base', default='HEAD')
    x = a.parse_args()
    print(json.dumps(parte(x.pedido, x.olho, x.modelo, x.peso, x.resposta, x.fonte, x.compara, x.modelo_cima, x.base), ensure_ascii=False))

