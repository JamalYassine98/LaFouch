"""COMO O APP É: o que uma tela aprovada tem, e o que um botão faz. E CONFERE UMA TELA: a de hoje com o retrato que o dono aprovou. São duas caixas das páginas da FONTE, no circuito."""
import glob, json, os, re
import casa

# onde está escrito o que um botão faz, na ordem em que vale: a regra da família, os botões de cada tela, como o código funciona · quantas linhas de cada
BOTOES = (('work/stella/memoria/conhecimentos/03-botoes.md', 3), ('docs/APP-BOTOES.md', 2), ('docs/APP-COMO-FUNCIONA.md', 2))
NAO_DIZEM = {'que', 'serve', 'para', 'botao', 'botão', 'faz', 'esse', 'este', 'esta', 'essa', 'tela', 'argus', 'senhor', 'qual', 'como', 'uma', 'com'}


def retratos(busca):
    """os retratos aprovados das telas que a busca nomeia: “ajustes” acha Ajustes, e “a tela de Ajustes” também. O nome exato primeiro; depois o mais comprido"""
    b = (busca or '').lower().strip(); L = []
    for f in sorted(glob.glob(os.path.join(casa.robo('argus', 'retratos', 'app'), '*.json'))) if b else ():
        try: x = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        n = (x.get('tela') or '').lower().strip()
        if n and (b in n or re.search(r'\b%s\b' % re.escape(n), b)): L.append(x)
    return sorted(L, key=lambda x: ((x.get('tela') or '').lower() != b, -len(x.get('tela') or '')))


def tela(busca, robo):
    """como ela foi aprovada, e o que tem nela"""
    diz = []
    for x in retratos(busca)[:3]:
        L = [('%s (%s)' % (l.get('nome'), l.get('faz')) if isinstance(l, dict) else str(l))[:70] for l in (x.get('ligacoes') or [])[:12]]
        diz.append('- a tela "%s" (aprovada %s): %s%s' % (x['tela'], x.get('aprovacao') or '?', x.get('lugar_mapa') or x.get('titulo') or '', '; os botões e linhas: ' + ', '.join(L) if L else ''))
    return '\n'.join(diz)


def botao(busca, robo):
    """as linhas que têm pelo menos metade das palavras dele"""
    t = (busca or '').lower(); W = [w for w in re.findall(r'[\wà-ú]+', t) if len(w) >= 3 and w not in NAO_DIZEM] + (['+'] if '+' in t else []); achou = []
    for arq, n in BOTOES if W else ():
        try: L = open(os.path.join(casa.raiz(), arq), encoding='utf-8').read().splitlines()
        except OSError: continue
        nota = sorted(((sum(w in l.lower() for w in W), i, l) for i, l in enumerate(L)), key=lambda x: -x[0])
        achou += [(k, '- %s:%d — %s' % (os.path.basename(arq), i + 1, re.sub(r'\s+', ' ', l)[:300])) for k, i, l in nota if k >= max(1, (len(W) + 1) // 2)][:n]
    return '\n'.join(t for _, t in sorted(achou, key=lambda x: -x[0])[:6])


def confere_tela(busca, robo, quem=None):
    """CONFERE UMA TELA: o app de hoje com o retrato, peça por peça, no navegador do PC; a primeira câmera do Argus a mostra, e fica parada no defeito. Uns 20 s. Tela sem retrato: '' """
    if not retratos(busca): return ''
    import aparelho; return aparelho.pede(casa.OLHOS_TODOS[0], {'faz': 'confere', 'tela': busca})
