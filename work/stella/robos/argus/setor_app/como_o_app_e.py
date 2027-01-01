"""COMO O APP É: o que uma tela aprovada tem, e o que um botão faz. É uma caixa da página da FONTE, no circuito."""
import os, re
import casa
import mapa_do_app as mapa

# onde está escrito o que um botão faz, na ordem em que vale: a regra da família, como o código funciona · quantas linhas de cada
BOTOES = (('work/stella/memoria/conhecimentos/03-botoes.md', 3), ('docs/APP-COMO-FUNCIONA.md', 2))
NAO_DIZEM = {'que', 'serve', 'para', 'botao', 'botão', 'faz', 'esse', 'este', 'esta', 'essa', 'tela', 'argus', 'senhor', 'qual', 'como', 'uma', 'com'}


def tela(busca, robo):
    """como ela foi aprovada, e o que tem nela"""
    diz = []
    for x in mapa.aprovados(busca)[:3]:
        L = [('%s (%s)' % (l.get('nome'), l.get('faz')) if isinstance(l, dict) else str(l))[:70] for l in (x.get('ligacoes') or [])[:12]]
        diz.append('- a tela "%s" (aprovada %s): %s%s' % (x['tela'], x.get('aprovacao') or '?', x.get('lugar_mapa') or x.get('titulo') or '', '; os botões e linhas: ' + ', '.join(L) if L else ''))
    return '\n'.join(diz)


def botao(busca, robo):
    """o que o mapa do app viu o botão fazer; depois, do que está escrito, as linhas que têm pelo menos metade das palavras dele"""
    t = (busca or '').lower(); W = [w for w in re.findall(r'[\wà-ú]+', t) if len(w) >= 3 and w not in NAO_DIZEM] + (['+'] if '+' in t else [])
    achou = [(k, '- no app, em %s, o botão “%s”: %s' % (mapa._nome(n), b['nome'], b['faz'])) for k, n, b in mapa.botoes(W)[:3]]
    for arq, n in BOTOES if W else ():
        try: L = open(os.path.join(casa.raiz(), arq), encoding='utf-8').read().splitlines()
        except OSError: continue
        nota = sorted(((sum(w in l.lower() for w in W), i, l) for i, l in enumerate(L)), key=lambda x: -x[0])
        achou += [(k, '- %s:%d — %s' % (os.path.basename(arq), i + 1, re.sub(r'\s+', ' ', l)[:300])) for k, i, l in nota if k >= max(1, (len(W) + 1) // 2)][:n]
    return '\n'.join(t for _, t in sorted(achou, key=lambda x: -x[0])[:6])
