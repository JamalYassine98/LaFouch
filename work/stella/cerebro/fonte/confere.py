"""A CONFERÊNCIA: o que se afirma tem de estar na fonte. Um lugar só para essa regra, na conversa (tem_fonte) e no trabalho: cada parte que um olho devolve ao Argus é conferida
pelo código, e nunca de cabeça (parte; quem exige é caminho_da_cabeca.confere).

    ele mexeu no app, ou no site → a porta do Argus
    ele respondeu → os números, medidos pelo código na fonte que ele leu. As palavras são dele, e não se reprovam (dono 15/12)
        o número que é uma contagem (“59 telas”) tem de bater com uma medida: estar escrito em outro lugar não basta. O que o código não mede sobe ao degrau de cima
    e a escada aprende quem dá conta de quê

    python3 work/stella/cerebro/fonte/confere.py parte <pedido> <OLHO> <motor> <peso> --resposta "…" --fonte <arquivos> → docs/status/pc/resultados/<pedido>.conferencia.json"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, re, subprocess

VAZIAS = set('a o e é de do da dos das que em no na nos nas um uma uns umas para pra por com sem se ao aos à às ele ela isso esse essa este esta '
             'não nao sim mais muito já ja eu você voce senhor tela está esta estão tem há foi ser são sao como mas ou'.split())
NUMERO = re.compile(r'(?<![\w./:#-])\d+(?:[.,]\d+)?(?![\w/:-])')      # o solto, e não o pedaço de um id ou de um caminho
CONTAGEM = re.compile(r'(?<![\w./:#-])(\d+)\s+(?:telas?|fichas?|linhas?|itens?|arquivos?|pastas?|se[cç][oõ]es|bot[oõ]es|aprovad[oa]s|olhos|regras|pedidos)\b', re.I)
SECAO = re.compile(r'\b(?:se[cç][aã]o|parte)\s+(\d+[a-z]?)\b')
DIVISA = re.compile(r'^\s*\|[\s:|-]+\|?\s*$')      # a linha que separa o cabeçalho de uma tabela
RESULTADOS = os.path.join('docs', 'status', 'pc', 'resultados')


def palavras(t): return [w for w in re.findall(r'[a-z0-9]+', casa.sem_acento((t or '').lower())) if len(w) > 2 and w not in VAZIAS]


def tem_fonte(diz, fonte, minimo=0.6):
    """a frase está apoiada no texto? A maior parte das palavras dela aparece nele; um número pode ser novo (uma conta)"""
    base = set(palavras(fonte)); p = [w for w in palavras(diz) if not w.isdigit()]
    return bool(base) and (not p or sum(w in base for w in p) / len(p) >= minimo)


# ── a parte de um olho ─────────────────────────────────────────────────────────────────────────────

def parte(pedido, olho, motor, peso, resposta, fontes=(), compara=None, motor_cima=None, base='HEAD', porta=None):
    """→ {'passou', 'motivo', 'fazer'}. compara = a resposta do motor de cima, para a mesma parte"""
    passou, motivo = _a_porta(base, porta or _roda_a_porta); deu, diz, fazer = _os_numeros(resposta or '', fontes, compara, motor_cima)
    r = {'pedido': pedido, 'olho': olho, 'modelo': motor, 'peso': peso, 'passou': passou and deu, 'motivo': '; '.join(motivo + diz) or 'nada a conferir além da fonte', 'fazer': fazer, 'modelo_cima': motor_cima}
    try: import escada; escada.anota_olho(olho, peso, motor, r['passou'] or compara is not None and not fazer)      # (com o de cima: o de baixo acertou se ele confirmou)
    except Exception: pass
    os.makedirs(RESULTADOS, exist_ok=True)
    with open(os.path.join(RESULTADOS, pedido + '.conferencia.json'), 'w', encoding='utf-8') as f: json.dump(r, f, ensure_ascii=False, indent=1)
    return r


def _a_porta(base, porta):
    """ele mexeu no app, ou no site? a porta rápida do Argus diz se passou"""
    mexeu = [f for f in subprocess.run(['git', 'diff', '--name-only', base], capture_output=True, text=True).stdout.split() if f and not f.startswith('docs/status/pc/')]; passou, motivo = True, []
    for lado, pastas in (('app', ('src/', 'www/')), ('site', ('catalogo/', 'www/loja/'))):
        if not any(f.startswith(pastas) for f in mexeu): continue
        deu, diz = porta(lado); passou = passou and bool(deu); motivo.append('a conferência do %s passou' % lado if deu else 'a conferência do %s não passou: %s' % (lado, diz[-300:]))
    return passou, motivo


def _roda_a_porta(lado):
    p = subprocess.run(['python3', casa.robo('argus', 'setor_%s' % lado, 'porta.py'), 'rapida'], capture_output=True, text=True, timeout=1500); return p.returncode == 0, p.stdout + p.stderr


def _os_numeros(resposta, fontes, compara, motor_cima):
    """→ (passou?, os motivos, o que fazer)"""
    texto = ' '.join(fonte(f) for f in fontes); motivo = []
    if fontes and not tem_fonte(resposta, texto): motivo.append('a resposta está nas palavras do olho (o código confere os números, não as palavras)')
    medido = _onde_ele_contou(resposta, {k: v for f in fontes for k, v in medidas(f).items()}); disse, escritos = numeros(resposta), numeros(texto)
    contado = {str(v): '%s: %d %s' % (k[0][:40], v, k[1]) for k, v in sorted(medido.items(), key=lambda x: x[1])}
    if disse & set(contado): motivo.append('contado pelo código (%s)' % '; '.join(contado[n] for n in sorted(disse & set(contado))))
    contagens = {m.group(1) for m in CONTAGEM.finditer(resposta)} if medido else set(); soltos = sorted(disse - escritos - set(contado) | contagens - set(contado))
    if not soltos: return True, motivo, ''
    if compara is None: return False, motivo + ['número sem fonte (%s): confirme no degrau de cima e rode de novo com --compara' % ', '.join(soltos)], 'subir'
    confirmou = soltos == sorted(numeros(compara) - escritos) or set(soltos) <= numeros(compara)
    motivo.append('o %s %s os números (%s)' % (motor_cima or 'degrau de cima', 'confirmou' if confirmou else 'NÃO confirmou', ', '.join(soltos)))
    return confirmou, motivo, '' if confirmou else 'usar a resposta do degrau de cima'


def _onde_ele_contou(resposta, medido):
    """ele disse ONDE contou, pelo título ou pelo número da seção? Só ali vale: o 26 de outra seção não confirma"""
    fala, secoes = set(palavras(resposta)), set(SECAO.findall(casa.sem_acento(resposta.lower())))
    def citou(onde): m = re.match(r'^(\d+[a-z]?)[.)\s]', onde); return bool(set(palavras(onde)) & fala) or bool(m and m.group(1) in secoes)
    ali = {k: v for k, v in medido.items() if citou(k[0])}; return ali or medido


def numeros(t): return {n.replace(',', '.') for n in NUMERO.findall(t or '')}


def fonte(f):
    """o texto de uma fonte: o arquivo inteiro · uma pasta: o nome do que há nela, com e sem a extensão · "tela:<OLHO>": o que está agora na tela do aparelho dele"""
    if os.path.isdir(f): return ' '.join(n + ' ' + os.path.splitext(n)[0] for n in sorted(os.listdir(f)))
    if f.startswith('tela:'):
        import aparelho; o = aparelho.pede(f[5:].strip().upper(), {'faz': 'olha'})
        return ' '.join([str(o.get('tela') or '')] + list(o.get('textos') or [])) if isinstance(o, dict) else ''
    return open(f, encoding='utf-8', errors='ignore').read() if os.path.isfile(f) else ''


def medidas(f):
    """O QUE O CÓDIGO CONTA numa fonte → {(onde, o quê): quantos}: os itens de uma pasta; num texto, as linhas de tabela e os itens de lista de cada título (com o que há dentro dele) e do
    arquivo inteiro. O cabeçalho da tabela não conta"""
    if os.path.isdir(f): return {(f, 'itens'): len(os.listdir(f))}
    if f.startswith('tela:'): return {}
    M, titulos, L = {}, [], fonte(f).split('\n')
    for i, l in enumerate(L):
        m = re.match(r'^(#{1,6})\s+(.+)', l); s = l.strip()
        if m: n = len(m.group(1)); titulos = [t for t in titulos if t[0] < n] + [(n, m.group(2).strip())]; continue
        if s.startswith('|'): o_que = None if DIVISA.match(s) or i + 1 < len(L) and DIVISA.match(L[i + 1]) else 'linhas'
        else: o_que = 'itens' if re.match(r'^([-*+]|\d+[.)])\s+', s) else None
        for onde in [t for _, t in titulos] + [os.path.basename(f)] if o_que else (): M[(onde, o_que)] = M.get((onde, o_que), 0) + 1
    return M


if __name__ == '__main__':
    import argparse
    a = argparse.ArgumentParser(description='a conferência do Argus para a parte de um olho')
    a.add_argument('acao', choices=['parte']); a.add_argument('pedido'); a.add_argument('olho'); a.add_argument('modelo'); a.add_argument('peso')
    a.add_argument('--resposta', required=True); a.add_argument('--fonte', nargs='*', default=[]); a.add_argument('--compara'); a.add_argument('--modelo-cima')
    a.add_argument('--base', default='HEAD')
    x = a.parse_args()
    print(json.dumps(parte(x.pedido, x.olho, x.modelo, x.peso, x.resposta, x.fonte, x.compara, x.modelo_cima, x.base), ensure_ascii=False))
