# A CONFERÊNCIA DA STELLA (dono 07/12, ponto 2: "pensar e conferir antes de responder") — UM lugar só para a regra fixa "o que ela afirma
# tem de estar na fonte": usada na conversa (robos/argus/motor/pede_stella.py), na ata da reunião (ata.py) e — 12/12 — na CONFERÊNCIA DO
# ARGUS de cada parte que um olho devolve (parte, abaixo; o trabalho.py exige que ela rode para cada pedido).
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import re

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
#   · a resposta → tem_fonte nas palavras E nos NÚMEROS: o número afirmado tem de estar na fonte; o que foi CONTADO (não está escrito em
#     lugar nenhum) só vale confirmado pelo degrau de cima (--compara: a mesma parte refeita no motor acima dá o mesmo número);
#   · o resultado volta à ESCADA (escada.anota_olho): é assim que ela aprende a pesar cada olho.
# Grava docs/status/pc/resultados/<pedido>.conferencia.json na pasta do trabalho — o trabalho.py não dá o pedido por pronto sem ela.
import json, os, subprocess
NUM = re.compile(r'(?<![\w./:#-])\d+(?:[.,]\d+)?(?![\w/:-])')   # o número solto (não o pedaço de um id, de um caminho ou de arquivo:linha)


def numeros(t): return set(n.replace(',', '.') for n in NUM.findall(t or ''))


def fonte(f):
    """o texto de uma fonte: o arquivo inteiro; a PASTA = os nomes do que tem dentro, com e sem a extensão (teste 5, 12/12: "7 fichas em
    .claude/agents/" estava certo e a conferência recusou, porque só sabia ler arquivo)."""
    if os.path.isdir(f): return ' '.join(n + ' ' + os.path.splitext(n)[0] for n in sorted(os.listdir(f))) + ' %d' % len(os.listdir(f))
    return open(f, encoding='utf-8', errors='ignore').read() if os.path.isfile(f) else ''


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
    if fontes and not tem_fonte(resposta, texto): passou = False; motivo.append('a resposta não está apoiada na fonte (%s)' % ', '.join(fontes))
    soltos = sorted(numeros(resposta) - numeros(texto))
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
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    a = argparse.ArgumentParser(description='a conferência do Argus para a parte de um olho')
    a.add_argument('acao', choices=['parte']); a.add_argument('pedido'); a.add_argument('olho'); a.add_argument('modelo'); a.add_argument('peso')
    a.add_argument('--resposta', required=True); a.add_argument('--fonte', nargs='*', default=[]); a.add_argument('--compara'); a.add_argument('--modelo-cima')
    a.add_argument('--base', default='HEAD')
    x = a.parse_args()
    print(json.dumps(parte(x.pedido, x.olho, x.modelo, x.peso, x.resposta, x.fonte, x.compara, x.modelo_cima, x.base), ensure_ascii=False))

